label day50_natsumige:
    $ day = timeline_day63
    $ day_num = "Day 63"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Almost a month later…"
    scene bg_keitaroroom_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s been so quiet ever since the camp term ended…."

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5c
    k "Even though we all still keep in touch from time to time, I still kinda miss waking up to seeing everyone at camp…"
    k "With Hunter reading his books, Hiro and Yoichi arguing… and Natsumi asking everyone to get ready…"

    show keitaro2 sad2 at center
    voice audio.keitaro_v_aww1
    k "Aww… I miss them so much…"

    play sound phone

    hide keitaro2_sleep
    hide keitaro2 sad2
    show keitaro_sleep at center
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised7
    k "E-Eh…? Who could this be…?"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh, it’s Natsumi!"

    play sound phonebutton
    show keitaro talking1 at center
    voice audio.keitaro_v_greeting1
    k "Hello, Natsumi~"

    voice audio.natsumi_v_keitaro3
    n "Hey, Keitaro! I’ve missed you so much!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh2
    k "Haha, but we just met up a couple of days ago!"

    voice audio.natsumi_v_thinking2a
    n "Is it okay if I come over today?"

    hide keitaro_sleep
    hide keitaro laugh1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking1
    k "Umm… I guess it’s okay. But why, though?"

    voice audio.natsumi_v_aww1
    n "Aww, don’t you miss me?"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro panic1 at center
    voice audio.keitaro_v_aah2
    k "A-Ack..! Of course I do!"

    voice audio.natsumi_v_laugh1
    n "Haha! I’m just kidding, Keitaro~ I actually have some news to tell you! But I really wanted to tell you in person!"

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Oh, sure, Natsumi! But let me clean up a bit and—"

    voice audio.natsumi_v_agree5a
    n "Okay, great! I’ll be there right away!"

    play sound phonebutton
    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… I wonder what Natsumi needs to tell me so badly that he'd want to come over all of a sudden."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro thinking2 at center
    voice audio.keitaro_v_well1
    k "Well, I guess I just have to wait for him to find out."

    show keitaro smile2 at center
    voice audio.keitaro_v_laugh4
    k "Good thing it’s the weekend and I don’t have any plans for today. It’d be nice to have his company~"
    k "I guess I better start cleaning before he—"

    play sound doorbell
    bs "Keitaro! Your friend is here! I’ll let him in, okay?"

    hide keitaro_sleep
    hide keitaro smile2
    show keitaro2_sleep at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_question4
    k "W-What…? That can’t be him…"

    show keitaro2_sleep at left2
    show keitaro2 worry1 at left2
    with move

    show natsumi2_casual at right2
    show natsumi2 talking1 at right2
    with dissolve

    voice audio.natsumi_v_greeting1
    n "Hi, Keitaro! "

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised6
    k "H-How did you… "

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_unsure1
    n "Well, I wanted to surprise you… but when I was in front of your house, I figured I’d ask for your permission first before coming in~"

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "W-Wouldn’t that spoil the surprise then…?"

    show natsumi2 thinking2 at right2
    voice audio.natsumi_v_agree3b
    n "R-Right… I should’ve thought this through… "

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha! That part of you is never gonna change, is it, Natsumi?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, what did you wanna surprise me with?"

    hide natsumi2_casual
    hide natsumi2 talking2
    show natsumi_casual at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_unsure1d
    n "A-Ah, right! Well… I got these for you!"

    show cg_fade at truecenter
    show fx_natsumi8 at fx_pos with dissolve

    voice audio.natsumi_v_laugh2
    n "It’s been exactly one month since we became an official couple!"

    voice audio.keitaro_v_amazed1
    k "Oh, w-wow. You kept track…?"

    voice audio.natsumi_v_yeah1
    n "Yeah! So, I decided to get you some chocolates and flowers! "

    voice audio.natsumi_v_laugh1
    n "I heard sweets and plant genitals are the most romantic gifts you can give a loved one for some reason~!"

    voice audio.keitaro_v_aww1
    k "Aww~ Haha, you’re adorable, Natsumi. It’s really sweet of you to do this~"

    voice audio.keitaro_v_well1
    k "You know, nobody’s ever really given me anything like this before… You’re the first ever!"

    voice audio.keitaro_v_gratitude2
    k "Thank you so much for the gifts!"

    hide cg_fade
    hide fx_natsumi8
    with dissolve

    show keitaro_sleep at center
    show keitaro smile1 at center
    with move


    k "*chu*"

    hide natsumi_casual
    hide natsumi talking1
    show natsumi2_casual_blush1 at right2
    show natsumi2 compassion1 at right2
    voice audio.natsumi_v_aww1
    n "A-Ah… I’m really glad you like it, Keitaro."

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    with move

    hide natsumi2_casual_blush1
    hide natsumi2 compassion1
    show natsumi_casual at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_gratitude1
    n "Thank you again for letting me come over!"
    n "Both of us have been quite busy with school so we barely see each other during the weekdays."

    show keitaro confused1 at left2
    voice audio.keitaro_v_confused1
    k "What are you talking about, Natsumi? We’ve been seeing each other every other day after our classes."

    show natsumi talking2 at right2
    voice audio.natsumi_v_agree3a
    n "Yeah, I know~ But when we meet, it’s just for around an hour or so… And sometimes we’re even with Hiro too."

    hide natsumi_casual
    hide natsumi talking2
    show natsumi2_casual at right2
    show natsumi2 compassion2 at right2
    voice audio.natsumi_v_unsure1b
    n "It doesn’t really give me the Keitaro-time I need, you know~"

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised6
    k "K-Keitaro-time…?"

    hide natsumi2_casual
    hide natsumi2 compassion2
    show natsumi_casual at right2
    show natsumi grin1 at right2
    voice audio.natsumi_v_yeah1
    n "Yeah! That’s what I call our time together! You can call it Natsumi-time too if you want to~ "

    show keitaro2 compassion1 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_thinking1
    k "Um…"

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway! That’s actually not the only reason I came~ "

    show natsumi talking2 at right2
    voice audio.natsumi_v_conjunction2
    n "I actually have some news for you from the camp! I kinda dropped by yesterday to see how everything was going."

    show natsumi grin1 at right2
    voice audio.natsumi_v_excited1
    n "They’ve actually started building a new cabin and expanding the obstacle course! Isn’t that exciting?"

    hide keitaro2_sleep
    hide keitaro2 compassion1
    hide keitaro_sweat2
    show keitaro_sleep at left2
    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed1
    k "Wow! I’m already looking forward to that!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree3a
    n "I know! My brother and the scoutmasters have been so busy with the improvements and renovations! I’m sure it’ll all be ready by next term!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh speaking of your brother, how’s everything going between you two? "

    show natsumi talking4 at right2
    voice audio.natsumi_v_surprised1
    n "Ah, Naoto and I have been great! Ever since the camp term finished, we’ve gotten closer than ever."

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "We talk every now and then, and he’s been taking me and my family to a lot of different places whenever we’re all free."
    n "Also, being a scoutmaster, he’s always giving me updates from the camp! "

    show natsumi talking4 at right2
    voice audio.natsumi_v_surprised2
    n "Which reminds me, I have some really important news to tell you, Keitaro!"

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_thinking5b
    k "Hmm? What is it? "

    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure1
    n "Well, Naoto actually told me about how the staff hiring was going so far."
    n "Even though there are a lot of new scoutmasters next year, the camp does still have enough resources and space to hire a few more, he said."

    show natsumi thinking1 at right2
    voice audio.natsumi_v_conjunction8b
    n "So, he kind of brought up my interest in being a scoutmaster to Scoutmaster Yoshi again."

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at left2
    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised11
    k "Oh…! What did Scoutmaster Yoshi say?"

    show natsumi awkward2 at right2
    voice audio.natsumi_v_unsure1b
    n "Well… he asked Naoto if I was still interested in being an assistant scoutmaster for the next term!"

    show keitaro excited1 at left2
    voice audio.keitaro_v_doubt3
    k "Wow, really?! That’s great news, Natsumi! Did you accept it?"

    show natsumi thinking3 at right2
    voice audio.natsumi_v_conjunction2
    n "To be honest, I’ve actually decided to decline the offer."

    show keitaro surprised1 at left2
    voice audio.keitaro_v_question5
    k "What?! But wasn’t that what you’ve always wanted? "

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "Is it because of school? "
    k "I remember Scoutmaster Yoshi saying he could make arrangements to have you as a part-timer during off-seasons, and a full-time staff every summer…!"

    hide natsumi_casual
    hide natsumi thinking3
    show natsumi2_casual at right2
    show natsumi2 talking2 at right2
    voice audio.natsumi_v_thinking2b
    n "I-It’s not about that, Keitaro."
    n "I’ve done a lot of thinking since the term ended… And I understand why Scoutmaster Yoshi couldn’t offer me the position back then. "

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "I realized I wanted to be a scoutmaster for the wrong reasons."

    show natsumi2 talking2 at right2

    n "And I proved to myself that there were still so many things I needed to learn. I really wasn’t sure I was ready for it yet."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_natsumi4
    k "Natsumi…"

    hide natsumi2_casual
    hide natsumi2 talking2
    show natsumi_casual at right2
    show natsumi surprised3 at right2
    voice audio.natsumi_v_surprised4b
    n "Don’t get me wrong! I still want to be a scoutmaster someday, but I want to be confident that I’m doing it for the right reasons when that time comes!"
    n "Also, one of the biggest reasons I’m turning this down is because of our friends…!"

    show natsumi thinking1 at right2
    voice audio.natsumi_v_laugh2
    n "When I come back next term to Camp Buddy, I want to enjoy my time with everyone as a scout!"

    show natsumi smile2 at right2
    voice audio.natsumi_v_laugh1
    n "I don’t want my goals to distract me from what really matters. Spending time with people I love!"
    n "But I still plan to help the camp in any way I can, and I know I can do that even if I’m not a scoutmaster!"

    hide keitaro2_sleep
    hide keitaro2 sad2
    show keitaro_sleep at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha… I can’t believe I’m hearing all of this from you, Natsumi. I guess you’ve really changed for the better, huh?"
    k "You’ve learned how to take things step by step and more importantly, you know your priorities a lot better now."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "At this point, I think you finally understand what’s really good for you. "

    show natsumi laugh1 at right2
    voice audio.natsumi_v_ithinkso2
    n "Hehe… I think so too, Keitaro!"

    show natsumi talking2 at right2
    voice audio.natsumi_v_but4
    n "But let me tell you the biggest reason why I didn’t want to be a scoutmaster yet…"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_confused1
    k "W-What is it?"

    show natsumi serious1 at right2
    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep_blush1 at left2
    show keitaro compassion1 at left2
    voice audio.natsumi_v_unsure1b
    n "If I became a scoutmaster, that would mean I’ll have less time to spend with you like I usually do."
    n "And I can’t have that. Especially with all the new campers who are definitely going to have a crush on you!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Pffft!"

    show natsumi talking3 at right2
    voice audio.natsumi_v_conjunction5
    n "You know how much you did for me the camp last term, right?! I’m sure there’s more than a couple guys who started liking you more than just a friend."
    n "With three times the people in camp next year, I think I have to start being more careful!"

    hide keitaro_sleep_blush1
    hide keitaro smile2
    show keitaro_sleep at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Hahaha! I actually thought you were serious for a second!"

    show keitaro smile1 at left2
    voice audio.keitaro_v_laugh4
    k "You’re such an adorable dork, Natsumi. Please don’t ever change!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Keitaro. I won’t. "
    n "Not if this is the Natsumi that can bring out that cute smile on your face."

    show keitaro pout1 at left2
    voice audio.keitaro_v_okay1
    k "Okay, now that was cheesy!"

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Hahaha!"
    n "Now that we got all the serious talk aside, there’s one last thing I’d like to ask you, Keitaro!"

    hide keitaro_sleep
    hide keitaro pout1
    show keitaro2_sleep at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised6
    k "What is, Natsumi?"

    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure1
    n "To celebrate our first month together as a couple, I’ve planned an extra-special vacation getaway~!"

    show natsumi excited1 at right2
    voice audio.natsumi_v_excited1
    n "My brother got free tickets to a beach festival! There’s going to be some cool shops by the shore! And at night, we can go see a fireworks show too!"

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at left2
    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed1
    k "Oh, wow! That’s sounds really fun, Natsumi! I’d love to go! "

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "That’s great! But just so you know, the event is happening today!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_surprised8
    k "W-Wah! T-Today? I’m not prepared…!"

    show natsumi talking2 at right2
    voice audio.natsumi_v_dontworry1
    n "That’s alright, I can help you pack up~! You have to say yes!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, guess you pretty much ambushed me, huh?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5a
    k "Alright then. Let me just get packed and ready, then we can leave right after! "

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree5a
    n "Awesome! I get to have you for the entire weekend!"
    n "I’ll go call my brother now and tell him you agreed! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Once we were ready, I met up with Naoto, and he drove us straight to the beach!{/i}"
    k "{i}I was actually really happy Natsumi asked me out on this date so suddenly.{/i}"
    k "{i}This was the first time he’d invited me to something as special as this!{/i}"

    play music beachside_day loop
    scene bg_natsumifx
    show fx_natsumi9a at fx_pos with dissolve
    k "{i}(Once we arrived, we started going around the booths and tried as many games as we could!){/i}"
    k "{i}(Natsumi even won me a cute frog plushie when he hit the bullseye in a shooting game booth!){/i}"

    show fx_natsumi9b at fx_pos with dissolve
    k "{i}(And then we tried a lot of the food stalls together. We ate so much that we couldn’t even have another bite by the end.){/i}"
    k "{i}(After that, decided to take a dip and spend some time in the water.){/i}"
    k "{i}(That night was the most memorable night I had with Natsumi so far. He and I got closer than ever before…){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)
    scene cg black with fade
    k "{i}Through the school year, we always kept in touch. We didn’t let a week pass by without seeing each other…{/i}"
    k "{i}We would go out on dates, visit each other’s places – sometimes we’d even go out just to take pictures and swim together!{/i}"
    k "{i}With so much going on between us, time passed by really quickly! {/i}"
    k "{i}And before I knew it, the school year had ended and it was summertime again!{/i}"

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
    play bgsound birds loop

    show natsumi_camp at left2
    show natsumi normal1 at left2
    show naoto_camp2 at right2
    show naoto talking1 at right2
    voice audio.naoto_v_lilbro1
    na "Ready for this year’s term, li’l bro?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree4a
    n "Of course! Now that you’re a scoutmaster, I can’t wait to see how you’ll be leading all of us!"
    n "You’d better watch your back, Naoto. Because I’ll be watching your every move~!"

    show naoto laugh1 at right2
    voice audio.naoto_v_laugh1c
    na "I almost feel a little intimidated! Hahaha!"

    show natsumi_camp at p5_4
    show natsumi normal1 at p5_4
    show naoto_camp2 at p5_5
    show naoto normal1 at p5_5
    with move

    show keitaro_camp_camera at p5_1
    show keitaro talking1 at p5_1
    with dissolve

    voice audio.keitaro_v_guys1b
    k "Hey, guys! I’m here!"

    show natsumi_camp at center
    show natsumi talking1 at center
    show naoto_camp2 at right
    show naoto normal1 at right
    show keitaro_camp_camera at left
    show keitaro normal1 at left
    with move

    voice audio.natsumi_v_keitaro1a
    n "There you are, Keitaro!"

    show keitaro talking1 at left
    voice audio.keitaro_v_greeting2
    k "Hello, Natsumi! Naoto!"

    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh2
    n "Haha, let me guess… you woke up late again?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left
    show keitaro2 talking2 at left
    voice audio.keitaro_v_agree2
    k "Y-Yeah… for some reason my alarm clock didn’t buzz in today…"

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Or maybe you just slept through it?"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at left
    show keitaro talking2 at left
    voice audio.keitaro_v_rush3c
    k "Oh, come on, Natsumi. I’m not really used to waking myself up, you know!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at center
    show natsumi talking1 at center
    voice audio.natsumi_v_unsure1d
    n "Well, that’ll change from now on!"

    show natsumi grin1 at center
    voice audio.natsumi_v_dontworry1
    n "Since we’re back at the camp, I’ll be waking you up every morning now!"

    show naoto worry1 at right
    voice audio.naoto_v_but1c
    na "But you’ve started waking up later than usual recently, li’l bro. I even had to lift your lazy butt off the bed!"

    show natsumi panic1 at center
    voice audio.natsumi_v_annoyed4d
    n "H-Hey, Naoto! Don’t embarrass me like that in front of Keitaro!"

    show naoto_camp2 at center
    show naoto playful1 at center
    show natsumi_camp at right
    show natsumi panic1 at right
    with move

    voice audio.naoto_v_keitaro7
    na "*whispering* You know, Natsumi got a haircut yesterday and kept asking me nonstop if he looked good enough for you – he must’ve been really excited to impress you, huh?"

    show naoto_camp2 at right
    show naoto laugh1 at right
    show natsumi_camp at center
    show natsumi panic1 at center
    with move

    hide natsumi_camp
    hide natsumi panic1
    show natsumi2_camp at center
    show natsumi2 annoyed2 at center
    voice audio.natsumi_v_shh1a
    n "D-Don’t you have to be inside by now, Naoto? You can’t be late on your first day as a scoutmaster!"

    show naoto talking4 at right
    voice audio.naoto_v_surprised1a2
    na "Oh, you’re right, Natsumi! "

    show naoto talking1 at right
    voice audio.naoto_v_goodbye1a
    na "I’ll go ahead, guys! See you inside!"

    hide naoto_camp2
    hide naoto talking1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show natsumi2_camp at right2
    show natsumi2 sigh1 at right2
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* Sorry about that, Keitaro. I guess some things between brothers just never change."

    hide natsumi2_camp
    hide natsumi2 sigh2
    show natsumi_camp at right2
    show natsumi compassion1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway! I really miss seeing you in your camp uniform! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Me too, Natsumi! It’s really been a while, huh?"

    show natsumi talking1 at right2
    voice audio.natsumi_v_surprised4e
    n "Yeah! And I see you brought your camera too!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Of course! I’m gonna make sure I take twice the number of pictures this summer!"

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Things are definitely gonna shake up a little more because of all the new improvements and people we’ll meet this term."

    show keitaro grin1 at left2
    voice audio.keitaro_v_conjunction1b
    k "And the fact that we’re going in as a couple will be interesting for sure too~"

    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    with move

    show yuuto_casual at p4_3
    show yuuto normal1 at p4_3
    show avan_casual at p4_4
    show avan normal1 at p4_4
    with dissolve


    yt "Hey!"



    ha "Hello, there! It’s been a while!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting1
    k "Oh, hello!"

    show keitaro thinking2 at p4_1
    voice audio.keitaro_v_thinking5a
    k "Hmmm... You guys look so familiar…"



    yt "How could you forget us?!? We’re like your best friends? Well not really… but I pretend we are…"




    yt "I am Dr. Shiba and this is Mr. Splish Splash. But you can call us Yuuto and Avan!"

    show natsumi surprised1 at p4_2
    voice audio.natsumi_v_surprised1
    n "Oh, now I remember you guys! Keitaro, we met them during our fundraising activity at the cyber café!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_agree2
    k "Ah, right! I’m so glad you guys decided to join this summer!"



    ha "Haha well, right after you guys told us about Camp Buddy, we were really intrigued."



    ha "I've never tried attending summer camps before, but Yuuto here just kept bugging me to enroll here with him."



    yt "Oh, come on! Once you found out you could get out of your bathtub and into a real pool, you were basically signed up."



    yt "Besides... I’ve been waiting to play with my new Shiba floatie forever. It’s adorable!"



    ha "Don’t give them the wrong idea, Yuuto. They might think you actually came here just for that."



    ha "Although, I have to admit the swimming pool here was the one thing that really got my attention. "



    ha "Public pools can get so crowded during summertime, so it’d be really cool if I could practice my swimming in peace. "



    yt "Avan! They’re gonna fall asleep if you keep talking about swimming. Remember what happened last time…? The old guy at the farmer's market…"



    ha "H-Hey…! You were pretty much the same way when you heard about their volleyball court."



    yt "Well it’ll be nice to have someone actually hit the ball back to me… You’re never any fun!"



    ha "*sigh* Please don’t mind him."



    yt "When do we get those fun costumes? If everyone one at camp wears the same thing, I can do whatever I want, and no one will know it’s me!"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_surprised2
    n "Oh, the uniforms will be distributed after the first assembly when everyone’s formally welcomed."

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_agree1
    k "Yeah, I remember them giving those to us on the first day too! "



    yt "That’s so cool! Do you think it would be weird if we get there a year early? Then we will be first to meet all the new campers! I hear there’s tons!"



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

    show natsumi_camp at left2
    show natsumi excited1 at left2
    show keitaro_camp_camera at right2
    show keitaro excited1 at right2
    with move

    voice audio.natsumi_v_keitaro1
    n "Did you hear that, Keitaro? There are hundreds of new recruits!"

    voice audio.keitaro_v_amazed4
    k "Y-Yeah, I can’t believe it!"

    show natsumi laugh3 at left2
    voice audio.natsumi_v_excited1
    n "Our friends must already be waiting for us inside too! "

    show keitaro excited1 at right2
    voice audio.keitaro_v_agree3
    k "I know! I can’t wait to see everyone again!"

    show natsumi grin1 at left2
    voice audio.natsumi_v_comeon3
    n "Let’s go together!!! "

    hide keitaro excited1
    hide natsumi talking1
    hide natsumi_camp
    hide keitaro_camp_camera
    hide screen location
    hide screen timeline
    hide screen quick_menu

    show cg natsumi11 with dissolve

    $ renpy.music.stop(channel='music', fadeout = 5.0)
    voice audio.keitaro_vs27_line1
    k "It’s time for a new adventure in Camp Buddy!!!"

    window hide

    show cg natsumi11:
        yalign 1.0 xalign 0.5
        linear 10 yalign 0.0

    $ renpy.pause(9, hard=True)
    scene cg white with dissolve
    $ renpy.pause(5, hard=True)

    $ persistent.routes_completed.append("natsumi")
    $ renpy.save_persistent()

    scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
