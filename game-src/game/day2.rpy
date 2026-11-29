label day2:
    scene cg black with fade
    play sound alarmclock
    voice audio.natsumi_v_greeting1
    n "Rise and shine, everyone."

    $ day = timeline_day02
    $ day_num = "Day 2"
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_day with fade
    play music outdoors loop
    play bgsound birds loop

    show natsumi_sleep at left2
    show natsumi normal1 at left2
    show keitaro2_sleep at right2
    show keitaro2 tired3 at right2

    voice audio.keitaro_v_thinking1
    k "A-Ahh… Good morning, Natsumi."

    show natsumi_sleep at left
    show natsumi normal1 at left
    show keitaro2_sleep at right
    show keitaro2 tired3 at right
    with move

    show hiro2_sleep at center
    show hiro2 tired1 at center
    with dissolve

    voice audio.hiro_v_sigh1
    hi "*yawn*"

    show natsumi talking1 at left
    voice audio.natsumi_v_greeting2
    n "Good morning, you two."
    n "Scoutmaster Yoshi will be gathering us at the campgrounds soon."

    show natsumi talking4 at left
    voice audio.natsumi_v_rush3
    n "We should start changing into our uniforms."
    n "You two go on ahead and change."

    voice audio.natsumi_v_conjunction1
    n "I’ll go and wake Yoichi up."

    show hiro2 tired2 at center
    voice audio.hiro_v_sigh2
    hi "It’s still SO early… Can’t I have five more minutes?"

    show keitaro2 worry1 at right
    voice audio.keitaro_v_hiro4
    k "We can’t be late on our first day of camp activities! Come on, Hiro! Get up!"

    show hiro2 tired1 at center
    voice audio.hiro_v_sad2
    hi "Hnn... Alright..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    scene bathroom_day with fade
    show keitaro_sleep at left2
    show keitaro talking2 at left2
    show hiro2_sleep at right2
    show hiro2 tired2 at right2
    voice audio.keitaro_v_rush1
    k "Hiro, this is our first official day… Show some determination!"

    voice audio.hiro_v_sigh1
    hi "Hnnn…"
    hi "I’m still feeling groggy from last night’s party."

    show hiro2 tired1 at right2
    voice audio.hiro_v_pain2
    hi "And my stomach is upset too."

    show keitaro compassion2 at left2
    voice audio.keitaro_v_unsure1
    k "Probably because you did nothing but eat last night."

    show keitaro_sleep at left
    show keitaro compassion2 at left
    show hiro2_sleep at right
    show hiro2 tired2 at right
    with move

    show hunter_camp at center
    show hunter normal2 at center
    with dissolve

    voice audio.hunter_v_greeting1
    hu "Hello."

    hide hiro2_sleep
    hide hiro2 tired2
    show hiro_sleep at right
    show hiro surprised3 at right
    show keitaro panic1 at left
    voice audio.keitaro_v_panic3
    k "Wah!" with vpunch

    voice audio.hiro_v_hey2
    hi "Man! You scared us."

    show keitaro confused2 at left
    voice audio.keitaro_v_hunter1
    k "H-Hunter, where did you come from?"

    show hunter confused2 at center
    voice audio.hunter_v_doubt1
    hu "I’ve been here the whole time."
    hu "I just finished changing into my uniform."

    hide keitaro_sleep
    hide keitaro confused2
    show keitaro2_sleep at left
    show keitaro2 compassion2 at left
    voice audio.keitaro_v_oh5
    k "Oh..."

    show hiro annoyed3 at right
    voice audio.hiro_v_hmph2
    hi "Geez! Next time at least let us know you’re there, would ya?"

    hide hunter_camp
    hide hunter confused2
    show hunter2_camp at center
    show hunter2 sad2 at center
    voice audio.hunter_v_apology5
    hu "I’m sorry..!"

    voice audio.hunter_v_i1
    hu "I’ll be going now."

    hide hunter2_camp
    hide hunter2 sad2
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 compassion2 at left2
    show hiro_sleep at right2
    show hiro annoyed3 at right2
    with move

    hide hiro_sleep
    hide hiro annoyed3
    show hiro2_sleep at right2
    show hiro2 pout2 at right2
    voice audio.hiro_v_unimpressed1
    hi "Man, that Hunter guy is such a weirdo. He just came out of nowhere!"

    show keitaro2 shy3 at left2
    voice audio.keitaro_v_hiro4
    k "Hiro! Ssh! What would you do if he heard that?"

    show hiro2 angry3 at right2
    voice audio.hiro_v_question2
    hi "What? I’m just saying the truth."

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_thinking1
    k "He said he was here the whole time… I can’t believe we didn’t notice him at all."

    show hiro2 pout2 at right2
    voice audio.hiro_v_hmph1
    hi "It's not our fault we can barely know when he’s there."

    hide keitaro2_sleep
    hide keitaro2 thinking3
    show keitaro_sleep at left2
    show keitaro angry1 at left2
    voice audio.keitaro_v_annoyed2
    k "Hiro! Stop saying these things about Hunter!"

    voice audio.hiro_v_rush1
    hi "Oh! Come on, you know I’m right—"

    hide keitaro_sleep
    hide keitaro angry1
    show keitaro2_sleep at left2
    show keitaro2 shy3 at left2
    voice audio.keitaro_v_hiro6
    k "Shh!!"

    show keitaro2_sleep at p6_1
    show keitaro2 awkward1 at p6_1
    show hiro2_sleep at p6_2
    show hiro2 normal2 at p6_2
    with move

    show natsumi_sleep at p6_5
    show natsumi talking2 at p6_5
    show yoichi_sleep at p6_6
    show yoichi normal1 at p6_6
    with dissolve

    voice audio.natsumi_v_yoichi2
    n "I told you, Yoichi! She really is out there."

    hide yoichi_sleep
    hide yoichi normal1
    show yoichi2_sleep at p6_6
    show yoichi2 annoyed2 at p6_6
    voice audio.yoichi_v_ignored1
    yi "Ugh… Not her again. I don’t want to play her stupid games today."

    show keitaro2_sleep at p4_1
    show keitaro2 confused1 at p4_1
    show hiro2_sleep at p4_2
    show hiro2 pout2 at p4_2
    show natsumi_sleep at p4_3
    show natsumi talking2 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 annoyed2 at p4_4
    with move

    hide hiro2_sleep
    hide hiro2 pout2
    show hiro_sleep at p4_2
    show hiro normal1 at p4_2
    voice audio.hiro_v_greeting1
    hi "Hey, guys! Who’re you talking about?"

    hide yoichi2_sleep
    hide yoichi2 annoyed2
    show yoichi_sleep at p4_4
    show yoichi angry6 at p4_4
    voice audio.yoichi_v_hiro9
    yi "None of your business, Torch-head!"

    show hiro angry5 at p4_2
    voice audio.hiro_v_hey2
    hi "Did you just call me Torch-head?!"

    show hiro pout1 at p4_2
    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at p4_3
    show natsumi2 compassion1 at p4_3
    show yoichi annoyed3 at p4_4
    voice audio.natsumi_v_worry2c
    n "Now, now, you two. Don’t get fired up so early in the morning."

    show natsumi2 normal2 at p4_3
    n "We are talking about Ms. Yuri, Hiro."

    show keitaro2 confused1 at p4_1
    show hiro normal2 at p4_2
    voice audio.keitaro_v_surprised6
    k "Who is Ms. Yuri, Natsumi?"

    show natsumi2 talking1 at p4_3
    n "She is Scoutmaster Yoshi’s assistant camp counselor."

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_yuri4
    yi "Yeah, and she’s a complete whacko."

    show natsumi2 laugh3 at p4_3
    voice audio.natsumi_v_laugh1
    n "Haha! Everyone knows about Ms. Yuri’s unique hobbies."

    hide yoichi_sleep
    hide yoichi playful1
    show yoichi2_sleep at p4_4
    show yoichi2 confused3 at p4_4
    voice audio.yoichi_v_unsure4
    yi "Tsk. Don’t tell me you’re actually looking forward to playing her games?"

    show yoichi2 playful2 at p4_4
    voice audio.yoichi_v_yoshinori1
    yi "You probably enjoy them, don’t you? You’re so lame."

    voice audio.keitaro_v_thinking1
    k "Are we meeting her today?"

    hide yoichi2_sleep
    hide yoichi2 playful2
    show yoichi_sleep at p4_4
    show yoichi playful1 at p4_4
    voice audio.yoichi_v_sarcastic2
    yi "Oh, you’ll meet her alright. Just make sure your fly isn’t down when you do or all hell breaks loose."

    show natsumi2 grin3 at p4_3
    voice audio.natsumi_v_iguaranteeit2
    n "I’m sure she’ll love meeting you both."

    show natsumi2 laugh3 at p4_3
    voice audio.natsumi_v_laugh1
    n "Haha! She always prepares the most interesting activities for us campers."

    hide natsumi2_sleep
    hide natsumi2 laugh3
    show natsumi_sleep at p4_3
    show natsumi talking4 at p4_3
    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at p4_1
    show keitaro normal2 at p4_1
    show hiro normal2 at p4_2
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, Keitaro, and Hiro. You two should get changed quickly!"
    n "The scoutmasters are waiting. I believe they’ve got something very important to tell you two!"

    show keitaro smile1 at p4_1
    voice audio.keitaro_v_ofcourse1
    k "Ah! Alright, Natsumi!"

    show natsumi grin1 at p4_3
    voice audio.natsumi_v_goodbye1
    n "I just need to gather everyone first! We’ll catch up with you two later!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_campsiteday with fade
    play bgsound birds loop
    play music camping_time loop

    show hiro_camp at p4_1
    show hiro normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    voice audio.keitaro_v_goro2
    k "Scoutmaster Yoshi!"

    scene cg buddylaw1 with fade
    voice audio.yoshinori_vs5_line1
    yo "Ah! There you are, Hiro and Keitaro."

    voice audio.yoshinori_vs5_line2
    yo "I’m afraid you two haven’t met Yuri. She’s your scoutmaster just like me."

    show cg buddylaw2 with Dissolve(0.25)
    voice audio.yuri_vs5_line1
    yu "Ohhh~! Why hello there, you two."

    voice audio.yuri_vs5_line2
    yu "My name is Yuri Nomoru! You can just call me Ms. Yuri!"

    show cg buddylaw5 with Dissolve(0.25)
    voice audio.keitaro_vs5_line1
    k "Hello, Ms. Yuri."

    show cg buddylaw3 with Dissolve(0.25)
    voice audio.yuri_vs5_line3
    yu "My my, what a cute pair! It’s a pleasure to meet you two as well!"

    show cg buddylaw1 with Dissolve(0.25)
    voice audio.yoshinori_vs5_line3
    yo "Me and Ms. Yuri are here to give you a quick briefing about Camp Buddy!"

    show cg buddylaw4 with Dissolve(0.25)
    voice audio.yuri_vs5_line4
    yu "Right!"

    voice audio.yuri_vs5_line5
    yu "Now that the two of you are official part of our Camp Buddy family, we have few but very important rules to follow during your stay here in the camp!"

    show cg buddylaw5 with Dissolve(0.25)
    voice audio.keitaro_vs5_line2
    k "R-Rules?"

    show cg buddylaw3 with Dissolve(0.25)
    voice audio.yuri_vs5_line6
    yu "Yup! We call it the “Buddy Law”!"

    show cg buddylaw6 with Dissolve(0.25)
    voice audio.yoshinori_vs5_line4
    yo "Yuri, why don’t you tell them about it?"

    show cg buddylaw2 with Dissolve(0.25)
    voice audio.yuri_vs5_line7
    yu "Of course! Number one rule!"

    show cg buddylaw7 with Dissolve(0.25)
    voice audio.yuri_vs5_line8
    yu "A buddy should be kind, helpful and trustworthy to each other!"

    voice audio.yuri_vs5_line9
    yu "We know that all of you have different personalities but that shouldn’t stop each of you from helping a buddy in need!"

    show cg buddylaw8 with Dissolve(0.25)
    voice audio.yuri_vs5_line10
    yu "If I catch you being mean to someone else, you’re gonna get it!"

    show cg buddylaw9 with Dissolve(0.25)
    voice audio.yoshinori_vs5_line5
    yo "Second rule! A buddy must be always ready for anything!"

    show cg buddylaw10 with Dissolve(0.25)
    voice audio.yoshinori_vs5_line6
    yo "No matter what situation you may face; you must always be prepared!"

    show cg buddylaw7 with Dissolve(0.25)
    voice audio.yuri_vs5_line11
    yu "And last but not the least, rule number three!"

    show cg buddylaw11 with Dissolve(0.25)
    voice audio.yuri_vs5_line12
    yu "A buddy should always show a bright smile on his face!"

    show cg buddylaw12 with Dissolve(0.25)
    voice audio.yuri_vs5_line13
    yu "Even through your hardest and saddest times, a buddy’s smile will surely lift up anyone’s spirit!"

    show cg buddylaw13 with Dissolve(0.25)
    voice audio.yuri_vs5_line14
    yu "So always do your best to show your warmest smile!"

    show cg buddylaw4 with Dissolve(0.25)
    voice audio.yuri_vs5_line15
    yu "But what matters most, is that you guys have fun. Alright?"

    scene bg_campsiteday with fade
    show hiro_camp at p4_1
    show hiro normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori grin1 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    voice audio.yoshinori_v_goodbye2
    yo "And that’s all you need to know about the Buddy Law!"
    yo "Do you two understand?"

    show hiro talking1 at p4_1
    show keitaro talking1 at p4_2
    voice audio.keitaro_v_goro2
    voice audio.hiro_v_goro2
    khi "Yes, sir!"

    show yuri talking4 at p4_4
    show yoshinori normal1 at p4_3
    show hiro normal1 at p4_1
    show keitaro normal1 at p4_2
    voice audio.yuri_v_surprised1b
    yu "Oh, one more thing. Since the camp focuses on team building and outdoor activities…"

    show yuri talking5 at p4_4
    yu "Mobile devices and other gaming gadgets are not allowed during camp activities! "

    voice audio.yuri_v_insult1
    yu "If you fail to follow these rules, I’m afraid I will have to confiscate your device!"

    show yuri laugh1 at p4_4
    voice audio.yuri_v_confident4b
    yu "There are many fun things you can do without them! Just look outside!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_conjunction2
    yu "But if you need to talk to a loved one, please don’t hesitate to use the phone at the scoutmaster’s office."

    show yoshinori talking1 at p4_3
    show yuri normal1 at p4_4
    voice audio.Yoshinori_v_conjunction1a
    yo "As both of you might already know, Camp Buddy is a scout-themed adventure summer camp!"

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_suspicious2
    yo "I know that sounds like a lot and might seem a bit confusing too!"

    hide yoshinori_camp
    hide yoshinori compassion1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "But we open the camp every summer to reach out to the youth in order to engage them in hands-on activities that are worthwhile and essential to becoming valuable members of the society!"

    show yoshinori2 talking2 at p4_3
    yo "Especially in a modern age like this where people are slowly losing their sense of interpersonal communication!"

    show yoshinori2 talking3 at p4_3
    voice audio.yoshinori_v_nevergiveup1
    yo "It’s all about working together and learning from each other, no matter what differences we all have."

    show hiro_camp at p7_4b
    show hiro normal2 at p7_4b
    show keitaro_camp_camera at p7_5b
    show keitaro normal2 at p7_5b
    show yoshinori2_camp at p7_6b
    show yoshinori2 talking3 at p7_6b
    show yuri_camp_cap at p7_7b
    show yuri talking1 at p7_7b
    with move

    show hunter_camp at p7_1b
    show hunter normal1 at p7_1b
    show natsumi_camp at p7_2b
    show natsumi talking1 at p7_2b
    show yoichi_camp at p7_3b
    show yoichi normal1 at p7_3b
    with dissolve

    voice audio.natsumi_v_yoshinori1
    n "Sir! I’ve gathered everyone up!"

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p7_6b
    show yoshinori normal1 at p7_6b
    voice audio.yoshinori_v_impressed2
    yo "Okay great! Now that we’re all here, we have a very important announcement to make."

    show yoshinori talking1 at p7_6b
    voice audio.yoshinori_v_yuri1
    yo "Yuri, why don’t you tell the boys about it?"

    show yuri talking1 at p7_7b
    voice audio. yuri_v_agree1a
    yu "Ah! Yes, of course! Tomorrow, we will be having an overnight camping trip at the nearby prairie!"
    yu "As your scoutmasters, we concluded it would be a fun first activity for Hiro and Keitaro to experience the great outdoors of Camp Buddy!"

    show yuri smile2 at p7_7b
    voice audio.yuri_v_excited1
    yu "Aren’t you all excited? We’re gonna learn about plenty of useful things regarding survival! We might even roast some marshmallows by the campfire!"

    show yoshinori normal1 at p7_6b
    voice audio.yoshinori_v_request2
    yo "We want you all to prepare your camping gear and equipment for this activity."
    yo "Make sure to finish preparing before sunset. We will be checking everything you have packed for the trip."

    voice audio.yoshinori_v_atoffice2
    yo "If you have any questions, I’ll be in my office."

    hide yoshinori_camp
    hide yoshinori norma1l
    hide yuri_camp_cap
    hide yuri smile2
    with dissolve

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show natsumi_camp at p5_2
    show natsumi talking1 at p5_2
    show yoichi_camp at p5_3
    show yoichi normal1 at p5_3
    show hiro_camp at p5_4
    show hiro normal2 at p5_4
    show keitaro_camp_camera at p5_5
    show keitaro normal2 at p5_5
    with move

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_3
    show yoichi2 sigh1 at p5_3
    voice audio.yoichi_v_sigh2
    yi "Wow… Sounds… Fun…"
    yi "Another lame camping trip."

    show natsumi compassion1 at p5_2
    voice audio.natsumi_v_compassion5
    n "Don’t be like that Yoichi. It’ll be great! "

    voice audio.natsumi_v_isntitgreat1
    n "We get to scout new places! We might even see something you find interesting along the way!"

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p5_2
    show natsumi2 sad1 at p5_2
    show yoichi2 annoyed4 at p5_3
    voice audio.yoichi_v_agree4
    yi "Like what? Poop and sticks? Count me out."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    with dissolve

    show hunter_camp at p4_1
    show hunter normal1 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    show hiro_camp at p4_3
    show hiro normal2 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro normal2 at p4_4
    with move

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at p4_3
    show hiro2 awkward3 at p4_3
    voice audio.hiro_v_sympathy1
    hi "Ah, don’t listen to him, Natsumi; Keitaro and I think it will be fun!"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p4_2
    show natsumi compassion1 at p4_2
    voice audio.natsumi_v_aww1
    n "Aww! I wish everyone had the same enthusiasm as you two."

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p4_1
    show hunter2 sad3 at p4_1
    voice audio.hunter_v_doubt1
    hu "Umm… If staying in the camp is an option, can I stay here?"

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p4_2
    show natsumi2 worry2 at p4_2
    voice audio.natsumi_v_hunter1
    n "Oh, not you too, Hunter."

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at p4_2
    show natsumi talking3 at p4_2
    voice audio.natsumi_v_encourage1
    n "All of us are required to leave. “We leave no buddy behind!” That’s my personal fourth buddy law!"

    voice audio.yoichi_v_lame1
    yi "LAAMMEE!!!"

    show natsumi angry2 at p4_2
    voice audio.natsumi_v_angry2a
    n "I heard that, Yoichi!"

    voice audio.yoichi_v_happy1
    yi "You were supposed to!"

    show natsumi sigh1 at p4_2
    voice audio.natsumi_v_sigh2
    n "Ugh..."

    show natsumi sad2 at p4_2
    voice audio.natsumi_v_request2
    n "Anyway, Hunter, you can’t be left behind. It’s the scoutmaster’s orders."

    show hunter2 sad2 at p4_1
    voice audio.hunter_v_isee1
    hu "Okay… I’ll be at the cabin then."

    hide hunter2_camp
    hide hunter2 sad2
    with dissolve

    show natsumi_camp at left
    show natsumi normal1 at left
    show hiro2_camp at center
    show hiro2 normal1 at center
    show keitaro_camp_camera at right
    show keitaro normal1 at right
    with move

    voice audio.natsumi_v_conjunction1
    n "Anyway, I will prepare my things early so that I can finish more tasks before sundown. "
    n "You two should pack up as well."

    show natsumi laugh1 at left
    voice audio.natsumi_v_goodbye1
    n "See you around!"

    hide natsumi_camp
    hide natsumi laugh1
    with dissolve

    show hiro2_camp at left2
    show hiro2 normal1 at left2
    show keitaro_camp_camera at right2
    show keitaro excited2 at right2
    with move

    voice audio.keitaro_v_celebrate1
    k "Ohh, Hiro! I’m so excited! I can’t wait to hike through the woods!"
    k "I’ve never done that before! Think about all the things we can find while hiking."

    show keitaro grin1 at right2
    voice audio.keitaro_v_excited1
    k "I should bring extra film for my camera! This is gonna be so much fun!"

    hide hiro2_camp
    hide hiro2 normal1
    show hiro_camp at left2
    show hiro craving2 at left2
    voice audio.hiro_v_mmm3
    hi "I’m more excited about the marshmallow part. But yeah, hiking sounds fun!"

    hide keitaro_camp_camera
    hide keitaro grin1
    show keitaro2_camp_camera at right2
    show keitaro2 compassion2 at right2
    voice audio.keitaro_v_laugh7
    k "Hiro, don’t you think about anything else besides food?"

    voice audio.hiro_v_scheming1
    hi "Food is love. Food is life."

    show yuri_camp_cap at p7_7b
    show yuri fangirl9 at p7_7b
    with moveinright

    voice audio.yuri_v_giggle1
    yu "Psst… Hey~"

    show hiro_camp at left
    show hiro surprised3 at left
    show keitaro2_camp_camera at center
    show keitaro2 compassion2 at center
    show yuri_camp_cap at right
    show yuri fangirl9 at right
    with move

    voice audio.hiro_v_hey2
    hi "Hey!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion2
    show keitaro_camp_camera at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_yuri2
    k "Oh! Scoutmaster Yuri!"

    show yuri fangirl1 at right
    voice audio.yuri_v_greeting1
    yu "Are you two somehow related?"
    yu "I noticed you two really get along with each other."

    show yuri fangirl2 at right
    voice audio.yuri_v_conjunction5a
    yu "This is going to sound ironic but that is pretty rare here."

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at left
    show hiro2 compassion2 at left
    show keitaro compassion1 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, we aren’t related, Ms. Yuri. Keitaro is my best friend!"

    show yuri fangirl9 at right
    voice audio.yuri_v_happy2
    yu "Oh, best friends?"
    yu "How long have you guys known each other?"

    show hiro2 talking1 at left
    voice audio.hiro_v_conjunction2c
    hi "Me and Keitaro grew up together."

    hide yuri_camp_cap
    hide yuri fangirl9
    show yuri_camp_cap_blush1 at right
    show yuri fangirl5 at right
    voice audio.yuri_v_heavybreathing1
    yu "OH...?" with vpunch

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at left
    show hiro grin1 at left
    voice audio.hiro_v_agree2d
    hi "Yeah! Ever since we were kids!"
    hi "And we both came from the same school and city."

    show hiro laugh1 at left
    voice audio.hiro_v_laugh2
    hi "And I promise that I’ll always be right by Keitaro’s side forever!"

    show yuri fangirl3 at right
    voice audio.yuri_v_heavybreathing2
    yu "F-Forever…?" with vpunch

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera_blush1 at center
    show keitaro2 shy1 at center
    voice audio.keitaro_v_hiro6
    k "H-Hiro… That’s really embarrassing…"

    voice audio.hiro_v_doubt3
    hi "Haha! But it’s true!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    show yuri doom1 at right
    voice audio.yuri_v_heavybreathing3
    yu "B…"
    yu "B…BL…"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 shy1
    show keitaro2_camp_camera at center
    show keitaro2 worry2 at center
    voice audio.keitaro_v_thinking3
    k "Uh… Ms. Yuri? Are you alright?"

    yu "Together… forever… "

    show keitaro2 worry3 at center
    voice audio.keitaro_v_surprised6
    k "Huh?"

    play music autumn_racoon loop
    show hiro surprised3 at left
    hide keitaro2_camp_camera
    hide keitaro2 worry3
    show keitaro_camp_camera at center
    show keitaro surprised3 at center
    hide yuri_camp_cap_blush1
    hide yuri doom1
    show yuri2_camp_cap_blush1 at right
    show yuri2 fangirl1 at right
    voice audio.yuri_v_kyaa3
    yu "Uwahh!! I can’t take it anymore! A bond between two best friends is just… Kyaa!" with vpunch
    yu "A bond that’s been cultivating for such a long time! A bond stronger than any ordinary connection!"

    show yuri2 fangirl3 at right
    voice audio.yuri_v_toocute1
    yu "Born from just being classmates, then slowly growing, developing into LOVE!"
    yu "Until the day comes, 'someone' steps up, collecting all his courage for one shining moment to confess!"

    show yuri2 fangirl13 at right
    voice audio.yuri_v_icanttake2
    yu "And both will run towards the sunset holding each other’s hands!"

    show yuri2 fangirl16 at right
    voice audio.yuri_v_couple4
    yu "YOU MUST BE A COUPLE?! RIGHT?! RIGHT?! PLEASE TELL ME YOU ARE A COUPLE."

    hide hiro_camp
    hide hiro surprised3
    hide keitaro_camp_camera
    hide keitaro surprised3
    show hiro2_camp_blush1 at left
    show hiro2 shy2 at left
    show keitaro2_camp_camera_blush1 at center
    show keitaro2 panic1 at center
    voice audio.hiro_v_panic3
    hi "W-Wha?!"
    hi "Did you come up with that whole story just now?"

    voice audio.keitaro_v_denial2
    k "N-No, Ms. Yuri! It’s not like that at all!"

    show yuri2 fangirl2 at right
    voice audio.yuri_v_takenaway5
    yu "NOOO!! I cannot accept that! You two have already been shipped together by my little fragile heart!"

    voice audio.keitaro_v_panic3
    k "W-What?!"

    show yuri2 fangirl5 at right
    voice audio.yuri_v_otp2
    yu "I’m already imagining all the things you two have done~!! My new OTP!"

    hide hiro2_camp_blush1
    hide hiro2 shy2
    show hiro2_camp at left
    show hiro2 confused2 at left
    voice audio.hiro_v_thinking1
    hi "O… T... P…?"

    show yuri2 fangirl1 at right
    voice audio.yuri_v_kyaa1
    yu "So you guys are the typical childhood-best-friends-setup, right?"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro2_camp_blush1 at left
    show hiro2 shy2 at left
    show keitaro2 shy1 at center
    voice audio.yuri_v_telldetails1
    yu "Tell me! Do you share rooms??"

    show hiro2_camp_blush1 at left1
    show hiro2 shy2 at left1
    show yuri2_camp_cap_blush1 at right1
    show yuri2 fangirl2 at right1
    with move

    voice audio.yuri_v_heavybreathing1
    yu "Have you taken baths together?!" with vpunch
    voice audio.yuri_v_heavybreathing2
    yu "Do you sleep with each other??"

    show hiro2_camp_blush1 at left2
    show hiro2 shy2 at left2
    show yuri2_camp_cap_blush1 at right2
    show yuri2 fangirl10 at right2
    show keitaro2_camp_camera_blush1 at center
    show keitaro2 shy1 at center
    with move

    voice audio.yuri_v_heavybreathing1
    yu "Do you hug each other while sleeping?!" with vpunch

    show hiro2_camp_blush1 at left3
    show hiro2 shy2 at left3
    show yuri2_camp_cap_blush1 at right3
    show yuri2 fangirl10 at right3
    show keitaro2_camp_camera_blush1 at center
    show keitaro2 shy1 at center
    with move

    show yuri2 fangirl16 at right3
    voice audio.yuri_v_kyaa3
    yu "Have you actually tried doing i—"

    show hiro2_camp_blush1 at p4_1
    show hiro2 shy2 at p4_1
    show keitaro2_camp_camera_blush1 at p4_2
    show keitaro2 shy1 at p4_2
    show yoshinori_camp at p4_4
    show yoshinori awkward3 at p4_4
    show yuri2_camp_cap_blush1 at p4_3
    show yuri2 fangirl2 at p4_3
    with move

    show yoshinori panic1 at p4_4
    voice audio.yoshinori_v_yuri4
    yo "Y-Yuri!" with vpunch

    hide hiro2_camp_blush1
    hide hiro2 shy2
    show hiro_camp_blush1 at p4_1
    show hiro shy2 at p4_1
    voice audio.hiro_v_yoshinori1
    hi "S-Scoutmaster Yoshi! Ms. Yuri is acting weird!"

    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_sigh2
    yo "*sigh*"

    show yuri2 fangirl10 at p4_3
    voice audio.yuri_v_fanfic2
    yu "This calls for a fanfic!!"
    voice audio.yuri_v_telldetails2
    yu "Do you mind telling me specifically what type of bond you two share? Is it intimate?"

    show yoshinori annoyed2 at p4_4
    show yoshinori_anger at p4_4
    voice audio.yoshinori_v_annoyed3
    yo "T-That’s enough, Yuri!"

    show yuri2_camp_cap_blush1 at center
    show yuri2 fangirl14 at center
    with MoveTransition(0.1)

    voice audio.yuri_v_kyaa3
    yu "Wait! I haven’t even seen them kiss yet!!" with vpunch

    show yuri2_camp_cap_blush1 at p4_3
    show yuri2 fangirl14 at p4_3
    with move

    hide yoshinori_anger
    show yoshinori_sweat1 at p4_4
    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "Just come with me, Yuri. I’ll get something to calm you down."

    show yuri2 fangirl15 at p4_3
    voice audio.yuri_v_otp3
    yu "At least let me see them kiss! Please!"

    show yoshinori annoyed2 at p4_4
    voice audio.yoshinori_v_yuri3
    yo "Y-Yuri… No! "

    show yoshinori awkward3 at p4_4
    voice audio.yoshinori_v_panic1
    yo "Ah! If you two don’t mind…"
    yo "I need to bring Yuri to the mess hall. She probably forgot to have her breakfast again."

    show yuri2 fangirl3 at p4_3
    voice audio.yuri_v_heavybreathing1
    yu "Waittt!! If you two aren’t a couple then you must already like someone else here in the camp?!" with vpunch
    yu "Yoichi has six pack abs! If you’re into that! "
    yu "Ohh, Hunter is a foreigner! He’s got that silent but cute factor!"

    show yuri2 fangirl5 at p4_3
    voice audio.yuri_v_heavybreathing2
    yu "Or maybe you want a more handsome senpai type like Natsumi?!"

    show yoshinori_anger at p4_4
    show yoshinori annoyed2 at p4_4
    voice audio.yoshinori_v_angry3
    yo "That’s enough, Yuri. You’re giving me secondhand embarrassment."

    show yuri2 fangirl14 at p4_3
    voice audio.yuri_v_takenaway3
    yu "Kyahhh~ Wait~!!! Nooooooooooo!!!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    hide yoshinori_camp
    hide yoshinori annoyed2
    hide yoshinori_anger
    hide yuri2_camp_cap_blush1
    hide yuri2 fangirl14
    with easeoutright

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.pause (1.0, hard=True)

    show hiro_camp_blush1 at left2
    show hiro serious3 at left2
    show keitaro2_camp_camera_blush1 at right2
    show keitaro2 awkward1 at right2
    with move

    voice audio.keitaro_v_thinking2
    k "What just happened..?"

    voice audio.hiro_v_cantputmyfinger1
    hi "I don’t know either…"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 awkward1
    show keitaro_camp_camera at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_rush1
    k "Let’s just head back to the cabin and invite everyone to lunch."

    hide hiro_camp_blush1
    hide hiro serious3
    show hiro2_camp at left2
    show hiro2 awkward1 at left2
    voice audio.hiro_v_impressed1
    hi "Good idea, Keitaro!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show keitaro2_camp_camera at left
    show keitaro2 awkward1 at left
    show hiro2_camp at center
    show hiro2 tired2 at center
    show natsumi_camp at right
    show natsumi surprised2 at right
    voice audio.natsumi_v_surprised1
    n "Oh, Keitaro and Hiro!"

    voice audio.natsumi_v_worry3
    n "Hmm? Are you two okay?"

    voice audio.keitaro_v_thinking1
    k "Umm…"

    show hiro2 awkward3 at center
    voice audio.hiro_v_well1
    hi "Ms. Yuri kinda weirded us out there when you guys left."

    show keitaro2_camp_camera at p4_1
    show keitaro2 awkward1 at p4_1
    show hiro2_camp at p4_2
    show hiro2 awkward2 at p4_2
    show natsumi_camp at p4_3
    show natsumi surprised2 at p4_3
    with move

    show yoichi_camp at p4_4
    show yoichi playful1 at p4_4
    with dissolve

    voice audio.yoichi_v_happy4
    yi "Hahaha! I told you she was a whacko."

    hide natsumi_camp
    hide natsumi surprised2
    show natsumi2_camp at p4_3
    show natsumi2 worry2 at p4_3
    voice audio.natsumi_v_yoichi2
    n "Yoichi, don’t be like that to Ms. Yuri!"

    show natsumi2 confused2 at p4_3
    n "What did she say to you two, anyway?"

    voice audio.hiro_v_thinking1
    hi "Errr... How do I say it…?"

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro2_camp_camera_blush1 at p4_1
    show keitaro2 awkward2 at p4_1
    voice audio.keitaro_v_unsure1
    k "…Something about me and Hiro together being a couple…"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 awkward2
    show keitaro2_camp_camera at p4_1
    show keitaro2 sigh2 at p4_1
    k "She even told us stuff like Natsumi being handsome, Hunter being cute, and Yoichi having six-pack abs.."

    show natsumi2 laugh1 at p4_3
    voice audio.natsumi_v_laugh1
    n "Hahaha! Scoutmaster Yuri is like that sometimes; pairing everyone with each other."
    n "She’s kinda into that stuff. Quite an interesting hobby, isn’t it?"

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p4_4
    show yoichi2 confused3 at p4_4
    voice audio.yoichi_v_unsure3
    yi "Are you kidding me?! You actually enjoy those weird games of hers?!"

    hide natsumi2_camp
    hide natsumi2 laugh1
    show natsumi_camp at p4_3
    show natsumi grin1 at p4_3
    voice audio.natsumi_v_isntitgreat1
    n "I’d be lying if I said I don’t. It’s really fun, seeing her like that."

    show yoichi2 annoyed3 at p4_4
    voice audio.yoichi_v_unimpressed3
    yi "You just like it because she always calls you handsome."

    show natsumi amazed1 at p4_3
    voice audio.natsumi_v_theresmore2
    n "She called you muscular and Hunter cute! She’s always complimenting us all."

    show keitaro2_camp_camera at p5_1
    show keitaro2 awkward1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 surprised2 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 annoyed3 at p5_4
    with move

    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    with dissolve

    voice audio.hunter_v_disagree1
    hu "I will take no part in this."

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p5_4
    show yoichi panic1 at p5_4
    voice audio.yoichi_v_angry1
    yi "God damn it! Where the hell did you come from?" with vpunch

    show hunter sad2 at p5_5
    voice audio.hunter_v_i1
    hu "I… I was here the entire time."

    show keitaro2 shy1 at p5_1
    voice audio.keitaro_v_aah3
    k "Ahh…"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p5_3
    show natsumi2 compassion2 at p5_3
    show natsumi_sweat2 at p5_3
    voice audio.natsumi_v_apology2a
    n "Ahh! We’re so sorry about that, Keitaro, Hiro."
    n "On everyone’s behalf, I apologize for acting so weird."

    hide yoichi_camp
    hide yoichi panic1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_natsumi8
    yi "Psh! You’re the weirdest among here, Mr. Perfect."

    hide keitaro2_camp_camera
    hide keitaro2 shy2
    show keitaro_camp_camera at p5_1
    show keitaro talking1 at p5_1
    voice audio.keitaro_v_disagree2
    k "No, not at all! I think you're all really fun and interesting!"

    hide natsumi_sweat2
    show natsumi2 laugh3 at p5_3
    voice audio.natsumi_v_laugh1
    n "Haha! You really are open-minded to almost everything, Keitaro."

    hide hiro2_camp
    hide hiro2 surprised2
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    voice audio.hiro_v_conjunction1
    hi "A-Anyway! We went here to invite everyone for lunch!"

    hide natsumi2_camp
    hide natsumi2 laugh3
    show natsumi_camp at p5_3
    show natsumi surprised2 at p5_3
    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p5_1
    show keitaro2 normal2 at p5_1
    voice audio.natsumi_v_surprised1
    n "Oh! But Scoutmaster Yoshi said we need to finish preparing before sundown."

    show natsumi normal1 at p5_3
    voice audio.natsumi_v_goodbye1
    n "I’ll go ahead and prepare my stuff now!"

    hide natsumi_camp
    hide natsumi normal1
    with dissolve

    show keitaro2_camp_camera at p4_1
    show keitaro2 normal2 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 annoyed2 at p4_3
    show hunter_camp at p4_4
    show hunter sad2 at p4_4
    with move

    show hiro hungry1 at p4_2
    voice audio.hiro_v_hungry3
    hi "I’m so hungry already.."

    hide keitaro2_camp_camera
    hide keitaro2 normal2
    show keitaro_camp_camera at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_conjunction1a
    k "Yoichi, Hunter, since you guys are here, why don’t we all have lunch together?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p4_1
    show keitaro2 awkward1 at p4_1
    show yoichi2 thinking1 at p4_3
    voice audio.yoichi_v_disagree1
    yi "Can’t. And speaking of lunch, I have stuff to do."

    hide yoichi2_camp
    hide yoichi2 thinking1
    with dissolve

    show keitaro2_camp_camera at left
    show keitaro2 awkward1 at left
    show hiro_camp at center
    show hiro hungry1 at center
    show hunter_camp at right
    show hunter sad2 at right
    with move

    hide hunter_camp
    hide hunter sad2
    show hunter2_camp at right
    show hunter2 sad3 at right
    voice audio.hunter_v_question1
    hu "I... need to start preparing while Yoichi isn’t around to bother me too. I’m sorry Keitaro, but this is kind of a rare opportunity for me."

    voice audio.hunter_v_goodbye2
    hu "I’ll catch up at the mess hall later…"

    hide hunter2_camp
    hide hunter2 sad3
    with dissolve

    show keitaro2_camp_camera at left2
    show keitaro2 awkward1 at left2
    show hiro_camp at right2
    show hiro hungry1 at right2
    with move

    hide hiro_camp
    hide hiro hungry1
    show hiro2_camp at right2
    show hiro2 pout1 at right2
    voice audio.hiro_v_hmph2
    hi "Hmph! If they don’t want to have lunch with us, fine! They didn’t have to make all those lame excuses."

    show keitaro2 sad1 at left2
    voice audio.keitaro_v_aww1
    k "Aww..."

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at right2
    show hiro grin1 at right2
    voice audio.hiro_v_muchfun2
    hi "I’ve got you all to myself, and that’s what matters!"
    hi "C’mon Keitaro, let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro_camp_camera at right2
    show keitaro serious1 at right2
    show hiro_camp at left2
    show hiro craving1 at left2
    voice audio.hiro_v_mmm4
    hi "Mmm~! It smells good here!"

    hide keitaro_camp_camera
    hide keitaro serious1
    show keitaro2_camp_camera at right2
    show keitaro2 sad1 at right2
    voice audio.keitaro_v_sad1
    k "I really wish we could have had lunch with everyone…"

    hide hiro_camp
    hide hiro craving1
    show hiro2_camp at left2
    show hiro2 sad2 at left2
    voice audio.hiro_v_question2
    hi "Huh…? You’re still thinking about that?!"
    hi "Don’t you want to spend your lunch with me?"

    show keitaro2 compassion2 at right2
    show keitaro_sweat2 at right2
    voice audio.keitaro_v_well1
    k "Ah... No, it’s not like that. I just think it would have been more fun if they were all here with us…"

    show hiro2 sigh2 at left2
    voice audio.hiro_v_sigh1
    hi "I see… Well, we still have a lot of days left here at camp, so I’m sure we’re bound to have lunch with them at some point."

    hide keitaro_sweat2
    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_isee1
    k "I guess you’re right, I’m sorry about that…"

    hide hiro2_camp
    hide hiro2 sigh2
    show hiro_camp at left2
    show hiro surprised3 at left2
    voice audio.hiro_v_surprised1a
    hi "Oh, look! Aren’t those the scoutmasters over at that table?"

    show keitaro2_camp_camera at p6_2
    show keitaro2 compassion3 at p6_2
    show hiro_camp at p6_1
    show hiro surprised3 at p6_1
    with move

    show yoshinori_camp2 at p6_5
    show yoshinori normal1 at p6_5
    show yuri_camp at p6_6
    show yuri normal1 at p6_6
    with dissolve

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at p6_1
    show hiro2 awkward3 at p6_1
    voice audio.hiro_v_laugh2
    hi "Looks like Ms. Yuri’s finally calmed down, huh?"

    show keitaro2 talking1 at p6_2
    show keitaro_sweat2 at p6_2
    voice audio.keitaro_v_unsure3
    k "Maybe we can have lunch with them instead?"

    show hiro2 confused3 at p6_1
    voice audio.hiro_v_unimpressed1
    hi "Eh? Are you serious? Wouldn’t that be awkward?"
    hi "Ms. Yuri might come up with another embarrassing fantasy about us two…"

    play music winter_wolf loop

    show aiden_apron2 at center
    show aiden laugh1 at center
    with moveinleft

    voice audio.aiden_v_orderup1
    mys_aiden "ORDER UP!!!"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p6_1
    show hiro surprised3 at p6_1
    voice audio.hiro_v_surprised2a
    hi "Yikes!"
    hi "Keitaro, watch out!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion3
    hide keitaro_sweat2
    show keitaro_camp_camera at p6_2
    show keitaro surprised3 at p6_2
    voice audio.keitaro_v_panic3
    k "What?"

    scene cg aiden1_1 with vpunch

    voice audio.aiden_vs6a_line1
    mys_aiden "W-WHOAAAA!!!"

    voice audio.hiro_vs6a_line1
    hi "Oh crap! He slipped!"

    voice audio.hiro_vs6a_line2
    hi "He’s going to fall over the scoutmaster’s table!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with vpunch
    play sound dishes
    $ renpy.pause (1.0, hard=True)


    scene bg_messhall_day_crowd with fade
    show screen location
    show screen timeline
    show screen quick_menu
    show aiden_apron2 at left
    show aiden panic4 at left
    show yoshinori_camp_cream_blush1 at center
    show yoshinori pain1 at center
    show yoshinori_sweat1 at center
    show yuri_camp at right
    show yuri surprised2 at right
    voice audio.yoshinori_vs6a_line1
    yo "Ahh… It’s hot..!"

    voice audio.yuri_vs6a_line1
    yu "Oh dear..."

    show aiden panic2 at left
    voice audio.aiden_vs6a_line2
    mys_aiden "GAAHHH!!! I’m sorry, Yoshi!!!" with vpunch

    show yoshinori pain2 at center
    voice audio.yoshinori_vs6a_line2
    yo "This is quite a mess…"

    show aiden_apron2 at left2
    show aiden shy3 at left2
    with move

    voice audio.aiden_vs6a_line3
    mys_aiden "I have a towel here… P-Please let me clean that up for you!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yuri fangirl2 at right
    voice audio.yuri_vs6a_line2
    yu "*gasp*"

    play music opposites_attract loop fadein 2.0

    hide yoshinori_camp_cream_blush1
    hide yoshinori pain2
    show yoshinori_camp_cream at center
    show yoshinori compassion2 at center
    show yoshinori_sweat1
    voice audio.yoshinori_vs6a_line3
    yo "No, no, Aiden, it’s alright. You don’t have to."

    show aiden sigh2 at left2
    voice audio.aiden_vs6a_line4
    a "I’m sorry..! It will never happen again!"

    show aiden sad1 at left2
    show yoshinori compassion1 at center
    voice audio.yoshinori_vs6a_line4
    yo "It’s really alright. More importantly, are you hurt?"

    voice audio.yoshinori_vs6a_line5
    yo "You tripped and landed face first."

    show yoshinori awkward3 at center
    voice audio.yoshinori_vs6a_line6
    yo "You shouldn’t be coming so fast when you’re serving something hot."

    hide yuri_camp
    hide yuri fangirl12
    show yuri_camp_blush1 at right
    show yuri fangirl5 at right
    voice audio.yuri_vs6a_line3
    yu "C-Coming...?! S-Something hot?!"

    show aiden compassion3 at left2
    voice audio.aiden_vs6a_line5
    a "I’m sorry, Yoshi! I’ll be more careful and gentle next time…"

    show yuri fangirl4 at right
    voice audio.yuri_vs6a_line4
    yu "G-Gentle…?"

    show yoshinori awkward2 at center
    voice audio.yoshinori_vs6a_line7
    yo "Ah… Is this milk you spilled on my pants? I hope it won’t stain."

    hide yuri_camp_blush1
    hide yuri fangirl14
    show yuri_camp_blush2 at right
    show yuri fangirl6 at right
    voice audio.yuri_vs6a_line5
    yu "A-Aiden’s milk…?!"

    show aiden angry2 at left2
    voice audio.aiden_vs6a_line6
    a "Ah! Please take it off now so I can wash it immediately!"

    hide yuri_camp_blush2
    hide yuri fangirl16
    show yuri2_camp_blush2 at right
    show yuri2 fangirl14 at right
    show aiden confused1 at left2
    show yoshinori confused1 at center
    voice audio.yuri_vs6a_line6
    yu "I can’t take this anymore!!! Just take me to paradise already!" with vpunch

    show yuri2 fangirl7 at right
    voice audio.yuri_vs6a_line7
    yu "Hnnnn… *faints*"

    play sound fallingbody
    hide yuri2_camp_blush2
    hide yuri2 fangirl17
    with moveoutbottom

    show yoshinori_camp_cream at right2
    show yoshinori surprised1 at right2
    show yoshinori_sweat1 at right2
    with move

    show aiden panic2 at left2
    voice audio.aiden_vs6a_line7
    a "Wahh!! Yuri! Are you alright?! Say something!!"

    show yoshinori compassion3 at right2
    show aiden sad1 at left2
    voice audio.yoshinori_vs6a_line8
    yo "It’s alright, Aiden. She’s probably just overwhelmed again."

    hide yoshinori_sweat1
    show yoshinori compassion1 at right2
    voice audio.yoshinori_vs6a_line9
    yo "I’ll take her to her cabin and get some new clothes for me as well."

    voice audio.yoshinori_vs6a_line10
    yo "You can get back to work… And be more careful next time, okay?"

    hide yoshinori_camp_cream
    hide yoshinori compassion3
    show yoshinori_camp_cream_blush1 at right2
    show yoshinori compassion3 at right2
    show yoshinori_sweat1 at right2
    voice audio.yoshinori_vs6a_line11
    yo "A-And also… please put on some clothes…"

    hide aiden_apron2
    hide aiden sad1
    show aiden2_apron2_blush1 at left2
    show aiden2 shy3 at left2
    show aiden_sweat2 at left2
    voice audio.aiden_vs6a_line8
    a "O-Okay…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide yoshinori_camp_cream_blush1
    hide yoshinori compassion3
    hide yoshinori_sweat1
    with dissolve

    hide aiden2_apron2_blush1
    hide aiden2 shy3
    show aiden2_apron2 at left2
    show aiden2 sigh2 at left2
    voice audio.aiden_vs6b_line1
    a "*sigh*"

    voice audio.aiden_vs6b_line2
    a "I hope I don’t get fired for this..."


    hide aiden_sweat2
    show aiden2_apron2 at right
    show aiden2 sigh2 at right
    with move

    show keitaro2_camp_camera at center
    show keitaro2 worry2 at center
    show hiro2_camp at left
    show hiro2 shy2 at left
    with dissolve

    voice audio.hiro_vs6b_line1
    hi "Hey, mister! Are you okay?"

    show aiden2 confused1 at right
    show hiro2 sad2 at left
    voice audio.aiden_vs6b_line3
    a "W-What? Who?"

    play music warm_touch loop
    show aiden2 grin1 at right
    voice audio.aiden_vs6b_line4
    a "Oh, why hello, you two! What can I do for ya?"

    show keitaro2 sad3 at center
    voice audio.keitaro_vs6b_line1
    k "*sniffle*"

    show aiden2 confused2 at right
    voice audio.aiden_vs6b_line5
    a "E-Eh… Did I say something wrong?"

    show keitaro2 sad6 at center
    voice audio.keitaro_vs6b_line2
    k "I… I was blocking your way… That’s why you tripped…"

    hide aiden2_apron2
    hide aiden2 confused2
    show aiden_apron2 at right
    show aiden annoyed3 at right
    voice audio.aiden_vs6b_line6
    a "Oh, so it’s your fault, huh?"

    show keitaro2 worry3 at center
    voice audio.keitaro_vs6b_line3
    k "I’m really sorry...!"

    show aiden annoyed3 at right
    voice audio.aiden_vs6b_line7
    a "You know what I do to bad boys who mess with my work?"

    show aiden_apron2 at right2
    show aiden confident6 at right2
    with move

    show aiden_apron2 at right
    show aiden confident6 at right
    with move

    show hiro2 surprised1 at left
    voice audio.aiden_vs6b_line8
    a "*pinches Keitaro’s cheeks*"

    play music autumn_racoon loop
    show keitaro2 pain2 at center
    voice audio.keitaro_vs6b_line4
    k "Owwwwww..!"

    hide aiden_apron2
    hide aiden confident6
    show aiden2_apron2 at right
    show aiden2 laugh1 at right
    voice audio.aiden_vs6b_line9
    a "Hahaha! It’s not your fault at all, silly!"

    voice audio.aiden_vs6b_line10
    a "It’s just an accident! And I should’ve been more careful."

    hide aiden2_apron2
    hide aiden2 laugh1
    show aiden_apron2 at right
    show aiden tired2 at right
    voice audio.aiden_vs6b_line11
    a "Wait a minute… You two don’t look familiar to me at all…"

    show aiden surprised2 at right
    voice audio.aiden_vs6b_line12
    a "Oh! I think I know who you are!"

    hide aiden_apron2
    hide aiden surprised2
    show aiden2_apron2 at right
    show aiden2 excited1 at right
    voice audio.aiden_vs6b_line13
    a "YOU MUST BE THE NEWLY HIRED HELPERS!" with vpunch

    hide aiden2_apron2
    hide aiden2 excited1
    show aiden_apron2 at right
    show aiden relief2 at right
    voice audio.aiden_vs6b_line14
    a "Whew! Finally! I’ve been requesting a helper from Yoshi for quite some time now."

    show keitaro2 awkward1 at center
    show hiro2 confused1 at left
    voice audio.hiro_vs6b_line2
    hi "Huh? What?"

    hide aiden_apron2
    hide aiden relief2
    show aiden2_apron2 at right
    show aiden2 grin1 at right
    voice audio.aiden_vs6b_line15
    a "You can start by helping me chop some vegetables and fruits for tonight’s menu!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left
    show hiro worry1 at left
    voice audio.hiro_vs6b_line3
    hi "W-Wait a minute!"

    voice audio.hiro_vs6b_line4
    hi "We’re not helpers!"

    show aiden2 confused2 at right
    voice audio.aiden_vs6b_line16
    a "What?! Then what are you?"

    show hiro angry1 at left
    voice audio.hiro_vs6b_line5
    hi "We’re new campers! We just joined yesterday."

    show aiden2 thinking1 at right
    voice audio.aiden_vs6b_line17
    a "Oh! Really?"

    show aiden2 confused1 at right
    voice audio.aiden_vs6b_line18
    a "Hmm… That’s odd, I thought we weren’t allowed to… "

    show aiden2 talking4 at right
    voice audio.aiden_vs6b_line19
    a "N-Nevermind."

    hide aiden2_apron2
    hide aiden2 talking4
    show aiden_apron2 at right
    show aiden laugh1 at right
    voice audio.aiden_vs6b_line20
    a "Anyway, welcome to Camp Buddy!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at left
    show hiro2 annoyed2 at left
    voice audio.hiro_vs6b_line6
    hi "How could you have mistaken us as helpers? Isn’t it already obvious from our uniform?"

    hide aiden_apron2
    hide aiden laugh1
    show aiden2_apron2 at right
    show aiden2 thinking2 at right
    voice audio.aiden_vs6b_line21
    a "Well, the staff’s and camper’s attire looks the same to me. Whoever designed it is total bonkers."

    show hiro2 confused1 at left
    voice audio.hiro_vs6b_line7
    hi "So, you’re the chef of this camp?"

    hide aiden2_apron2
    hide aiden2 thinking2
    show aiden_apron2 at right
    show aiden normal1 at right
    voice audio.aiden_vs6b_line22
    a "Yep! Aiden Flynn at your service!"

    voice audio.aiden_vs6b_line23
    a "It’s a pleasure to meet you both, Hiro, Keitaro!"

    voice audio.hiro_vs6b_line8
    hi "H-How did you know our names?"

    show keitaro_sweat2 at center
    show keitaro2 compassion2 at center
    voice audio.keitaro_vs6b_line5
    k "It’s written on our uniforms, Hiro."

    show hiro2 serious2 at left
    voice audio.hiro_vs6b_line9
    hi "Oh."

    show keitaro2 worry1 at center
    hide keitaro_sweat2
    voice audio.keitaro_vs6b_line6
    k "I’m sorry again about that accident, Sir Aiden."

    hide aiden_apron2
    hide aiden normal1
    show aiden2_apron2 at right
    show aiden2 playful4 at right
    voice audio.aiden_vs6b_line24
    a "Oho~ Sir Aiden, eh? "

    show aiden2 laugh1 at right
    voice audio.aiden_vs6b_line25
    a "I like the sound of that! Hahaha!"

    show hiro2 confused2 at left
    voice audio.hiro_vs6b_line10
    hi "Umm..."

    hide aiden2_apron2
    hide aiden2 laugh1
    show aiden_apron2 at right
    show aiden confused1 at right
    voice audio.aiden_vs6b_line26
    a "You look troubled. Is something… bothering you?"

    show hiro2 serious3 at left
    voice audio.hiro_vs6b_line11
    hi "I don’t want to sound rude but… "

    show hiro2 angry3 at left
    voice audio.hiro_vs6b_line12
    hi "Why the hell are you butt-naked?"

    hide aiden_apron2
    hide aiden confused1
    show aiden2_apron2 at right
    show aiden2 confident5 at right
    voice audio.aiden_vs6b_line27
    a "Oh, you mean this?"

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    hide hiro2_camp
    hide hiro2 angry3
    show keitaro_camp_camera_blush1 at center
    show keitaro shy1 at center
    show hiro_camp_blush1 at left
    show hiro panic1 at left
    voice audio.hiro_vs6b_line13
    hi "H-hey!! Don’t lift it up! People are eating here!" with vpunch

    hide aiden2_apron2
    hide aiden2 confident5
    show aiden_apron2 at right
    show aiden pout2 at right
    voice audio.aiden_vs6b_line28
    a "Hey, hey, hey! Don’t judge me! Kitchen work is super hard, you know?"

    hide aiden_apron2
    hide aiden pout2
    show aiden2_apron2 at right
    show aiden2 sigh1 at right
    voice audio.aiden_vs6b_line29
    a "Buying the ingredients, doing all the prep work, cooking multiple dishes, then serving it on time."

    voice audio.aiden_vs6b_line30
    a "Imagine, doing all that work while you are in a cramped kitchen."

    show aiden2 sigh4 at right
    voice audio.aiden_vs6b_line31
    a "You don’t know how hot it gets in there, especially this summer season."

    hide keitaro_camp_camera_blush1
    hide keitaro shy1
    hide hiro_camp_blush1
    hide hiro panic1
    show keitaro_camp_camera at center
    show keitaro awkward1 at center
    show hiro_camp at left
    show hiro surprised1 at left
    voice audio.hiro_vs6b_line14
    hi "I gotta hand it to you; that is quite impressive."

    hide aiden2_apron2
    hide aiden2 sigh4
    show aiden_apron2 at right
    show aiden compassion2 at right
    voice audio.aiden_vs6b_line32
    a "You think so? Hehe!"

    show aiden talking1 at right
    voice audio.aiden_vs6b_line33
    a "Well, if you understand, you must know your way around the kitchen. "

    show keitaro excited1 at center
    voice audio.keitaro_vs6b_line7
    k "Oh! Yes! Hiro is an excellent cook too! He always cooks me yummy food back at home!"

    show keitaro yummy1 at center
    voice audio.keitaro_vs6b_line8
    k "He makes the best pumpkin soup!"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at left
    show hiro2 awkward3 at left
    show keitaro normal1 at center
    voice audio.hiro_vs6b_line15
    hi "Oh, Keitaro stop it. You’re embarrassing me!"

    hide aiden_apron2
    hide aiden talking1
    show aiden2_apron2 at right
    show aiden2 amazed1 at right
    voice audio.aiden_vs6b_line34
    a "That’s awesome! Where did you learn how to cook?"

    hide hiro2_camp
    hide hiro2 awkward3
    show hiro_camp at left
    show hiro laugh1 at left
    voice audio.hiro_vs6b_line16
    hi "My mother taught me most of the things I can cook! She even has her own recipe book that I still keep with me."

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at left
    show hiro2 serious1 at left
    voice audio.hiro_vs6b_line17
    hi "Wait a minute…"

    voice audio.hiro_vs6b_line18
    hi "If you’re the cook here…"

    hide hiro2_camp
    hide hiro2 serious1
    show hiro_camp at left
    show hiro excited1 at left
    voice audio.hiro_vs6b_line19
    hi "Don’t tell me you were the one who cooked the feast last night?!"

    hide aiden2_apron2
    hide aiden2 amazed1
    show aiden_apron2 at right
    show aiden grin1 at right
    voice audio.aiden_vs6b_line35
    a "Yeah, it was me."

    show hiro amazed1 at left
    voice audio.hiro_vs6b_line20
    hi "I just want to tell you it was super awesome! Everything on the table was just too glorious!"

    show aiden compassion3 at right
    voice audio.aiden_vs6b_line36
    a "You’re too kind! I always try my best to serve everyone the best dish I can cook!"

    hide aiden_apron2
    hide aiden compassion3
    show aiden2_apron2 at right
    show aiden2 surprised2 at right
    voice audio.aiden_vs6b_line37
    a "Oh! It all makes sense now!"

    voice audio.aiden_vs6b_line38
    a "No wonder Yoshi asked me to cook a lot of food yesterday. It was for your welcome party!"

    show aiden2 compassion4 at right
    voice audio.aiden_vs6b_line39
    a "I’m sorry if I failed to properly greet you two yesterday. After cooking, I was too tired and the next thing I knew I dozed off inside the storage room."

    show aiden2 excited2 at right
    voice audio.aiden_vs6b_line40
    a "Hey, I just had an idea! Hiro, you can come over every morning and help me with cooking if you want! I can teach you some of the recipes I know!"

    voice audio.aiden_vs6b_line41
    a "And let me have a taste of your cooking as well!"

    show hiro grin1 at left
    voice audio.hiro_vs6b_line21
    hi "Sounds awesome! Sign me up!"

    hide aiden2_apron2
    hide aiden2 excited2
    show aiden_apron2 at right
    show aiden laugh1 at right
    voice audio.aiden_vs6b_line42
    a "Hahaha! You’re lucky to have a friend who knows how to cook, Keitaro!"

    show aiden talking2 at right
    voice audio.aiden_vs6b_line43
    a "Anyway! I’ve got to clean up that mess! I need to get a mop and a bucket!"

    show aiden talking6 at right
    voice audio.aiden_vs6b_line44
    a "I’m dead if Yoshi comes back here to see the floor still full of spilled chicken soup."

    show aiden talking1 at right
    voice audio.aiden_vs6b_line45
    a "If you guys want to get some lunch, just go over the counter and scoop yourselves anything you want!"

    show keitaro talking1 at center
    voice audio.keitaro_vs6b_line9
    k "Thank you, Sir Aiden! I’m sorry again for the trouble!"

    show aiden smile1 at right
    voice audio.aiden_vs6b_line46
    a "Don’t mention it! Seeya!"

    hide aiden_apron2
    hide aiden smile1
    with dissolve

    show keitaro_camp_camera at right2
    show keitaro talking1 at right2
    show hiro_camp at left2
    show hiro grin1 at left2
    with move

    show hiro talking1 at left2
    voice audio.hiro_vs6b_line22
    hi "Alright, Keitaro! Let’s grab our lunch! I’m starving!"

    show keitaro smile1 at right2
    voice audio.keitaro_vs6b_line10
    k "Okay!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop
    show keitaro_camp_camera at right2
    show keitaro laugh1 at right2
    show hiro_camp at left2
    show hiro craving1 at left2
    voice audio.hiro_v_mmm3
    hi "Mmm~ This is delicious!"

    voice audio.keitaro_v_conjunction1b
    k "It’s hard to believe that Sir Aiden cooked all that food for everyone just by himself."

    show hiro talking1 at left2
    voice audio.hiro_v_agree1
    hi "I know right?! He’s got real skills!"

    hide keitaro_camp_camera
    hide keitaro laugh1
    show keitaro2_camp_camera at right2
    show keitaro2 tired3 at right2
    voice audio.keitaro_v_sympathy2
    k "I still feel kind of guilty that he’s also the only one who had to clean up that spilled soup."
    k "I should’ve helped him out at least."

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_confused1
    hi "Come to think of it… Shouldn’t someone else be in charge of cleaning?"

    show keitaro2 confused1 at right2
    voice audio.keitaro_v_thinking2
    k "Hmm… He did mention something about new helpers."

    show hiro2_camp at center
    show hiro2 confused1 at center
    show keitaro2_camp_camera at right
    show keitaro2 confused1 at right
    with move

    show natsumi_camp at left
    show natsumi normal1 at left
    with dissolve

    voice audio.natsumi_v_greeting1
    n "Hi! Sorry if I’m late, did I miss anything?"

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at right
    show keitaro talking2 at right
    voice audio.keitaro_v_surprised10
    k "Oh! Hi, Natsumi! We just met Sir Aiden!"

    show natsumi talking1 at left
    voice audio.natsumi_v_agree3a
    n "Ah! That’s right, I forgot to introduce you guys to him yesterday! He is always so busy!"
    n "Sir Aiden is a helper here in Camp Buddy! We consider him one of the scoutmaster’s assistants, though."

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at right
    show keitaro2 confused2 at right
    voice audio.keitaro_v_doubt2
    k "A helper? I thought he was the chef here."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at left
    show natsumi2 thinking2 at left
    voice audio.natsumi_v_conjunction2
    n "That’s right, actually! Though cooking is just one of his tasks here!"

    show natsumi2 talking1 at left
    voice audio.natsumi_v_theresmore2
    n "He’s also in charge of maintenance, healthcare, gardening and even physical education!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at center
    show hiro surprised1 at center
    voice audio.hiro_v_doubt2
    hi "Whoa! That’s a lot. You sure we’re talking about the same Aiden?"
    hi "I mean, he just told us that he does all the kitchen work by himself. And that job alone is supposed to take the entire day!"

    show natsumi2 compassion1 at left
    voice audio.natsumi_v_unsure1
    n "I’m not sure how he manages to do everything… Even Scoutmaster Yoshi is concerned about how much he does here."

    show natsumi2 laugh1 at left
    n "He is one of my inspirations, though! Such a hard worker that all the scouts can look up to."

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at right
    show keitaro amazed2 at right
    voice audio.keitaro_v_amazed2
    k "He’s amazing!!!"

    voice audio.natsumi_v_laugh1
    n "When he lets us, we do help him from time to time."

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at center
    show hiro2 worry1 at center
    voice audio.hiro_v_thatsucks1
    hi "Now I kinda feel bad for him. Just look at this mess hall, it’s so full of campers to feed."
    hi "I can’t imagine how he can keep up with all of his own work."

    show keitaro_camp_camera at p6_6
    show keitaro surprised1 at p6_6
    show natsumi2_camp at p6_4
    show natsumi2 laugh1 at p6_4
    show hiro2_camp at p6_5
    show hiro2 worry1 at p6_5
    with move

    show hunter_camp at p6_2
    show hunter worry2 at p6_2
    with dissolve

    hide natsumi2_camp
    hide natsumi2 laugh1
    show natsumi_camp at p6_4
    show natsumi surprised1 at p6_4
    voice audio.keitaro_v_oh8
    k "Hey... Is that Hunter?"

    show hiro2 confused2 at p6_5
    voice audio.hiro_v_question2
    hi "Why is he just standing there with his meal?"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p6_4
    show natsumi2 surprised1 at p6_4
    voice audio.natsumi_v_question1
    n "Maybe he’s trying to find a table with a vacant seat?"

    show keitaro talking1 at p6_6
    voice audio.keitaro_v_hunter2
    k "Hunter!"

    show hunter surprised3 at p6_2
    hu "...!"

    show keitaro talking2 at p6_6
    k "We have a bit of space left over here! Wanna sit with us?"

    show hunter surprised1 at p6_2
    voice audio.hunter_v_surprised1
    hu "Oh…!"

    show keitaro_camp_camera at p4_4
    show keitaro talking2 at p4_4
    show natsumi2_camp at p4_2
    show natsumi2 surprised1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 confused2 at p4_3
    show hunter_camp at p6_1
    show hunter compassion2 at p6_1
    with move

    voice audio.hunter_v_gratitude1
    hu "Thank you, Keitaro."

    voice audio.hunter_v_question2
    hu "I hope you don’t mind me sharing the table with you guys."

    show keitaro grin1 at p4_4
    voice audio.keitaro_v_sure1
    k "It’s totally fine! Here, sit beside me!"

    show hiro2 confused3 at p4_3
    voice audio.hiro_v_unimpressed2
    hi "There’s a bigger space beside Natsumi."

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at p4_2
    show natsumi smile1 at p4_2
    voice audio.natsumi_v_hunter1
    n "Come here, Hunter. It’s less cramped here!"

    show hunter normal2 at p6_1
    voice audio.hunter_v_agree2a
    hu "Umm.. Okay."

    show hunter_camp at p4_1
    show hunter normal2 at p4_1
    with move

    show hiro2 surprised3 at p4_3
    voice audio.hiro_v_conjunction3
    hi "By the way, Keitaro. Aren’t you excited for tomorrow?"

    show keitaro excited1 at p4_4
    voice audio.keitaro_v_excited1
    k "Very excited! It’s going to be our first time camping outdoors!"
    k "I’m gonna make sure all my camera batteries are fully charged!"
    k "I can take pictures of all sorts of stuff!"

    show hunter surprised1 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh. You like photography, Keitaro?"

    hide hiro2_camp
    hide hiro2 surprised3
    show hiro_camp at p4_3
    show hiro confident2 at p4_3
    voice audio.hiro_v_mykeitaro1
    hi "He LOVES it."

    voice audio.hunter_v_isee1
    hu "So that’s why Keitaro always brings a camera with him."

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p4_1
    show hunter2 laugh1 at p4_1
    voice audio.hunter_v_laugh4
    hu "I think it’s an interesting hobby."

    show keitaro smile1 at p4_4
    voice audio.keitaro_v_conjunction1b
    k "Thank you! Do you have hobbies as well, Hunter?"

    show hunter2 shy1 at p4_1
    voice audio.hunter_v_conjunction2c
    hu "Well, I kinda like to read books. I also dra—"

    show hiro amazed1 at p4_3
    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro! Show us some of the pictures you’ve taken so far."

    show natsumi surprised2 at p4_2
    voice audio.natsumi_v_surprised1
    n "Oh! Interesting! I’d love to see them as well!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show keitaro_sweat1 at p4_4
    show keitaro compassion3 at p4_4
    voice audio.keitaro_v_well2
    k "Ahh… well I don’t bring the photos around with me. I keep them all in my bag in the cabin."

    play music winter_wolf loop
    show keitaro_camp_camera at p5_4
    show keitaro_sweat1 at p5_4
    show keitaro compassion3 at p5_4
    show natsumi_camp at p5_2
    show natsumi surprised2 at p5_2
    show hiro_camp at p5_3
    show hiro amazed1 at p5_3
    show hunter2_camp at p5_1
    show hunter2 shy1 at p5_1
    with move

    show yoichi_camp at p5_5
    show yoichi grin1 at p5_5
    voice audio.yoichi_v_greeting2
    yi "HEY, NEWBLOODS!" with vpunch
    yi "Whatchu got there?"

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_yoichi2
    n "Oh, Yoichi! We were just talking about Keitaro’s camera."

    show yoichi_camp at p6_5
    show yoichi grin1 at p6_5
    with MoveTransition(0.1)

    hide keitaro_camp_camera
    hide keitaro_sweat1
    hide keitaro compassion3
    show keitaro_camp at p5_4
    show keitaro_sweat1 at p5_4
    show keitaro awkward1 at p5_4
    with Dissolve(0.1)

    show yoichi_camp at p5_5
    show yoichi grin1 at p5_5
    with move

    voice audio.yoichi_v_hehe1
    yi "*grabs Keitaro’s camera*"

    show hiro angry5 at p5_3
    voice audio.hiro_v_hey2
    hi "Hey! Give that back to Keitaro!"

    show yoichi annoyed5 at p5_5
    voice audio.yoichi_v_hiro3
    yi "Geez, Torch-head! I just want to take a look!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Geez, Torch-head! I just want to take a look!{fast}"
        "It's kinda rude.":
            $ score_hiro += 1
            $ working = True
            hide keitaro_camp
            hide keitaro_sweat1
            hide keitaro awkward1
            show keitaro2_camp at p5_4
            show keitaro2 worry2 at p5_4
            show keitaro_sweat2 at p5_4
            voice audio.keitaro_v_well1
            k "You can ask me if you want to take a look, Yoichi."

            show hiro annoyed1 at p5_3
            voice audio.hiro_v_boastful2
            hi "See? Even Keitaro thinks you’re rude!"

            show hiro angry3 at p5_3
            hi "And stop calling me Torch-head!"

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at p5_5
            show yoichi2 annoyed4 at p5_5
            voice audio.yoichi_v_ignored2
            yi "He didn’t say anything about being rude."

            show yoichi2 angry5 at p5_5
            yi "And it’s not like I care about what he thinks anyway."

            show keitaro2 compassion2 at p5_4
            show keitaro_sweat2 at p5_4
            voice audio.keitaro_v_compassion3
            k "It’s okay, Hiro. Yoichi is our friend too. I guess he can borrow it."
        "It's a private matter.":
            $ score_hunter += 1
            $ working = True
            hide keitaro_camp
            hide keitaro_sweat1
            hide keitaro awkward1
            show keitaro2_camp at p5_4
            show keitaro2 shy1 at p5_4
            show keitaro_sweat2 at p5_4
            voice audio.keitaro_v_well1
            k "I-It’s private…"

            show hunter2 angry3 at p5_1
            voice audio.hunter_v_annoyed3
            hu "You should respect Keitaro’s privacy, Yoichi."
            hu "You can’t just grab things out of other people’s hands."

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at p5_5
            show yoichi2 annoyed4 at p5_5
            voice audio.yoichi_v_hey2
            yi "Hey! Who asked you?"

            show keitaro2 compassion2 at p5_4
            show hunter2 normal2 at p5_1
            voice audio.keitaro_v_compassion3
            k "It’s okay, Hunter. Yoichi is our friend too. I guess he can borrow it."
        "It's alright.":
            $ score_yoichi += 1
            $ working = True
            hide keitaro_camp
            hide keitaro_sweat1
            hide keitaro awkward1
            show keitaro2_camp at p5_4
            show keitaro2 compassion1 at p5_4
            show keitaro_sweat2 at p5_4
            voice audio.keitaro_v_compassion3
            k "It’s okay, Hiro. Yoichi is our friend too. I guess he can borrow it."

            show yoichi playful1 at p5_5
            voice audio.yoichi_v_insult2b
            yi "See? Keitaro is alright with it."

            hide yoichi_camp
            hide yoichi playful1
            show yoichi2_camp at p5_5
            show yoichi2 angry3 at p5_5
            voice audio.yoichi_v_sigh1
            yi "Why can’t you all be more understanding like him?"
        "You should ask for permission first.":
            $ score_natsumi +=1
            $ working = True
            hide keitaro_camp
            hide keitaro_sweat1
            hide keitaro awkward1
            show keitaro2_camp at p5_4
            show keitaro2 compassion1 at p5_4
            show keitaro_sweat2 at p5_4
            voice audio.keitaro_v_well1
            k "You can ask me if you want to take a look, Yoichi."

            show natsumi compassion2 at p5_2
            voice audio.natsumi_v_agree3a
            n "Keitaro is right."

            show natsumi shy2 at p5_2
            n "You should’ve at least asked for Keitaro’s permission first, Yoichi.."

            hide yoichi_camp
            hide yoichi annoyed5
            show yoichi2_camp at p5_5
            show yoichi2 angry2 at p5_5
            voice audio.yoichi_v_natsumi1
            yi "Oh shut up, Mr. Perfect. No one asked for your opinion."

            show keitaro2 compassion2 at p5_4
            show natsumi normal1 at p5_2
            voice audio.keitaro_v_compassion3
            k "It’s okay, Natsumi. Yoichi is our friend too. I guess he can borrow it."
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hiro angry2 at p5_3
    voice audio.hiro_v_angry3
    hi "Grrr..."

    play music warm_touch loop
    hide yoichi2_camp
    hide yoichi2 angry2
    hide yoichi2 angry3
    hide yoichi2 annoyed5
    show yoichi_camp at p5_5
    show yoichi angry6 at p5_5
    voice audio.yoichi_v_unimpressed3
    yi "Ugh. Stop being a sissy!"

    hide hiro_camp
    hide hiro angry2
    show hiro2_camp at p5_3
    show hiro2 pout2 at p5_3
    voice audio.hiro_v_hmph2
    hi "Hmph."

    hide yoichi_camp
    hide yoichi angry6
    show yoichi2_camp at p5_5
    show yoichi2 confused2 at p5_5
    voice audio.yoichi_v_thinking2
    yi "How do you work this stupid camera anyway?"

    hide hiro2_camp
    hide hiro2 pout2
    show hiro_camp at p5_3
    show hiro playful2 at p5_3
    voice audio.hiro_v_scheming2
    hi "Hehehe! Never seen a camera before?"
    hi "Oh yeah, there aren’t any cameras in the wild."

    hide yoichi2_camp
    hide yoichi2 confused2
    show yoichi_camp at p5_5
    show yoichi annoyed6 at p5_5
    voice audio.yoichi_v_hiro8
    yi "Shut up, Torch-head. I’m talking to Keitaro."

    show keitaro2 compassion3 at p5_4
    voice audio.keitaro_v_worry1b
    k "C-Calm down, both of you."

    hide keitaro2_camp
    hide keitaro2 compassion3
    hide keitaro_sweat2
    show keitaro_camp at p5_4
    show keitaro talking1 at p5_4
    k "It’s called an instant camera, Yoichi. It instantly prints out pictures you capture."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro_camp_camera at p5_4
    show keitaro smile1 at p5_4
    with Dissolve(0.1)

    voice audio.keitaro_v_idea1
    k "Here, I’ll show you how to use it, Yoichi."

    show keitaro wink2 at p5_4
    k "You just have to point it at anything you want to snap a picture of… like this. "

    show keitaro wink1 at p5_4
    voice audio.keitaro_v_saycheese1
    k "And just press the button above to take a photo!"

    play sound camerashot
    show yoichi dizzy1 at p5_5
    voice audio.yoichi_v_pain3
    yi "KHH!!" with flash

    show yoichi tired2 at p5_5
    voice audio.yoichi_v_insult3
    yi "Stupid!"

    hide keitaro_camp_camera
    hide keitaro wink1
    show keitaro2_camp_camera at p5_4
    show keitaro2 compassion3 at p5_4
    show keitaro_sweat2 at p5_4
    voice audio.keitaro_v_laugh6
    k "Haha! I’m sorry!"

    hide hunter2_camp
    hide hunter2 angry3
    hide hunter2 shy1
    show hunter_camp at p5_1
    show hunter surprised2 at p5_1
    voice audio.hunter_v_surprised2
    hu "Oh look, it’s printing the picture already."

    hide natsumi_camp
    hide natsumi shy2
    hide natsumi talking1
    show natsumi2_camp at p5_2
    show natsumi2 surprised2 at p5_2
    voice audio.natsumi_v_surprised1
    n "So, it’s ‘that’ type of camera!"

    show hiro excited2 at p5_3
    voice audio.hiro_v_surprised1a
    hi "Ohh! I wanna see!"

    play music autumn_racoon loop
    show cg_fade
    show fx_stolenshot at fx_pos

    voice audio.natsumi_v_laugh2
    n "Hahaha! You look funny here, Yoichi."

    voice audio.hiro_v_laugh1
    hi "HAHAHA! Yeah, you look like a confused doofus!"

    voice audio.hunter_v_laugh2
    hu "*giggle*"

    voice audio.yoichi_v_hey2
    yi "Hey!"

    hide cg_fade
    hide fx_stolenshot
    with dissolve

    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    show keitaro2_camp_camera at p5_4
    show keitaro2 normal1 at p5_4
    show natsumi2_camp at p5_2
    show natsumi2 normal1 at p5_2
    show hiro_camp at p5_3
    show hiro excited2 at p5_3
    show hunter_camp at p5_1
    show hunter normal2 at p5_1
    voice audio.keitaro_v_conjunction2b
    k "I hope you don’t mind if I keep this, Yoichi."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_5
    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh?! Why would you want that?"

    show keitaro2 compassion2 at p5_4
    voice audio.keitaro_v_well1
    k "Well, film is expensive. Besides, it’ll make such a nice addition to my collection.."

    show yoichi2 awkward2 at p5_5
    voice audio.yoichi_v_agree3
    yi "S-Sure, do whatever you want with it."

    hide keitaro2_camp_camera
    hide keitaro2 compassion2
    show keitaro_camp_camera at p5_4
    show keitaro normal1 at p5_4
    voice audio.keitaro_v_gratitude1
    k "Thank you, Yoichi!"

    show hiro panic2 at p5_3
    voice audio.hiro_v_ignored1
    hi "Hey, Keitaro! How come you never take pictures of me?!"

    hide yoichi2_camp
    hide yoichi2 awkward2
    show yoichi_camp at p5_5
    show yoichi playful1 at p5_5
    voice audio.yoichi_v_happy3
    yi "Probably because you’re too stupid and annoying!"

    voice audio.hiro_v_denial4
    hi "No, I'm not!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p5_4
    show keitaro2 compassion3 at p5_4
    show keitaro_sweat2 at p5_4
    voice audio.keitaro_v_confused2
    k "What are you saying, Hiro? I have a lot of pictures of you!"

    show hiro pout2 at p5_3
    voice audio.hiro_v_hmph1
    hi "I can’t believe that I’ll be sharing your collection with that jungle boy."

    show hunter excited1 at p5_1
    voice audio.hunter_v_amazed1
    hu "That sounds really interesting, Keitaro. I would love to see your photo collection someday."

    hide hunter_camp
    hide hunter excited1
    show hunter2_camp at p5_1
    show hunter2 talking1 at p5_1
    hu "What do you usually take pictures of?"

    hide keitaro2_camp_camera
    hide keitaro2 compassion3
    hide keitaro_sweat2
    show keitaro_camp_camera at p5_4
    show keitaro talking2 at p5_4
    voice audio.keitaro_v_well1
    k "Well, I’m no professional at it; this is actually my first camera. It was a birthday gift from my parents."
    k "And I usually just capture the fun times I get to spend with my friends."

    show keitaro smile2 at p5_4
    voice audio.keitaro_v_laugh7
    k "It’s a good way to preserve my memories."

    show keitaro awkward1 at p5_4
    show yoichi confident2 at p5_5
    hide hiro_camp
    hide hiro pout2
    show hiro2_camp at p5_3
    show hiro2 pain2 at p5_3
    voice audio.yoichi_v_hehe3
    play sound headbonk
    yi "*hits Hiro on the head*" with vpunch

    voice audio.hiro_v_rage1
    hi "Owww!! What was that for?!"

    hide yoichi_camp
    hide yoichi confident2
    show yoichi2_camp at p5_5
    show yoichi2 annoyed3 at p5_5
    voice audio.yoichi_v_insult2b
    yi "That’s for calling me jungle boy."

    show natsumi2 laugh3 at p5_2
    voice audio.natsumi_v_laugh3
    n "Haha! I think it suits you, Yoichi!"

    hide hiro2_camp
    hide hiro2 pain2
    show hiro_camp at p5_3
    show hiro playful2 at p5_3
    voice audio.hiro_v_agree1
    hi "Haha! I know right!"

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p5_5
    show yoichi angry6 at p5_5
    voice audio.yoichi_v_rage1
    yi "Hey! Shut your mouth, Mr. Perfect!"

    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_grr4
    yi "Grrr!!"

    show keitaro laugh1 at p5_4
    hide hiro_camp
    hide hiro playful2
    show hiro2_camp at p5_3
    show hiro2 confused3 at p5_3
    voice audio.keitaro_v_laugh3
    k "Hahaha!"

    hide yoichi_camp
    hide yoichi annoyed2
    show yoichi2_camp at p5_5
    show yoichi2 angry4 at p5_5
    voice audio.yoichi_v_hey1
    yi "Hey! What are you laughing at, Keitaro?!"

    show keitaro compassion1 at p5_4
    voice audio.keitaro_v_satisfied3
    k "Haha! I’m just really happy."
    k "I didn’t think I was gonna be able to have lunch with all of you together."

    show keitaro compassion3 at p5_4
    k "But here we are now. "

    show keitaro grin1 at p5_4
    k "I’m really having fun."

    hide natsumi2_camp
    hide natsumi2 laugh3
    show natsumi_camp at p5_2
    show natsumi compassion2 at p5_2
    voice audio.natsumi_v_aww1
    n "You’re really something, Keitaro."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p5_3
    show hiro surprised3 at p5_3
    voice audio.hiro_v_keitaro3
    hi "Hey, Keitaro! Let’s go and prepare our stuff already!"
    hi "Natsumi and Hunter are already done with their stuff!"

    show yoichi2 confident1 at p5_5
    voice audio.yoichi_v_apology4
    yi "Hmph! You don't need to do any of that!"

    show yoichi2 confident3 at p5_5
    voice audio.yoichi_v_confident2
    yi "Who needs any of that stuff when you have all the natural instincts you need to survive in the wild?!"

    show hiro playful2 at p5_3
    voice audio.hiro_v_sarcastic1
    hi "Yeah, coming from someone who legit came from the wild."

    hide yoichi2_camp
    hide yoichi2 confident3
    show yoichi_camp at p5_5
    show yoichi rage2 at p5_5
    voice audio.yoichi_v_argh2
    yi "That’s it, Torch-head! You’re gonna get it!!" with vpunch

    show hiro laugh3 at p5_3
    voice audio.hiro_v_laugh1
    hi "Hahaha! Catch me if you can!"

    hide hiro_camp
    hide hiro laugh3
    with moveoutleft

    show yoichi rage1 at p5_5
    voice audio.yoichi_v_teasing4
    yi "Heh! Come back here, Torch-head!" with vpunch

    hide yoichi_camp
    hide yoichi rage1
    with moveoutleft

    show keitaro_camp_camera at right
    show keitaro compassion3 at right
    show hunter2_camp at left
    show hunter2 talking1 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    with move

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking1
    n "Huh. For the first time, I’m not sure if Yoichi was actually angry or just playing around."
    n "I guess that just means Hiro’s attitude can actually keep up with Yoichi’s!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at center
    show natsumi talking1 at center
    voice audio.natsumi_v_conjunction1
    n "Anyway, Keitaro. You should go ahead and pack your things up too."

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at left
    show hunter smile3 at left
    voice audio.hunter_v_doubt4
    hu "Umm… Here’s a checklist of what you need in case you have any trouble remembering what to bring, Keitaro."

    show keitaro surprised1 at right
    voice audio.keitaro_v_gratitude2
    k "Oh! This is so helpful, Hunter! Thank you so much."

    hide hunter_camp
    hide hunter smile3
    show hunter2_camp at left
    show hunter2 shy1 at left
    voice audio.hunter_v_response2
    hu "Y-You’re welcome…"

    show keitaro grin1 at right
    voice audio.keitaro_v_rush2
    k "Alright then! I’ll go back to the cabin and start packing up!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}Haha! I can’t even tell if Hiro is really friends with Yoichi or not.{/i}"
    k "{i}And seeing Natsumi and Hunter smile like that… I feel like this is a great start to all of us getting closer with each other.{/i}"
    k "{i}I’ll do my best to keep it this way!{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_sunset
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    show keitaro_camp_camera at left
    show keitaro surprised1 at left
    show hiro_camp at center
    show hiro pout1 at center
    show yoichi_camp at right
    show yoichi normal1 at right
    voice audio.keitaro_v_surprised10
    k "Oh! You two are already here!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at right
    show yoichi2 annoyed4 at right
    voice audio.yoichi_v_hiro9
    yi "Well, Torch-head here headed straight inside the cabin. He even tried to lock me out."

    show hiro angry1 at center
    voice audio.hiro_v_insult1
    hi "Because you’re so noisy! You don’t have to yell all over the campgrounds when you’re playing chase with someone."

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at right
    show yoichi playful1 at right
    voice audio.yoichi_v_hah2
    yi "Hah! Just admit it! You got scared of me and tried to hide here!"
    yi "You’re just as boring as everybody here after all!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at center
    show hiro2 tired1 at center
    voice audio.hiro_v_sigh1
    hi "Ugh… I don’t feel like talking to him anymore, Keitaro."

    show keitaro compassion3 at left
    voice audio.keitaro_v_laugh7
    k "Haha. It’s time to prepare our stuff, anyway."
    k "It’s already way past noon and the scoutmasters will be checking if we’re prepared or not."

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at left
    show keitaro2 thinking1 at left
    voice audio.keitaro_v_letssee1
    k "Hunter gave me a checklist of what to bring. I think it might be useful."

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at right
    show yoichi2 confused1 at right
    voice audio.yoichi_v_doubt2
    yi "Tissue? Conditioner? Cologne?"
    yi "Where the hell do you think we’re going to? A palace?"

    show hiro2 compassion2 at center
    voice audio.hiro_v_conjunction2d
    hi "I hate to say it, but I agree with Yoichi. I don’t think we need this stuff, Keitaro."

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at left
    show keitaro_sweat1 at left
    show keitaro compassion2 at left
    voice audio.keitaro_v_well1
    k "W-Well… There are some important stuff on this checklist too. I guess we can just bring what we need."

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at right
    show yoichi annoyed1 at right
    voice audio.yoichi_v_goodbye1
    yi "Count me out. I’m already set."

    hide yoichi_camp
    hide yoichi annoyed1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro compassion2 at left2
    show keitaro_sweat1 at left2
    show hiro2_camp at right2
    show hiro2 sigh3 at right2
    with move

    voice audio.hiro_v_annoyed3
    hi "Ugh… Is he always this annoying?"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway, let’s start packing now! We don’t want to be caught empty-handed on our first camp activity, Hiro!"

    show hiro2 confused2 at right2
    voice audio.hiro_v_confused1
    hi "Hmm… What should we bring?"
    $ shuffle_menu()
    $ working = False
    menu:
        hi "Hmm… What should we bring?{fast}"
        "Let's not forget to bring a map and a guide!":
            $ score_hunter += 1
            $ working = True
            hide keitaro_sweat1
            show keitaro grin2 at left2
            voice audio.keitaro_v_idea1
            k "We shouldn’t forget to bring a map and other guides!"

            show hiro2 confused1 at right2
            voice audio.hiro_v_unsure2
            hi "I guess we might need that in case we get lost."
            hi "Looks like the list Hunter made came in handy after all."
        "All we need is to rely on our instincts!":
            $ score_yoichi += 1
            $ working = True
            hide keitaro_sweat1
            show keitaro grin2 at left2
            voice audio.keitaro_v_idea1
            k "All we need is to rely on our instincts!"

            show hiro2 shy2 at right2
            voice audio.hiro_v_panic2
            hi "What? Are you seriously thinking the same way as that jungle boy?"
            hi "We need to show the scoutmasters that we actually prepared something."
        "Everything is equally important!":
            $ score_natsumi += 1
            $ working = True
            hide keitaro_sweat1
            show keitaro grin2 at left2
            voice audio.keitaro_v_idea1
            k "Everything is equally important! We should be mentally and physically prepared for anything!"

            show hiro2 tired3 at right2
            voice audio.hiro_v_hmph1
            hi "You sounded like Natsumi there for a second."
            hi "I guess it won’t hurt to try being completely prepared for a change."
        "Food always comes first!":
            $ score_hiro += 1
            $ working = True
            hide keitaro_sweat1
            show keitaro grin2 at left2
            voice audio.keitaro_v_idea1
            k "Food always comes first!"

            hide hiro2_camp
            hide hiro2 confused2
            show hiro_camp at right2
            show hiro grin1 at right2
            voice audio.hiro_v_mykeitaro1
            hi "You just read my mind, Keitaro!"
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound bagdrop
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    show keitaro_camp_camera at p5_1
    show keitaro normal1 at p5_1
    show natsumi_camp at p5_2
    show natsumi normal1 at p5_2
    show hunter_camp at p5_3
    show hunter normal1 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.natsumi_v_greeting1
    n "Keitaro, are you done? Scoutmaster Yoshi will be gathering us shortly."

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_agree2
    k "Yeah! But let me do one final check to see if I missed something."

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p5_1
    show keitaro2 confused1 at p5_1
    voice audio.keitaro_v_letssee1
    k "Let’s see… extra clothes… insect repellant… first aid and… a bottle of water!"

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at p5_1
    show keitaro grin1 at p5_1
    voice audio.keitaro_v_okay1
    k "Okay, I guess that’s about everything I need!"

    show hiro smile1 at p5_4
    voice audio.hiro_v_ignored3
    hi "I’m all prepared as well!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_3
    show hunter2 confused3 at p5_3
    voice audio.hunter_v_yoichi1
    hu "How about you, Yoichi? You didn’t pack anything at all..."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_5
    show yoichi2 confused3 at p5_5
    voice audio.yoichi_v_confused1
    yi "Huh? Since when did you start caring?"

    show hunter2 sad2 at p5_3
    voice audio.hunter_v_i1
    hu "I..."

    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_ignored6
    yi "But meh~! I don’t care about packing! I don’t need any of those things!"

    hide hunter2_camp
    hide hunter2 sad2
    show hunter_camp at p5_3
    show hunter shy3 at p5_3
    voice audio.hunter_v_itsokay1
    hu "A…Are you sure it’s okay?"

    hide hiro_camp
    hide hiro smile1
    show hiro2_camp at p5_4
    show hiro2 annoyed2 at p5_4
    show hunter sad3 at p5_3
    voice audio.hiro_v_insult2
    hi "Just leave him be, Hunter! We’re not the ones getting scolded later, anyway!"

    show keitaro normal1 at p5_1
    voice audio.keitaro_v_yoichi3
    k "Here you go, Yoichi."

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    voice audio.yoichi_v_surprised3
    yi "Huh? What’s this?"

    show keitaro smile1 at p5_1
    voice audio.keitaro_v_dontworry1
    k "Your things. I packed them up for you."

    show natsumi compassion2 at p5_2
    voice audio.natsumi_v_isntitgreat1
    n "I guess Keitaro knew you had no plans of preparing, so he did it for you."

    show yoichi panic1 at p5_5
    voice audio.yoichi_v_sad3
    yi "I uh... eh…"

    hide yoichi_camp
    hide yoichi panic1
    show yoichi_camp_blush1 at p5_5
    show yoichi shy2 at p5_5
    yi "T-Tha—"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p5_4
    show hiro angry5 at p5_4
    voice audio.hiro_v_panic1
    hi "WHAT?! Keitaro, how could you? You can’t just let him off the hook!" with vpunch

    show keitaro compassion3 at p5_1
    voice audio.keitaro_v_conjunction2b
    k "It’s okay, Hiro! I had some spare time!"

    show hiro pout2 at p5_4
    voice audio.hiro_v_ignored1
    hi "That’s not fair!"

    voice audio.keitaro_v_encourage2
    k "Don’t worry. I’ve got something for you too! I grabbed this from the mess hall when you ran off earlier. I know it’s your favorite."

    show hiro amazed1 at p5_4
    voice audio.hiro_v_amazed3
    hi "Wooowwww~ Cheezie Chips?!"

    show hiro kiss1 at p5_4
    voice audio.hiro_v_laugh2
    hi "Ok, I forgive you."

    show hunter confused3 at p5_3
    voice audio.hunter_v_sarcastic4
    hu "That was fast…"

    show natsumi talking2 at p5_2
    voice audio.natsumi_v_conjunction1
    n "We really should head out now, guys! Scoutmaster Yoshi must be waiting outside!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro normal1 at p4_2
    show hunter_camp at p4_3
    show hunter normal1 at p4_3
    show hiro_camp at p4_4
    show hiro normal1 at p4_4
    voice audio.natsumi_v_thinking1
    n "Now, we must wait for the scoutmasters to call us."

    show hunter sad3 at p4_3
    voice audio.hunter_v_denial5
    hu "But… Yoichi’s still inside."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_4
    show hiro2 annoyed2 at p4_4
    voice audio.hiro_v_conjunction2a
    hi "What happened to him, anyway? He just froze and got all quiet when you gave him his bag, Keitaro."

    show keitaro compassion1 at p4_2
    voice audio.keitaro_v_dontworry1
    k "Well, at least, we’re all ready for the scoutmasters’ inspection."

    show natsumi surprised1 at p4_1
    hide keitaro_camp_camera
    hide keitaro compassion1
    show keitaro2_camp_camera at p4_2
    show keitaro2 confused2 at p4_2
    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p4_4
    show hiro surprised2 at p4_4
    show hunter surprised3 at p4_3
    voice audio.taiga_vs7_line1
    mys_taiga "Amateurs!"

    show natsumi_camp at p7_1a
    show natsumi surprised1 at p7_1a
    show keitaro2_camp_camera at p7_2a
    show keitaro2 confused2 at p7_2a
    show hunter_camp at p7_3a
    show hunter surprised3 at p7_3a
    show hiro_camp at p7_4a
    show hiro surprised2 at p7_4a
    with move

    show lee_camp at p6_4
    show lee normal1 at p6_4
    show taiga_camp at p6_5
    show taiga normal1 at p6_5
    show eduard_camp at p6_6
    show eduard normal1 at p6_6
    with dissolve

    play music foolish_trio loop
    voice audio.taiga_vs7_line2
    mys_taiga "Oh, so you’re that new goody-two-shoes everyone’s talking about?"

    show taiga confused1 at p6_5
    voice audio.taiga_vs7_line3
    mys_taiga "What’s so special about you?"

    show taiga playful1 at p6_5
    voice audio.taiga_vs7_line4
    mys_taiga "Took you so long to prepare something so simple!"

    show keitaro2 sad1 at p7_2a
    voice audio.keitaro_vs7_line1
    k "W-What..?"

    show taiga confident4 at p6_5
    voice audio.taiga_vs7_line5
    t "As for me, the great Taiga Akatora, finished preparing way ahead of you slowpokes!"

    show natsumi worry2 at p7_1a
    voice audio.natsumi_vs7_line1
    n "That’s great, Taiga. But this is not a competition."

    show taiga confident2 at p6_5
    voice audio.taiga_vs7_line6
    t "No matter, it just proves that I’m better than all of you combined!"

    voice audio.taiga_vs7_line7
    t "Isn’t that right, Eduard?"

    show eduard playful6 at p6_6
    voice audio.eduard_vs7_line1
    e "Totally~! That feces-colored-haired guy is so not fabulous!"

    voice audio.eduard_vs7_line2
    e "It’s no doubt that you are like, way better than he is."

    show eduard annoyed1 at p6_6
    voice audio.eduard_vs7_line3
    e "And oh my god. Like those clothes, just really need to go. Stat."

    hide hunter_camp
    hide hunter surprised3
    show hunter2_camp at p7_3a
    show hunter2 sad3 at p7_3a
    voice audio.hunter_vs7_line1
    hu "But aren’t we all wearing the same uniforms…?"

    show eduard angry4 at p6_6
    voice audio.eduard_vs7_line4
    e "Oh my god! Sheesh! I’m talking about his scarf, doofus!"

    show eduard annoyed3 at p6_6
    voice audio.eduard_vs7_line5
    e "Seriously? Green?? Green is not a creative color!"

    voice audio.eduard_vs7_line6
    e "Right, Lee?"

    show lee confident1 at p6_4
    voice audio.lee_vs7_line1
    l "Yes, that is indeed accurate, and according to my calculations, there is nothing to be threatened about this new camper."

    show lee confident3 at p6_4
    voice audio.lee_vs7_line2
    l "For the physical and mental capabilities of that Keitaro, was it? It’s no doubt that yours, Taiga, is far more superior!"

    show hiro angry2 at p7_4a
    voice audio.hiro_vs7_line1
    hi "Hey! Just who do you think you are?!"

    show taiga playful2 at p6_5
    voice audio.taiga_vs7_line8
    t "Oh! You must be his sidekick, huh?"

    voice audio.taiga_vs7_line9
    t "Must be hard living under his shadow all the time."

    show hiro angry5 at p7_4a
    voice audio.hiro_vs7_line2
    hi "What..?!"

    show natsumi angry2 at p7_1a
    voice audio.natsumi_vs7_line2
    n "That’s enough, Taiga!"
    n "That’s not the way to greet our new members."

    hide taiga_camp
    hide taiga playful2
    show taiga2_camp at p6_5
    show taiga2 angry7 at p6_5
    voice audio.taiga_v_suspicious3
    t "Psh! So what if they’re new here?"
    t "How come they get special treatment from everyone?"

    show taiga2 annoyed4 at p6_5
    voice audio.taiga_v_angry1a
    t "Especially that stupid Keitaro."

    show lee angry1 at p6_4
    voice audio.lee_v_impossible1
    l "It seems everyone’s taken a predilection to him already. He hasn’t even done anything near exemplary. Not according to my standards at least."

    show eduard angry3 at p6_6
    voice audio.eduard_v_celebrate2
    e "Oh my god. I know, right? I don’t get why everyone’s extra nice to him."
    e "It’s so eww."

    show hiro angry6 at p7_4a
    voice audio.hiro_v_rage2
    hi "How dare you badmouth Keitaro, you bunch of bullies!"

    hide taiga2_camp
    hide taiga2 annoyed4
    show taiga_camp at p6_5
    show taiga laugh2 at p6_5
    voice audio.taiga_v_laugh4a
    t "Hahaha! What are you going to do? Cry?"

    show hiro angry4 at p7_4a
    voice audio.hiro_v_angry2
    hi "Natsumi, if this guy doesn’t stop, I'm seriously gonna punch his face!"

    show taiga confident2 at p6_5
    voice audio.taiga_v_sarcastic1
    t "Go ahead. See what happens."

    show natsumi angry1 at p7_1a
    voice audio.natsumi_v_rage1
    n "Please Taiga, stop provoking us. Or else I’m going to call the scoutmaster."

    show eduard angry2 at p6_6
    voice audio.eduard_v_rage2
    e "How dare you talk back to Taiga like that!?"

    show natsumi angry4 at p7_1a
    voice audio.natsumi_v_angry2b
    n "Because you three are behaving like children!"

    show natsumi sad2 at p7_1a
    n "It wouldn’t hurt to be a little nicer to them, Taiga."

    show taiga annoyed4 at p6_5
    voice audio.taiga_v_response1c
    t "I wouldn’t be caught dead hanging out with you people."

    show taiga confident1 at p6_5
    t "Right, guys?"

    show eduard laugh4 at p6_6
    voice audio.eduard_v_insult1c
    e "Totally. They have no sense of fashion at all."

    show lee laugh1 at p6_4
    voice audio.lee_v_insult1b
    l "Adding insult to injury, just by looking at them, I conclude that “hanging out” with these people would do nothing but lower our IQ’s."

    show taiga laugh1 at p6_5
    voice audio.taiga_v_agree1b
    t "Yeah, that’s right! Hahaha!"

    show natsumi_camp at p8_1
    show natsumi angry1 at p8_1
    show keitaro2_camp_camera at p8_2
    show keitaro2 confused2 at p8_2
    show hunter2_camp at p8_3
    show hunter2 sad3 at p8_3
    show hiro_camp at p8_4
    show hiro angry4 at p8_4
    show taiga_camp at p8_7
    show taiga laugh1 at p8_7
    show lee_camp at p8_6
    show eduard_camp at p8_8
    show lee surprised2 at p8_6
    show eduard surprised1 at p8_8
    with move

    show yoichi_camp at center
    show yoichi angry4 at center
    voice audio.yoichi_v_teasing5
    yi "Say one more thing about Keitaro and I’ll make sure it’s the last thing you ever do!" with vpunch

    hide taiga_camp
    hide taiga laugh1
    show taiga2_camp at p8_7
    show taiga2 confused6 at p8_7
    voice audio.taiga_v_conjunction2a
    t "You know we could’ve been best buds, Yoichi. But you chose to be with these losers."

    show taiga2 angry5 at p8_7
    voice audio.taiga_v_sigh1
    t "What a waste!"

    show yoichi angry6 at center
    voice audio.yoichi_v_rage3
    yi "Yeah. I know they’re losers! But they’re MY losers, so shut your mouth!"

    hide taiga2_camp
    hide taiga2 angry5
    show taiga_camp at p8_7
    show taiga angry2 at p8_7
    voice audio.taiga_v_angry2b
    t "Oh yeah?! " with vpunch

    show yoichi angry1 at center
    voice audio.yoichi_v_celebrate1
    yi "YEAH!!!"
    with vpunch

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yoichi_camp at p8_5
    show yoichi angry1 at p8_5
    show lee_camp at p9_7
    show eduard_camp at p9_9
    show lee surprised2 at p9_7
    show eduard surprised1 at p9_9
    show taiga_camp at p9_8
    show taiga angry1 at p9_8
    with move

    show yoshinori_camp at p9_6
    show yoshinori angry2 at p9_6
    with dissolve

    show natsumi sad1 at p8_1
    show hiro normal2 at p8_4

    yo "Yoichi! Taiga! What’s going on here?"

    hide taiga_camp
    hide taiga angry2
    show taiga2_camp at p9_8
    show taiga2 angry1 at p9_8
    voice audio.taiga_v_angry3b
    t "Grr…"
    t "Come on, guys."

    hide taiga2_camp
    hide taiga2 angry1
    hide eduard_camp
    hide eduard laugh4
    hide lee_camp
    hide lee laugh1
    with dissolve

    show natsumi_camp at p6_1
    show natsumi angry1 at p6_1
    show keitaro2_camp_camera at p6_2
    show keitaro2 sad1 at p6_2
    show hunter2_camp at p6_3
    show hunter2 sad3 at p6_3
    show hiro_camp at p6_4
    show hiro angry4 at p6_4
    show yoichi_camp at p6_5
    show yoichi angry1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori angry2 at p6_6
    with move

    show yoichi rage2 at p6_5
    voice audio.yoichi_v_argh4
    yi "Come back here, you little runt!!!" with vpunch

    hide yoshinori_camp
    hide yoshinori angry2
    show yoshinori2_camp at p6_6
    show yoshinori2 angry4 at p6_6
    voice audio.yoshinori_v_yoichi1
    yo "Yoichi! Don’t you dare cause trouble again!"
    yo "This is not how scouts should act!"

    show yoichi panic2 at p6_5
    voice audio.yoichi_v_pain1
    yi "B-But they—"

    show yoshinori2 angry3 at p6_6
    voice audio.yoshinori_v_angry1
    yo "No buts!"
    yo "Remember the first rule of the Buddy Law?"

    play music camping_time loop fadein 2.0

    show natsumi awkward1 at p6_1
    show keitaro2 awkward1 at p6_2
    show hunter2 normal1 at p6_3
    show hiro normal2 at p6_4
    show yoshinori2 talking6 at p6_6
    voice audio.yoshinori_v_rage1
    yo "You can’t just go around charging at people like that!"

    show yoshinori2 talking3 at p6_6
    show yoichi shy1 at p6_5
    voice audio.yoshinori_v_idea2
    yo "But never fear! For I, your scoutmaster, will guide you towards becoming a more respectful and kind-hearted camper!"

    hide yoichi_camp
    hide yoichi shy1
    show yoichi2_camp at p6_5
    show yoichi2 thinking2 at p6_5
    voice audio.yoshinori_v_nevergiveup2
    yo "Scouts never grouse at hardships! Neither should they bicker at each other, nor resort to violence during any and all congenial conversations!"

    show yoichi2 awkward2 at p6_5
    voice audio.yoshinori_v_aimforbest1
    yo "Everyone should exchange kindness with one another. Extend a helping hand to those who are in need. Be thoughtful and sincere to your peers!"

    show yoichi2 annoyed2 at p6_5
    voice audio.yoshinori_v_request1
    yo "Only through these guidelines can lifetime bonds be created."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    with dissolve

    show natsumi_camp at p5_1
    show natsumi angry1 at p5_1
    show keitaro2_camp_camera at p5_2
    show keitaro2 sad1 at p5_2
    show hunter2_camp at p5_3
    show hunter2 sad3 at p5_3
    show hiro_camp at p5_4
    show hiro normal2 at p5_4
    show yoshinori2_camp at p5_5
    show yoshinori2 talking3 at p5_5
    with move

    voice audio.yoshinori_v_whatmatters1
    yo "“The energy of the mind is the essence of life,” as the wise Aristotle said!"

    hide natsumi_camp
    hide natsumi angry1
    show natsumi2_camp at p5_1
    show natsumi2 awkward1 at p5_1
    voice audio.natsumi_v_yoshinori5
    n "Scoutmaster Yoshi…"

    voice audio.yoshinori_v_conjunction3a
    yo "In these types of situations, one must be aware of your surroundings and—"

    show natsumi2 shy2 at p5_1
    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p5_5
    show yoshinori surprised2 at p5_5
    voice audio.natsumi_v_conjunction2
    n "Y-Yoichi already left…"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction2c
    yo "Oh. If that’s the case…"
    yo "It’s time to check your packing assignments!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    k "{i}And so, Scoutmaster Yoshi checked our bags one by one.{/i}"
    k "{i}Everything went smoothly…{/i}"
    k "{i}But I couldn’t help but think about my first meeting with Taiga and his friends.{/i}"
    k "{i}It was my first time meeting them, and yet they seemed to dislike me already. Hate me even.{/i}"
    k "{i}I wonder what I did to make them feel that way…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show keitaro2_sleep at left
    show keitaro2 sigh4 at left
    show hiro2_sleep at center
    show hiro2 confused2 at center
    show natsumi2_sleep at right
    show natsumi2 confused1 at right
    voice audio.keitaro_v_sigh1
    k "..."

    voice audio.hiro_v_thinking1
    hi "Uhh...?"
    k "..."

    voice audio.natsumi_v_keitaro1
    n "Keitaro."
    k "..."

    hide hiro2_sleep
    hide hiro2 confused2
    show hiro_sleep at center
    show hiro worry1 at center
    voice audio.hiro_v_keitaro1
    hi "Keitaro!"

    hide keitaro2_sleep
    hide keitaro2 sigh4
    show keitaro_sleep at left
    show keitaro surprised2 at left
    voice audio.keitaro_v_panic3
    k "Ahh! Ehh! What?"

    voice audio.hiro_v_compassion1a
    hi "Whoa, you were really spacing out! What’s wrong?"

    hide keitaro_sleep
    hide keitaro surprised2
    show keitaro2_sleep at left
    show keitaro2 laugh2 at left
    show keitaro_sweat2 at left
    voice audio.keitaro_v_dontworry1
    k "N-Nothing! I’m fine, Hiro."

    hide hiro_sleep
    hide hiro worry1
    show hiro2_sleep at center
    show hiro2 annoyed4 at center
    voice audio.hiro_v_suspicious1
    hi "You’re a bad liar, Keitaro. I know something’s bothering you."

    show natsumi2 compassion1 at right
    voice audio.natsumi_v_comeon1
    n "Come on, you can tell us!"

    hide keitaro_sweat2
    show keitaro2 sad5 at left
    voice audio.keitaro_v_well2
    k "W-Well it’s about what happened before."

    show natsumi2 shy2 at right
    voice audio.natsumi_v_surprised1
    n "Oh, you mean Taiga and his friends?"

    show hiro2 sad2 at center
    voice audio.hiro_v_conjunction2a
    hi "Well, it was one heck of an intro."

    voice audio.natsumi_v_compassion3
    n "What are you feeling right now, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "What are you feeling right now, Keitaro?{fast}"
        "If it's a fight they want, then it's a fight they'll get.":
            $ score_yoichi += 1
            $ working = True
            hide keitaro2_sleep
            hide keitaro2 sad5
            show keitaro_sleep at left
            show keitaro angry3 at left
            voice audio.keitaro_v_hmph1
            k "If it’s a fight they want, then it’s a fight they will get."

            show keitaro_sleep at p4_2
            show keitaro angry1 at p4_2
            show hiro2_sleep at p4_3
            show hiro2 sad2 at p4_3
            show natsumi2_sleep at p4_4
            show natsumi2 shy2 at p4_4
            with move

            show yoichi_sleep at p4_1
            show yoichi talking2 at p4_1
            with dissolve

            voice audio.yoichi_v_hehe6
            yi "Hehe… I never knew you had it in you!"

            show keitaro surprised1 at p4_2
            voice audio.keitaro_v_yoichi1
            k "Y-Yoichi!"

            voice audio.yoichi_v_encourage2
            yi "Maybe you've got some guts after all."

            show yoichi grin1 at p4_1
            yi "If you ever wanna get some payback, just make sure to invite me."

            show yoichi grin2 at p4_1
            voice audio.yoichi_v_hehe3
            yi "Let’s beat them up together!"
            yi "I’ll make sure that they never bother you again."

            show yoichi laugh2 at p4_1
            voice audio.yoichi_v_happy3
            yi "Hahahaha!"

            show natsumi2 worry2 at p4_4
            voice audio.natsumi_v_doubt1
            n "A-Are you serious about beating them up, Keitaro?"

            hide yoichi_sleep
            hide yoichi laugh2
            show yoichi2_sleep at p4_1
            show yoichi2 confused3 at p4_1
            voice audio.yoichi_v_sarcastic2
            yi "Of course, he’s serious!"

            hide yoichi2_sleep
            hide yoichi2 confused3
            show yoichi_sleep at p4_1
            show yoichi angry1 at p4_1
            yi "The only way to get rid of those three for good is through force!"

            hide hiro2_sleep
            hide hiro2 sad2
            show hiro_sleep at p4_3
            show hiro angry1 at p4_3
            voice audio.hiro_v_ignored3
            hi "I’ll beat them up for you, if that’s what you want, Keitaro!"

            hide keitaro_sleep
            hide keitaro surprised1
            show keitaro2_sleep at p4_2
            show keitaro2 worry2 at p4_2
            show keitaro_sweat2 at p4_2
            voice audio.keitaro_v_conjunction2a
            k "W-When I said fight; I was thinking more of a competition…"

            hide keitaro_sweat2
            show keitaro2 confused3 at p4_2
            k "L-Like to a contest? To show them who’s better?"

            hide natsumi2_sleep
            hide natsumi2 worry2
            show natsumi_sleep at p4_4
            show natsumi laugh1 at p4_4
            voice audio.natsumi_v_laugh1
            n "Haha! I figured! I could never imagine Keitaro beating up someone."

            hide yoichi_sleep
            hide yoichi angry1
            show yoichi2_sleep at p4_1
            show yoichi2 tired2 at p4_1
            voice audio.yoichi_v_doubt1
            yi "I thought we were going to beat them up in a dark alley or something!"

            hide natsumi_sleep
            hide natsumi laugh1
            show natsumi2_sleep at p4_4
            show natsumi2 annoyed1 at p4_4
            voice audio.natsumi_v_rage2
            n "I’m pretty sure we’ll get in trouble if we did that, Yoichi."

            show yoichi2 annoyed1 at p4_1
            voice audio.yoichi_v_agree2a
            yi "Well, whatever. If you guys change your mind. Just call me. I’m always ready to kick some ass."

            hide yoichi2_sleep
            hide yoichi2 annoyed1
            with dissolve

            show keitaro2_sleep at left
            show keitaro2 sigh1 at left
            show hiro_sleep at center
            show hiro angry1 at center
            show natsumi2_sleep at right
            show natsumi2 annoyed1 at right
            with move

            voice audio.keitaro_v_sigh5
            k "*sigh* I guess it’s best to get this out of my head for this night."

            hide natsumi2_sleep
            hide natsumi2 annoyed1
            show natsumi_sleep at right
            show natsumi compassion1 at right
            show keitaro2 compassion1 at left
            voice audio.natsumi_v_yeah1
            n "Yeah, you don’t want to ruin your camping mood, right?"

            show hiro grin1 at center
            voice audio.hiro_v_conjunction1
            hi "Aaaanyway! We should get some sleep now!"

            hide hiro_sleep
            hide hiro grin1
            show hiro2_sleep at center
            show hiro2 awkward3 at center
            hi "We don’t wanna be late for tomorrow’s camping trip, Keitaro!"

            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at left
            show keitaro smile1 at left
            voice audio.keitaro_v_agree1
            k "Yeah, you’re right!"

            hide hiro2_sleep
            hide hiro2 awkward3
            show hiro_sleep at center
            show hiro smile1 at center
            voice audio.hiro_v_laugh2
            hi "Okay then, time to sleep!"

            k "{i}(Thanks for sticking up for me Yoichi. I guess I can tell myself I’m safe whenever you’re around.){/i}"
        "I guess I shouldn't mind them that much.":
            $ score_natsumi+=1
            $ working = True
            show keitaro2 compassion1 at left
            voice audio.keitaro_v_unsure3
            k "I guess I shouldn’t mind them that much…"

            hide natsumi2_sleep
            hide natsumi2 shy2
            show natsumi_sleep at right
            show natsumi talking1 at right
            voice audio.natsumi_v_yeah1
            n "That’s right."
            n "How mature of you to think like that, Keitaro."
            n "However, I think it’s best to go straight to the scoutmaster if they ever bother you again."

            show hiro2 pout2 at center
            voice audio.hiro_v_hmph1
            hi "You two are way too kind."

            hide hiro2_sleep
            hide hiro2 pout2
            show hiro_sleep at center
            show hiro angry1 at center
            voice audio.hiro_v_boastful2
            hi "You guys need to know how to fight back."
            hi "Not only to defend yourselves, but to defend others too!"

            show natsumi sad1 at right
            n "I tried the diplomatic approach with them, but it didn’t seem to work as well as I thought…"

            hide natsumi_sleep
            hide natsumi sad1
            show natsumi2_sleep at right
            show natsumi2 sigh3 at right
            voice audio.natsumi_v_apology2
            n "I’m sorry, Keitaro. I should’ve tried harder."

            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at left
            show keitaro panic1 at left
            voice audio.keitaro_v_disagree2
            k "N-No, Natsumi! It’s okay, I really appreciate what you did."

            hide hiro_sleep
            hide hiro angry1
            show hiro2_sleep at center
            show hiro2 pout2 at center
            hide keitaro_sleep
            hide keitaro panic1
            show keitaro2_sleep at left
            show keitaro2 sad1 at left
            voice audio.hiro_v_conjunction2b
            hi "Well, if Scoutmaster Yoshi hadn’t arrived, I would’ve punched that Taiga in the face."

            hide natsumi2_sleep
            hide natsumi2 sigh3
            show natsumi_sleep at right
            show natsumi angry5 at right
            voice audio.natsumi_v_but3
            n "But there will be consequences if we resort to violence."

            show natsumi worry2 at right
            n "We don’t want to get in trouble, right?"

            hide natsumi_sleep
            hide natsumi worry2
            show natsumi2_sleep at right
            show natsumi2 sad2 at right
            voice audio.natsumi_v_request2
            n "It was Rule Number One in the Buddy Law to be nice to your fellow ‘buddy’."

            show hiro2 sigh3 at center
            voice audio.hiro_v_sigh1
            hi "*sigh* Fine. I guess I should just get it off my mind."

            hide natsumi2_sleep
            hide natsumi2 sad2
            show natsumi_sleep at right
            show natsumi smile2 at right
            voice audio.natsumi_v_yeah1
            n "That’s right! We shouldn’t let anyone ruin our camping mood."

            show keitaro2 compassion1 at left
            voice audio.keitaro_v_gratitude1
            k "Thank you for making me feel better."

            show natsumi grin3 at right
            voice audio.natsumi_v_response1
            n "It’s my pleasure, Keitaro."

            show natsumi normal1 at right
            n "How about we all head to bed now?"

            show hiro2 tired2 at center
            voice audio.hiro_v_angry1
            hi "Good idea, all this Taiga talk is melting my brain."

            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at left
            show keitaro smile1 at left
            voice audio.keitaro_v_agree1
            k "Okay then. Let’s get some sleep."

            show natsumi grin1 at right
            n "Good night, everyone!"
            k "Good night, Natsumi."

            k "{i}(I knew I could always depend on you, Natsumi. You know just the right thing to say to make me feel better.){/i}"
        "I feel offended about what they said about us.":
            $ score_hiro+=1
            $ working = True
            show keitaro2 sad3 at left
            voice audio.keitaro_v_conjunction2c
            k "I feel upset. The things they all said about me… about us."

            show hiro2 pout1 at center
            voice audio.hiro_v_hmph2
            hi "Yeah! What’s with those three?!"

            show natsumi2 sad2 at right
            voice audio.natsumi_v_unsure1
            n "Oh, don’t you mind those three. Thinking about them will only ruin your evenings."

            hide hiro2_sleep
            hide hiro2 pout1
            show hiro_sleep at center
            show hiro angry2 at center
            voice audio.hiro_v_angry2
            hi "But we can’t just let that slide! They were badmouthing my best friend!"

            show natsumi2 sad1 at right
            voice audio.natsumi_v_worry2b
            n "C-Calm down, Hiro…"

            show hiro annoyed3 at center
            voice audio.hiro_v_angry1
            hi "It just really pisses me off. They were saying so many mean things about Keitaro. "

            show hiro angry4 at center
            hi "And they just ran away the minute Scoutmaster Yoshi came. It’s so unfair!"

            show keitaro2 pain1 at left
            voice audio.keitaro_v_hiro7
            k "Ah, Hiro. Please don’t feel too upset about this."

            hide hiro_sleep
            hide hiro angry4
            show hiro2_sleep at center
            show hiro2 pout2 at center
            voice audio.hiro_v_hmph1
            hi "I just can’t let those three ruin our camping mood."

            show hiro2 sigh3 at center
            voice audio.hiro_v_sigh1
            hi "I dragged you here with me so we can have fun together, not to get picked on by some jerks."

            show hiro2 sad3 at center
            hi "If there’s one thing I hate the most, it’s seeing you sad."

            hide hiro2_sleep
            hide hiro2 sad3
            show hiro_sleep at center
            show hiro angry1 at center
            voice audio.hiro_v_confident2
            hi "Don’t worry, Keitaro! Next time, I won’t let them come at you like that!"

            show keitaro2 compassion3 at left
            voice audio.keitaro_v_gratitude1
            k "Thank you so much for your concern, Hiro."

            hide natsumi2_sleep
            hide natsumi2 sad1
            show natsumi_sleep at right
            show natsumi compassion2 at right
            voice audio.natsumi_v_conjunction1
            n "Are you feeling better now, Keitaro?"

            hide keitaro2_sleep
            hide keitaro2 compassion3
            show keitaro_sleep at left
            show keitaro grin1 at left
            voice audio.keitaro_v_response4
            k "I-I’m not sad anymore. See, I’m smiling!"
            k "Let’s just call it a day! We still have a long day tomorrow!"

            hide keitaro_sleep
            hide keitaro grin1
            show keitaro2_sleep at left
            show keitaro2 compassion1 at left
            voice audio.keitaro_v_apology2
            k "I’m sorry for bringing all that up."

            hide hiro_sleep
            hide hiro angry1
            show hiro2_sleep at center
            show hiro2 compassion1 at center
            voice audio.hiro_v_response2
            hi "Don’t even sweat it. As long as you feel better. "

            hide hiro2_sleep
            hide hiro2 pout2
            show hiro_sleep at center
            show hiro grin2 at center
            voice audio.hiro_v_laugh2
            hi "Okay then, time to sleep!"

            show hiro grin1 at center
            hi "Good night, Keitaro!"

            k "{i}(You’re a true friend, Hiro… I’m glad you’re always by my side.){/i}"
        "I wonder what made them dislike me so much.":
            $ score_hunter +=1
            $ working = True
            show keitaro2 sad3 at left
            voice audio.keitaro_v_unwell1
            k "I wonder what made them dislike me so much."

            show keitaro2_sleep at p4_2
            show keitaro2 sad3 at p4_2
            show hiro2_sleep at p4_3
            show hiro2 sad2 at p4_3
            show natsumi2_sleep at p4_4
            show natsumi2 shy2 at p4_4
            with move

            show hunter2_sleep at p4_1
            show hunter2 normal2 at p4_1
            with dissolve

            voice audio.hunter_v_suspicious1
            hu "There’s no use in thinking about it."

            hide keitaro2_sleep
            hide keitaro2 sad3
            show keitaro_sleep at p4_2
            show keitaro awkward1 at p4_2
            voice audio.keitaro_v_hunter4
            k "H-Hunter...?!"

            show hiro2 confused1 at p4_3
            voice audio.hiro_v_panic2
            hi "Man, you always pop out of nowhere!"

            show hunter2 angry3 at p4_1
            voice audio.hunter_v_confident4
            hu "People make fun of others because of their own insecurities."
            hu "There’s no point in thinking about why they did that to you."

            show hunter2 angry1 at p4_1
            voice audio.hunter_v_conjunction2b
            hu "The more you let them see they affect you, the harder they’ll press."
            hu "Don’t give them the attention that they clearly want."

            show keitaro surprised1 at p4_2
            voice audio.keitaro_v_hunter5
            k "Hunter…"

            show hunter2 shy4 at p5_1
            voice audio.hunter_v_i1
            hu "I… I’m sorry for suddenly cutting into the conversation…"

            hide hunter2_sleep
            hide hunter2 shy4
            with dissolve

            show keitaro_sleep at left
            show keitaro surprised1 at left
            show hiro2_sleep at center
            show hiro2 confused2 at center
            show natsumi2_sleep at right
            show natsumi2 shy2 at right
            with move

            voice audio.hiro_v_thinking1
            hi "O…kay??"

            show natsumi2 relief1 at right
            voice audio.natsumi_v_thinking1
            n "I think Hunter was giving you advice on how to handle them."

            show natsumi2 thinking3 at right
            n "A few weeks earlier, Taiga used to make fun of Hunter. He was… quite easy prey for them."

            show natsumi2 compassion2 at right
            n "And then they eventually got tired of it because Hunter simply didn’t mind them."

            hide natsumi2_sleep
            hide natsumi2 compassion2
            show natsumi_sleep at right
            show natsumi grin1 at right
            voice audio.natsumi_v_laugh2
            n "I guess that’s one way to keep them away."

            hide keitaro_sleep
            hide keitaro surprised1
            show keitaro2_sleep at left
            show keitaro2 compassion1 at left
            voice audio.keitaro_v_compassion7
            k "I understand…"

            k "{i}(I can’t believe that I heard something so mature from Hunter.){/i}"

            hide hiro2_sleep
            hide hiro2 confused2
            show hiro_sleep at center
            show hiro grin1 at center
            voice audio.hiro_v_conjunction1
            hi "Aaaanyway! We should get some sleep now!"

            hide hiro_sleep
            hide hiro grin1
            show hiro2_sleep at center
            show hiro2 awkward3 at center
            hi "We don’t want to be late for tomorrow’s camping trip, Keitaro!"

            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at left
            show keitaro smile1 at left
            voice audio.keitaro_v_agree1
            k "Yeah, you’re right!"

            hide hiro2_sleep
            hide hiro2 awkward3
            show hiro_sleep at center
            show hiro smile1 at center
            voice audio.hiro_v_laugh2
            hi "Okay then, time to sleep!"

            k "{i}(Thank you, Hunter. I’ll keep that in mind.){/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    play sound sleeping_time
    $ time_transition_night_to_day()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    jump day3
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
