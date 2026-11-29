label day50_hunterpe:
    $ day = timeline_day40
    $ day_num = "Day 40"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "A few days later… "
    scene bg_keitaroroom_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s been so quiet ever since the camp term ended…."

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "Even though we all still keep in touch from time to time, I still kinda miss waking up to seeing Natsumi doing chores and Hiro and Yoichi arguing… "

    show keitaro shy1 at center
    k "And Hunter reading his books..."

    hide keitaro_sleep
    hide keitaro shy1
    show keitaro2_sleep at center
    show keitaro2 talking2 at center
    voice audio.keitaro_v_unsure2
    k "Hmm… Maybe I should invite them out today?"
    k "Haha, I’ll just leave them all a message to—"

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

    play sound phonebutton
    show keitaro talking1 at center
    voice audio.keitaro_v_greeting1
    k "Hello, Hunter~"

    hu "Keitaro! I have some good news! "
    play sound static2
    hu "It’s really exciting! I- TSSSHHH into- TSSSHHH! "

    show keitaro confused3 at center
    voice audio.keitaro_v_question3
    k "W-What?"

    play sound static2
    hu "*inaudible noises*"

    show keitaro talking2 at center
    voice audio.keitaro_v_hunter3
    k "W-Wait, Hunter! I really can’t understand what you’re saying! Could you try to-"

    play sound phonebutton
    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    k "..."

    voice audio.keitaro_v_thinking5a
    k "Okay, that was weird."

    show keitaro2 thinking3 at center
    voice audio.keitaro_v_thinking1
    k "Hunter seemed excited about something… but his signal was so choppy. "

    show keitaro2 thinking2 at center
    voice audio.keitaro_v_unsure3
    k "Maybe I should try to get a better signal and call him ba-"

    play sound message
    hide keitaro2_sleep
    hide keitaro2 thinking2
    show keitaro_sleep at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_oh3
    k "Oh! He just sent me a message…!"
    hu "\"Keitaro, I’ll be coming over to tell you some amazing news! See you later~\""

    show keitaro panic1 at center
    voice audio.keitaro_v_aah2
    k "Hngh…! I’m not expecting any visitors today! I should clean up before he gets here!"

    play sound cleaningroom
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='sound', fadeout = 3.0)
    scene cg black with fade
    k "{i}While cleaning my room, I couldn’t help but try and guess what Hunter’s surprise could have been.{/i}"
    k "{i}But he did sound excited! Maybe it was for the best that I waited for him to break the news to me in person!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_keitaroroom_day with fade
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show keitaro_casual at center
    show keitaro talking1 at center
    voice audio.keitaro_v_agree5d
    k "There we go~ All clean! And I’m fresh from a bath too~ "

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "Now, I just need to wait for Hunter to—"

    play sound doorbell
    bs "Keitaro! You have a visitor!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Ah, that must be him! I’m coming, sis!"

    show keitaro_casual at p5_1
    show keitaro normal1 at p5_1
    with move

    play music fireside_fast loop
    show hunter_casual at p5_5
    show hunter laugh1 at p5_5
    with dissolve

    voice audio.hunter_v_keitaro3
    hu "Keitaro!!!" with vpunch

    show keitaro surprised1 at p5_1
    voice audio.keitaro_v_amazed2
    k "W-Whoa!"

    show keitaro_casual at left3
    show keitaro surprised1 at left3
    show hunter_casual at right3
    show hunter excited1 at right3
    with move

    voice audio.hunter_v_surprised1
    hu "You won’t believe what just happened!"
    hu "I wasn’t even sure how I got it-"

    show hunter amazed1 at right3
    voice audio.hunter_v_happy1b
    hu "But I just got the result! I’m so happy!!"

    show keitaro confused1 at left3
    voice audio.keitaro_v_hunter3
    k "H-Hunter! W-What’s going on? Please calm down."

    show hunter laugh1 at right3
    voice audio.hunter_v_laugh1
    hu "Haha! Okay, so do you remember that opportunity Sir Goro offered me back in camp?"

    show keitaro surprised1 at left3
    voice audio.keitaro_v_oh3
    k "Oh! You don’t mean…"

    show hunter smile2 at right3
    voice audio.hunter_v_agree4b1
    hu "Yes! My parents finally agreed to let me enroll! "

    show keitaro amazed1 at left3
    voice audio.keitaro_v_amazed4
    k "Oh, my gosh! Hunter! That’s amazing news! "

    show hunter laugh1 at right3
    voice audio.hunter_v_laugh3
    hu "I know, right?! I just couldn’t contain my excitement!"
    hu "I really wanted to tell you my parents let me take the entrance exam sooner, but I waited to see whether I passed or not."

    show keitaro talking2 at left3
    voice audio.keitaro_v_question4
    k "W-What? Why didn’t you, Hunter? I would’ve wanted to wish you luck on the exam, at least!"

    show hunter smile1 at right3
    voice audio.hunter_v_agree4c
    hu "Yeah, I did! Haha, but it’s okay! I just wanted to see the look on your face when I told you I’d be going for sure!"

    show keitaro excited1 at left3
    voice audio.keitaro_v_impressed2
    k "This really is amazing, Hunter! I’m so glad your parents decided to let you do this!"

    show keitaro talking1 at left3
    k "How did you convince them to let you enroll?"

    show hunter talking2 at right3
    voice audio.hunter_v_conjunction4b1
    hu "Well, it wasn’t easy. My parents have already finished with their business here and have to move to work in another country for a few months."
    hu "They were really worried about leaving me all the way here for the first time as well…"

    show hunter talking3 at right3
    voice audio.hunter_v_denial4
    hu "But I reminded them of what I said back in camp… about how much I wanted to do this and that I’d grown enough to know what I needed to do."

    show hunter talking2 at right3
    voice audio.hunter_v_conjunction2c
    hu "And after a lot of thinking, they finally decided to let me stay and pursue art school here!"

    hide keitaro_casual
    hide keitaro talking1
    show keitaro2_casual at left3
    show keitaro2 confused2 at left3
    voice audio.keitaro_v_but1
    k "B-But will you be okay, Hunter? You’re parents are gonna be away from you for quite a long time!"

    show hunter smile1 at right3
    voice audio.hunter_v_conjunction4b2
    hu "Well, I’ve basically been living apart from them every day… "

    show hunter laugh1 at right3
    voice audio.hunter_v_laugh1
    hu "And besides, they already know I’ve learned enough in Camp Buddy to prove I can take care of myself and make decisions on my own!"

    hide keitaro2_casual
    hide keitaro2 confused2
    show keitaro_casual at left3
    show keitaro amazed1 at left3
    voice audio.keitaro_v_impressed2
    k "That’s incredible news, Hunter! "

    show keitaro confused1 at left3
    voice audio.keitaro_v_thinking5a
    k "Where are you staying now that they’re not here, though?"

    show hunter smile1 at right3
    voice audio.hunter_v_conjunction2c
    hu "That’s what I came here for too, actually! "

    show keitaro awkward2 at left3
    voice audio.keitaro_v_surprised7
    k "E-Eh?"

    show hunter talking1 at right3
    voice audio.hunter_v_conjunction4b2
    hu "Well, since they want to make sure their only son is alright, they arranged everything for me and prepared a dorm room for me to stay in! "

    show hunter talking2 at right3
    voice audio.hunter_v_soo1a2
    hu "So, I was wondering if you could help me out with moving my stuff? Only if you can, though!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_agree2
    k "Of course, Hunter! I’d be happy to! "

    show hunter smile2 at right3
    voice audio.hunter_v_gratitude1
    hu "Thank you, Keitaro! You’re really the best! "

    show hunter_casual at center
    show hunter smile2 at center
    with move

    show keitaro compassion1 at left3

    hu "Chu~!"

    show hunter_casual at right3
    show hunter smile2 at right3
    with move

    voice audio.hunter_v_laugh2
    hu "You’re the best boyfriend ever! "

    hide keitaro_casual
    hide keitaro compassion1
    show keitaro_casual_blush1 at left3
    show keitaro compassion3 at left3
    voice audio.keitaro_v_aww1
    k "Aww~ I can start helping you out now if you want! I have the whole day free, anyway!"

    show hunter surprised1 at right3
    voice audio.hunter_v_surprised1
    hu "Oh! That’d be great! I’ll call up the driver!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Hunter and I went to grab all of his stuff from his parents’ apartment and headed straight to his dorm…{/i}"
    k "{i}While in the car, Hunter was so excited, he could hardly stop his legs from fidgeting the entire time!{/i}"
    k "{i}And right before we arrived, Hunter asked me to close my eyes and wait… {/i}"
    $ renpy.pause (1.0, hard=True)
    voice audio.hunter_v_agree2d
    hu "Okay~ You can open your eyes now, Keitaro!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_hunterdorm_day with fade
    $ location = location_artschool
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show keitaro_casual at left2
    show keitaro surprised1 at left2
    show hunter_casual at right2
    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "Tada~! "

    show keitaro amazed1 at left2
    voice audio.keitaro_v_amazed2
    k "Whoa! Is this really your dorm room?! It looks so cozy!"

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh3
    hu "Haha, yeah, my parents just chose something they thought would really suit me…"
    hu "They kept saying things like, “We want nothing but the best for our boy!”"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Hehe! I guess it’s just the perks of being their only son."

    show hunter smile1 at right2
    voice audio.hunter_v_agree4c3
    hu "Haha, yeah. "

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "I have to admit the room they chose might be a bit compact... But I really like it this way~!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, it’s nice to see how well your parents know you, Hunter!"
    k "I still can’t believe they let you live here on your own, though! I didn't think they'd do it so soon!"

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction2a
    hu "Actually, there are still some things that they’re quite strict about, like hiring someone to clean up my room at least once a week. "
    hu "And they also have someone on staff to check on me from time to time."

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "I guess I kinda forgot how they sheltered you before, Hunter! "

    show hunter smile1 at right2
    voice audio.hunter_v_conjunction2b
    hu "I really don't mind, though. I understand they just want to make sure I'm always safe and healthy."

    hide keitaro_casual
    hide keitaro talking2
    show keitaro2_casual at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_thinking1
    k "I kinda wonder, though… why didn’t your parents get you a room to share? I mean, it’d be probably be more fun if you had roommates or something."

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, they preferred that I have a private room for myself for now."
    hu "They don’t quite trust other people that much yet."

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "…Does that mean that I can’t stay here sometimes?"

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh! Of course you can stay here, Keitaro! I’ve told my parents that I’d invite all my friends from camp to hang out, especially you!"

    hide keitaro2_casual
    hide keitaro2 thinking1
    show keitaro_casual at left2
    show keitaro relief1 at left2
    voice audio.keitaro_v_agree5a
    k "Oh, that’s good! I thought I’d get in trouble just for visiting you!"

    hide keitaro_casual
    hide keitaro relief1
    show keitaro2_casual at left2
    show keitaro2 awkward1 at left2
    k "T-Though… did you tell them that we’re… you know… boyfriends yet?"

    show hunter shy1 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… not yet. But one thing’s for sure – they really like you, Keitaro! So there’s nothing you should worry about!"

    hide keitaro2_casual
    hide keitaro2 awkward1
    show keitaro_casual at left2
    show keitaro relief4 at left2
    voice audio.keitaro_v_relief4
    k "Phew! That’s a relief!"

    show hunter laugh2 at right2
    voice audio.hunter_v_laugh1
    hu "Haha, please feel free to visit me anytime you’d like!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "I’m so glad to see your parents really support you so much, Hunter!"

    show hunter smile1 at right2
    voice audio.hunter_v_agree1b
    hu "Yup! I just need to prove to them they made the right choice by letting me pursue my dreams! "

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! What are your plans now that you’re an art student by the way?"
    k "Any goals you want to meet before your parents come back?"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, I’ve been thinking about it… "
    hu "But honestly, I want to be good enough for my work to be published!"

    show hunter thinking2 at right2
    voice audio.hunter_v_doubt2
    hu "Kind of like… umm… a comic book!"

    show keitaro amazed2 at left2
    voice audio.keitaro_v_impressed2
    k "Oh, wow! That’s cool! "

    show hunter laugh2 at right2
    voice audio.hunter_v_laugh2
    hu "My first work is gonna be inspired by everything I’ve experienced in Camp Buddy! "

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking2
    k "I guess that means polishing your writing skills too! Comic book writing needs a lot of skill in storytelling!"

    show hunter smile1 at right2
    voice audio.hunter_v_conjunction4b2
    hu "Well, I have my writing teacher right here!"
    hu "Don’t you have a published book, hehe?"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_aww1
    k "Ah, I just got lucky! I never expected Mr. Clermont would actually want to publish that into a book!"
    k "But I’m sure art schools like these can offer to teach you how to do storyboarding too! I mean, it’s got to be part of their curriculum, right?"

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction2c
    hu "Yeah! Actually, I’m not planning on just making a comic!"
    hu "I’m also interested in learning digital art as well as polishing my traditional drawing and painting skills."

    show hunter smile2 at right2
    voice audio.hunter_v_laugh1
    hu "And of course, I kinda wanted to try photography! Just like you, Keitaro!"
    hu "I want to learn everything I can while I’m in this school! "

    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed2
    k "Wow, that’s a lot to take in! This must be like Camp Buddy all over again for you! You’re gonna learn tons of new stuff!"

    show keitaro compassion1 at left2
    k "Just remember to take things one step at a time, okay?"

    show hunter talking1 at right2
    voice audio.hunter_v_agree4e3
    hu "Of course! That’s one important thing I learned in Camp Buddy!"

    show hunter smile1 at right2
    voice audio.hunter_v_thinking1
    hu "And speaking of which…"
    hu "Since I’ll be staying here for my studies, it’s highly likely that I’ll be joining camp the next term as well!"

    show keitaro amazed1 at left2
    voice audio.keitaro_v_impressed2
    k "Oh, wow! More good news! Everything’s turned out so well for you, Hunter!"

    show keitaro grin1 at left2
    k "That makes both of us then! I'll be joining next term as well!"

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "I hope everyone can come back next term too! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "I think most of them are gonna enroll again too! I’ve been keeping in touch with everyone!"

    show hunter excited1 at right2
    voice audio.hunter_v_celebrate4c
    hu "Yay! I can’t wait for next year now! "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Hahaha, but first you gotta focus on your studies! Make the scoutmasters proud when you get back! "

    show hunter smile1 at right2
    voice audio.hunter_v_agree4c1
    hu "Yeah! I definitely will!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, Hunter! There is something I wanted to do while I’m here… "

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, what is it, Keitaro?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well… I was wondering if you could tour me around the campus, so I could take some pictures as souvenirs! "

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh7
    k "I want something to look at whenever I imagine how your studies are going. "

    show hunter amazed1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh, I'd absolutely love to, Keitaro!! Sure, come with me!"

    show keitaro awkward2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, we don’t have to go now, Hunter. We can do that after we finish unpacking your stuff and fixing up your room! "

    show hunter laugh1 at right2
    voice audio.hunter_v_compassion1d
    hu "It’s okay, Keitaro! We can do that after we finish the tour! "
    hu "This is the perfect time to show you around, anyway. It’s still the summer break and campus isn’t busy yet~!"

    show hunter_casual at center
    show hunter laugh2 at center
    with move

    voice audio.hunter_v_laugh2
    hu "Let’s go! You have to see our classrooms first! They’re super big and each student has their own workstation! "

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh1
    k "Hahaha! You’re more excited than I am!"

    scene cg black with fade
    k "{i}And so, Hunter gave me a tour around the campus. There were so many facilities there I didn’t know a school could even have!{/i}"
    k "{i}They had different rooms and classes for every kind of art I could think of and even some I couldn’t! Hunter’s school really was top of the line! {/i}"
    k "{i}I could see in Hunter’s eyes how eager he was to learn all he could in his new school! I’m sure this really was the best thing for him!{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}After finishing up the tour, we headed straight back to the dorms, spending the rest of the day unpacking Hunter’s stuff and fixing up his whole room… {/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_hunterdorm_day with fade
    $ location = location_artschool
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_casual at left2
    show keitaro relief4 at left2
    show hunter_casual at right2
    show hunter smile1 at right2
    voice audio.keitaro_v_relief4
    k "Whew! And that should be the last box!"

    show hunter shy1 at right2
    voice audio.hunter_v_wow2
    hu "Wow… This really does feel like my room now~"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_compliment1c
    k "Haha, that’s great~! It’s a good thing your room has more than enough shelves and cabinets for all your stuff!"

    show hunter smile2 at right2
    voice audio.hunter_v_gratitude2
    hu "Thank you so much for helping me move in again, Keitaro!"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_response1
    k "You’re welcome, Hunter! Thanks for giving me a tour around your school too! This place really is amazing! "

    show hunter talking1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh, I’m so glad you enjoyed the tour! Sorry if your stay here took your entire day, though. We would’ve finished by sunset if I didn’t drag you along for the tour."

    show keitaro talking2 at left2
    voice audio.keitaro_v_aah2
    k "Ah, no no, Hunter! I was the one who wanted to go, after all! I had a lot of fun today, really."
    k "And I’ve taken so many pictures too. Now, there's no way I'll forget just how awesome your stay here is going to be."

    show hunter surprised2 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, speaking of pictures, Keitaro! There’s something I’d like to show you…!"


    voice audio.keitaro_v_oh4
    k "Oh, the photos I lent you back in camp!"

    show hunter laugh1 at right2
    voice audio.hunter_v_agree4b
    hu "Yeah! Believe it or not, I actually look at these pictures every night before I sleep! "
    hu "Remembering all the fun times we spent with everyone in camp really makes me happy!"
    hu "I get why you love collecting these now!"

    show keitaro grin1 at left2
    voice audio.keitaro_v_hunter3
    k "Tell you what, Hunter. You can keep them!"
    k "And maybe we could even decorate your bedside with these photos! Like what I did in my room!"

    show hunter amazed2 at right2
    voice audio.hunter_v_surprised3f
    hu "Waahhh! Keitaro! That’d be awesome! You’d really let me do that?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Of course! This is your room, and these are your photos!"

    show keitaro smile1 at left2
    voice audio.keitaro_v_rush1
    k "Let’s go set them up over here~!"

    show hunter smile2 at right2
    voice audio.hunter_v_agree2b
    hu "Okay!"

    show keitaro_casual at right2
    show keitaro normal1 at right2
    show hunter_casual at right
    show hunter shy1 at right
    with move

    voice audio.hunter_v_keitaro2
    hu "Ah… This is so cool, Keitaro. I can’t believe your pictures are gonna decorate my bed!"

    show keitaro grin1 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, me neither, Hunter~!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_hunter2
    k "You know, Hunter, when we went around the campus earlier, I was surprised by how prestigious your school was. You really do deserve to study here."

    hide keitaro_casual
    hide keitaro talking1
    show keitaro2_casual at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_but1
    k "But… just how much is the tuition here, anyway?"

    hide hunter_casual
    hide hunter shy1
    show hunter2_casual at right
    show hunter2 thinking2 at right
    voice audio.hunter_v_thinking1
    hu "Well… it’s really expensive. That’s for sure."

    hide hunter2_casual
    hide hunter2 thinking2
    show hunter_casual at right
    show hunter talking1 at right

    hu "But I plan to apply for a scholarship to make sure my parents don’t have to pay so much, though!"

    hide keitaro2_casual
    hide keitaro2 worry1
    show keitaro_casual at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh! How are you gonna do that, Hunter?"

    show hunter smile1 at right
    voice audio.hunter_v_conjunction4a2
    hu "Ms. Yuri and Sir Goro contacted the academy to help me out! "
    hu "They arranged my scholarship application! Now, all I need to do is make sure my grades are good enough every semester to keep it!"

    show keitaro amazed1 at right2
    voice audio.keitaro_v_amazed2
    k "Wah! That’s amazing to hear! I’m sure your parents really appreciate that, Hunter!"

    show hunter shy1 at right
    voice audio.hunter_v_agree4d2
    hu "Yeah… It’s the least I could do for them, for letting me enroll in such a world-class school."

    show keitaro smile1 at right2
    voice audio.keitaro_v_laugh4
    k "And I’m sure you’ll do well too! I bet you’re excited to start already, huh? "

    show hunter smile1 at right
    voice audio.hunter_v_conjunction2b
    hu "Actually, I am!"

    show hunter laugh1 at right
    voice audio.hunter_v_laugh2
    hu "I’ve even already gone in and asked about the curriculum!"

    hide hunter_casual
    hide hunter laugh1
    show hunter2_casual at right
    show hunter2 thinking1 at right
    voice audio.hunter_v_thinking1
    hu "They offer different ones for every field of art, but we’ll be learning about a little bit of everything while studying for our own course! Here have a look!"

    show keitaro_casual at left3
    show keitaro talking2 at left3
    show hunter2_casual at right3
    show hunter2 thinking1 at right3
    with move

    voice audio.keitaro_v_oh3
    k "Oh… so, your first class is anatomy? Hmm… but aren’t you an expert on this already?"

    hide hunter2_casual
    hide hunter2 thinking1
    show hunter_casual at right3
    show hunter laugh1 at right3
    voice audio.hunter_v_laugh3
    hu "Haha, you flatter me too much, Keitaro. Besides, I really just studied anatomy on my own. Learning from my professors will be completely different!"

    show hunter talking2 at right3

    hu "I actually heard that the school is going to hire a model for our reference in our first class!"

    show keitaro laugh1 at left3
    voice audio.keitaro_v_laugh7
    k "Haha, that kinda reminds me of that time in camp when you were teaching me how to draw!"

    show hunter surprised3 at right3
    voice audio.hunter_v_surprised2
    hu "Oh yeah… But we kinda played too much and ended up—"

    hide hunter_casual
    hide hunter surprised3
    show hunter2_casual_blush1 at right3
    show hunter2 shy1 at right3
    hu "*gulp*"

    hide keitaro_casual
    hide keitaro laugh1
    show keitaro2_casual_blush1 at left3
    show keitaro2 awkward2 at left3
    voice audio.keitaro_v_aah2
    k "Ah… About that…"

    show keitaro2 thinking1 at left3
    voice audio.keitaro_v_thinking1
    k "We haven’t really spent that kind of time together ever since camp ended…"

    show keitaro2 awkward2 at left3
    voice audio.keitaro_v_well1
    k "And back at home, I’ve… kinda always been thinking about all the times we did it together…"

    voice audio.keitaro_v_perv1a
    k "So when I heard we were gonna see each other, I couldn’t help but wanna do it with you again."

    hide keitaro2_casual_blush1
    hide keitaro2 awkward2
    show keitaro_casual_blush1 at left3
    show keitaro laugh2 at left3
    voice audio.keitaro_v_laugh7
    k "Haha...! I’m sorry if I’m bringing this up too suddenly."

    show hunter2 compassion3 at right3
    voice audio.hunter_v_compassion1b
    hu "It’s okay, Keitaro. I... actually feel the same way."

    show hunter2 compassion2 at right3
    voice audio.hunter_v_conjunction1b
    hu "In fact… I was gonna ask you if you could stay the night since it’s already late…"

    show hunter2 shy1 at right3

    hu "And… I really didn’t wanna miss this chance while we’re together…"

    show keitaro playful1 at left3
    voice audio.keitaro_v_oh1
    k "Oh…! So does that mean, you wanna try some ‘anatomy practice’ too?"

    hide hunter2_casual_blush1
    hide hunter2 shy1
    show hunter_casual_blush1 at right3
    show hunter laugh1 at right3
    voice audio.hunter_v_laugh1
    hu "Hahaha, Keitaro, you really put things weirdly sometimes.."

    show keitaro laugh2 at left3
    voice audio.keitaro_v_but1
    k "But I know that’s just how you like it, haha~"

    show hunter_casual_blush1 at right
    show hunter smile1 at right
    show keitaro_casual_blush1 at right3
    show keitaro wink2 at right3
    with move

    voice audio.keitaro_v_scheming1a
    k "Here, Hunter. Let's do a little 'advanced studying' tonight."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}We eagerly stripped each other down, excited to finally have a good time together again…{/i}"
    k "{i}As I laid Hunter down on his bed, he stared up at me with such a happy face… I could tell he had missed this just as much as I did. {/i}"


    $ foreplay_bg = "hunterdorm"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Hunter"
    $ label_afterforeplay = "afterforeplay_day50_hunter"
    $ foreplay_costume_char1 = "naked"
    $ foreplay_costume_char2 = "naked"
    jump foreplay

    label afterforeplay_day50_hunter:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene cg black with fade
        $ location = location_artschool
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music fireside loop

        jump day50_hunter_12

    label day50_hunter_aftersx:
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_hunterdorm_day with fade
        $ location = location_artschool
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music fireside loop

        show keitaro_naked at left3
        show keitaro smile1 at left3
        show hunter2_naked at right3
        show hunter2 tired1 at right3
        hu "Zzzzz…"

        show keitaro compassion1 at left3
        voice audio.keitaro_v_laugh4
        k "Haha… Looks like Hunter’s sleeping tight…"
        $ renpy.pause (1.0, hard=True)
        k "..."

        show keitaro smile1 at left3
        voice audio.keitaro_v_iloveyou1b
        k "I love you, Hunter…"

        show keitaro_naked at center
        show keitaro smile2 at center
        with move

        k "*kisses Hunter’s forehead*"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}After that night, I kept in touch with Hunter through the school year only to find out he was getting high grades in all his classes!{/i}"
        k "{i}And it wasn’t long until his parents found out how well he was doing too. Hunter told me how proud they were and how much closer he was to them now. {/i}"
        k "{i}Although, I guess I could say the same for the two of us! Even though we were both busy with our studies, Hunter and I never forgot to spend time with each other every now and then.{/i}"
        k "{i}We would go out on dates, visit each other’s places, and even do our hobbies together whenever we could! {/i}"
        k "{i}With so much going on between us, time passed by really quickly! And before I knew it, the school year had ended and it was summertime again!{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (3.0, hard=True)

        scene bg_entrance_day with fade
        $ day = timeline_day01
        $ day_num = "Day 01"
        $ location = location_entrance
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound birds loop
        play music greatest_memories_casual loop

        show archer_casual at left
        show archer normal1 at left
        show heather_casual at center
        show heather normal1 at center
        show hunter_camp_cap at right
        show hunter smile1 at right
        voice audio.hunter_v_gratitude4
        hu "Dad, Mom! Thank you again for attending the opening ceremony with me!"
        hu "I’m so glad you guys were able to come!"

        show heather talking3 at center
        voice audio.heather_v_agree1c
        he "Of course! It’s the least your father and I could do for doing such a great job in art school!"

        show archer talking3 at left
        voice audio.archer_v_agreed2a
        ar "Indeed, not only did you get a scholarship, you’re also top in your class! And it’s only your first year there!"

        show archer laugh2 at left
        voice audio.archer_v_laugh1a
        ar "Hahaha! I wouldn’t expect anything less! "

        show hunter talking1 at right
        voice audio.hunter_v_well1
        hu "W-Well, I just wanted to show I really was doing my best! I mean, you guys were already nice enough to send me there and then here to Camp Buddy again!"

        show heather compassion2 at center
        voice audio.heather_v_hunter1b
        he "I’m so proud of you, son~! "

        show archer compassion2 at left
        voice audio.archer_v_son3a
        ar "Haha, yeah! Our boy grew up so fast!"

        show hunter compassion3 at right
        voice audio.hunter_v_mom5
        hu "Mom… Dad… "

        voice audio.keitaro_v_hunter2
        k "Hunter!"

        show archer_casual at p4_1
        show archer normal1 at p4_1
        show heather_casual at p4_2
        show heather normal1 at p4_2
        show hunter_camp_cap at p4_3
        show hunter smile1 at p4_3
        with move

        show keitaro_camp at p4_4
        show keitaro normal1 at p4_4
        with dissolve

        voice audio.hunter_v_keitaro1
        hu "Keitaro! There you are!"

        show keitaro talking1 at p4_4
        voice audio.keitaro_v_greeting5a
        k "Good morning, Mr. and Mrs. Springfield! It’s a pleasure seeing you guys again!"

        show archer talking3 at p4_1
        voice audio.archer_v_keitaro4
        ar "Ah~ Good ol’ Keitaro! Hunter has been telling so many stories about you!"

        show keitaro smile2 at p4_4
        voice audio.keitaro_v_oh3
        k "O-Oh! It’s my pleasure, Mr. Springfield!"

        show archer talking1 at p4_1
        voice audio.archer_v_thinking1a
        ar "I know this is a bit selfish to ask, but if it’s alright with you, could you stick by our boy’s side again this summer term?"

        show heather talking2 at p4_2
        voice audio.heather_v_agree1b
        he "My thoughts exactly, honey~! Knowing Keitaro is around, I’m sure our dear Hunter will get to have fun and learn a lot of new things~!"

        show hunter surprised2 at p4_3
        voice audio.hunter_v_mom4
        hu "Mom! Dad! You’re embarrassing me! "

        show keitaro laugh2 at p4_4
        voice audio.keitaro_v_laugh1
        k "Haha, I’ll definitely do my best, Mr. and Mrs. Springfield! You can count on me to take care of Hunter!"

        show heather talking4 at p4_2
        voice audio.heather_v_gratitude1e
        he "Thank you so much for always being with our son to guide him when we're not here."
        he "You’re already like a son to us now too, Keitaro~!"

        show hunter shy2 at p4_3
        voice audio.hunter_v_panic7a
        hu "Ah… guys… Don’t you two have a meeting later?"

        show heather laugh1 at p4_2
        voice audio.heather_v_conjunction1d
        he "Hahaha! Well, I guess that’s our cue, honey~"

        show archer talking5 at p4_1
        voice audio.archer_v_agreed2b
        ar "Alright, alright! We’ll let you two have your fun now!"

        show heather compassion2 at p4_2
        voice audio.heather_v_hunter1h
        he "Please take care, dear! Don’t forget to call us, okay? "

        show hunter smile2 at p4_3
        voice audio.hunter_v_agree5b
        hu "Yes, Mom! I love you both!"

        show archer compassion2 at p4_1
        voice audio.archer_v_son3b
        ar "We love you too, son! Now, go enjoy your summer vacation! You deserve it!"

        hide archer_casual
        hide archer compassion2
        hide heather_casual
        hide heather compassion2
        with dissolve

        show hunter_camp_cap at left2
        show hunter smile1 at left2
        show keitaro_camp at right2
        show keitaro talking1 at right2
        with move

        voice audio.keitaro_v_hunter1
        k "Your parents really are the nicest people! "

        show hunter shy1 at left2
        voice audio.hunter_v_agree4d1
        hu "Haha, yeah… "
        hu "I realized that they were always like that. I guess they were just so worried I couldn’t stand up for myself before… "

        show hunter smile2 at left2
        voice audio.hunter_v_laugh2
        hu "It explains why they were so protective of me back then…"
        hu "I’m so glad I was able to hear them say they’re proud of me!"

        show keitaro talking1 at right2
        voice audio.keitaro_v_well1
        k "Well, they’re not the only ones, Hunter! "

        show keitaro laugh1 at right2
        k "I am too! And so is everyone in the camp! Just look how far you’ve come!"
        k "You’re so close to achieving your dream! And we’re all so happy for you!"

        show hunter compassion3 at left2
        voice audio.hunter_v_keitaro4
        hu "Aww, Keitaro…"

        show hunter_camp_cap at p4_1
        show hunter normal1 at p4_1
        show keitaro_camp at p4_2
        show keitaro normal1 at p4_2
        with move

        show yuuto_casual at p4_3
        show yuuto normal1 at p4_3
        show avan_casual at p4_4
        show avan normal1 at p4_4
        with dissolve


        yt "Hey!"



        ha "Hello, there! It’s been a while!"

        show keitaro confused1 at p4_2
        voice audio.keitaro_v_thinking5a
        k "W-Wait... You guys look so familiar…"



        yt "How could you forget us?!? We’re like your best friends! Well not really… but I pretend we are…"




        yt "I am Dr. Shiba and this is Mr. Splish Splash. But you can call us Yuuto and Avan!"

        show hunter surprised1 at p4_1
        voice audio.hunter_v_surprised1
        hu "Oh, I do remember you guys! Keitaro, we met them during our fundraising activity!"

        show keitaro talking1 at p4_2
        voice audio.keitaro_v_agree2
        k "Ah, right! I’m so glad you guys decided to join this summer!"



        ha "Haha well, right after you guys told us about Camp Buddy, we were really intrigued."



        ha "I've never tried attending summer camps before, but Yuuto here just kept bugging me to enroll here with him."



        yt "Oh, come on! Once you found out you could get out of your bathtub and into a real pool, you were basically signed up."



        yt "Besides... I’ve been waiting to play with my new shiba floatie for forever. It’s adorable!"



        ha "Don’t give them the wrong idea, Yuuto. They might think you actually came here just for that."



        ha "Although, I have to admit the swimming pool here was the one thing that really got my attention. "



        ha "Public pools can get so crowded during summertime, so it’d be really cool if I could practice my swimming in peace. "



        yt "Avan! They’re gonna fall asleep if you keep talking about swimming. Remember what happened last time…? The old guy at the farmer's market…"



        ha "H-Hey…! You were pretty much the same way when you heard about their volleyball court."



        yt "Well it’ll be nice to have someone actually hit the ball back to me… You’re never any fun!"



        ha "*sigh* Please don’t mind him."



        yt "When do we get those fun costumes? If everyone one at camp wears the same thing, I can do whatever I want, and no one will know it’s me!"

        show hunter talking2 at p4_1
        voice audio.hunter_v_surprised1
        hu "Oh, the uniforms will be given after the first assembly when everyone’s formally welcomed."

        show keitaro talking2 at p4_2
        voice audio.keitaro_v_agree1
        k "Yeah, I remember them giving those to us on the first day too! "



        yt "That’s so cool! Do you think it would be weird if we get there early? Then we’ll be first to meet all the new campers! I hear there’re tons!"



        ha "You’re such a weirdo sometimes… "



        yt "To the lockers!"

        hide yuuto_casual
        hide yuuto normal1
        with moveoutleft



        ha "H-Hey, Yuuto! I thought we were gonna go to the pool first! "



        ha "Please excuse me, you two! I’ll see you guys inside!"

        hide avan_casual
        hide avan normal1
        with moveoutleft

        show hunter_camp_cap at left2
        show hunter excited1 at left2
        show keitaro_camp at right2
        show keitaro normal1 at right2
        with move

        voice audio.hunter_v_keitaro1b
        hu "Did you hear that, Keitaro? There are hundreds of new recruits!"

        show keitaro talking1 at right2
        voice audio.keitaro_v_agree2
        k "Y-Yeah, I can’t believe it!"

        show hunter talking1 at left2
        voice audio.hunter_v_conjunction4b1
        hu "Our friends must be waiting for us inside already too!"

        show keitaro excited1 at right2
        voice audio.keitaro_v_agree3
        k "I know! I can’t wait to see everyone again!"

        show hunter laugh1 at left2
        voice audio.hunter_v_happy1c1
        hu "Let’s go together!!!"

        hide keitaro excited1
        hide hunter laugh1
        hide hunter_camp_cap
        hide keitaro_camp
        hide screen location
        hide screen timeline
        hide screen quick_menu

        show cg hunter10 with dissolve

        voice audio.keitaro_vs27_line1
        k "It’s time for a new adventure in Camp Buddy!!!"

        window hide

        show cg hunter10:
            yalign 1.0 xalign 0.5
            linear 10 yalign 0.0

        $ renpy.music.stop(channel='music', fadeout = 9.0)
        $ renpy.pause(9, hard=True)
        scene cg white with dissolve
        $ renpy.pause(5, hard=True)

        $ persistent.routes_completed.append("hunter")
        $ renpy.save_persistent()

        scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
