label day1:
    $ day = timeline_day01
    $ day_num = "Day 1"
    $ time = timeline_timeday
    $ location = location_entrance


    scene cg black
    show screen quick_menu
    play sound busengine
    mys_k "{i}How does one preserve and treasure memories?{/i}"
    mys_k "{i}Memories can be incredibly valuable, as some of us may want to remember certain moments of our lives.{/i}"
    mys_k "{i}It could be a good one that made you smile, or a bad thing that taught you a lesson.{/i}"
    mys_k "{i}Unfortunately, some of these wonderful moments can be forgotten.{/i}"
    mys_k "{i}Most things do not last forever. Everything is meant to change or fade away through time.{/i}"
    mys_k "{i}Memories are one of them.{/i}"
    mys_k "{i}What can I do to make mine last forever? Is it even possible? Is it a greedy request?{/i}"
    mys_k "{i}Some people say that all good things come to an end.{/i}"
    mys_k "{i}I don't want to accept that!{/i}"
    mys_k "{i}That's why I'll take the chance to find a way to keep all of my greatest memories!{/i}"

    play sound busdoor
    con "LAST STOP, CAMP BUDDY!"
    hide screen quick_menu
    scene cg white with dissolve
    show cg arrival1 with dissolve
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    voice audio.keitaro_vs1_line1
    mys_k "Let’s see... It should be right about here."

    voice audio.keitaro_vs1_line2
    mys_k "Ohh! Camp Buddy!"

    show cg arrival2 with Dissolve(0.25)
    voice audio.keitaro_vs1_line3
    mys_k "It looks so amazing!"


    voice audio.keitaro_vs1_line4
    mys_k "This must be the place Hiro was telling me about!"


    show cg arrival1 with Dissolve(0.1)

    voice audio.keitaro_vs1_line5
    mys_k "I hope I’m not too late, though. I should have arrived about an hour ago."

    voice audio.keitaro_vs1_line6
    mys_k "I'll get a scolding from him if he finds out that I overslept again..."
    mys_k "..."

    voice audio.keitaro_vs1_line7
    mys_k "It’s pretty quiet here for some reason."

    voice audio.keitaro_vs1_line8
    mys_k "Shouldn't summer camps be lively and fun?"

    voice audio.keitaro_vs1_line9
    mys_k "To be honest, I'm still kind of nervous. I'm not really the type of person who attends summer camps."


    show cg arrival2 with Dissolve(0.1)
    voice audio.keitaro_vs1_line10
    mys_k "But this is going to be a new experience for me!"

    voice audio.keitaro_vs1_line11
    mys_k "I guess it's time to take a picture!"
    scene cg black with dissolve

    scene bg_entrance_day with dissolve
    show screen location
    show screen timeline
    play sound camerashot
    show keitaro_casual at center
    show keitaro normal1 at center
    with flash
    voice audio.keitaro_vs1_line12
    mys_k "....Aaand there!"

    voice audio.keitaro_vs1_line13
    mys_k "Wow! Such a nice shot!"

    show keitaro grin1 at center
    voice audio.keitaro_vs1_line14
    mys_k "Another picture for my album!"

    voice audio.keitaro_vs1_line15
    mys_k "It's been a while since I last met up with Hiro. I'm sure he'd like to see all of the photographs I've been taking since the start of summer vacation."

    voice audio.keitaro_vs1_line16
    mys_k "I know how much he loves looking at my photograph album!"

    hide keitaro_casual
    hide keitaro grin1
    show keitaro2_casual at center
    show keitaro2 confused1 at center
    voice audio.keitaro_vs1_line17
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    mys_k "Speaking of Hiro, where is he?"

    scene cg hiro1 with dissolve
    play music autumn_racoon loop
    voice audio.hiro_vs1_line1
    mys_hiro "KEITARO!!"

    voice audio.hiro_vs1_line2
    mys_hiro "I’m so glad you made it!"

    voice audio.keitaro_vs1_line18
    k "Hiro! There you are!"

    voice audio.hiro_vs1_line3
    hi "What took you so long? I was looking for you!"

    voice audio.hiro_vs1_line4
    hi "For a second there, I thought you already ditched me."

    voice audio.keitaro_vs1_line19
    k "Huh? No! I wouldn’t do something like that!"

    show cg hiro2 with Dissolve(0.1)
    voice audio.hiro_vs1_line5
    hi "Hahaha! I’m just kidding!"

    scene bg_entrance_day with dissolve
    show keitaro_casual at left2
    show keitaro normal1 at left2
    show hiro_casual at right2
    show hiro normal1 at right2
    voice audio.hiro_vs1_line6
    hi "I see that you brought your camera with you!"

    show hiro laugh1 at right2
    voice audio.hiro_vs1_line7
    hi "That is so you!"

    show keitaro grin1 at left2
    voice audio.keitaro_vs1_line20
    k "Of course! I can’t miss this opportunity to add new pictures to my collection!"

    hide hiro_casual
    hide hiro laugh1
    show hiro2_casual at right2
    show hiro2 compassion2 at right2
    voice audio.hiro_vs1_line8
    hi "You’re pretty late though… as usual!"

    voice audio.hiro_vs1_line9
    hi "I bet you overslept again."

    hide keitaro_casual
    hide keitaro grin1
    show keitaro2_casual at left2
    show keitaro2 angry1 at left2
    voice audio.keitaro_vs1_line21
    k "Hey! In my defense, I am absolutely, one-hundred percent sure that I remembered to set my alarm clock!"

    hide hiro2_casual
    hide hiro2 compassion2
    show hiro_casual at right2
    show hiro laugh2 at right2
    voice audio.hiro_vs1_line10
    hi "Yeah, you haven’t changed at all! Hahaha!"

    show keitaro2 compassion3 at left2
    voice audio.keitaro_vs1_line22
    k "Actually, I was worried you wouldn’t find this place."

    voice audio.keitaro_vs1_line23
    k "You’re usually bad with directions."

    show hiro pout1 at right2
    voice audio.hiro_vs1_line11
    hi "Hey!"

    hide hiro_casual
    hide hiro pout1
    show hiro2_casual_blush1 at right2
    show hiro2 compassion3 at right2
    voice audio.hiro_vs1_line12
    hi "Well… Yeah you’re right."

    hide keitaro2_casual
    hide keitaro2 compassion3
    show keitaro_casual at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_vs1_line24
    k "Hahaha!"

    hide hiro2_casual_blush1
    hide hiro2 compassion3
    show hiro_casual at right2
    show hiro talking1 at right2
    show keitaro normal1 at left2
    voice audio.hiro_vs1_line13
    hi "Anyway, this is the \"Camp Buddy\" place I told you about!"

    hide hiro_casual
    hide hiro talking1
    show hiro2_casual at right2
    show hiro2 compassion2 at right2
    voice audio.hiro_vs1_line14
    hi "It’s kinda one of those summer camping thingies."

    voice audio.hiro_vs1_line15
    hi "I know you like to take pictures of nature and stuff too."

    hide hiro2_casual
    hide hiro2 compassion2
    show hiro_casual at right2
    show hiro grin1 at right2
    voice audio.hiro_vs1_line16
    hi "So I figured it would be nice to spend our summer here!"

    show hiro normal1 at right2
    show keitaro excited1 at left2
    voice audio.keitaro_vs1_line25
    k "Yeah! I actually read about it in their brochure on my way here."

    voice audio.keitaro_vs1_line26
    k "It said: Camp Buddy is a scout-themed adventure summer camp!"

    voice audio.keitaro_vs1_line27
    k "They have activities like swimming, hiking, and of course, camping!"

    show hiro grin1 at right2
    voice audio.hiro_vs1_line17
    hi "Yup! I knew you would like it!"

    show keitaro amazed1 at left2
    voice audio.keitaro_vs1_line28
    k "I’m really excited about it!"

    show keitaro smile1 at left2
    voice audio.keitaro_vs1_line29
    k "Thank you so much for bringing me here!"

    show hiro talking2 at right2
    voice audio.hiro_vs1_line18
    hi "It’s my pleasure!"

    hide hiro_casual
    hide hiro talking2
    show hiro2_casual at right2
    show hiro2 compassion1 at right2
    voice audio.hiro_vs1_line19
    hi "If there’s anyone I would want to spend my summer with, it would be you, Keitaro."

    hide hiro2_casual
    hide hiro2 compassion1
    show hiro_casual at right2
    show hiro smile1 at right2
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    voice audio.hiro_vs1_line20
    hi "Come on! Let’s go inside!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)


    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop
    show keitaro_casual at left2
    show keitaro surprised2 at left2
    show hiro_casual at right2
    show hiro surprised1 at right2
    voice audio.keitaro_v_amazed2
    k "Wow! This place is bigger than I thought!"
    k "Those cabins look comfy!"
    k "I can see the mountains and the lake from here too."

    voice audio.hiro_v_agree1
    hi "Yeah! You’re right!"

    show hiro grin1 at right2
    hi "I’m really getting pumped up to see the activities we’re gonna be doing here!"

    show keitaro grin1 at left2
    voice audio.keitaro_v_excited2
    k "Me too!"

    show keitaro_casual at center
    show keitaro grin1 at center
    show hiro_casual at right
    show hiro grin1 at right
    with MoveTransition(0.3)

    show yoshinori_camp at left
    show yoshinori normal1 at left
    with Dissolve(0.25)

    show keitaro awkward1 at center
    show hiro surprised1 at right
    voice audio.yoshinori_v_greeting2
    mys_yoshi "Attention!"

    hide keitaro_casual
    hide keitaro awkward1
    show keitaro2_casual at center
    show keitaro2 sad2 at center
    voice audio.keitaro_v_thinking3
    k "Oh! Umm... Hi!"

    show hiro talking2 at right
    voice audio.hiro_v_greeting1
    hi "Heya, mister!"

    show yoshinori laugh1 at left
    voice audio.yoshinori_v_laugh1
    mys_yoshi "Welcome to Camp Buddy! How may I help you two?"

    show hiro talking1 at right
    voice audio.hiro_v_goro2
    hi "We’re here to join Camp Buddy, sir!"

    show yoshinori surprised1 at left
    voice audio.yoshinori_v_surprised4a
    mys_yoshi "Join? Oh! You two must be Mr. Nagame and Mr. Akiba?"

    show hiro smile1 at right
    voice audio.hiro_v_agree2a
    hi "Yup. That’s us!"

    show yoshinori normal1 at left
    voice audio.yoshinori_v_agree2b
    mys_yoshi "Yes, I was expecting you both."

    show yoshinori talking1 at left
    voice audio.Yoshinori_v_conjunction1a
    yo "My name is Yoshinori Nagira!"

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at left
    show yoshinori2 talking1 at left
    voice audio.yoshinori_v_compassion2a
    yo "And I am the scoutmaster of Camp Buddy!"

    hide keitaro2_casual
    hide keitaro2 sad2
    show keitaro_casual at center
    show keitaro laugh1 at center
    show hiro normal1 at right
    voice audio.keitaro_v_goro2
    k "It’s a pleasure to meet you, sir!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at left
    show yoshinori laugh1 at left
    voice audio.yoshinori_v_amazed3
    yo "Wow! Such enthusiasm!"
    yo "I can see you two have the potential to become great scouts!"

    hide yoshinori_camp
    hide yoshinori laugh1
    show yoshinori2_camp at left
    show yoshinori2 talking3 at left
    voice audio.yoshinori_v_encourage1
    yo "It brings a tear to my eye knowing that our youth today still shows interest for honorary activities!"

    show keitaro awkward1 at center
    show hiro serious2 at right
    voice audio.yoshinori_v_aimforbest1
    yo "I am most proud of you two for taking the initiative to seek out doing what’s right for our community."

    voice audio.yoshinori_v_conjunction3a
    yo "And, as a scoutmaster I swore never to turn my back on those who—"

    hide hiro_casual
    hide hiro serious2
    show hiro2_casual at right
    show hiro2 awkward3 at right
    voice audio.hiro_v_thinking1
    hi "S-Sir…"

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at left
    show yoshinori surprised2 at left
    voice audio.yoshinori_v_panic1
    yo "Ehem... Ahh, yes."

    show yoshinori talking1 at left
    voice audio.yoshinori_v_ignored1
    yo "Why don't you two have a look around the camp while I prepare your accommodations?"

    voice audio.yoshinori_v_idea2
    yo "I'll let my best scout guide you around the camp and introduce you to the other campers!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_natsumi2
    yo "Natsumi!"


    show yoshinori_camp at p4_1
    show yoshinori talking1 at p4_1
    show keitaro_casual at p4_3
    show keitaro awkward1 at p4_3
    show hiro2_casual at p4_4
    show hiro2 awkward4 at p4_4
    with MoveTransition(0.3)

    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    with dissolve

    voice audio.natsumi_v_reportingforduty2
    n "Natsumi, reporting for duty!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_request2
    yo "Would you please attend to our new campers and give them a tour of Camp Buddy?"

    show natsumi smile1 at p4_2
    voice audio.natsumi_v_agree1a
    n "With pleasure, sir!"

    show yoshinori smile1 at p4_1
    voice audio.yoshinori_v_atoffice2
    yo "I'll be taking my leave now. Take care of them. Alright, Natsumi?"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree2a
    n "Roger that!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (0.5, hard=True)

    scene cg natsumi4 with fade
    play music summer_beetle loop
    voice audio.natsumi_vs2_line1
    n "Greetings!"

    voice audio.hiro_vs2_line1
    hi "Hahaha! No need to be so formal, dude!"

    voice audio.hiro_vs2_line2
    hi "Just a simple “hi” is cool."

    voice audio.natsumi_vs2_line2
    n "Oh, I apologize."

    show cg natsumi2 with Dissolve(0.1)
    voice audio.natsumi_vs2_line3
    n "It’s just that I always treat people with utmost respect."

    voice audio.keitaro_vs2_line1
    k "It’s alright, you can greet us any way you like to."

    show cg natsumi1 with Dissolve(0.1)
    voice audio.natsumi_vs2_line4
    n "I’m afraid we haven’t introduced ourselves properly."

    voice audio.natsumi_vs2_line5
    n "My name is Natsumi Hamasaki."

    voice audio.natsumi_vs2_line6
    n "Scoutmaster Yoshinori has put me in charge of some of the tasks here."

    voice audio.keitaro_vs2_line2
    k "Oh! It’s so nice to meet you."

    show cg natsumi3 with Dissolve(0.1)
    voice audio.natsumi_vs2_line7
    n "It’s my pleasure to meet you both as well!"

    scene bg_campsiteday with dissolve
    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro_casual at center
    show keitaro normal1 at center
    show hiro_casual at right
    show hiro normal1 at right
    voice audio.natsumi_vs2_line8
    n "You two must be Keitaro and Hiro."

    show natsumi talking1 at left
    voice audio.natsumi_vs2_line9
    n "Scoutmaster Yoshi and I were expecting you."

    voice audio.natsumi_vs2_line10
    n "Whenever you need anything, you can always approach me."

    show natsumi laugh1 at left
    voice audio.natsumi_vs2_line11
    n "I’ll make sure to contribute towards your memorable experience here at Camp Buddy!"

    show hiro grin1 at right
    voice audio.hiro_vs2_line3
    hi "Thanks, dude!"

    hide hiro_casual
    hide hiro grin1
    show hiro2_casual at right
    show hiro2 confused1 at right
    voice audio.hiro_vs2_line4
    hi "Is there a place here where we could get some grub?"

    show hiro2 hungry1 at right
    voice audio.hiro_vs2_line5
    hi "I’m starving!"

    hide keitaro_casual
    hide keitaro normal1
    show keitaro2_casual_blush1 at center
    show keitaro2 shy1
    voice audio.keitaro_vs2_line3
    k "H-Hiro!"

    hide keitaro2_casual_blush1
    hide keitaro2 shy1
    show keitaro2_casual at center
    show keitaro2 awkward1 at center
    voice audio.natsumi_vs2_line12
    n "Hahaha! It’s alright. Scoutmaster Yoshi ordered me to give you guys a quick tour around the campgrounds!"

    show natsumi normal1 at left
    voice audio.natsumi_vs2_line13
    n "Let's start with the mess hall."

    voice audio.natsumi_vs2_line14
    n "I'm sure Hiro can get something nice from there."

    hide hiro2_casual
    hide hiro2 hungry1
    show hiro_casual at right
    show hiro cheer1 at right
    voice audio.hiro_vs2_line6
    hi "Woohoo! Now we’re talking!"

    show natsumi smile1 at left
    voice audio.natsumi_vs2_line15
    n "Just follow me!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)

    $ renpy.pause (3.0, hard=True)

    $ time = timeline_timeday
    $ location = location_messhall
    scene bg_messhall_day_crowd with dissolve
    play music warm_touch loop
    play bgsound messhall loop
    show screen location
    show screen timeline
    show screen quick_menu
    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro_casual at center
    show keitaro normal1 at center
    show hiro_casual at right
    show hiro normal1 at right
    voice audio.natsumi_v_welcome1
    n "Welcome to the mess hall!"

    show hiro craving2 at right
    voice audio.hiro_v_mmm2
    hi "Mmmmm! It smells so good here!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_amazed1
    k "Yeah. A bit crowded as well."

    show natsumi smile1 at left
    voice audio.natsumi_v_agree3a
    n "Yes! Most of the campers hang out here."

    show natsumi talking1 at left
    voice audio.natsumi_v_theresmore2
    n "Also, this is where we’ll have our daily meals!"
    n "Our chef serves only the healthiest food, packed with energy and nutrition!"

    show natsumi surprised2 at left
    voice audio.natsumi_v_surprised1
    n "Oh! You guys should try out the pizza here! It’s delicious!"

    show natsumi laugh1 at left
    voice audio.natsumi_v_excited1
    n "Drizzled with bacon and lots of cheese!"

    hide hiro_casual
    hide hiro craving2
    show hiro2_casual at right
    show hiro2 playful2 at right
    voice audio.hiro_v_scheming2
    hi "Pfft! So much for nutrition…"

    hide keitaro_casual
    hide keitaro surprised1
    show keitaro2_casual at center
    show keitaro2 shy1 at center
    voice audio.keitaro_v_hiro7
    k "Hey, Hiro...! Sshh!"

    show hiro2 playful1 at right
    voice audio.hiro_v_laugh2
    hi "Oopsie."

    show natsumi talking1 at left
    voice audio.natsumi_v_rush1
    n "Come on guys, let’s go get som—"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at left
    show natsumi2 surprised1 at left
    show keitaro2 confused1 at center
    show hiro2 surprised2 at right
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.yoichi_vs3_line1
    mys_yoichi "I TOLD YOU I WANT IT, SO JUST GIVE IT TO ME!"

    voice audio.keitaro_v_surprised6
    k "Huh?"

    show hiro2 surprised3 at right
    voice audio.hiro_vs3_line1
    hi "There’s a commotion over there!"

    scene cg yoichi2 with dissolve
    play music winter_wolf loop
    voice audio.hunter_vs3_line1
    mys_hunter "This is mine…"

    show cg yoichi1 with Dissolve(0.1)
    voice audio.yoichi_vs3_line2
    mys_yoichi "Do I look like I frikkin’ care?!"

    voice audio.hunter_vs3_line2
    mys_hunter "C-Can you please just get your own?"


    show cg yoichi2 with Dissolve(0.1)
    voice audio.yoichi_vs3_line3
    mys_yoichi "Heh! Is that so?!"


    show cg yoichi1 with dissolve
    voice audio.yoichi_vs3_line4
    mys_yoichi "You asked for it!"

    scene bg_messhall_day_crowd with dissolve
    show natsumi2_camp at left
    show natsumi2 sigh1 at left
    show keitaro2_casual at center
    show keitaro2 worry1 at center
    show hiro_casual at right
    show hiro worry1 at right
    voice audio.natsumi_vs3_line1
    n "Ugh… not again…"

    scene bg_messhall_day_crowd with dissolve
    show hunter_camp at left2
    show hunter sad1 at left2
    show yoichi_camp at right2
    show yoichi normal1 at right2
    voice audio.hunter_vs3_line3
    mys_hunter "But this is the last piece from the lunch counter…"

    show yoichi angry1 at right2
    voice audio.yoichi_vs3_line5
    mys_yoichi "I told you, I already ate mine!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at right2
    show yoichi2 angry3 at right2
    voice audio.yoichi_vs3_line6
    mys_yoichi "But I’m still hungry—"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at right2
    show yoichi angry1 at right2
    voice audio.yoichi_vs3_line7
    mys_yoichi "SO GIVE ME YOURS!" with vpunch

    show hunter worry1 at left2
    voice audio.hunter_vs3_line4
    mys_hunter "G-Go away..!!"

    hide hunter_camp
    hide hunter worry1
    with moveoutleft

    show yoichi rage2 at right2
    voice audio.yoichi_vs3_line8
    mys_yoichi "GRAAAGHH! YOU’RE NOT GOING ANYWHERE!!!" with vpunch

    hide yoichi_camp
    hide yoichi rage2
    with moveoutleft

    show natsumi2_camp at left
    show natsumi2 serious1 at left
    show keitaro2_casual at center
    show keitaro2 worry2 at center
    show hiro2_casual at right
    show hiro2 panic2 at right
    with dissolve

    voice audio.hiro_vs3_line2
    hi "H-Hey, he’s going after that guy! Shouldn’t we do something?"

    show natsumi2 angry1 at left
    voice audio.natsumi_vs3_line2
    n "Don’t worry, I'll handle this."

    show natsumi2 angry4 at left
    voice audio.natsumi_vs3_line3
    n "YOICHI!!!"

    show natsumi2_camp at p4_2
    show natsumi2 angry4 at p4_2
    show keitaro2_casual at p4_3
    show keitaro2 worry2 at p4_3
    show hiro2_casual at p4_4
    show hiro2 panic2 at p4_4
    with MoveTransition(0.3)

    show yoichi_camp at p4_1
    show yoichi annoyed5 at p4_1
    with dissolve

    voice audio.yoichi_vs3_line9
    yi "What?!"

    voice audio.natsumi_vs3_line4
    n "What did I tell you about manners?!"

    hide yoichi_camp
    hide yoichi annoyed5
    show yoichi2_camp at p4_1
    show yoichi2 annoyed4 at p4_1
    voice audio.yoichi_vs3_line10
    yi "Pfft! Manners-shmanners! Who are you? My mom?!"

    show natsumi2 angry1 at p4_2
    voice audio.natsumi_vs3_line5
    n "We have new members here and the first thing you show them is your rotten attitude?"

    show yoichi2 confused3 at p4_1
    voice audio.yoichi_vs3_line11
    yi "New members?!"

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p4_2
    show natsumi angry3 at p4_2
    voice audio.natsumi_vs3_line6
    n "Yes, and they are right beside me."

    hide natsumi_camp
    hide natsumi angry3
    show natsumi2_camp at p4_2
    show natsumi2 angry1 at p4_2
    voice audio.natsumi_vs3_line7
    n "You should at least try to give them a good first impression!"

    show yoichi2 annoyed2 at p4_1
    voice audio.yoichi_vs3_line12
    yi "Tch! Who needs first impressions?! Shouldn’t they know by now that this camp sucks?!"

    show natsumi2 angry2 at p4_2
    voice audio.natsumi_vs3_line8
    n "Hey! Don’t go there!"

    show natsumi2 sigh1 at p4_2
    voice audio.natsumi_vs3_line9
    n "This is the reason why some guys quit the camp."

    voice audio.natsumi_vs3_line10
    n "You’re always scaring them away."

    show hiro2 serious1 at p4_4
    hi "..."

    show keitaro2 awkward1 at p4_3
    voice audio.keitaro_vs3_line2
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    k "Umm..."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_2
    show natsumi panic1 at p4_2
    voice audio.natsumi_vs3_line11
    n "A-Ah! I’m really sorry about that!"

    show natsumi sad2 at p4_2
    voice audio.natsumi_vs3_line12
    n "Just introduce yourself to them, Yoichi!"

    play music warm_touch fadein 2.0
    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_1
    show yoichi annoyed2 at p4_1
    voice audio.yoichi_vs3_line13
    yi "Hmph! Fine."

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_vs3_line14
    yi "Hi. My name is Yoichi Yukimura… blah blah…"

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at p4_2
    show natsumi2 sad2 at p4_2
    voice audio.natsumi_vs3_line13
    n "Let me apologize on his behalf for such terrible attitude..."

    show natsumi2 sigh2 at p4_2
    voice audio.natsumi_vs3_line14
    n "Yoichi here is quite hard-headed… most of the time."

    hide natsumi2_camp
    hide natsumi2 sigh2
    show natsumi_camp at p4_2
    show natsumi compassion1 at p4_2
    voice audio.natsumi_vs3_line15
    n "A-Anyway, I'd like you to meet our new camp buddies."

    show natsumi normal1 at p4_2
    voice audio.natsumi_vs3_line16
    n "This is Hiro."

    show hiro2 confused1 at p4_4
    voice audio.hiro_vs3_line3
    hi "Uhhh... Hello?"

    show yoichi annoyed3 at p4_1
    yi "*stares*"

    hide yoichi_camp
    hide yoichi annoyed3
    show yoichi2_camp at p4_1
    show yoichi2 annoyed4 at p4_1
    voice audio.yoichi_vs3_line15
    yi "He looks dumb."

    hide hiro2_casual
    hide hiro2 confused1
    show hiro_casual at p4_4
    show hiro angry5 at p4_4
    voice audio.hiro_vs3_line4
    hi "WHAT DID YOU JUST SAY TO ME?!"

    show natsumi angry4 at p4_2
    voice audio.natsumi_vs3_line17
    n "YOICHI!!! Stop that!"

    show yoichi2 pain1 at p4_1
    play sound headbonk
    n "*hits Yoichi on the head*" with vpunch

    voice audio.yoichi_vs3_line16
    yi "Owww!"

    hide natsumi_camp
    hide natsumi angry4
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    voice audio.natsumi_vs3_line18
    n "A-Ahh… I'm terribly sorry, Hiro."

    hide hiro_casual
    hide hiro angry5
    show hiro2_casual at p4_4
    show hiro2 annoyed1 at p4_4
    voice audio.hiro_vs3_line5
    hi "Hmph. Watch your mouth!"

    show yoichi2 confused1 at p4_1
    voice audio.yoichi_vs3_line17
    yi "Who’s the other one?"

    show keitaro2 awkward2 at p4_3
    voice audio.keitaro_vs3_line3
    k "U-Umm…"

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_vs3_line19
    n "His name is Keitaro."

    hide keitaro2_casual
    hide keitaro2 awkward2
    show keitaro_casual at p4_3
    show keitaro awkward1 at p4_3
    voice audio.keitaro_vs3_line4
    k "N-Nice to meet you, Yoichi."

    show yoichi2 sniff1 at p4_1
    voice audio.yoichi_vs3_line18
    yi "Hmmm… *sniff* *sniff*"

    hide yoichi2_camp
    hide yoichi2 sniff1
    show yoichi_camp at p4_1
    show yoichi shy1 at p4_1
    voice audio.yoichi_vs3_line19
    yi "You smell nice."

    hide yoichi_camp
    hide yoichi shy1
    show yoichi2_camp at p4_1
    show yoichi2 annoyed1 at p4_1
    voice audio.yoichi_vs3_line20
    yi "But you look as dumb as your friend here."

    hide hiro2_casual
    hide hiro2 annoyed1
    show hiro_casual at p4_4
    show hiro angry5 at p4_4
    voice audio.hiro_vs3_line6
    hi "HOW DARE YOU!" with vpunch

    show natsumi2 panic1 at p4_2
    voice audio.natsumi_vs3_line20
    n "Please stop!"

    hide natsumi2_camp
    hide natsumi2 panic1
    show natsumi_camp at p4_2
    show natsumi shy2 at p4_2
    voice audio.natsumi_vs3_line21
    n "Yoichi, why don’t you go outside and play instead?"

    show yoichi2 angry4 at p4_1
    voice audio.yoichi_vs3_line21
    yi "Well, I was going to in the first place!"

    show yoichi2 tired2 at p4_1
    voice audio.yoichi_vs3_line22
    yi "I was getting bored here anyway."

    $ renpy.music.stop(channel='music', fadeout = 3.0)

    hide yoichi2_camp
    hide yoichi2 tired2
    with dissolve

    show natsumi_camp at left
    show natsumi sigh2 at left
    show keitaro_casual at center
    show keitaro awkward1 at center
    show hiro_casual at right
    show hiro annoyed3 at right
    with MoveTransition(0.3)

    voice audio.hiro_v_angry3
    hi "I can’t believe that guy!"
    hi "No wonder this place is called a ‘mess’ hall."

    hide keitaro_casual
    hide keitaro awkward1
    show keitaro2_casual at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "Just ignore him for now, Hiro… We don’t want to get in trouble on our first day…"

    hide hiro_casual
    hide hiro annoyed3
    show hiro2_casual at right
    show hiro2 pout1 at right
    voice audio.hiro_v_hmph2
    hi "You know I can't just stay quiet when someone says mean things about you."

    hide keitaro2_casual
    hide keitaro2 sigh1
    show keitaro_casual at center
    show keitaro compassion1 at center
    voice audio.keitaro_v_worry3a
    k "We’re here to have a great time, right?"

    show keitaro compassion2 at center
    k "Let's just forget about it. Okay?"

    show hiro2 sigh1 at right
    voice audio.hiro_v_sigh1
    hi "Hnn... Alright, Keitaro. If you say so..."

    hide natsumi_camp
    hide natsumi sigh2
    show natsumi2_camp at left
    show natsumi2 sigh1 at left
    voice audio.natsumi_v_sigh2
    n "*sigh*"

    hide keitaro_casual
    hide keitaro compassion2
    show keitaro2_casual at center
    show keitaro2 sad2 at center
    k "Are you okay, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left
    show natsumi surprised2 at left
    voice audio.natsumi_v_panic1
    n "A-Ahh! I'm fine, don't worry."

    show hiro2 worry1 at right
    voice audio.hiro_v_thatsucks1
    hi "Dang! You handle these kinds of people every day?"
    hi "Must be hard."

    hide natsumi_camp
    hide natsumi surprised2
    show natsumi2_camp at left
    show natsumi2 relief1 at left
    voice audio.natsumi_v_itsalright2
    n "It's alright."

    show natsumi2 sad1 at left
    voice audio.natsumi_v_but1
    n "So... I’m guessing you guys are going to leave now too?"

    hide keitaro2_casual
    hide keitaro2 sad2
    show keitaro_casual at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_surprised5
    k "What? Of course not!"

    play music summer_beetle loop
    hide hiro2_casual
    hide hiro2 worry1
    show hiro_casual at right
    show hiro laugh1 at right
    show keitaro normal1 at center
    voice audio.hiro_v_laugh2
    hi "We wouldn’t leave over something like that!"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at left
    show natsumi surprised2 at left
    voice audio.natsumi_v_doubt1
    n "R-Really?! I'm so glad to hear it!"
    n "Here I thought Yoichi's behavior might have caused you to reconsider joining the camp."

    show hiro grin2 at right
    voice audio.hiro_v_compassion2
    hi "It's alright, dude!"

    show natsumi relief1 at left
    voice audio.natsumi_v_gratitude2
    n "Thanks."
    n "You guys are really cool."

    show natsumi talking1 at left
    voice audio.natsumi_v_conjunction1
    n "Shall we continue the tour? We’ll check out the cabins next."

    show keitaro grin1 at center
    voice audio.keitaro_v_oh3
    k "Oh, sure thing!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    $ renpy.pause (2.0, hard=True)

    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with dissolve
    play music warm_touch loop
    show screen location
    show screen timeline
    show screen quick_menu
    show natsumi_camp at right
    show natsumi normal1 at right
    show keitaro_casual at left
    show keitaro normal1 at left
    show hiro_casual at center
    show hiro normal1 at center
    voice audio.natsumi_v_welcome1
    n "Welcome to our cabin!"
    n "These will be our lodgings for the entire duration of the camp."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Wow! It looks so cozy!"

    show natsumi laugh1 at right
    voice audio.natsumi_v_laugh1
    n "We all have our own lockers and just over there is our bathroom!"

    show natsumi compassion2 at right
    voice audio.natsumi_v_conjunction4
    n "Although, we shouldn’t get used to the comfort here."
    n "There will be times where we’ll be camping out in the middle of the woods and have to sleep inside tents!"

    show keitaro excited1 at left
    voice audio.keitaro_v_excited2
    k "Now that sounds like camping!"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree5a
    n "That's about everything I needed to show you here in Camp Buddy for now."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at right
    show natsumi2 thinking2 at right
    voice audio.natsumi_v_thinking1
    n "Though I heard from Scoutmaster Yoshi that the obstacle course is under development. We're not allowed to go there yet."

    show hiro excited2 at center
    voice audio.hiro_v_excited1
    hi "Ooh! Count me excited!"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at right
    show natsumi talking1 at right
    voice audio.natsumi_v_relief1
    n "Lastly, if you have any questions about the camp, just approach me and I will assist you!"

    show keitaro smile1 at left
    voice audio.keitaro_v_gratitude1
    k "Thank you so much for the tour, Natsumi."

    show hiro grin1 at center
    voice audio.hiro_v_thanksdude2
    hi "Yeah! Thanks, dude!"

    show natsumi grin1 at right
    voice audio.natsumi_v_response2
    n "It’s my pleasure!"

    show natsumi normal1 at right
    n "Alright then, I have to report back to the scoutmaster now."

    show natsumi laugh1 at right
    voice audio.natsumi_v_goodbye1
    n "You guys make yourselves comfortable, okay?"

    show keitaro normal1 at left
    voice audio.keitaro_v_goodbye1
    k "Okay, Natsumi! Thanks again!"

    hide natsumi_camp
    hide natsumi normal1
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    show keitaro_casual at left2
    show keitaro normal1 at left2
    show hiro_casual at right2
    show hiro normal1 at right2
    with MoveTransition(0.3)

    $ renpy.pause (2.0, hard=True)
    play music autumn_racoon_slow

    voice audio.hiro_v_confused1
    hi "So… what do you think, Keitaro?"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh7
    k "I really like it here!"

    show keitaro talking1 at left2
    k "The scoutmaster and the other scouts here are really… interesting!"

    hide hiro_casual
    hide hiro normal1
    show hiro2_casual at right2
    show hiro2 shy1 at right2
    voice audio.hiro_v_well2
    hi "I guess you could say that."

    show hiro2 confused2 at right2
    voice audio.hiro_v_sooo2
    hi "So what do you think we should do now?"

    show keitaro worry1 at left2
    voice audio.keitaro_v_conjunction2c
    k "I’m actually kinda tired."
    k "I guess I’ll just sit here and rest for a moment."

    show hiro2 normal1 at right2
    hi "Alright, Keitaro."

    hide hiro2_casual
    hide hiro2 normal1
    show hiro_casual at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh! I completely forgot to get some grub after all that craziness in the mess hall."
    hi "It’s already past lunch time…"

    show hiro smile1 at right2
    voice audio.hiro_v_relief3
    hi "I’ll get you something to eat too, okay?"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_gratitude1
    k "That’s really nice of you, Hiro. Thank you!"

    show hiro grin1 at right2
    voice audio.hiro_v_response1
    hi "Anything for you, Keitaro!"

    hide hiro_casual
    hide hiro grin1
    with dissolve

    show keitaro_casual at center
    show keitaro compassion1 at center
    with MoveTransition(0.3)


    show keitaro normal1 at center
    k "{i}(It’s really peaceful here.){/i}"
    k "{i}(I hope there’ll be plenty of fun memories here in Camp Buddy!){/i}"
    k "{i}(I’ll make sure to take plenty of pictures to save every moment!){/i}"
    k "{i}(I guess I have Hiro to thank for that.){/i}"

    hide keitaro_casual
    hide keitaro normal1
    show keitaro2_casual at center
    show keitaro2 confused2 at center
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.keitaro_v_surprised7
    k "Eh? Is that…"

    scene cg hunter1 with fade
    play music fireside
    voice audio.keitaro_vs4_line1
    k "{i}(Oh, it’s that guy Yoichi was bullying before!){/i}"

    voice audio.keitaro_vs4_line2
    k "{i}(I wonder if he is alright.){/i}"

    voice audio.keitaro_vs4_line3
    k "{i}(Was he there the entire time?){/i}"

    voice audio.keitaro_vs4_line4
    k "{i}(I didn’t notice him at all…){/i}"

    voice audio.keitaro_vs4_line5
    k "{i}(He seems to be into that book he’s reading…){/i}"

    show cg hunter2 with Dissolve(0.1)
    voice audio.hunter_vs4_line1
    mys_hunter "Yes?"

    voice audio.keitaro_vs4_line6
    k "O-Oh… I-it’s nothing."

    voice audio.keitaro_vs4_line7
    k "Sorry for disturbing you."


    show cg hunter1 with Dissolve(0.1)
    voice audio.hunter_vs4_line2
    mys_hunter "..."

    voice audio.keitaro_vs4_line8
    k "I-I'm Keitaro by the way."

    hide cg hunter1
    show cg hunter4
    voice audio.hunter_vs4_line3
    mys_hunter "Nice to meet you, Keitaro."

    voice audio.keitaro_vs4_line9
    k "Are you alright?"


    show cg hunter3 with Dissolve(0.1)
    voice audio.hunter_vs4_line4
    mys_hunter "Yes, I am. Why do you ask?"

    voice audio.keitaro_vs4_line10
    k "W-Well... I was there when you had an argument with Yoichi before."

    voice audio.hunter_vs4_line5
    mys_hunter "I’m fine."


    show cg hunter1 with Dissolve(0.1)
    voice audio.keitaro_vs4_line11
    k "I-I see…"

    voice audio.keitaro_vs4_line12
    k "Umm…"

    mys_hunter "..."

    voice audio.keitaro_vs4_line13
    k "{i}(This is really awkward…){/i}"

    voice audio.keitaro_vs4_line14
    k "{i}(I should probably just leave him alone…){/i}"


    show cg hunter4 with Dissolve(0.1)
    voice audio.hunter_vs4_line6
    hu "Hunter..."

    voice audio.keitaro_vs4_line15
    k "Huh?"

    voice audio.hunter_vs4_line7
    hu "M-My name is Hunter."

    voice audio.keitaro_vs4_line16
    k "Oh. It's very nice to meet you, Hunter."

    voice audio.keitaro_vs4_line17
    k "You seem to love reading books."

    voice audio.keitaro_vs4_line18
    k "That looks interesting!"

    scene bg_cabin_day with fade
    show keitaro2_casual at left2
    show keitaro2 awkward1 at left2
    show hunter_camp at right2
    show hunter normal1 at right2
    voice audio.keitaro_vs4_line19
    k "E-Eh...? Why did you close it?"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at right2
    show hunter2 normal2 at right2
    voice audio.hunter_vs4_line9
    hu "I just finished reading a chapter."

    hide keitaro2_casual
    hide keitaro2 awkward1
    show keitaro_casual at left2
    show keitaro normal2 at left2
    voice audio.keitaro_vs4_line20
    k "Oh, I see."

    show keitaro compassion1 at left2
    voice audio.keitaro_vs4_line21
    k "What was it about? If you don't mind me asking..."

    show hunter2 thinking1 at right2
    voice audio.hunter_vs4_line10
    hu "Well..."

    show hunter2 compassion1 at right2
    voice audio.hunter_vs4_line11
    hu "Just promise me you won’t laugh about it."

    show keitaro surprised1 at left2
    voice audio.keitaro_vs4_line22
    k "O-Of course!"

    show hunter2 talking2 at right2
    voice audio.hunter_vs4_line12
    hu "It’s about a brave and loyal knight…"

    voice audio.hunter_vs4_line13
    hu "Who embarked on a journey to find a cure for his prince who has fallen ill…"

    voice audio.keitaro_vs4_line23
    k "Oh! I think I remember reading something similar before."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at right2
    show hunter surprised1 at right2
    voice audio.hunter_vs4_line14
    hu "Really? You like to read books too?"

    show keitaro grin1 at left2
    voice audio.keitaro_vs4_line24
    k "Yeah, my big sister has a ton of these kinds of books!"

    voice audio.keitaro_vs4_line25
    k "Sometimes she lets me borrow some of them."

    show hunter talking2 at right2
    voice audio.hunter_vs4_line15
    hu "I see..."

    show hunter sad3 at right2
    voice audio.hunter_vs4_line16
    hu "People usually think I’m weird because of my hobbies."

    show keitaro confused3 at left2
    voice audio.keitaro_vs4_line26
    k "Eh? It’s not weird at all!"

    show keitaro smile1 at left2
    voice audio.keitaro_vs4_line27
    k "Reading books is completely normal."

    hide hunter_camp
    hide hunter sad3
    show hunter2_camp at right2
    show hunter2 smile3 at right2
    voice audio.hunter_vs4_line17
    hu "You’re among the few who understands."

    voice audio.hunter_vs4_line18
    hu "It's very nice to meet you, Keitaro."

    show hunter2_camp at right
    show hunter2 smile3 at right
    show keitaro_casual at left
    show keitaro smile1 at left
    with MoveTransition(0.3)

    show hiro_casual at center
    show hiro grin1 at center
    with dissolve

    voice audio.hiro_v_keitaro3
    hi "I’m back, Keitaro~ I got you some potato chips."

    show hiro surprised2 at center
    voice audio.hiro_v_surprised1a
    hi "Oh? You made a new friend?"

    voice audio.keitaro_v_agree2
    k "Ah, yeah. Hiro, this is Hunter!"

    hide hunter2_camp
    hide hunter2 smile3
    show hunter_camp at right
    show hunter smile1 at right
    voice audio.hunter_v_greeting1
    hu "H-Hello, nice to meet you."

    show hiro normal1 at center

    hi "Heya, dude. You're the one from the mess hall, right?"

    voice audio.hunter_v_agree1a
    hu "Yes. That was me."

    hide hiro_casual
    hide hiro normal1
    show hiro2_casual at center
    show hiro2 confused1 at center
    voice audio.hiro_v_worry4
    hi "Sooooo, whatcha guys talking about?"

    show keitaro smile2 at left
    voice audio.keitaro_v_well1
    k "Well, Hunter here was reading his book."
    k "And we were just talking about that."

    show hiro2 serious3 at center
    voice audio.hiro_v_unimpressed2
    hi "Oh. Me and books don’t get along very well."
    hi "I find it really boring and I fall asleep the moment I flip a page."

    show hunter sigh3 at right
    voice audio.hunter_v_sad3
    hu "..."

    hide keitaro_casual
    hide keitaro smile2
    show keitaro2_casual at left
    show keitaro2 worry2 at left
    voice audio.hunter_v_i1
    hu "I... I have to go."

    hide hunter_camp
    hide hunter sigh3
    with dissolve

    show hiro2_casual at right2
    show hiro2 serious3 at right2
    show keitaro2_casual at left2
    show keitaro2 worry2 at left2
    with move

    show hiro2 confused1 at right2
    voice audio.hiro_v_question1
    hi "Eh? What’s up with him?"

    show keitaro2 angry3 at left2
    voice audio.keitaro_v_hiro7
    k "You just called his hobby boring."

    voice audio.hiro_v_unimpressed2
    show hiro2 confused3 at right2
    hi "W-What...? I didn’t mean to offend him or anything."

    voice audio.keitaro_v_hmph1
    show keitaro2 angry2 at left2
    k "Still, that wasn’t a nice thing to say."

    show keitaro2 sad1 at left2
    k "You should apologize to him, Hiro."

    show hiro2 panic1 at right2
    voice audio.hiro_v_panic1
    hi "What? Why should I apologize?"
    hi "I didn’t do anything wrong to him."

    show hiro2 annoyed1 at right2
    voice audio.hiro_v_rush4
    hi "You're just too kind, Keitaro."

    show keitaro2 sigh3 at left2
    voice audio.keitaro_v_sigh5
    k "*sigh*"

    hide hiro2_casual
    hide hiro2 annoyed1
    show hiro_casual at right2
    show hiro laugh1 at right2
    voice audio.hiro_v_conjunction1
    hi "Aaaanyway!"
    hi "Come on! Let's eat these chips!"

    hide keitaro2_casual
    hide keitaro2 sigh3
    show keitaro_casual at left2
    show keitaro confused3 at left2
    voice audio.keitaro_v_doubt1
    k "Are we really having chips for lunch?"

    show hiro grin1 at right2
    voice audio.hiro_v_boastful1
    hi "Of course not! I got pizza for us too!"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_okay1
    k "Alright then. Let’s eat, then get some rest after."

    scene cg black with fade
    k "{i}Hiro and I met some interesting people.{/i}"
    k "{i}Natsumi, Yoichi, and Hunter.{/i}"
    k "{i}Three different people. Each of them unique in their own way.{/i}"
    k "{i}I can’t wait to know more about them!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_cabin_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    show natsumi_camp at center
    show natsumi normal1 at center
    voice audio.natsumi_v_greeting1
    n "Hello, guys. I’m back."

    show keitaro_casual at left
    show keitaro normal1 at left
    show hiro_casual at right
    show hiro normal1 at right
    with dissolve

    voice audio.keitaro_v_greeting1
    k "Oh. Hi, Natsumi."

    show natsumi talking1 at center
    voice audio.natsumi_v_conjunction1
    n "I just got back from the scoutmaster’s office and he asked me to give these to you guys."
    show natsumi smile1 at center
    n "These are your official Camp Buddy uniforms."

    show keitaro excited1 at left
    voice audio.keitaro_v_amazed2
    k "Oh, wow! Cool!"

    show hiro amazed2 at right
    voice audio.hiro_v_awesome3
    hi "Yeah! They look awesome! Totally diggin’ the scout look!"

    show natsumi talking1 at center
    voice audio.natsumi_v_unsure2
    n "A scout must wear it at all times."
    n "Especially during our activities."

    show hiro amazed1 at right
    voice audio.hiro_v_impressed2
    hi "Cool! They even have our names and some cool patches too!"

    show natsumi laugh1 at center
    voice audio.natsumi_v_isntitgreat1
    n "Each uniform has its own unique appearance."
    n "They’re designed to match your personal tastes as well."

    show natsumi grin1 at center
    voice audio.natsumi_v_comeon1
    n "Go on! Try them on!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with dissolve
    show screen location
    show screen timeline
    show screen quick_menu
    show keitaro_camp_camera at left
    show keitaro serious1 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show hiro_camp at right
    show hiro amazed1 at right
    voice audio.hiro_v_amazed2
    hi "Wahh! Keitaro! You look really cute!"

    hide keitaro_camp_camera
    hide keitaro serious1
    show keitaro2_camp_camera_blush1 at left
    show keitaro2 playful1 at left
    voice audio.keitaro_v_doubt1
    k "R-Really?"

    show hiro grin1 at right
    voice audio.hiro_v_laugh2
    hi "Hehe! Yes, you do!"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 playful1
    show keitaro_camp_camera_blush1 at left
    show keitaro smile1 at left
    play voice audio.keitaro_v_well1
    k "Well, you look good in your uniform too, Hiro…"

    show natsumi talking1 at center
    hide keitaro_camp_camera_blush1
    hide keitaro smile1
    show keitaro_camp_camera at left
    show keitaro normal1 at left
    voice audio.natsumi_v_theresmore2
    n "If you guys have noticed, each uniform has been assigned with a specific color scheme."
    n "Just to represent each scout’s personality, interests and hobbies."

    show hiro talking1 at right
    voice audio.hiro_v_impressed2
    hi "Oh, cool! I got an orange colored scarf! My favorite color!"

    hide keitaro_camp_camera_blush1
    hide keitaro smile1
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    voice audio.keitaro_v_agree2
    k "Yeah! Orange really fits you, Hiro!"
    k "Just like your hair!"

    show keitaro surprised1 at left
    voice audio.keitaro_v_surprised11
    k "Oh! And I got my favorite color too."

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at left
    show keitaro2 confused3 at left
    k "H-How did you know about these things?"

    show natsumi surprised1 at center
    voice audio.natsumi_v_question1
    n "Didn’t you input them on your registration forms?"

    voice audio.keitaro_v_surprised7
    k "Ehh?"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at right
    show hiro2 awkward3 at right
    voice audio.hiro_v_laugh2
    hi "Heh heh... I kinda signed us up on their website a week ago."
    hi "You weren't there, so I filled out the form for you."

    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh1
    n "Haha! I guess Hiro knows you quite well, Keitaro."

    hide hiro2_camp
    hide hiro2 awkward3
    show hiro_camp at right
    show hiro confident2 at right
    voice audio.hiro_v_well2
    hi "Well, we’ve been best friends since we were kids."
    hi "Of course I know everything about Keitaro!"

    show natsumi normal1 at center
    voice audio.natsumi_v_conjunction1
    n "Now that you two have your personalized uniforms-"

    show natsumi grin1 at center
    voice audio.natsumi_v_celebrate1
    n "You are now both official members of Camp Buddy!"

    hide keitaro2_camp_camera
    hide keitaro2 confused3
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    show hiro laugh1 at right
    voice audio.hiro_v_impressed1
    hi "Alright!"

    show natsumi grin3 at center
    voice audio.natsumi_v_rush3
    n "Come on. Let’s go to the mess hall."
    n "Scoutmaster Yoshi has prepared something for you two."

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left
    show keitaro2 confused2 at left
    voice audio.keitaro_v_surprised6
    k "For us?"

    show hiro surprised1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, wow! I wonder what it could be."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (2.0, hard=True)

    $ time = timeline_timeday
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_messhall_party1_sunset with dissolve
    play bgsound messhall loop

    show keitaro_camp_camera at p4_1
    show keitaro awkward1 at p4_1
    show hiro_camp at p4_2
    show hiro normal2 at p4_2
    show natsumi_camp at p4_3
    show natsumi normal2 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    voice audio.yoshinori_v_thereyouare1
    yo "Ah! There you are."

    voice audio.yoshinori_v_request2
    yo "On behalf of the whole camp…"

    show keitaro surprised1 at p4_1
    show hiro surprised1 at p4_2
    show yoshinori laugh1 at p5_5
    voice audio.yoshinori_v_laugh2
    play music autumn_racoon loop
    yo "We’re throwing you, Keitaro and Hiro, a welcome party!" with vpunch

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    voice audio.yoshinori_v_celebrate2
    yo "Welcome to Camp Buddy!"
    yo "Help yourselves and dig in!"

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at p4_1
    show keitaro2 shy1 at p4_1
    voice audio.keitaro_v_aah2
    k "Waah… Did you all really have to do this?"

    show natsumi laugh1 at p4_3
    voice audio.natsumi_v_laugh2
    n "Haha! You don’t have to be shy, Keitaro!"
    n "We always throw a welcome party for every new recruit."

    hide yoshinori2_camp
    hide yoshinori2 laugh1
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree2b
    yo "Well spoken, Natsumi! Here at Camp Buddy, a scout should never be neglected!"
    yo "You two are part of our family now!"

    show yoshinori excited1 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "Ahh, yes! Unity!"

    hide yoshinori_camp
    hide yoshinori excited1
    show yoshinori2_camp at p4_4
    show yoshinori2 talking3 at p4_4
    show natsumi normal1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "All scouts must be united in any situation they may face!"
    yo "No one should leave a buddy behind!"

    show keitaro2 awkward1 at p4_1
    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_2
    show hiro2 surprised2 at p4_2
    voice audio.yoshinori_v_aimforbest1
    yo "I look forward to each and every one cooperating and becoming one with each other no matter what."
    yo "Create spectacular memories and experiences with each other to establish long lasting bonds!"

    show yoshinori2 talking6 at p4_4
    voice audio.yoshinori_v_compassion2a
    yo "And as a Scoutmaster, I will serve as a guide to your success and oversee all the responsibilities given to you are carried out correctly and safely!"

    voice audio.yoshinori_v_conjunction3a
    yo "Furthermore—"

    hide hiro2_camp
    hide hiro2 surprised2
    show hiro_camp at p4_2
    show hiro amazed1 at p4_2
    show natsumi awkward1 at p4_3
    voice audio.hiro_v_amazed3
    hi "Wooow..! Is that pizza?!"

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro_camp_camera at p4_1
    show keitaro panic2 at p4_1
    voice audio.keitaro_v_hiro5
    k "H-Hiro!"

    voice audio.hiro_v_rush3
    hi "Keitaro. It's pizza. Let's go. NOW!"

    voice audio.keitaro_v_wait1
    k "B-But Scoutmaster Yoshi is-"

    hide keitaro_camp_camera
    hide keitaro panic2
    hide hiro_camp
    hide hiro amazed1
    with dissolve

    show yoshinori2_camp at right2
    show yoshinori2 talking6 at right2
    show natsumi_camp at left2
    show natsumi awkward1 at left2
    with MoveTransition(0.3)

    voice audio.yoshinori_v_countonme1
    yo "I am proud as a scoutmaster to see the youths of today rise up to become the beacons of hope in our communit—"

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at left2
    show natsumi2 awkward3 at left2
    voice audio.natsumi_v_yoshinori5
    n "S-Scoutmaster Yoshi, they already left…"

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at right2
    show yoshinori awkward3 at right2
    voice audio.yoshinori_v_ignored1
    yo "Oh, right! Very well then."

    show yoshinori smile1 at right2
    voice audio.yoshinori_v_atoffice2
    yo "You go ahead and spend time with your new buddies, Natsumi! I’ll be at my office if you need me."

    hide natsumi2_camp
    hide natsumi2 awkward3
    show natsumi_camp at left2
    show natsumi compassion2 at left2
    voice audio.natsumi_v_agree1a
    n "Affirmative!"

    hide yoshinori_camp
    hide yoshinori awkward3
    with dissolve

    show natsumi_camp at center
    show natsumi compassion2 at center
    with MoveTransition(0.3)

    hide natsumi_camp
    hide natsumi compassion2
    show natsumi2_camp at center
    show natsumi2 panic2 at center
    voice audio.natsumi_v_surprised1
    n "Oh dear! The welcome party’s already so disorganized!" with vpunch
    n "It’s just started and there’s already a mess in every corner!"
    n "…And these chairs should be properly aligned!"

    show natsumi2 panic1 at center
    voice audio.natsumi_v_panic1
    n "Ah, this table’s filthy too! A little wiping should fix that."

    hide natsumi2_camp
    hide natsumi2 panic1
    with dissolve

    show keitaro2_camp_camera at left2
    show keitaro2 compassion1 at left2
    show hiro_camp at right2
    show hiro craving1 at right2
    with dissolve

    voice audio.hiro_v_mmm3
    hi "I could eat all of this and die happy right now… This is pizza heaven!"

    show keitaro2 laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha! Slow down, Hiro!"

    show keitaro2_camp_camera at left
    show keitaro2 laugh2 at left
    show hiro_camp at right
    show hiro craving1 at right
    with move

    show yoichi_camp at center
    show yoichi talking2 at center
    with dissolve

    voice audio.yoichi_v_greeting4
    yi "Hey, new-bloods!"
    yi "If you thought the pizza was good, I bet you haven’t tried the fries!"

    show keitaro2 awkward2 at left
    voice audio.keitaro_v_yoichi1
    k "Yoichi!"

    show hiro excited1 at right
    voice audio.hiro_v_amazed3
    hi "Wow… Those fries have bacon bits and melted cheese!!"
    hi "Can I try?"

    show yoichi playful1 at center
    voice audio.yoichi_v_happy3
    yi "Haha! Go get some yourself! This one’s mine!"

    show hiro talking1 at right
    voice audio.hiro_v_keitaro1
    hi "Come on, Keitaro. Let’s get some of those fries!"

    hide hiro_camp
    hide hiro talking1
    with dissolve

    show keitaro2_camp_camera at right2
    show keitaro2 panic1 at right2
    show yoichi_camp at left2
    show yoichi playful1 at left2
    with MoveTransition(0.3)

    show keitaro2 shy1 at right2
    voice audio.keitaro_v_wait1
    k "Wait up, Hiro!"

    show yoichi normal1 at left2
    voice audio.yoichi_v_keitaro6
    yi "Hey, you! Keitaro, was it?"

    show keitaro2 confused1 at right2
    voice audio.keitaro_v_surprised6
    k "Y-Yes?"

    show yoichi laugh1 at left2
    voice audio.yoichi_v_happy2
    yi "Is this party sick or what?!"
    yi "We get to eat all the food we want!"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_agree1
    k "R-Right...!"

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_thinking1
    k "Umm…"

    hide yoichi_camp
    hide yoichi laugh1
    show yoichi2_camp at left2
    show yoichi2 confused1 at left2
    voice audio.yoichi_v_confused1
    yi "W-What…? Are you scared of me?"

    show yoichi2_camp at left
    show yoichi2 confused1 at left
    show keitaro2_camp_camera at right
    show keitaro2 worry2 at right
    with move

    show natsumi_camp at center
    show natsumi annoyed2 at center
    with dissolve

    voice audio.natsumi_v_yoichi1
    n "Yoichi! Would you please stop stirring up trouble and making a mess?"

    hide natsumi_camp
    hide natsumi annoyed2
    show natsumi2_camp at center
    show natsumi2 sigh3 at center
    voice audio.natsumi_v_request1
    n "A-And please go wash your hands. Your uniform’s already covered in stains!"

    show yoichi2 tired2 at left
    voice audio.yoichi_v_natsumi2
    yi "Oh, come on, Mr. Perfect! I wasn’t even making trouble to begin with!"
    yi "Just enjoy the party!"

    show natsumi2 thinking2 at center
    voice audio.natsumi_v_unsure2
    n "Everything needs to be in order to minimize what needs tidying up later on."

    show yoichi2 annoyed2 at left
    voice audio.yoichi_v_annoyed1
    yi "Tch! Do whatever you want."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at left
    show yoichi laugh3 at left
    voice audio.yoichi_v_celebrate2
    yi "Who’s ready to play some games?!" with vpunch
    yi "I KNOW I AM! WOOHOO!!"

    hide yoichi_camp
    hide yoichi laugh3
    with dissolve

    show keitaro2_camp_camera at right2
    show keitaro2 worry2 at right2
    show natsumi2_camp at left2
    show natsumi2 thinking2 at left2
    with MoveTransition(0.3)

    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh2
    n "Where does Yoichi get his energy?"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left2
    show natsumi sad2 at left2
    n "I hope he wasn’t bothering you too much."

    hide keitaro2_camp_camera
    hide keitaro2 worry2
    show keitaro_camp_camera at right2
    show keitaro compassion2 at right2
    voice audio.keitaro_v_compassion2
    k "Not at all, Natsumi! I’m having tons of fun!"

    show natsumi grin1 at left2
    voice audio.natsumi_v_happy1
    n "Okay. That’s great then."

    voice audio.natsumi_v_goodbye1
    n "I'll go clean up the mess Yoichi made."

    hide natsumi_camp
    hide natsumi grin1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro compassion2 at left2
    with move

    show hiro2_camp at right2
    show hiro2 confused1 at right2
    with dissolve

    voice audio.hiro_v_worry1
    hi "Where were you, Keitaro? I thought you were gonna come with me?"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_oh8
    k "Oh! I’m sorry, Hiro."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at right2
    show hiro smile1 at right2
    voice audio.hiro_v_relief1
    hi "Don’t worry, there’s still plenty of food on the table."
    hi "Oh and I got you this chocolate bar! It’s the last one left! It must be really good!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_gratitude1
    k "W-Wow! Thank you, Hiro!"

    hide hiro_camp
    hide hiro smile1
    show hiro2_camp at right2
    show hiro2 normal1 at right2
    voice audio.hiro_v_conjunction1
    hi "So, Keitaro! What do you want to do now?"
    $ working = False
    $ shuffle_menu()
    menu:
        hi "So, Keitaro! What do you want to do now?{fast}"
        "I want to try all the food.":

            $ working = True
            $ score_hiro += 1
            show keitaro compassion1 at left2
            voice audio.keitaro_v_unsure1
            k "I just had one slice of pizza… Maybe I should try all the other food as well!"

            hide hiro2_camp
            hide hiro2 normal1
            show hiro_camp at right2
            show hiro grin1 at right2
            voice audio.hiro_v_laugh2
            hi "It’s all right behind you! There are still loads of stuff I want to try too!"

            show hiro talking1 at right2
            voice audio.hiro_v_rush3
            hi "Come on, let’s go!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 5.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 5.0)
            $ renpy.pause (2.0, hard=True)

            $ time = timeline_timenight
            $ location = location_messhall
            show screen location
            show screen timeline
            show screen quick_menu
            scene bg_messhall_party1_night with dissolve
            play music autumn_racoon_slow

            show hiro_camp at right2
            show hiro hungry1 at right2
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            hi "*buuuurrrrppp*"

            voice audio.hiro_v_pain1
            hi "My tummy kinda hurts..."

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh7
            k "Haha! It’s because you ate way too much, way too fast!"

            show hiro laugh1 at right2
            voice audio.hiro_v_laugh1
            hi "Hahaha! I can’t help it! You know how I love to eat."

            k "Yeah, I think you ate that whole box of pizza all by yourself!"

            hi "Did I? It was so delicious that I probably lost count! Haha!"

            voice audio.keitaro_v_laugh6
            k "Hahaha!"

            hide hiro_camp
            hide hiro laugh1
            show hiro2_camp at right2
            show hiro2 pout1 at right2
            voice audio.hiro_v_hey3
            hi "Heyyy! What’s so funny?"

            show keitaro compassion3 at left2
            voice audio.keitaro_v_well1
            k "It’s just that I remembered something back when we were in grade school."
            k "You loved to eat so much, that you actually took the apple from the teacher’s desk."

            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh9
            k "Worst part of it was you got caught then cried in front of the whole class!"

            hide hiro2_camp
            hide hiro2 pout1
            show hiro_camp_blush1 at right2
            show hiro panic1 at right2
            voice audio.hiro_v_keitaro12
            hi "Hey! Why’d you have to bring that up again?"
            hi "That’s all in the past!"

            hide hiro_camp_blush1
            hide hiro panic1
            show hiro_camp at right2
            show hiro grin1 at right2
            voice audio.hiro_v_scheming1
            hi "I’m a grown man now! I’m not a crybaby anymore! Hehehe!"

            show keitaro playful1 at left2
            voice audio.keitaro_v_agree1
            k "Of course you are, Hiro."

            hide hiro_camp
            hide hiro grin1
            show hiro2_camp at right2
            show hiro2 worry1 at right2
            voice audio.hiro_v_sad1
            hi "Then what’s with the sarcastic look, Keitaro?"

            show keitaro grin1 at left2
            voice audio.keitaro_v_hiro8
            k "Haha! I’m just kidding, Hiro!"

            show hiro2 sigh3 at right2
            voice audio.hiro_v_sigh1
            hi "Oh, of all the things you had to remember."

            show keitaro laugh1 at left2
            voice audio.keitaro_v_satisfied3
            k "It can’t be helped, Hiro! How could I forget something like that? I wish I had a picture of it, though!"

            show hiro2 serious1 at right2
            play sound stomachgrowl
            hi "..."

            hide keitaro_camp_camera
            hide keitaro laugh1
            show keitaro2_camp_camera at left2
            show keitaro2 awkward2 at left2
            voice audio.keitaro_v_surprised7
            k "Wha— You’re still hungry??"


            show hiro2 awkward1 at right2
            voice audio.hiro_v_well2
            hi "I forgot to have dessert!"

            show keitaro2 confused1 at left2
            voice audio.keitaro_v_doubt1
            k "You still have room for dessert?!"

            hide hiro2_camp
            hide hiro2 awkward1
            show hiro_camp at right2
            show hiro normal1 at right2
            voice audio.hiro_v_agree2a
            hi "Of course!"

            show hiro sad1 at right2
            voice audio.hiro_v_conjunction2b
            hi "But all of the cake and chocolate are already gone!"

            hide hiro_camp
            hide hiro sad1
            show hiro2_camp at right2
            show hiro2 cheer1 at right2
            voice audio.hiro_v_thatsucks1
            hi "That sucks..."

            show hiro2 surprised2 at right2
            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I know! You can have that chocolate bar you gave me a while ago."

            show keitaro smile1 at left2
            k "I kinda figured that you’d want it after anyway."

            show keitaro grin2 at left2
            voice audio.keitaro_v_encourage1
            k "You’re not the only one who knows everything about their best friend!"
            k "Here you go!"
            k "*hands over the chocolate bar*"

            hide hiro2_camp
            hide hiro2 surprised2
            show hiro_camp at right2
            show hiro grin1 at right2
            voice audio.hiro_v_celebrate1
            hi "Alright! Can’t say no to that!"

            show hiro talking1 at right2
            voice audio.hiro_v_gratitude1
            hi "Thank you so much!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_response2
            k "Haha! It’s no big deal!"

            show hiro kiss1 at right2
            voice audio.hiro_v_mykeitaro1
            hi "You know me well, huh?"

            show hiro craving1 at right2
            voice audio.hiro_v_mmm2
            hi "*eats chocolate*"

            hide keitaro_camp_camera
            hide keitaro grin2
            show keitaro2_camp_camera at left2
            show keitaro2 awkward1 at left2
            voice audio.keitaro_v_thinking2
            k "Umm… Hiro?"

            hide hiro_camp
            hide hiro craving1
            show hiro2_camp at right2
            show hiro2 confused3 at right2
            voice audio.hiro_v_question1
            hi "Yes?"

            hide keitaro2_camp_camera
            hide keitaro2 awkward1
            show keitaro_camp_camera_blush1 at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_gratitude2
            k "Well… I just wanted to say ‘thank you’ for bringing me to this place."

            hide keitaro_camp_camera_blush1
            hide keitaro compassion1
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            k "I’m really having fun so far considering this is just our first night here."

            hide hiro2_camp
            hide hiro2 confused3
            show hiro_camp at right2
            show hiro grin1 at right2
            voice audio.hiro_v_laugh2
            hi "Heh, my pleasure! I’m having fun here too!"

            show hiro normal1 at right2
            hi "It’s been a while since I’ve seen you enjoy yourself like this."

            show hiro smile1 at right2
            voice audio.hiro_v_response2
            hi "Besides, I’ll do anything to see that cute smile of yours."

            hide keitaro_camp_camera
            hide keitaro normal1
            show keitaro_camp_camera_blush1 at left2
            show keitaro awkward2 at left2
            voice audio.keitaro_v_aah3
            k "A..Ahh.."


            show keitaro_camp_camera_blush1 at left
            show keitaro awkward2 at left
            show hiro_camp at right
            show hiro smile1 at right
            with move

            show natsumi_camp at center
            show natsumi normal1 at center
            with dissolve

            show hiro normal1 at right
            hide keitaro_camp_camera_blush1
            hide keitaro awkward2
            show keitaro_camp_camera at left
            show keitaro awkward1 at left
            voice audio.natsumi_v_greeting1
            n "Hey there!"
            n "Seems to me like you two are having a good time!"

            show hiro laugh1 at right
            voice audio.hiro_v_agree2d
            hi "Yeah! The food here is awesome!"

            show natsumi talking1 at center
            voice audio.natsumi_v_happy1
            n "Glad to hear that!"

            show natsumi talking2 at center
            voice audio.natsumi_v_conjunction1
            n "By the way, Scoutmaster Yoshi asked me to gather everyone together! I think he has an announcement to make!"
        "Wait... Aren't we missing someone?":
            $ working = True
            $ score_hunter += 1
            show keitaro confused1 at left2
            voice audio.keitaro_v_thinking3
            k "Wait… Aren’t we missing someone?"

            show hiro2 confused1 at right2
            voice audio.hiro_v_question1
            hi "Really?"

            k "Yeah. Where’s Hunter?"

            show hiro2 confused3 at right2
            voice audio.hiro_v_surprised1a
            hi "Oh, him…? I haven't seen him ever since he stormed off a while ago."

            show keitaro annoyed1 at left2
            voice audio.keitaro_v_grr1
            k "*glares*"

            show hiro2 panic1 at right2
            voice audio.hiro_v_panic7
            hi "Whaaaattt?"

            show keitaro angry2 at left2
            voice audio.keitaro_v_hmph1
            k "It's because you told him that his hobby was boring!"

            show hiro2 confused1 at right2
            voice audio.hiro_v_unimpressed2
            hi "Pfft! You’re still going on about that?"

            hide keitaro_camp_camera
            hide keitaro angry2
            show keitaro2_camp_camera at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_but1
            k "Well.. it was really mean, you might have hurt his feelings."
            k "I’ll go look for him for a bit, alright?"

            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at right2
            show hiro annoyed2 at right2
            voice audio.hiro_v_doubt2
            hi "Why are you being so nice to him anyway?"

            voice audio.keitaro_v_confused2
            k "Aren’t we supposed to make new friends here?"

            show hiro sigh3 at right2
            voice audio.hiro_v_sigh1
            hi "*sigh* You’re right."

            hide hiro_camp
            hide hiro sigh3
            show hiro2_camp at right2
            show hiro2 sigh3 at right2
            hi "Guess I’ll just stay here to eat some more."

            show hiro2 awkward3 at right2
            voice audio.hiro_v_goodbye1
            hi "See you later, then!"

            hide keitaro2_camp_camera
            hide keitaro2 sad2
            show keitaro_camp_camera at left2
            show keitaro smile1 at left2
            voice audio.keitaro_v_goodbye1
            k "Alright, Hiro!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)

            $ time = timeline_timenight
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            scene bg_cabin_night_lightson with dissolve
            play music fireside loop
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            show hunter_camp at right2
            show hunter normal1 at right2
            voice audio.keitaro_v_hunter2
            k "Oh, Hunter! There you are."

            show hunter surprised3 at right2
            voice audio.hunter_v_keitaro2
            hu "Keitaro?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_conjunction2a
            k "I’ve been looking for you."

            show hunter surprised1 at right2
            voice audio.hunter_v_really1
            hu "You were?"

            show keitaro laugh2 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! Why don't you join us in the mess hall? There's plenty of food there!"

            hide hunter_camp
            hide hunter surprised1
            show hunter2_camp at right2
            show hunter2 compassion2 at right2
            voice audio.hunter_v_imfine1
            hu "Ahh… I’m fine here, Keitaro."

            hide hunter2_camp
            hide hunter2 compassion2
            show hunter_camp at right2
            show hunter smile1 at right2
            voice audio.hunter_v_well1
            hu "I’m not really good with crowds."

            show hunter shy1 at right2
            hu "I tend to easily get nervous around them…"

            hide keitaro_camp_camera
            hide keitaro laugh2
            show keitaro2_camp_camera at left2
            show keitaro2 compassion1 at left2
            voice audio.keitaro_v_isee1
            k "Ohh… I see…"

            show keitaro2 compassion2 at left2
            k "I’ll just stay with you here then, if that’s alright with you."

            play sound stomachgrowl
            hide hunter_camp
            hide hunter smile1
            show hunter_camp_blush1 at right2
            show hunter worry2 at right2
            hu "..."


            show keitaro2 compassion1 at left2
            voice audio.keitaro_v_thinking3
            k "Sounds like you’re hungry."

            hide hunter_camp_blush1
            hide hunter worry2
            show hunter2_camp_blush1 at right2
            show hunter2 shy2 at right2
            voice audio.hunter_v_sad1
            hu "Ah...! H-How embarrassing…"

            hide keitaro2_camp_camera
            hide keitaro2 compassion1
            show keitaro_camp_camera at left2
            show keitaro laugh1 at left2
            voice audio.keitaro_v_dontworry1
            k "It’s alright! I have just the thing!"

            hide hunter2_camp_blush1
            hide hunter2 shy2
            show hunter_camp at right2
            show hunter surprised4 at right2
            k "*hands over the chocolate bar*"

            show keitaro smile1 at left2
            k "Hiro gave this to me but you can have it~"

            hide hunter_camp
            hide hunter surprised4
            show hunter2_camp at right2
            show hunter2 shy2 at right2
            voice audio.hunter_v_denial5
            hu "If it’s from Hiro, then you’re the one who should eat it."

            show keitaro talking1 at left2
            voice audio.keitaro_v_idea1
            k "Ah! How about we share it then?"

            show keitaro playful1 at left2
            hide hunter2_camp
            hide hunter2 shy2
            show hunter_camp at right2
            show hunter surprised4 at right2
            voice audio.keitaro_v_letssee1
            k "Here you go~ Half for me, and the other half for you!"

            hide hunter_camp
            hide hunter surprised4
            show hunter2_camp_blush1 at right2
            show hunter2 laugh1 at right2
            voice audio.hunter_v_gratitude1
            hu "T-Thank you."
            hu "You’re really nice."

            show keitaro laugh2 at left2
            voice audio.keitaro_v_response2
            k "No problem, Hunter! I want to make new friends here."

            hide hunter2_camp_blush1
            hide hunter2 laugh1
            show hunter_camp_blush1 at right2
            show hunter shy1 at right2
            voice audio.hunter_v_afriend1
            hu "Friends…"

            show keitaro smile1 at left2
            voice audio.keitaro_v_agree1
            k "Yeah~!"

            hide hunter_camp_blush1
            hide hunter shy1
            show hunter_camp at right2
            show hunter sad1 at right2
            voice audio.hunter_v_doubt1
            hu "By the way… I want to apologize for walking out earlier."
            hu "I k-kinda got nervous a-and I panicked—"

            show keitaro compassion3 at left2
            voice audio.keitaro_v_oh3
            k "Oh that? Forget about it!"
            k "Hiro’s just a bit more straightforward than most."

            hide keitaro_camp_camera
            hide keitaro compassion3
            show keitaro2_camp_camera at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_apology2
            k "He doesn’t think about what’s coming out of his mouth."

            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            voice audio.keitaro_v_conjunction2b
            k "But he’s a nice person too! In fact, I’ve been friends with him for as long as I can remember!"

            hide hunter_camp
            hide hunter sad1
            show hunter2_camp at right2
            show hunter2 sad2 at right2
            voice audio.hunter_v_isee1
            hu "I-I see…"

            show hunter2 sad2 at right2
            voice audio.hunter_v_afriend4
            hu "It must be nice… To have a friend."

            hide keitaro_camp_camera
            hide keitaro normal1
            show keitaro2_camp_camera at left2
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_surprised6
            k "Huh? Don’t you have any friends here?"

            hu "It’s very difficult for me to make friends…"

            hide keitaro2_camp_camera
            hide keitaro2 compassion2
            show keitaro_camp_camera at left2
            show keitaro grin2 at left2
            voice audio.keitaro_v_dontworry1
            k "Don’t worry!"
            k "From now on, I’ll be your friend!"

            hide hunter2_camp
            hide hunter2 sad2
            show hunter2_camp_blush1 at right2
            show hunter2 surprised1 at right2
            voice audio.hunter_v_really1
            hu "R-Really?"
            hu "That’s—"

            show hunter2_camp_blush1 at right
            show hunter2 surprised1 at right
            show keitaro_camp_camera at left
            show keitaro grin2 at left
            with move

            hide hunter2_camp_blush1
            hide hunter2 surprised1
            show hunter_camp at right
            show hunter normal1 at right
            show hiro_camp at center
            show hiro laugh1 at center
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            voice audio.hiro_v_keitaro1
            hi "Keitaro! There you are!" with vpunch

            hide keitaro_camp_camera
            hide keitaro grin2
            show keitaro2_camp_camera at left
            show keitaro2 confused1 at left
            voice audio.keitaro_v_surprised7
            k "E-Eh?"

            show hiro talking2 at center
            voice audio.hiro_v_rush3
            hi "Scoutmaster Yoshinori wants us to go back to the mess hall!"
            hi "Come on, let's go!"

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left
            show keitaro surprised1 at left
            voice audio.keitaro_v_oh3
            k "Oh! O-Okay! I’ll be right there."

            show hiro talking1 at center
            voice audio.hiro_v_goodbye1
            hi "Okay! I’ll wait for you outside!"

            hide hiro_camp
            hide hiro talking1
            with dissolve

            show hunter_camp at right2
            show hunter normal1 at right2
            show keitaro_camp_camera at left2
            show keitaro surprised1 at left2
            with move

            show keitaro compassion1 at left2
            voice audio.keitaro_v_hunter1
            k "Let’s talk again soon, Hunter!"

            show keitaro smile1 at left2
            k "I'm glad I made a new friend."

            voice audio.keitaro_v_goodbye1
            k "See ya!"

            show keitaro surprised1 at left2
            hide hunter_camp
            hide hunter normal1
            show hunter2_camp at right2
            show hunter2 compassion1 at right2
            voice audio.hunter_v_wait3
            hu "W-Wait!"

            show hunter2 shy2 at right2
            voice audio.hunter_v_question2
            hu "Can I come with you?"

            show keitaro compassion2 at left2
            voice audio.keitaro_v_oh4
            k "Oh, I was going to invite you, but I thought you’d maybe feel bothered by the crowd."

            hide hunter2_camp
            hide hunter2 shy2
            show hunter_camp at right2
            show hunter compassion2 at right2
            hu "I know but… I guess it won’t hurt to grab a snack there..."

            show keitaro smile1 at left2
            voice audio.keitaro_v_rush2
            k "That sounds great, Hunter! Let's go!"
        "Let's go play some games!":
            $ working = True
            $ score_yoichi += 1
            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh3
            k "Let’s play some games with Yoichi!"

            show keitaro talking1 at left2
            k "I think it’s a good time to start making new friends!"

            show hiro2 tired1 at right2
            voice audio.hiro_v_nah2
            hi "Nah, I wanna stay here and eat instead."

            show hiro2 tired3 at right2
            hi "I’m already in paradise!"

            show hiro2 tired2 at right2
            voice audio.hiro_v_conjunction2c
            hi "Besides, I don’t want anything to do with that Yoichi guy."

            show hiro2 pout2 at right2
            hi "He’s way too wild for me to handle!"

            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at left2
            show keitaro2 playful2 at left2
            voice audio.keitaro_v_but1
            k "But you’re a little like that too!"

            hide hiro2_camp
            hide hiro2 pout3
            show hiro_camp at right2
            show hiro pout1 at right2
            voice audio.hiro_v_hey3
            hi "Hey! I’m not that wild."

            hide hiro_camp
            hide hiro surprised3
            show hiro2_camp at right2
            show hiro2 compassion3 at right2
            voice audio.hiro_v_compassion2
            hi "But sure, you can head over there if you want to play some games."

            hide hiro2_camp
            hide hiro2 compassion3
            show hiro_camp at right2
            show hiro craving1 at right2
            hi "I still have lots of food I wanna try here!"

            hide keitaro2_camp_camera
            hide keitaro2 playful2
            show keitaro_camp_camera at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_okay1
            k "I'll go check out what they’re playing then!"

            show hiro smile1 at right2
            voice audio.hiro_v_goodbye1
            hi "Hurry back, okay?"

            show keitaro smile1 at left2
            voice audio.keitaro_v_goodbye1
            k "Alright, Hiro!"

            hide hiro_camp
            hide hiro smile1
            with dissolve

            show keitaro_camp_camera at center
            show keitaro smile1 at center
            with move

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.pause (1.0, hard=True)

            play music winter_wolf loop

            show keitaro_camp_camera at left
            show keitaro smile1 at left
            with move

            show keitaro awkward1 at left
            show yoichi_camp at right
            show yoichi laugh2 at right
            voice audio.yoichi_v_happy4
            yi "HAHAHAHA!!!" with vpunch

            show yoichi talking2 at right
            voice audio.yoichi_v_unsure4
            yi "Is that all you’ve got?!"
            yi "What a bunch of weaklings!"

            show yoichi grin1 at right
            voice audio.yoichi_v_impatient1
            yi "Come on! Can’t any one of you give me a challenge?"

            show yoichi excited1 at right
            voice audio.yoichi_v_greeting1
            yi "Oh! It’s the new blood!"

            voice audio.yoichi_v_hey2
            yi "Hey! Newbie come over here!!"

            hide keitaro_camp_camera
            hide keitaro smile1
            show keitaro2_camp_camera at left
            show keitaro2 shy1 at left
            k "{i}(I think going here was a bad decision...){/i}"

            show keitaro2_camp_camera at left2
            show keitaro2 shy1 at left2
            show yoichi_camp at right2
            show yoichi excited1 at right2
            with move

            show yoichi playful1 at right2
            voice audio.yoichi_v_happy2
            yi "You up for a round of arm wrestling?"

            show keitaro2 panic1 at left2
            voice audio.keitaro_v_surprised7
            k "A-Arm wrestling?"

            show yoichi talking2 at right2
            voice audio.yoichi_v_yeah1
            yi "Yeah! Just a quick match!"

            show keitaro2 worry2 at left2
            voice audio.keitaro_v_thinking1
            k "I’m not really that strong, Yoichi."

            hide yoichi_camp
            hide yoichi talking2
            show yoichi2_camp at right2
            show yoichi2 thinking2 at right2
            voice audio.yoichi_v_unimpressed3
            yi "Pshh! Come on! Don’t be a sissy."

            show keitaro2_camp_camera at left3
            show keitaro2 shy1 at left3
            show yoichi2_camp at right3
            show yoichi2 thinking2 at right3
            with move

            voice audio.keitaro_v_aah2
            k "A-Alright, I'll try..."

            hide yoichi2_camp
            hide yoichi2 thinking2
            show yoichi_camp at right3
            show yoichi excited2 at right3
            voice audio.yoichi_v_loadof7
            yi "Get a load of this!!!"

            show keitaro2 pain1 at left3
            voice audio.keitaro_v_pain3
            k "O-Ooow!" with vpunch

            show yoichi laugh2 at right3
            voice audio.yoichi_v_celebrate1
            yi "YEAH!!! Instant knockout!"

            yi "Another one for the alpha-male!"

            show keitaro2 pain2 at left3
            voice audio.keitaro_v_aah1
            k "A… Ahh…"

            hide keitaro2_camp_camera
            hide keitaro2 pain2
            with dissolve

            show yoichi_camp at center
            show yoichi confused1 at center
            with move

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            voice audio.yoichi_v_confused1
            yi "Huh?"

            show yoichi angry1 at center
            yi "Hey! Where are you going?!"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at center
            show yoichi2 tired1 at center
            voice audio.yoichi_v_annoyed3
            yi "Tch."

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)

            scene bg_cabin_night_lightson with fade
            $ time = timeline_timenight
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music winter_wolf_slow loop
            show keitaro2_camp_camera at center
            show keitaro2 pain2 at center
            voice audio.keitaro_v_pain2
            k "Ow… My arm hurts…"

            show keitaro2 sad1 at center
            k "Yoichi didn’t hold back at all..."
            k "He’s really scary…"

            show keitaro2 sigh1 at center
            voice audio.keitaro_v_sigh2
            k "Hiro was right, Yoichi might be too wild for either of us to handle."

            show keitaro2_camp_camera at left2
            show keitaro2 sigh1 at left2
            with MoveTransition(0.3)

            show yoichi2_camp at right2
            show yoichi2 annoyed3 at right2
            with dissolve

            voice audio.yoichi_v_keitaro4
            yi "What are you doing yapping to yourself here?"

            hide keitaro2_camp_camera
            hide keitaro2 sigh1
            show keitaro_camp_camera at left2
            show keitaro awkward2 at left2
            voice audio.keitaro_v_yoichi3
            k "Y-Yoichi..!"

            show yoichi2 annoyed4 at right2
            voice audio.yoichi_v_ignored2
            yi "Did it really hurt that much?"

            hide keitaro_camp_camera
            hide keitaro awkward2
            show keitaro2_camp_camera at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_aah3
            k "I- uhh…"

            show yoichi2 awkward2 at right2
            voice audio.yoichi_v_agree3b
            yi "Look, I know you’re scared of me."

            show keitaro2 shy1 at left2
            voice audio.keitaro_v_surprised7
            k "N-No, it's not like that..."

            show yoichi2 confused1 at right2
            voice audio.yoichi_v_unimpressed1
            yi "Come on, you’re not fooling anybody."

            show keitaro2 shy1 at left2
            k "..."

            show yoichi2 awkward2 at right2
            voice audio.yoichi_v_annoyed1
            yi "Tch. Don’t give me that look."

            show yoichi2 shy4 at right2
            voice audio.yoichi_v_sad5
            yi "I just…"
            yi "You know…"
            yi "The thing is…"

            hide yoichi2_camp
            hide yoichi2 awkward2
            show yoichi_camp at right2
            show yoichi rage2 at right2
            voice audio.yoichi_v_argh4
            yi "GRAAAGH! This is frustrating!" with vpunch

            hide yoichi_camp
            hide yoichi rage2
            show yoichi2_camp_blush1 at right2
            show yoichi2 angry2 at right2
            voice audio.yoichi_v_agree3a
            yi "Fine! I'm sorry, alright?!"
            yi "I was too hard on you back there."

            show keitaro2 sad2 at left2
            voice audio.keitaro_v_compassion3
            k "I-I'm really okay, Yoichi...!"

            hide keitaro2_camp_camera
            hide keitaro2 sad2
            show keitaro_camp_camera at left2
            show keitaro compassion2 at left2
            k "I know you were just trying to have fun…! I can understand that!"

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_insult1
            yi "Tsk. You made me say all those stupid things."

            hide yoichi2_camp_blush1
            hide yoichi2 annoyed2
            show yoichi_camp at right2
            show yoichi angry1 at right2
            voice audio.yoichi_v_angry1
            yi "I take it all back!"

            hide keitaro_camp_camera
            hide keitaro compassion2
            show keitaro2_camp_camera at left2
            show keitaro2 compassion2 at left2
            show keitaro_sweat2 at left2
            k "..."

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at right2
            show yoichi2 confused2 at right2
            voice audio.yoichi_v_confused1
            yi "Huh?"

            hide yoichi2_camp
            hide yoichi2 confused2
            show yoichi_camp at right2
            show yoichi playful1 at right2
            voice audio.yoichi_v_hehe3
            yi "Say, is that a chocolate bar in your pocket?"

            show keitaro2 awkward1 at left2
            voice audio.keitaro_v_thinking1
            k "Y-Yes?"

            show yoichi grin1 at right2
            voice audio.yoichi_v_hah1
            yi "Give it to me."

            voice audio.keitaro_v_question6
            k "W-What?"

            show yoichi angry6 at right2
            voice audio.yoichi_v_teasing4
            yi "Just give it to me or else I’ll whack you!"

            show keitaro2 panic1 at left2
            voice audio.keitaro_v_aah1
            k "O-Okay! Fine, here you go…"
            k "*hands over the chocolate bar*"

            show keitaro2 sad5 at left2
            k "..."

            hide yoichi_camp
            hide yoichi angry6
            show yoichi2_camp at right2
            show yoichi2 pout1 at right2
            voice audio.yoichi_v_apology1
            yi "..."

            show yoichi2 annoyed1 at right2
            voice audio.yoichi_v_sigh3
            yi "Here. You take half."
            yi "You better be grateful I gave you that."

            show yoichi2 annoyed2 at right2
            voice audio.yoichi_v_annoyed4
            yi "Tch. New bloods like you really annoy me."

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            hide yoichi2_camp
            hide yoichi2 annoyed2
            with dissolve

            show keitaro2_camp_camera at center
            show keitaro2 sad5 at center
            hide keitaro_sweat2
            with move

            show keitaro2 sigh1 at center
            voice audio.keitaro_v_relief1
            k "Whew… I’m glad that’s over…"

            show keitaro2 awkward1 at center
            voice audio.keitaro_v_but1
            k "But… Yoichi apologized to me."

            voice audio.keitaro_v_unsure3
            k "I guess he isn’t a bad person after all…"
            k "I should go outside now. Hiro must be looking for me."
        "I want to relax for a moment.":
            $ working = True
            $ score_natsumi += 1
            show keitaro playful1 at left2
            voice audio.keitaro_v_thinking3
            k "I guess I’m gonna sit down and relax for a bit."

            hide hiro2_camp
            hide hiro2 normal1
            show hiro_camp at right2
            show hiro smile1 at right2
            voice audio.hiro_v_surprised1a
            hi "Oh! Alright, then!"
            hi "I’ll go get some more grub!"

            show hiro laugh1 at right2
            voice audio.hiro_v_goodbye1
            hi "Just call me if you need anything, okay?"

            show keitaro smile1 at left2
            voice audio.keitaro_v_agree1
            k "Alright, Hiro!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            hide hiro_camp
            hide hiro smile1
            with dissolve

            $ renpy.pause (1.0, hard=True)

            show natsumi2_camp at right2
            show natsumi2 sad1 at right2
            with dissolve

            voice audio.natsumi_v_sigh2
            n "...!"

            hide natsumi2_camp
            hide natsumi2 sad1
            with dissolve

            hide keitaro_camp_camera
            hide keitaro smile1
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_surprised7
            k "Ehh...? Natsumi seems to be in a hurry."
            k "He’s heading to the cabins… I wonder if he’s alright?"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.pause (2.0, hard=True)

            scene bg_cabin_night_lightson with fade
            $ time = timeline_timenight
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music summer_beetle_slow loop
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            show natsumi_camp at right2
            show natsumi surprised1 at right2

            voice audio.keitaro_v_natsumi3
            k "Natsumi?"

            voice audio.natsumi_v_surprised1
            n "Oh, Keitaro! What brings you here?"

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro awkward1 at left2
            voice audio.keitaro_v_thinking1
            k "I was about to ask you the same thing…"

            show natsumi grin1 at right2
            voice audio.natsumi_v_laugh1
            n "Haha! You caught me! I was about to clean this room so that, once the party’s over, we can all get some quality sleep!"

            hide keitaro_camp_camera
            hide keitaro awkward1
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_but1
            k "But… Aren’t we supposed to lay back and have fun outside?"

            hide natsumi_camp
            hide natsumi grin1
            show natsumi2_camp at right2
            show natsumi2 relief1 at right2
            voice audio.natsumi_v_conjunction2
            n "Oh. I have to take this opportunity while everyone’s still out there."

            hide natsumi2_camp
            hide natsumi2 relief1
            show natsumi_camp at right2
            show natsumi grin1 at right2
            voice audio.natsumi_v_gratitude1
            n "But thank you for checking up on me, though."

            n "I’m just making sure everything is going perfectly."

            hide natsumi_camp
            hide natsumi grin1
            show natsumi2_camp at right2
            show natsumi2 shy1 at right2
            voice audio.natsumi_v_but5
            n "I just can’t let this place look dirty."
            n "Scoutmaster Yoshi will be disappointed if he finds out I’m slacking off."

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro confused2 at left2
            voice audio.keitaro_v_isee1
            k "Oh, I see…"
            k "I can help you clean up if you want."

            hide natsumi2_camp
            hide natsumi2 shy1
            show natsumi_camp at right2
            show natsumi smile1 at right2
            voice audio.natsumi_v_aww1
            n "Aww~ That is so thoughtful of you, Keitaro!"
            n "But it’s totally fine!"

            show natsumi laugh3 at right2
            voice audio.natsumi_v_confident1
            n "Please take your time and enjoy the party."
            n "This party is for you and Hiro after all."

            hide keitaro_camp_camera
            hide keitaro confused2
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_thinking3
            k "Umm…"
            k "At least eat something, Natsumi. "
            k "I haven’t seen you touch any food yet."

            show natsumi relief1 at right2
            voice audio.natsumi_v_thinking1
            n "Oh yeah… I totally forgot about dinner."

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro grin1 at left2
            voice audio.keitaro_v_oh3
            k "Oh, I have just the thing!"
            k "Hiro gave this to me, but I think you need this more than I do."
            k "*hands over the chocolate bar*"

            show natsumi surprised1 at right2
            voice audio.natsumi_v_question1
            n "A chocolate bar?"

            show natsumi laugh1 at right2
            voice audio.natsumi_v_laugh1
            n "Haha. You know, Keitaro, even though we just met, I think you’re one of the nicest, warmest scouts I’ve met around here!"
            n "I'll be sure to eat this as soon as I finish cleaning up and organizing everything."

            show keitaro compassion1 at left2
            show keitaro_sweat1 at left2
            voice audio.keitaro_v_natsumi3
            k "Natsumi! How about we sit down and relax for a while?"

            show natsumi sad2 at right2
            voice audio.natsumi_v_but1
            n "B-But I need to make sure tha—"

            show keitaro sad1 at left2
            voice audio.keitaro_v_sympathy4
            k "Everyone out there is having a great time while you’re here stressing over these things…"

            show natsumi surprised1 at right2
            n "...!"

            show natsumi compassion1 at right2
            voice audio.natsumi_v_agree6a
            n "Okay, you got me! I’ll sit down here for a minute with you."

            show natsumi grin1 at right2
            voice audio.natsumi_v_conjunction4
            n "But we have to share this chocolate bar together!"

            show keitaro laugh1 at left2
            hide keitaro_sweat1
            voice audio.keitaro_v_sure2
            k "Sure! I’d love to!"

            show keitaro_camp_camera at left3
            show keitaro laugh1 at left3
            show natsumi_camp at right3
            show natsumi grin1 at right3
            with move

            show natsumi relief2 at right3
            voice audio.natsumi_v_sigh1
            n "Mnn... It’s really sweet!"

            show keitaro yummy1 at left3
            voice audio.keitaro_v_agree1
            k "Yeah! *munch munch*"

            show natsumi relief4 at right3
            voice audio.natsumi_v_relief2
            n "Phew..."

            show natsumi compassion2 at right3
            n "This feels nice."

            show keitaro relief1 at left3
            voice audio.keitaro_v_relief2
            k "I’m glad to see you relaxed, Natsumi."

            hide natsumi_camp
            hide natsumi compassion2
            show natsumi2_camp at right3
            show natsumi2 sad2 at right3
            voice audio.natsumi_v_apology2
            n "I feel embarrassed for letting you see this workaholic side of mine."
            n "Scoutmaster Yoshi has always left me in charge of most activities around the camp."
            n "That is why I have to be responsible. I can’t let him down."

            show keitaro talking2 at left3
            voice audio.keitaro_v_encourage2
            k "I’m sure Scoutmaster Yoshi only did that because he knew that you’re the only one capable of doing it."
            k "I can see you’re a hardworking, responsible person."
            k "But you may want to chill sometimes."

            hide natsumi2_camp
            hide natsumi2 sigh1
            show natsumi_camp at right3
            show natsumi compassion2 at right3
            voice audio.natsumi_v_gratitude2
            n "I guess you’re right. Thank you, Keitaro."

            show natsumi laugh1 at right3
            voice audio.natsumi_v_laugh1
            n "You know what? I’m really happy that you joined Camp Buddy."
            n "I think your presence here will be for the best."

            show keitaro compassion1 at left3
            voice audio.keitaro_v_doubt1
            k "Really? You think so?"

            $ renpy.music.stop(channel='music', fadeout = 3.0)

            show keitaro_camp_camera at left
            show keitaro compassion1 at left
            show natsumi_camp at right
            show natsumi laugh1 at right
            with move

            show yoshinori_camp at center
            show yoshinori normal1 at center
            with dissolve

            show keitaro awkward1 at left
            show natsumi surprised1 at right

            voice audio.yoshinori_v_natsumi2
            yo "Natsumi, there you are! I’ve been looking for you!"

            show natsumi shy1 at right
            voice audio.natsumi_v_panic1
            n "A-Ah! I was just chatting with Keitaro, sir!"

            show yoshinori talking1 at center
            voice audio.yoshinori_v_request2
            yo "Can you help me gather everyone back at the mess hall? I need to make an announcement."

            show natsumi smile1 at right
            voice audio.natsumi_v_agree1a
            n "Affirmative, sir! "

            show yoshinori laugh1 at center
            voice audio.yoshinori_v_gratitude1
            yo "Thank you, Natsumi!"

            hide yoshinori_camp
            hide yoshinori laugh1
            with dissolve

            show natsumi normal1 at right
            show keitaro normal1 at left
            voice audio.natsumi_v_keitaro1
            n "Keitaro, thank you for accompanying me!"

            voice audio.natsumi_v_rush3
            n "Let's head over to the mess hall, shall we?"

            show keitaro smile1 at left
            voice audio.keitaro_v_rush1
            k "Okay, Natsumi!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    k "{i}And so… everyone was gathered by Scoutmaster Yoshinori.{/i}"
    k "{i}It sounded like he was about to tell us something very important.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)

    $ time = timeline_timenight
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_messhall_party1_night with dissolve
    play music op_minigame loop

    show yoshinori_camp at p6_1
    show yoshinori normal1 at p6_1
    show keitaro_camp_camera at p6_2
    show keitaro normal1 at p6_2
    show hiro_camp at p6_3
    show hiro normal1 at p6_3
    show natsumi_camp at p6_4
    show natsumi normal1 at p6_4
    show yoichi_camp at p6_5
    show yoichi normal1 at p6_5
    show hunter_camp at p6_6
    show hunter normal1 at p6_6
    voice audio.yoshinori_v_greeting1
    yo "I would like to have everyone’s attention please!"

    show yoshinori talking1 at p6_1
    yo "This has been a special night for all of us here at Camp Buddy!"

    voice audio.yoshinori_v_celebrate2
    yo "We have officially welcomed the newest members of Camp Buddy-"
    yo "Keitaro Nagame and Hiro Akiba."

    show yoshinori laugh1 at p6_1
    voice audio.yoshinori_v_aimforbest2
    yo "I hope that all of you have unforgettable experiences together, discover one another, and most importantly, develop long-lasting bonds!"

    voice audio.yoshinori_v_whatmatters1
    yo "We value each and every one of you here. No buddy should be ever left behind!"

    show yoshinori normal1 at p6_1
    voice audio.yoshinori_v_keitaro1
    yo "Keitaro, would you like to say anything to your new family?"

    show keitaro surprised2 at p6_2
    voice audio.keitaro_v_aah3
    k "Ah...!"

    hide keitaro_camp_camera
    hide keitaro surprised2
    show keitaro2_camp_camera at p6_2
    show keitaro2 awkward1 at p6_2
    voice audio.keitaro_v_thinking1
    k "Umm…"

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro_camp_camera at p6_2
    show keitaro talking1 at p6_2
    voice audio.keitaro_v_gratitude1
    k "I want to thank everyone for your warm welcome of me and Hiro!"
    k "We really appreciate everyone’s hospitality!"
    k "I hope we can create wonderful new memories together here at Camp Buddy!"

    show hiro surprised2 at p6_3
    voice audio.hiro_v_surprised1a
    hi "Oh, oh! Keitaro! Why don’t we take a picture!"

    show keitaro amazed1 at p6_2
    voice audio.keitaro_v_agree1
    k "Great idea, Hiro!"

    voice audio.keitaro_v_saycheese1
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg white with dissolve
    play sound camerashot
    $ renpy.pause (1.0, hard=True)
    show cg grouphoto1:
        zoom 5.0 xalign 0.5 yalign 0.5
        ease 2.0 zoom 1.0
    with dissolve
    show screen location
    show screen timeline
    show screen quick_menu
    k "{i}My first day here in Camp Buddy was nothing like what I expected!{/i}"
    k "{i}A lot has happened considering it was just the first day. I really had so much fun!{/i}"
    k "{i}Me and Hiro got to meet a lot of new people.{/i}"
    k "{i}Scoutmaster Yoshinori, Natsumi, Hunter and Yoichi.{/i}"
    k "{i}They all have very unique personalities!{/i}"
    k "{i}I can’t wait to get to know more about them!{/i}"
    k "{i}This is the start of an exciting new chapter of my life!{/i}"
    k "{i}Camp Buddy! Here I go!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day2
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
