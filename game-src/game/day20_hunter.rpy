label day20_hunter:
    $ day = timeline_day20
    $ day_num = "Day 20"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show natsumi_sleep at p5_1
    show natsumi amazed1 at p5_1
    show yoichi_sleep at p5_2
    show yoichi normal1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro talking2 at p5_3
    show hunter_sleep at p5_4
    show hunter surprised1 at p5_4
    show hiro_sleep at p5_5
    show hiro surprised1 at p5_5
    voice audio.keitaro_v_conjunction1b
    k "…And then that’s when Sir Goro dismissed us. I was on the edge of my seat the whole time…"

    voice audio.natsumi_v_impressed2
    n "Wow… It’s kinda surprising that Sir Goro agreed to let Taiga off the hook like that."

    show yoichi confused3 at p5_2
    voice audio.yoichi_v_confused1
    yi "Are you sure we’re talking about the same old geezer who was so pissed off about us going night swimming?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree2
    k "Sir Goro had every right to be angry after what we all did, Yoichi. I'm just happy that Scoutmaster Yoshi, Ms. Yuri, and I were able to convince him not to expel me."

    hide hiro_sleep
    hide hiro surprised1
    show hiro2_sleep at p5_5
    show hiro2 sigh1 at p5_5
    voice audio.hiro_v_sigh1
    hi "*sigh* Good thing too! At least, I can finally relax, knowing that Keitaro is safe."

    hide hiro2_sleep
    hide hiro2 sigh1
    show hiro_sleep at p5_5
    show hiro pout1 at p5_5
    voice audio.hiro_v_hmph2
    hi "But still I’m kinda annoyed Taiga's around! You really should've let them kick him out!"

    show hunter talking3 at p5_4
    voice audio.hunter_v_confident2
    hu "I'm sure there's more to Taiga than we're seeing, guys. There's no way Keitaro would defend him if he didn't know that, after all."

    show natsumi compassion2 at p5_1
    voice audio.natsumi_v_unsure1
    n "Well, Keitaro's always been kind to everyone no matter what they do."

    show hiro pout2 at p5_5
    voice audio.hiro_v_angry1
    hi "I’m still keeping my eyes peeled! I just can’t trust that guy anymore, especially after everything he did!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_conjunction4b1
    hu "Well, you never know. Like Sir Goro, maybe he’ll have a change of heart too."

    show yoichi annoyed4 at p5_2
    voice audio.yoichi_v_annoyed5a1
    yi "Sheesh! Frogboy’s niceness is just spreading all over the place, isn't it?"

    show natsumi talking4 at p5_1
    voice audio.natsumi_v_conjunction1
    n "At any rate, it’s back to normal for us! We should have started doing our daily chores by now."

    show yoichi playful3 at p5_2
    voice audio.yoichi_v_hah1
    yi "\"Chores,\" my ass. Do I look like that's something I wanna do?"

    show hiro talking1 at p5_5
    voice audio.hiro_v_surprised1a
    hi "Oh, right! I’ve gotta help Bro-Aiden with the cooking again today too."

    show yoichi talking2 at p5_2
    voice audio.yoichi_v_conjunction1d
    yi "Well, I’m off to my usual spot! Catch you losers later!"

    hide yoichi_sleep
    hide yoichi talking2
    with dissolve

    show hiro pout1 at p5_5
    voice audio.hiro_v_hmph2
    hi "Hmph! What a lazy bum! "

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha! I thought you'd be used to it by now, Hiro."

    show hiro talking2 at p5_5
    voice audio.hiro_v_conjunction2c
    hi "Well, if you guys need me, I’ll be in the kitchen, alright?"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree5a
    n "And I’ll be hanging the laundry!"

    voice audio.natsumi_v_goodbye1
    n "See you guys at lunchtime! "

    hide natsumi_sleep
    hide natsumi talking1
    hide hiro_sleep
    hide hiro talking2
    with dissolve

    show keitaro_sleep at left2
    show keitaro smile1 at left2
    show hunter_sleep at right2
    show hunter smile1 at right2
    with move

    voice audio.keitaro_v_laugh4
    k "Hehe, I guess we should go get busy as well."

    show keitaro talking1 at left2
    voice audio.keitaro_v_hunter10
    k "Do you have anything planned this morning, Hunter?"

    show hunter thinking2 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm… Well, I did have something I wanted to draw…"
    hu "For some reason, I haven’t been able to take my mind off it, so I want to sketch it as soon as I can!"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "For some reason, I haven’t been able to take my mind off it, so I want to sketch it as soon as I can!{fast}"
        "Can I watch you draw?":
            $ working = True
            $ score_hunter += 2
            show keitaro excited1 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Oh! Can I watch you while you draw?"
            k "I’ve actually really been wanting to see you draw from scratch!"

            show hunter talking1 at right2
            voice audio.hunter_v_surprised1
            hu "Ah! That’d be fun, Keitaro! Let me get my sketchbook!"
        "You should draw it now!":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh, you should definitely draw it now, while we've got the time!"
            k "And since I don’t have anything to do today either… would you mind if I accompanied you?"

            show hunter laugh1 at right2
            voice audio.hunter_v_agree4c3
            hu "Sure thing, Keitaro! That’ll be fun. Let me just get my sketchbook!"
        "That sounds productive!":
            $ working = True
            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "That sounds really productive, Hunter!"

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "Looks like everyone’s got their thing this morning, huh?"

            show hunter smile1 at right2
            voice audio.hunter_v_conjunction4c2
            hu "Well, if you want, you can watch me draw it now! "

            show keitaro talking1 at left2
            voice audio.keitaro_v_excited4a
            k "Oh, sure! I’d love to! Today's probably a free day anyway~"

            show hunter talking1 at right2
            voice audio.hunter_v_agree2b
            hu "Okay, let me just get my sketchbook!"
        "Are you planning to draw me again?":
            $ working = True
            $ score_hunter -= 1
            show keitaro playful2 at left2
            voice audio.keitaro_v_laugh1
            k "Hehe~ Are you planning to draw me again?"

            show hunter shy3 at right2
            voice audio.hunter_v_surprised3b2
            hu "A-Ah… Well… I actually was planning to draw something else…"

            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh8
            k "Ooh! I’m excited to know what it is!"

            show hunter smile1 at right2
            voice audio.hunter_v_conjunction4c2
            hu "Well, if you want, you can watch me draw it now! "

            show keitaro talking1 at left2
            voice audio.keitaro_v_excited4a
            k "Oh, sure! I’d love to! Today's probably a free day anyway~"

            show hunter talking1 at right2
            voice audio.hunter_v_agree2b
            hu "Okay, let me just get my sketchbook!"
    show keitaro excited1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright! I’ll go fix the bed and set up a spot for us."

    hide hunter_sleep
    hide hunter talking1
    hide hunter laugh1
    with dissolve

    show keitaro_sleep at left3
    show keitaro relief1 at left3
    with move

    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    voice audio.keitaro_v_relief3
    k "Whew! There we go~ Sheet neatly tucked."

    show hunter_sleep at right2
    show hunter smile1 at right2
    with dissolve

    voice audio.hunter_v_keitaro1
    hu "I got my pencil and sketchbook, Keitaro!"

    show keitaro amazed1 at left3
    voice audio.keitaro_v_amazed2
    k "Whoa! That was fast, Hunter!"

    show keitaro laugh1 at left3
    voice audio.keitaro_v_laugh2
    k "Haha! You’re really excited about this, huh?"

    show hunter compassion3 at right2
    voice audio.hunter_v_apology1a
    hu "A-Ah, sorry! Chances like this don’t really come that often; I found I really enjoy drawing with someone else, especially if it’s you, Keitaro!"

    show keitaro compassion1 at left3
    voice audio.keitaro_v_aww2
    k "Aww~ You’re so cute when you’re like this!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_rush1
    k "Now come here and let’s get that drawing started~!"

    show hunter_sleep at right3
    show hunter smile1 at right3
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg hunter8_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music fireside loop

    voice audio.keitaro_vsu7_line1
    k "So what are you drawing today, Hunter?"

    voice audio.hunter_vsu7_line1
    hu "You’ll find out soon! It's a surprise~"

    show cg hunter8_2 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line2
    k "You know, I’ve been really curious… You never told me what got you into drawing in the first place!"

    voice audio.hunter_vsu7_line2
    hu "Well, to be honest, a lot of things. But if I had to pick, it would be the books for my studies, and the novels and comic books my parents would always buy for me."

    show cg hunter8_3 with Dissolve(0.25)
    voice audio.hunter_vsu7_line3
    hu "My favorites would probably be the ones made by manga artists…!"

    voice audio.hunter_vsu7_line4
    hu "I used to look at all their cool drawings, and it really made me want to try it out myself."

    voice audio.hunter_vsu7_line5
    hu "What I’d read from them really fired up my imagination, and I would pour it out in my drawings. "

    show cg hunter8_4 with Dissolve(0.25)
    voice audio.hunter_vsu7_line6
    hu "It really made me feel like I had a colorful world of my own!"

    voice audio.keitaro_vsu7_line3
    k "So that’s how it happened! I always wanted to know how you started!"

    show cg hunter8_5 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line4
    k "And oh, Hunter…! Are you drawing what I think you are?"

    show cg_fade at truecenter
    show fx_hunter6b at fx_pos with dissolve

    voice audio.keitaro_vsu7_line5
    k "This is the meteor shower we watched the other night… isn't it?"

    voice audio.hunter_vsu7_line7
    hu "Yes! It was so beautiful, and I wished it didn't have to end."

    voice audio.hunter_vsu7_line8
    hu "So, I put it on paper."

    voice audio.keitaro_vsu7_line6
    k "H-How do you draw like that, Hunter? It’s so realistic…"

    voice audio.hunter_vsu7_line9
    hu "Oh, it’s nowhere near done, Keitaro."

    voice audio.keitaro_vsu7_line7
    k "Are you joking? This is already amazing! "

    voice audio.hunter_vsu7_line10
    hu "Thank you for the compliment, Keitaro."

    voice audio.hunter_vsu7_line11
    hu "Drawing scenery like this is really relaxing!"

    voice audio.hunter_vsu7_line12
    hu "It's funny how I tend to love things that I never really see up close."

    hide cg_fade
    hide fx_hunter6b
    with dissolve

    show cg hunter8_6 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line8
    k "What do you mean, Hunter? "

    voice audio.hunter_vsu7_line13
    hu "Well, I was really curious about the outdoors when I was younger..."

    voice audio.hunter_vsu7_line14
    hu "Since my parents were always moving around from country to country because of their job… I'd usually just find myself inside different buildings, different houses, or different rooms all the time."

    show cg hunter8_7 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line9
    k "You mean… like literally all the time? You really never went out?"

    voice audio.hunter_vsu7_line15
    hu "Umm… Well, yes… "

    show cg hunter8_8 with Dissolve(0.25)
    voice audio.hunter_vsu7_line16
    hu "We never really settled in one place, so my parents would always ask me to stay indoors, knowing how unfamiliar I was with the new areas."

    voice audio.hunter_vsu7_line17
    hu "The only time I ever really got to go out was when it was time for us to fly to another place and move again."

    voice audio.hunter_vsu7_line18
    hu "It's why I never really made any friends growing up either…"

    show cg hunter8_9 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line10
    k "But what about school, Hunter?"

    voice audio.hunter_vsu7_line19
    hu "Well, my parents would have private tutors to come over and teach me."

    voice audio.keitaro_vsu7_line11
    k "But that means… you never experienced having classmates either…"

    show cg hunter8_10 with Dissolve(0.25)
    voice audio.hunter_vsu7_line20
    hu "Y-Yeah… But it’s okay! I’m pretty sure I learned everything a normal student needs to know!"

    voice audio.keitaro_vsu7_line12
    k "W-Well, since they’re always taking you with them, that must mean they've got some time to spend with you, right?"

    voice audio.hunter_vsu7_line21
    hu "Oh, no, not at all, Keitaro. They’re too busy for that. But they do hire people to take care of me while they’re away."

    show cg hunter8_11 with Dissolve(0.25)
    voice audio.hunter_vsu7_line22
    hu "But really... I'm just used to my parents being away and me being alone most of the time."

    $ shuffle_menu()
    $ working = False
    menu:
        hu "But really… I’m just used to my parents being away and me being alone most of the time.{fast}"
        "You won't be alone again.":
            $ working = True
            $ score_hunter += 2

            show cg hunter8_15 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line13d
            k "On the bright side, you finally have a lot of new friends here in Camp Buddy!"

            show cg hunter8_17 with Dissolve(0.25)
            voice audio.hunter_vsu7_line24cd
            hu "Haha! Yeah that’s right."

            voice audio.keitaro_vsu7_line15cd
            k "It’s also nice to know that you focus more on trying new things now than worrying about the things you missed out."

            show cg hunter8_19 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line16d
            k "But as long as I’m here, you’ll never feel alone again!"
        "At least now have a new home here.":
            $ working = True
            $ score_hunter += 1
            show cg hunter8_14 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line13c
            k "On the bright side, you finally have a new home with all of us in Camp Buddy!"

            show cg hunter8_17 with Dissolve(0.25)
            voice audio.hunter_vsu7_line24cd
            hu "Haha! Yeah that’s right."

            voice audio.keitaro_vsu7_line15cd
            k "It’s also nice to know that you focus more on trying new things now than worrying about the things you missed out."

            show cg hunter8_18 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line16c
            k "But as long as you’re here in Camp Buddy you’ll never feel alone!"
        "No wonder you're so shy.":
            $ working = True
            show cg hunter8_13 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line13b
            k "Oh, the reason you’re so shy all makes sense now, Hunter…"

            voice audio.hunter_vsu7_line23b
            hu "A-Ah... I guess it does…"

            show cg hunter8_16 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line14ab
            k "Considering how you grew up, I guess there really wasn’t a way for you to meet people or make friends…"
        "I feel so bad for you.":
            $ working = True
            $ score_hunter -= 1
            show cg hunter8_12 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line13a
            k "Hunter... I feel so bad that you had to go through all of that."

            voice audio.hunter_vsu7_line23a
            hu "A-Ah…"

            show cg hunter8_16 with Dissolve(0.25)
            voice audio.keitaro_vsu7_line14ab
            k "Considering how you grew up, I guess there really wasn’t a way for you to meet people or make friends…"

    show cg hunter8_20 with Dissolve(0.25)
    voice audio.hunter_vsu7_line25
    hu "Well, I didn’t really mind being alone back then, Keitaro. My hobbies were always there to keep me busy!"

    show cg hunter8_21 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line17
    k "I'll bet you could really go professional with those hobbies of yours, Hunter!"

    voice audio.hunter_vsu7_line26
    hu "Umm… I don’t think my parents would see art as a very ‘successful’ career choice, though."

    voice audio.keitaro_vsu7_line18
    k "Why not? You’re really good at it! Even I know you’ll be an art superstar someday!"

    show cg hunter8_22 with Dissolve(0.25)
    voice audio.hunter_vsu7_line27
    hu "Well, my parents are so business oriented. They’re always aiming for higher goals."

    voice audio.hunter_vsu7_line28
    hu "And me, being their only child... I know they have really high expectations for who I'll become in the future."

    show cg hunter8_23 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line19
    k "Do they have something else planned out for you, Hunter?"

    voice audio.hunter_vsu7_line29
    hu "Yeah, they want me to help out in the family business. They even bought me all the books and programs for me to understand what they do."

    show cg hunter8_24 with Dissolve(0.25)
    voice audio.hunter_vsu7_line30
    hu "It’s part of the reason they always took me out of the country with them. That way, I could learn with different tutors who’d teach me everything they wanted me to know about business management…"

    voice audio.keitaro_vsu7_line20
    k "Oh… Sounds like your parents really push you hard…"

    show cg hunter8_25 with Dissolve(0.25)
    voice audio.hunter_vsu7_line31
    hu "N-No, not at all, Keitaro, They’re very kind and loving… they’re just somewhat strict about the future they want for me."

    voice audio.hunter_vsu7_line32
    hu "The only thing that they had any trouble with is teaching me confidence… "

    voice audio.hunter_vsu7_line33
    hu "They were worried that I didn’t know how to speak or interact with people all that well because I was too shy or too timid."

    voice audio.hunter_vsu7_line34
    hu "Apparently, it’s not a good trait to have in business management."

    show cg hunter8_26 with Dissolve(0.25)
    voice audio.hunter_vsu7_line35
    hu "So, they sent me here to summer camp, hoping I would socialize and learn to speak better."

    voice audio.hunter_vsu7_line36
    hu "That and they also happened to have a business trip here this summer."

    show cg hunter8_27 with Dissolve(0.25)
    voice audio.keitaro_vsu7_line21
    k "I see... Well, it all worked out for you in the end, don’t you think? You’ve really learned how to open up with all of us!"

    show cg hunter8_28 with Dissolve(0.25)
    voice audio.hunter_vsu7_line37
    hu "Yes! And I’m really happy because, if it weren’t for them... I never would have met so many amazing people, especially you, Keitaro."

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
    play bgsound birds loop
    play music warm_touch loop

    show hunter_sleep at left3
    show hunter smile1 at left3
    show keitaro_sleep at right3
    show keitaro normal1 at right3
    voice audio.hunter_v_conjunction1d2
    hu "Anyway, I think I’m done with the piece~ Take a look, Keitaro."

    show cg_fade at truecenter
    show fx_hunter6b at fx_pos with dissolve
    voice audio.keitaro_v_amazed2
    k "Wow, Hunter! It looks so beautiful!"

    voice audio.keitaro_v_amazed4
    k "I can’t believe I actually watched you work on this!"

    voice audio.hunter_v_laugh2
    hu "It would’ve turned out much better if it was in color, though. It’s too bad I didn’t bring all my paints and colored pencils!"

    voice audio.keitaro_v_surprised6
    k "But for you to catch this moment so precisely with just pencils and paper... It really takes so much skill, Hunter!"

    voice audio.hunter_v_laugh1
    hu "Haha! Thank you again, Keitaro! I’m really glad you liked it!"

    hide cg_fade
    hide fx_hunter6b
    with dissolve

    show keitaro talking1 at right3
    voice audio.keitaro_v_hunter1
    k "Looks like that’s another piece to add to your collection, Hunter."

    show hunter laugh1 at left3
    voice audio.hunter_v_laugh4
    hu "Haha, yes. I plan to compile all of my drawings into one big portfolio~ I actually have some old ones back at home that contain my first ever drawings."

    show keitaro amazed1 at right3
    voice audio.keitaro_v_amazed2
    k "Wow, I would love to see that someday!"

    show hunter shy3 at left3
    voice audio.hunter_v_doubt2
    hu "I’m too embarrassed to show them to anyone. Those drawings were finished such a long time ago - They’re so different from what I can do now."

    show keitaro grin1 at right3
    voice audio.keitaro_v_surprised6
    k "I bet they’re still awesome, though! Besides, old works just prove how much you’ve improved over time!"

    play sound stomachgrowl
    show hunter worry1 at left3
    voice audio.hunter_v_surprised3c1
    hu "A-Ahh…"

    show keitaro talking1 at right3
    voice audio.keitaro_v_oh3
    k "Oh, looks like someone’s hungry~"

    show hunter worry2 at left3
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, we haven’t really had any breakfast this morning."

    show keitaro smile1 at right3
    voice audio.keitaro_v_hunter3c
    k "Want to get something to eat, Hunter? It’s almost lunchtime anyway."

    show hunter talking2 at left3
    voice audio.hunter_v_agree2d
    hu "Sure, Keitaro! I’d love that. "

    show keitaro talking1 at right3
    voice audio.keitaro_v_agree5a
    k "Alright! Let’s get dressed then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play bgsound messhall loop
    play music warm_touch loop

    show seto_camp at p9_1
    show seto normal1 at p9_1
    show felix_camp at p9_2
    show felix normal1 at p9_2
    show yoichi_camp at p9_3
    show yoichi talking1 at p9_3
    show hiro_camp at p9_4
    show hiro normal1 at p9_4
    show natsumi_camp at p9_5
    show natsumi normal1 at p9_5
    show hunter_camp at p9_7
    show hunter normal1 at p9_7
    show keitaro_camp at p9_8
    show keitaro normal1 at p9_8
    voice audio.yoichi_v_hey1
    yi "There you two dorks are!"

    show seto_camp at p7_1c
    show seto normal1 at p7_1c
    show felix_camp at p7_2c
    show felix normal1 at p7_2c
    show yoichi_camp at p7_3c
    show yoichi normal1 at p7_3c
    show hiro_camp at p7_4c
    show hiro normal1 at p7_4c
    show natsumi_camp at p7_5c
    show natsumi normal1 at p7_5c
    show hunter_camp at p7_6c
    show hunter normal1 at p7_6c
    show keitaro_camp at p7_7c
    show keitaro talking1 at p7_7c
    with move

    voice audio.keitaro_v_greeting1
    k "Hello, everyone!"

    show natsumi talking1 at p7_5c
    voice audio.natsumi_v_greeting2
    n "Hi, guys~ I was just about to fetch you two! "

    show hiro talking2 at p7_4c
    voice audio.hiro_v_celebrate1
    hi "And just in time too. Lunch just got served!"

    show hunter smile1 at p7_6c
    voice audio.hunter_v_greeting2
    hu "Hello too, Felix and Seto! Are you guys joining our table today?"

    show seto laugh2 at p7_1c
    voice audio.seto_v_laugh1d
    s "Haha, yeah~ We heard that Sir Goro changed his mind about expelling Keitaro, so we’re here to celebrate with you."

    show felix talking4 at p7_2c
    voice audio.felix_v_conjunction3a1
    f "We knew you couldn’t have been the one to pull that photo prank on Sir Goro, Keitaro. I’m so glad you were able to clear your name."

    show keitaro talking2 at p7_7c
    voice audio.keitaro_v_well1
    k "W-Well, I have these guys to thank for all that! "

    show seto sigh2 at p7_1c
    voice audio.seto_v_sigh1
    s "Tell me about it! I can’t believe you guys even had to squeeze that embarrassing story out of me."

    show seto talking3 at p7_1c
    voice audio.seto_v_conjunction1c
    s "Anyway, looks like everyone got busy today huh?"

    show yoichi playful1 at p7_3c
    voice audio.yoichi_v_hah1
    yi "Heh. Except for Twinkerbell and Frogboy. Those two are always busy getting it on with each other!"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p7_4c
    show hiro2 angry1 at p7_4c
    voice audio.hiro_v_rush4
    hi "*sigh* Come on, Wolfboy, you've been pulling that joke every single time. Come up with something new already!"

    show natsumi talking2 at p7_5c
    voice audio.natsumi_v_yoichi5
    n "And you didn’t exactly do any chores either, Yoichi."

    show yoichi angry3 at p7_3c
    voice audio.yoichi_v_whatever3
    yi "Blah blah blah, whatever, you dorks."

    show felix talking3 at p7_2c
    voice audio.felix_v_hunter2
    f "So, Hunter! What were you and Keitaro doing this morning?"

    show hunter worry1 at p7_6c
    voice audio.hunter_v_surprised2
    hu "oh! I was just sketching something and Keitaro kept me company until I finished."

    show natsumi laugh1 at p7_5c
    voice audio.natsumi_v_laugh2
    n "That sounds really nice and relaxing!"

    show yoichi annoyed1 at p7_3c
    voice audio.yoichi_v_doubt1
    yi "What the?! How come ya’ll get pissed when I don’t do any chores, but no one bats an eye when these two do the exact same thing?"

    hide hiro2_camp
    hide hiro2 angry1
    show hiro_camp at p7_4c
    show hiro angry1 at p7_4c
    voice audio.hiro_v_shush1
    hi "Shut up, Wolfboy! No one’s talking to you."

    show keitaro talking2 at p7_7c
    voice audio.keitaro_v_but2
    k "But Hunter is really good with art, guys!"
    k "You should show them what you drew when you get the chance, Hunter! It really is a great piece!"

    show felix talking1 at p7_2c
    voice audio.felix_v_oh1
    f "Oh, I would love to see that~!"

    show seto talking3 at p7_1c
    voice audio.seto_v_agree3a
    s "Me too!"

    show seto_camp at p10_1a
    show seto normal1 at p10_1a
    show felix_camp at p10_2a
    show felix normal1 at p10_2a
    show yoichi_camp at p10_3a
    show yoichi talking2 at p10_3a
    show hiro_camp at p10_4a
    show hiro normal1 at p10_4a
    show natsumi_camp at p10_5a
    show natsumi normal1 at p10_5a
    show hunter_camp at p10_6a
    show hunter normal1 at p10_6a
    show keitaro_camp at p10_7a
    show keitaro normal1 at p10_7a
    with move

    show eduard_camp at p10_9a
    show eduard sad4 at p10_9a
    show lee_camp at p10_10a
    show lee sad3 at p10_10a
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Psst, guys. Take a look at Four-eyes and Spaghetti-boy over there."

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p10_6a
    show hunter2 confused1 at p10_6a
    voice audio.hunter_v_confused1
    hu "Huh. Looks like Taiga’s not with them today."

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p10_5a
    show natsumi2 thinking1 at p10_5a
    voice audio.natsumi_v_thinking1
    n "Hmm… And judging from their faces, they don’t seem like they’re having a good day."

    show hiro playful2 at p10_4a
    voice audio.hiro_v_boastful3a
    hi "Heh. They’re probably down because their great overlord got busted. "

    show keitaro worry1 at p10_7a
    voice audio.keitaro_v_hiro5
    k "H-Hiro, don’t say that… Eduard and Lee didn’t do anything to help Taiga frame me… They didn’t even try to cover for him."

    voice audio.keitaro_v_unsure1
    k "M-Maybe we should go talk to them and invite them to our table?"

    show seto talking1 at p10_1a
    voice audio.seto_v_thinking2a
    s "I wouldn’t do that if I were you… I heard Taiga screaming at them from the cabin next door, even with my music on."

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at p10_7a
    show keitaro2 worry1 at p10_7a
    voice audio.keitaro_v_doubt1
    k "R-Really? W-Well… That does sound like something Taiga would do…"
    k "Did you hear what Taiga was angry about? "

    show seto talking6 at p10_1a
    voice audio.seto_v_disagree1b
    s "Beats me. The second he started screaming, I bolted out of there."

    show keitaro2 sad6 at p10_7a
    voice audio.keitaro_v_isee2
    k "I see…"

    hide eduard_camp
    hide eduard sad4
    hide lee_camp
    hide lee sad3
    with dissolve

    show seto_camp at p7_1c
    show seto normal1 at p7_1c
    show felix_camp at p7_2c
    show felix normal1 at p7_2c
    show yoichi_camp at p7_3c
    show yoichi normal1 at p7_3c
    show hiro_camp at p7_4c
    show hiro normal1 at p7_4c
    show natsumi2_camp at p7_5c
    show natsumi2 thinking1 at p7_5c
    show hunter2_camp at p7_6c
    show hunter2 thinking1 at p7_6c
    show keitaro2_camp at p7_7c
    show keitaro2 sad1 at p7_7c
    with move

    k "{i}(Taiga’s still probably too upset to come out now after all that’s happened…){/i}"
    k "{i}(And for him to lash out on Eduard and Lee like that… it’s no wonder they were upset… I hope everything turns out alright for them...){/i}"

    voice audio.keitaro_v_thinking5a
    k "I hope they settle things with Taiga soon…"

    show felix talking1 at p7_2c
    voice audio.felix_v_thinking1d
    f "Even after all the things Taiga did to you, you’re still worried about him… "

    show hiro talking2 at p7_4c
    voice audio.hiro_v_agree4e
    hi "Yeah, that’s what we told him after we figured out he decided to give Taiga a second chance."

    show seto annoyed2 at p7_1c
    voice audio.seto_v_doubt1b
    s "I gotta hand it to you, Keitaro. If I was in your shoes, I would’ve asked the scoutmasters to kick him out by now!"

    show felix sad1 at p7_2c
    voice audio.felix_v_thinking1c
    f "Me too… "

    show keitaro2 panic1 at p7_7c
    voice audio.keitaro_v_aah2
    k "Ah…"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p7_5c
    show natsumi talking1 at p7_5c
    voice audio.natsumi_v_conjunction1
    n "Anyway, guys! The scoutmasters asked me to tell you guys that we won’t be having any activities today!"

    show yoichi playful1 at p7_3c
    voice audio.yoichi_v_hah1
    yi "Hah! Now that’s more like it!"

    show seto amazed1 at p7_1c
    voice audio.seto_v_amazed1
    s "Cool! I’ll finally be able to finish my game!"

    show felix angry2 at p7_2c
    voice audio.felix_v_seto10
    f "S-Seto…! Don’t say that out loud, you don’t want the other scouts to hear you sneaked your video game into camp, do you?"

    show seto laugh2 at p7_1c
    voice audio.seto_v_oops1a
    s "Oops, hehe."

    show natsumi talking2 at p7_5c
    voice audio.natsumi_v_conjunction4
    n "Although… I did offer to do some chores, so we could be productive for the rest of the day."

    show yoichi confused3 at p7_3c
    voice audio.yoichi_v_question1c2
    yi "You did what?!"

    show natsumi talking4 at p7_5c
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Yoichi! I only offered to do chores myself, and it’s only a little cleanup at the scoutmaster’s office, anyway!"
    n "But you’re free to join me if you don’t have anything else to do!"

    show yoichi playful3 at p7_3c
    voice audio.yoichi_v_hah2
    yi "In your dreams, Mr. Perfect!"

    show hiro talking1 at p7_4c
    voice audio.hiro_v_well2
    hi "I guess I’ll go help Bro-Aiden clean things up back in the kitchen then."
    hi "He always gives me a treat whenever we finish chores, anyway! Last time it was ice cream with marshmallow toppings!"

    show yoichi talking2 at p7_3c
    voice audio.yoichi_v_agree8c2
    yi "Did you just say marshmallows? Then I’m coming with, Torch-head!"

    show hiro surprised1 at p7_4c
    voice audio.hiro_v_disagree1
    hi "No way! We're there to clean, not make an even bigger mess!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p7_6c
    show hunter talking2 at p7_6c
    voice audio.hunter_v_natsumi2
    hu "Oh, Natsumi! I don’t have anything else to do today! Can I help you out with your chores?"

    hide keitaro2_camp
    hide keitaro2 panic1
    show keitaro_camp at p7_7c
    show keitaro talking1 at p7_7c
    voice audio.keitaro_v_oh3
    k "I wanna help too! Hunter and I were just relaxing the whole morning, anyway~!"

    show natsumi laugh1 at p7_5c
    voice audio.natsumi_v_happy2b
    n "That’d be great, guys! Feel free to join in!"

    voice audio.natsumi_v_rush1
    n "Let's finish up our lunch first, so we can get going!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}As soon as we finished lunch, everyone went to do their respective chores.{/i}"
    k "{i}After everything that went on the past few days, it was really nice to see things settling down and going back to normal.{/i}"
    k "{i}…Except for Taiga.{/i}"
    k "{i}We didn’t see him all day, and judging from what I heard from Seto… it looks like he took everything that happened with Sir Goro really hard.{/i}"
    $ renpy.pause (1.0, hard=True)

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show natsumi_camp at left
    show natsumi talking1 at left
    show hunter_camp at center
    show hunter normal1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.natsumi_v_gratitude2
    n "Thanks for helping me clean the office again, you guys. I know I can always count on you both! "

    show hunter smile1 at center
    voice audio.hunter_v_response2
    hu "It’s our pleasure, Natsumi! We know how much you have on your hands, so we’d like to help you as much as we can."

    show natsumi compassion1 at left
    voice audio.natsumi_v_aww1
    n "Aww~ That’s really thoughtful of you, Hunter!"

    show keitaro thinking2 at right
    voice audio.keitaro_v_thinking5a
    k "That should be all your chores for today, right Natsumi? "

    show natsumi talking1 at left
    voice audio.natsumi_v_agree3a
    n "Yes, Keitaro. I think that was the last-"

    show natsumi surprised2 at left
    voice audio.natsumi_v_surprised1
    n "Oh, dear! I completely forgot about the laundry! I was supposed to stop the washing machine an hour ago!" with vpunch

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at right
    show keitaro2 smile1 at right
    voice audio.keitaro_v_laugh4
    k "Oops. Guess I spoke too soon."

    show natsumi thinking1 at left
    voice audio.natsumi_v_thinking1
    n "I just need to take the clothes out for now, alright?"

    show hunter talking1 at center
    voice audio.hunter_v_agree2b
    hu "Sure thing, Natsumi! We’ll finish things up here for you!"

    show natsumi talking1 at left
    voice audio.natsumi_v_gratitude1
    n "Thanks! I’ll be right back!"

    hide natsumi_camp
    hide natsumi talking1
    with dissolve

    show hunter_camp at left2
    show hunter laugh1 at left2
    show keitaro2_camp at right2
    show keitaro2 smile1 at right2
    with move

    voice audio.hunter_v_laugh2
    hu "Natsumi is just such a hard worker, isn’t he?"

    hide keitaro2_camp
    hide keitaro2 smile1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, he almost does as many chores here as Sir Aiden!"

    show hunter talking1 at left2
    voice audio.hunter_v_conjunction1b
    hu "Well, anyway, I think we’re done here with the office now!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree1
    k "Yeah! All clean and sparkly!"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_conjunction1c
    k "By the way, I just noticed it now… Sir Goro’s office seems to have a lot of decorative pictures, doesn’t it?"

    show hunter talking2 at left2
    voice audio.hunter_v_agree1b
    hu "Yes, and they’re actually paintings too!"

    show keitaro surprised2 at right2
    voice audio.keitaro_v_question4
    k "W-What?! Even that huge map and all those group pictures on his table?!"

    show hunter talking1 at left2
    voice audio.hunter_v_agree4b
    hu "Yes, Keitaro. They’re all canvas in oil."

    show keitaro amazed1 at right2
    voice audio.keitaro_v_amazed2
    k "Whoa! I was so sure they were pictures! Who knew Sir Goro was such a big fan of art too?"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at left2
    show hunter2 smile1 at left2
    voice audio.hunter_v_conjunction2b
    hu "I was surprised too. In fact, I'm kind of inspired to draw something again tonight!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, you did bring your sketchbook. Maybe you should draw something from here in the office too before we leave!"

    show hunter2 thinking2 at left2
    voice audio.hunter_v_thinking1
    hu "O-Or I could just wait until we’re back in the cabin. So I can draw in my comfort zone?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "That sounds nice, Hunter~ You're gonna fill up your sketchbook in no time!"

    hide hunter2_camp
    hide hunter2 thinking2
    show hunter_camp at left2
    show hunter laugh1 at left2
    voice audio.hunter_v_laugh2
    hu "Hehe, there’s actually only two blank pages left… I might ask Ms. Yuri to buy me a new one in case she goes out sometime soon."

    show hunter_camp at p5_1
    show hunter laugh1 at p5_1
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    with move

    play sound doorclose
    show yoshinori_camp at p5_3
    show yoshinori normal1 at p5_3
    show yuri_camp at p5_4
    show yuri talking2 at p5_4
    show goro_camp at p5_5
    show goro normal2 at p5_5
    with dissolve

    voice audio.yuri_v_goro2
    yu "Think about it, Dad. Why would Keitaro defend Taiga like that for no reason at all?"

    show goro confused3 at p5_5
    voice audio.goro_v_thinking1b
    g "I'm just trying to get my head around it, Yuri. But maybe you're right... maybe that Akatora boy will improve thanks to—"

    show yoshinori talking2 at p5_3
    voice audio.yoshinori_v_surprised1a
    yo "O-Oh! You two!"

    show goro confused2 at p5_5
    voice audio.goro_v_confused3b
    g "What are you two doing in the office? Don't tell me you've changed your mind, Mr. Naga—"

    show yuri angry2 at p5_4
    voice audio.yuri_v_hmph1c
    yu "Ahem?! "

    hide goro_camp
    hide goro confused2
    show goro2_camp at p5_5
    show goro2 confused2 at p5_5
    voice audio.goro_v_apology2a
    g "I'm sorry. I mean, what is your business here, you two?"

    show yoshinori talking2 at p5_3
    voice audio.yoshinori_v_goro2
    yo "Ah, Sir Goro! I do recall Natsumi offering to clean up your office this morning since we didn’t have any activities today."
    yo "Although, why are you two here instead of him?"

    show hunter worry1 at p5_1
    voice audio.hunter_v_apology6a5
    hu "A-Ah! Sorry for the intrusion, sir! Natsumi was with us a while ago, but left to stop the washing machines and fetch the laundry."

    hide goro2_camp
    hide goro2 confused2
    show goro_camp at p5_5
    show goro talking8 at p5_5
    voice audio.goro_v_agree1c
    g "I see."

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_goro2
    k "We’ve just finished, though, sir! We’ll leave immediately. "

    show hunter talking1 at p5_1
    voice audio.hunter_v_agree1b
    hu "R-Right."

    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show keitaro_camp at p5_5
    show keitaro normal2 at p5_5
    show yoshinori_camp at p5_1
    show yoshinori talking1 at p5_1
    show yuri_camp at p5_2
    show yuri normal1 at p5_2
    show goro_camp at p5_3
    show goro normal1 at p5_3
    with move

    play sound bookdrop
    voice audio.yoshinori_v_hunter3
    yo "Oh, Hunter! You dropped something."

    show goro_camp at p5_2
    show goro confused3 at p5_2
    show yuri_camp at p5_3
    show yuri normal1 at p5_3
    with move

    voice audio.goro_v_thinking2a
    g "These illustrations… Are you the one responsible for these?"

    show hunter worry2 at p5_4
    voice audio.hunter_v_yessir1b2
    hu "A-Ah, yes, sir… It’s kind of a hobby of mine."

    show yuri surprised1 at p5_3
    voice audio.yuri_v_surprised1b
    yu "Oh, haven’t I mentioned Hunter’s artistic talents? He’s really quite gifted!"

    show yuri laugh2 at p5_3
    voice audio.yuri_v_giggle2
    yu "Hehe~ He even lets me request some pieces from him from time to time."

    show yoshinori surprised3 at p5_1
    voice audio.yoshinori_v_surprised2b
    yo "A-Ah… S-So, H-Hunter made those drawings because of your… "

    show yoshinori awkward1 at p5_1
    yo "N-Nevermind…"

    hide goro_camp
    hide goro confused3
    show goro2_camp at p5_2
    show goro2 talking5 at p5_2
    voice audio.goro_v_amazed2a
    g "Extraordinary!"

    show yoshinori surprised3 at p5_1
    show yuri surprised2 at p5_3
    voice audio.yoshinori_v_confused4a
    yo "H-Huh...?"

    show goro2 talking6 at p5_2
    voice audio.goro_v_amazed2a
    g "I didn’t know we had a scout who could illustrate like this! "

    show yuri thinking1 at p5_3
    voice audio.yuri_v_unimpressed1
    yu "You know you should pay more attention to your scouts, Dad~"

    hide goro2_camp
    hide goro2 talking6
    show goro_camp at p5_2
    show goro talking3 at p5_2
    voice audio.goro_v_yuri3
    g "Yuri, you never told me either."
    g "I just value that someone can create something like this. It's a wonderful talent to behold, after all."

    show yuri talking2 at p5_3
    voice audio.yuri_v_thinking2
    yu "Is that why you sent me to art and writing class back then, Dad?"

    show goro talking7 at p5_2
    voice audio.goro_v_ignored2
    g "Ahem…"

    hide goro_camp
    hide goro talking7
    show goro2_camp at p5_2
    show goro2 talking8 at p5_2
    voice audio.goro_v_conjunction1b
    g "At any rate, what school did you go to, Mr. Springfield? Your art teacher must be exceptional to be able to mold you into crafting works like these!"

    show hunter surprised1 at p5_4
    voice audio.hunter_v_surprised1
    hu "O-Oh no, sir. I didn’t go to any art school or have anyone to teach me… It’s just a little hobby of mine… "
    hu "B-But I am glad to see you like my drawings! It’s a real honor coming from you, sir!"

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at p5_2
    show goro surprised4 at p5_2
    voice audio.goro_v_angry1b
    g "What? You're actually able to draw like this as a hobby?"

    show yuri talking3 at p5_3
    voice audio.yuri_v_conjunction5a
    yu "I think you guys are missing the most important thing here: Hunter simply loves what he does and has a lot of passion for it."
    yu "That’s not to mention all the time he’s spent polishing his skill…"

    show goro confused2 at p5_2
    voice audio.goro_v_thinking2a
    g "Hmm… Interesting… "
    g "Keep this up, Mr. Springfield. We could use someone with your potential here soon."

    show hunter smile1 at p5_4
    voice audio.hunter_v_gratitude1
    hu "T-Thank you, Sir Goro!"

    hide goro_camp
    hide goro confused2
    show goro2_camp at p5_2
    show goro2 talking5 at p5_2
    voice audio.goro_v_goodbye1d
    g "Now, if you'll excuse us, we have a few matters to discuss. So, please see yourselves out for the moment, boys."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide keitaro_camp
    hide keitaro talking2
    hide hunter_camp
    hide hunter smile1
    with dissolve

    show yoshinori_camp at left
    show yoshinori thinking1 at left
    show goro2_camp at center
    show goro2 normal1 at center
    show yuri_camp at right
    show yuri normal1 at right
    with move

    voice audio.yoshinori_v_thinking1
    yo "It’s been a while since I’ve seen you compliment a camper like that, sir."

    hide goro2_camp
    hide goro2 normal1
    show goro_camp at center
    show goro confused1 at center
    g "..."
    g "I’m just acting according to the feedback you've given me."

    show goro talking9 at center
    voice audio.goro_v_request2
    g "Please go and get Aiden for now. I have something I want to discuss with you all."

    show yoshinori talking2 at left
    voice audio.yoshinori_v_agree5b1
    yo "R-Right. Of course, sir."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal2 at p5_4
    show hiro2_camp at p5_5
    show hiro2 tired1 at p5_5
    voice audio.hiro_v_yawn1d
    hi "*yawn* I’m really tired… "

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_unsure1b
    n "Well, you were helping in the kitchen for almost the entire day, Hiro… It’s only natural to feel a little sleepy now."
    n "Although, it looks like you are finished with all your chores. If you want, you can sleep early tonight."

    show hiro2 tired2 at p5_5
    voice audio.hiro_v_thinking3a
    hi "Hnnn… I guess that sounds good. Wolfboy just kept bugging me and Sir Aiden the whole time we were cleaning up the kitchen this afternoon!"

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_hey1
    yi "Hey! You should be thankful I was helping!"

    hide hiro2_camp
    hide hiro2 tired2
    show hiro_camp at p5_5
    show hiro talking1 at p5_5
    voice audio.hiro_v_conjunction1
    hi "Anyway, how did your office-cleaning go, you three?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_conjunction2a
    n "Actually, I had to leave Keitaro and Hunter midway because I forgot to finish laundry!"

    show hunter talking3 at p5_1
    voice audio.hunter_v_compassion1b
    hu "Don’t worry, Natsumi! It was only a little dusting left by that time anyway."

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh, Hunter! We should tell them about what the scoutmasters said about your drawing!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_agree4b
    hu "Oh yeah. Sir Goro saw my sketchbook and he really liked my drawings…!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree2
    k "He couldn’t believe that Hunter learned it all by himself too! We were both so surprised how much Sir Goro likes art!"

    show hiro talking1 at p5_5
    voice audio.hiro_v_panic1
    hi "What? I don’t believe it."

    show yoichi talking4 at p5_4
    voice audio.yoichi_v_yeah1
    yi "Yeah, I never thought that old geezer could be that nice to anyone."

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_well1
    k "Well, I was there too. And I’m telling you guys, Sir Goro really did praise Hunter’s drawings."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_thinking1
    n "Hmm… If you think about it, Sir Goro started to change over the past few days ever since he reconsidered Keitaro's expulsion."
    n "And he even agreed to Keitaro’s terms and let Taiga stay in camp!"

    show yoichi playful1 at p5_4
    voice audio.yoichi_v_hah1
    yi "Ha! I bet the old geezer hit his head on a rock really hard and it knocked the douchebag-ness right out of his system!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_5
    show hiro2 pout2 at p5_5
    voice audio.hiro_v_hmph1
    hi "S-Sometimes I wonder why I ever almost believe whatever you’re saying…"

    hide hunter_camp
    hide hunter smile1
    show hunter2_camp at p5_1
    show hunter2 smile1 at p5_1
    voice audio.hunter_v_conjunction2c
    hu "To be honest, I think Ms. Yuri contributed a lot to her father’s change of heart… Sir Goro has his own problems and issues to deal with too, after all."

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_3
    show natsumi talking4 at p5_3
    voice audio.natsumi_v_conjunction1
    n "Either way, let’s just be happy that Sir Goro is changing for the better."

    play sound doorknock

    show hunter2_camp at p7_3c
    show hunter2 surprised1 at p7_3c
    show keitaro_camp at p7_4c
    show keitaro surprised1 at p7_4c
    show natsumi_camp at p7_5c
    show natsumi surprised1 at p7_5c
    show yoichi_camp at p7_6c
    show yoichi normal2 at p7_6c
    show hiro2_camp at p7_7c
    show hiro2 annoyed1 at p7_7c
    with move

    show lee_camp at p7_1c
    show lee sad1 at p7_1c
    show eduard_camp at p7_2c
    show eduard sad1 at p7_2c
    with dissolve

    voice audio.eduard_v_thinking2c
    e "Ummm… Hello."

    hide yoichi_camp
    hide yoichi normal2
    show yoichi2_camp at p7_6c
    show yoichi2 confused3 at p7_6c
    voice audio.yoichi_v_confused1
    yi "Huh? What are you idiots doing here?"

    show lee thinking1 at p7_1c
    voice audio.lee_v_greeting2
    l "U-Umm… Greetings! We come in peace!"

    show eduard angry1 at p7_2c
    voice audio.eduard_v_lee4
    e "L-Lee! I told you not to be awkward! You sound like an alien!"

    show lee talking2 at p7_1c
    voice audio.lee_v_but1a1
    l "B-But this is how I talk normally!"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p7_6c
    show yoichi angry1 at p7_6c
    voice audio.yoichi_v_doubt1
    yi "If you dorks are here again to cause trouble, then back off!"

    show lee talking3 at p7_1c
    voice audio.lee_v_request1
    l "N-No! We’re just here to talk to your leader and chief of staff, also known as the one called Keitaro Nagame of Cabin One."

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh, you’re hopeless."

    voice audio.eduard_v_conjunction2b
    e "Look, we don’t mean any harm. We’re just here to ask for a favor… I-If that’s okay…"

    hide hiro2_camp
    hide hiro2 annoyed1
    show hiro_camp at p7_7c
    show hiro angry4 at p7_7c
    voice audio.hiro_v_angry3
    hi "You have some nerve to come in here and just ask for a favor! After what your leader did to us!"

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "We assure you, our intentions are completely free of hostility!"
    l "If anything, we’re here to request a peace treaty with you people."

    hide hiro_camp
    hide hiro angry4
    show hiro2_camp at p7_7c
    show hiro2 annoyed2 at p7_7c
    voice audio.hiro_v_unimpressed2
    hi "You think we’d believe you guys after everything that’s happened? I bet you’re just accomplices to whatever Taiga is scheming right now."

    show eduard worry2 at p7_2c
    voice audio.eduard_v_comeon
    e "Come on, guys! We helped you out in your little investigation!"

    show hunter2 confused2 at p7_3c
    voice audio.hunter_v_suspicious2
    hu "Hmmm… They did tell us the truth the other day…"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p7_7c
    show hiro angry1 at p7_7c
    voice audio.hiro_v_sarcastic1
    hi "How can we be sure that you guys aren’t doing Taiga’s bidding as we speak?!"
    hi "I’m one-hundred percent sure that, ever since Keitaro showed Taiga mercy, he’s started plotting his revenge against him!"

    show hiro angry5 at p7_7c
    voice audio.hiro_v_boastful3b
    hi "And I’m two-hundred percent sure that’s what these two are here to do right now!"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_question1
    e "Hello? How can we be scheming with Taiga if he locked us out of our cabin?"

    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_confused2
    k "What…? Taiga locked you out of your cabin…? Is that why you guys looked so upset?"

    hide hunter2_camp
    hide hunter2 confused2
    show hunter_camp at p7_3c
    show hunter talking2 at p7_3c
    voice audio.hunter_v_conjunction4b1
    hu "Well… Seto did say that he heard them arguing before…"

    show eduard worry2 at p7_2c
    voice audio.eduard_v_request1d
    e "That’s why we’re hoping you guys would listen to us so we can explain better!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p7_5c
    show natsumi2 thinking1 at p7_5c
    voice audio.natsumi_v_doubt3
    n "Maybe they’re really telling the truth, guys…? "

    voice audio.natsumi_v_denial3c
    n "I mean, do we really have any proof they had anything to do with the photo in the first place…?"

    show yoichi annoyed1 at p7_6c
    voice audio.yoichi_v_teasing3
    yi "I’m watching you two closely. You got that?! One wrong move and I’ll beat you two to a pulp!"

    show lee talking2 at p7_1c
    voice audio.lee_v_gratitude2
    l "T-Thank you. We guarantee you our motives are benevolent."

    show eduard shy2 at p7_2c
    voice audio.eduard_v_conjunction2b
    e "So, yeah~ Like I said a while ago… we’re actually here to ask you guys a favor…"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p7_6c
    show yoichi2 annoyed1 at p7_6c
    voice audio.yoichi_v_confused1
    yi "Huh? After all the trouble your sad excuse of a leader got us in, you’d dare to ask us a favor?"

    show eduard sad4 at p7_2c
    voice audio.eduard_v_agree2a
    e "I get that you’re all still mad about that… But we’re telling you, we’re just as disappointed..!"

    show lee sad3 at p7_1c
    voice audio.lee_v_thinking2b
    l "Taiga was distressed that we’ve spread information about Sir Goro’s photograph to all of you…"

    show eduard sad4 at p7_2c
    voice audio.eduard_v_denial2
    e "He said that we helped you bust him for that camera issue thingy!"
    e "I mean, like, we didn’t sell him out!"

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_sigh2
    e "We didn’t even know what he was doing in the first place! If we did, we’d even try and cover for him..!"
    e "When he found out about that… he locked us out of our cabin…"

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh3
    l "And what hurts more is that he’s now saying we’re no longer his friends…"

    show hunter sad1 at p7_3c
    voice audio.hunter_v_confused1
    hu "Huh…? Why would he say something like that…?"

    show hiro confused1 at p7_7c
    voice audio.hiro_v_agree4a
    hi "Yeah… I don't get why you guys are friends with him in the first place…"

    show lee talking2 at p7_1c
    voice audio.lee_v_thinking2b
    l "You see, our leader, Taiga, wasn’t at all like this when we first engaged in companionship with him."

    show lee sad4 at p7_1d

    l "Something about him has changed. He’s no longer the same Taiga that we’ve adored and respected..."
    l "It’s quite the complex narrative, really… It might take a while to properly explain."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p7_6c
    show yoichi tired3 at p7_6c
    voice audio.yoichi_v_goodbye3
    yi "OKAY. BYE."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 talking2 at p7_4c
    voice audio.keitaro_v_yoichi2
    k "Y-Yoichi! I think we should at least give them a bit of our time. I mean, maybe we can actually learn more about what really happened to Taiga before all this."

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at p7_3c
    show hunter2 talking2 at p7_3c
    voice audio.hunter_v_agree4b
    hu "Yeah, I’d also like to find out why he’s so angry with Keitaro… And everyone else for that matter…"

    hide yoichi_camp
    hide yoichi tired3
    show yoichi2_camp at p7_6c
    show yoichi2 angry3 at p7_6c
    voice audio.yoichi_v_agree3b
    yi "UGH. Fine…"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p7_4c
    show keitaro talking1 at p7_4c
    voice audio.keitaro_v_dontworry1
    k "Don’t worry. We’re here to listen!"

    show eduard compassion1 at p7_2c
    e "..."

    show lee compassion1 at p7_1c
    l "..."

    show lee talking2 at p7_1c
    voice audio.lee_v_agree3d2
    l "Alright. I assume that you all have the adequate time to listen to my complete and detailed narrative."

    voice audio.lee_v_conjunction2b
    l "On the day that I arrived in this outdoor complex, I initiated to disclose all my characteristics, accolades and educational background as scheduled to me by our superior, who is named Scout—"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p7_6c
    show yoichi angry1 at p7_6c
    voice audio.yoichi_v_hey2
    yi "OKAY, WAIT! HOLD UP!"
    yi "Can’t you talk like a normal person? I can’t understand a single word you’re saying with all these mumbo jumbo words flapping out of your mouth."

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh… He’s always like this when he’s nervous."

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p7_5c
    show natsumi shy2 at p7_5c
    voice audio.natsumi_v_lee3
    n "Just relax, Lee."

    show lee surprised1 at p7_1c
    voice audio.lee_v_confused3
    l "Y-You mean talk less like an intellectual…?"

    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_well1
    k "W-Well, just talk normally! No need to extend your sentences or add any unnecessary jargon. "

    show hiro annoyed2 at p7_7c
    voice audio.hiro_v_thinking1
    hi "Okay, now you’re starting to sound like him, Keitaro."

    show lee talking2 at p7_1c
    voice audio.lee_v_response2a
    l "R-Right… Okay, I will endeavor— I mean, I will try."

    show lee thinking1 at p7_1c
    voice audio.lee_v_thinking2
    l "So, umm… As I was saying, when I first arrived at this establishment, I introduced myself, like Scoutmaster Yoshi said…"
    l "I memorized and rehearsed a script before I came, and I have to say, that I presented myself quite adequately and professionally!"

    show lee relief2 at p7_1c
    voice audio.lee_v_conjunction2c
    l "Everybody applauded at my amazing introduction and awarded me for best thesis and presentation!"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at p7_7c
    show hiro2 angry1 at p7_7c
    voice audio.hiro_v_wait1
    hi "Okay, wait. Now you’re just messing with us! Why the hell would you be presenting a thesis to everyone who's meeting you for the first time?!"
    hi "Aren’t those the project-thingies you’re supposed to write in school? "

    show lee confident3 at p7_1c
    voice audio.lee_v_conjunction2a
    l "I think you’ve got it confused. The word ‘thesis’ is very versatile. It generally means, 'a statement or theory that is put forward as a premise to be maintained or proved' – in layman’s terms: an argument."
    l "And I’m proving and defending myself as a candidate worthy of this camp."

    show yoichi annoyed4 at p7_6c
    voice audio.yoichi_v_annoyed5b2
    yi "I’m getting a headache… "

    show natsumi sigh2 at p7_5c
    voice audio.natsumi_v_sigh2
    n "I’m pretty confused as well…"

    show eduard angry1 at p7_2c
    voice audio.eduard_v_lee4
    e "Lee! Come on! Stop fooling around!"

    show eduard annoyed3 at p7_2c
    voice audio.eduard_v_suspicious2
    e "And that’s not what happened either! When you finished introducing yourself, everybody was just confused and quiet because nobody understood a word you said!"
    e "It’s just like now!"

    show lee angry1 at p7_1c
    voice audio.lee_v_hmph1a3
    l "Hngh! F-Fine! "
    l "I was just adding some spice to my tale since... it’s actually a very unflattering story…"

    show hiro2 sad2 at p7_7c
    voice audio.hiro_v_request5
    hi "Just talk casually so it’ll be easier for all of us, please?!"

    show lee thinking1 at p7_1c
    voice audio.lee_v_conjunction2c
    l "Well, Eduard was right about one thing… There was no applause… In fact, it was the complete opposite."
    l "After a long moment of silence, everyone just laughed at me because of all the big words I used…"

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh3
    l "With such a bad introduction, I was very much avoided and labeled as a \"nerd\". Nobody wanted to be friends with me because I was too complex."

    show lee sigh1 at p7_1c
    l "It didn't take long for people to just start calling me names and bullying me to no end."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p7_4c
    show keitaro2 worry1 at p7_4c
    voice audio.keitaro_v_sympathy3
    k "That… sounds horrible… "

    show natsumi confused2 at p7_5c
    voice audio.natsumi_v_confused2a
    n "I don't understand. The scoutmasters managed to keep watch all over the camp. How could something like this just slip past them?"

    show eduard annoyed1 at p7_2c
    voice audio.eduard_v_request1c
    e "You wanna try and pin this on the scoutmasters? Please. This kind of thing happens everywhere, with or without them keeping an eye on things. "
    e "Even I was picked on for being too feminine…"

    show hunter2 thinking1 at p7_3c
    voice audio.hunter_v_thinking1
    hu "But how did you two end up being friends with someone like Taiga then…? "

    show lee worry2 at p7_1c
    voice audio.lee_v_conjunction2a
    l "Like we stated a while ago, Taiga wasn’t always like this."

    show lee talking2 at p7_1c
    voice audio.lee_v_conjunction1b
    l "One day, Eduard was getting picked on, like the daily routine it was…"
    l "And that’s when we met Taiga… He stood up for Eduard and fought all his bullies off!"

    show eduard laugh1 at p7_2c
    voice audio.eduard_v_celebrate1
    e "It was just such a miracle! I was gonna cry so hard until my knight in shining armor, my hero – Taiga – arrived!"

    show eduard confident2 at p7_2c
    voice audio.eduard_v_celebrate10b
    e "He came in and beat the snot out of those bullies like it was nothing!"
    e "And I’ll never forget the words that he said: “How dare you bully someone just because of who they are?!”"

    show lee talking1 at p7_1c
    voice audio.lee_v_agree2a
    l "That’s true! I was there to witness it all! My eyes were in awe at how bravely Taiga stood up for Eduard the way he did."
    l "When the bullies came for me next, I thought to myself, \"Maybe I could be like Taiga and fight back too!\""

    show lee worry2 at p7_1c
    voice audio.lee_v_but1a2
    l "But… things only ended in reverse, and they beat me up instead…"
    l "I… was devastated. Even though I believed in myself, tried to become like my hero… they all proved I was nothing close to him."

    show lee sad4 at p7_1c
    voice audio.lee_v_sigh3
    l "And that’s when Taiga approached me and gave me a tap on the shoulder… He told me I had “guts” for telling my bullies off like I did."

    show lee sad2 at p7_1c
    voice audio.lee_v_but1a4
    l "But he also told me that just barking like a dog wouldn’t get me anywhere… I needed to learn how to use my smarts to fight back!"
    l "And ever since then, he's protected me and made sure I grew as a person under his wing."

    show hunter2 confused1 at p7_3c
    voice audio.hunter_v_suspicious2
    hu "That doesn’t exactly sound like the Taiga we know…"

    show hiro2 confused1 at p7_7c
    voice audio.hiro_v_agree4a
    hi "Yeah… What the heck happened to him?!"

    show lee talking3 at p7_1c
    voice audio.lee_v_conjunction3b1
    l "Actually… When Taiga joined, he wasn’t anything like he is now…"
    l "He was kind of like you, Keitaro."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p7_4c
    show keitaro confused3 at p7_4c
    voice audio.keitaro_v_surprised7
    k "Eh? He was like me…? What do you mean?"

    show lee talking2 at p7_1c
    voice audio.lee_v_conjunction2b
    l "Well, he was just really friendly and kind… Even cheerful most of the time!"
    l "I thought Natsumi and Yoichi would have told you this! They used to be roommates, after all!"

    hide natsumi_camp
    hide natsumi confused2
    show natsumi2_camp at p7_5c
    show natsumi2 thinking1 at p7_5c
    voice audio.natsumi_v_thinking1
    n "We did tell them what we knew about Taiga… But to be honest, I didn’t get to know Taiga well enough to understand why he’d end up doing these things…"

    show natsumi2 talking2 at p7_5c
    n "Over the last few years, I’ve only been focusing on helping the scoutmasters however I could. I didn’t really make friends with the other campers until this year."

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p7_6c
    show yoichi2 talking3 at p7_6c
    voice audio.yoichi_v_agree9a1
    yi "Yeah. It was pretty much like that for me too… except for the helping part."
    yi "It was only when Frogboy joined the camp that I started really getting to know people around me."

    show eduard relief3 at p7_2c
    voice audio.eduard_v_conjunction1a
    e "Well, you guys obviously missed out on a lot about Taiga. After he defended us from those bullies, Taiga really became our hero."
    e "But that made him some enemies too… Which led to that dreadful event last year…"

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at p7_4c
    show keitaro2 sad2 at p7_4c
    voice audio.keitaro_v_well1
    k "Well… I’ve heard the story from Natsumi and Yoichi..."
    k "I remember Natsumi told us that Taiga was exposed as a cheater during last year’s event which ended up in a serious fistfight… "

    show natsumi2 confused2 at p7_5c
    voice audio.natsumi_v_confused2b
    n "I still don’t understand what Taiga’s motives were for doing that… It doesn’t make sense that he’d go that far just for our team to win that prize…"

    show yoichi2 talking1 at p7_6c
    voice audio.yoichi_v_thinking3
    yi "Well, he did have a ton of guys who hated him before that based on Four-eyes and Spaghetti-boy’s stories. "

    show keitaro2 confused1 at p7_4c
    k "I really want to know what happened from Taiga’s point of view."

    show keitaro2 thinking3 at p7_4c
    voice audio.keitaro_v_thinking2
    k "It’s not fair to just listen to what one side has to say."

    show eduard talking3 at p7_2c
    voice audio.eduard_v_conjunction1a
    e "Lee and I promised Taiga that we wouldn’t let anyone know about it…but I think it would help him if you guys did."
    e "He just wants to be understood and accepted after all…"

    show hiro2 confused2 at p7_7c
    voice audio.hiro_v_thinking3a
    hi "Is there something we still don’t know about Taiga?"

    show eduard talking2 at p7_2c
    voice audio.eduard_v_conjunction3a
    e "Well… Taiga was really just a victim. At least if we’re talking about what happened last year."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p7_5c
    show natsumi confused3 at p7_5c
    voice audio.natsumi_v_confused1b
    n "How is that so...? All of the campers were convinced of Taiga’s mishaps back then…"

    show lee thinking2 at p7_1c
    voice audio.lee_v_conjunction2a
    l "Well.. if you think about it, why did Scoutmaster Yoshi not take direct action to rebuke Taiga last year if he really was responsible for that scandal?"

    hide natsumi_camp
    hide natsumi confused3
    show natsumi2_camp at p7_5c
    show natsumi2 talking4 at p7_5c
    voice audio.natsumi_v_thinking1
    n "Now that you mention it… If Taiga really was the one making trouble in the camp, Scoutmaster Yoshi would’ve done something about him…"

    show eduard compassion2 at p7_2c
    voice audio.eduard_v_conjunction2a
    e "As I’ve said before, Taiga had made some enemies while defending Lee and I from our bullies…"
    e "And that brings us to the time of the first sports competition. Remember how the five of us were in a group, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p7_5c
    show natsumi talking4 at p7_5c
    voice audio.natsumi_v_agree3a
    n "Yeah. We were teammates with Taiga, Yoichi, and Lee. Taiga wanted our team to win so much, but then we didn’t even get to compete because we won by default..."

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p7_6c
    show yoichi playful3 at p7_6c
    voice audio.yoichi_v_hah1
    yi "Heh. Then it turned out that the guy actually threatened and even beat up one of the members of the team we were up against. "

    show lee tired2 at p7_1c
    voice audio.lee_v_disagree3b
    l "That’s where everyone was wrong…"
    l "While it’s correct that Taiga did want to win the prize, he did not perpetrate the crimes he was accused of."

    show natsumi confused4 at p7_5c
    voice audio.natsumi_v_doubt1
    n "R-Really? But everyone was so sure it was Taiga…"

    show eduard angry3 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "That’s just it! They were so mean! They convinced everyone that it was Taiga, when he didn’t do anything wrong!"
    e "Those jerks even beat up their own teammate, and made it look like Taiga was the one who did it by forcing that poor guy to lie and say it was Taiga who did it to him!"

    show hiro2 confused1 at p7_7c
    voice audio.hiro_v_doubt4
    hi "Are you sure it really wasn’t Taiga? It seems like something he would do…"

    show eduard annoyed3 at p7_2c
    voice audio.eduard_v_annoyed5b
    e "Ugh, no way! He would never hurt someone who didn’t deserve it! Back then, at least…"

    show lee angry2 at p7_1c
    voice audio.lee_v_conjunction1b
    l "Anyways! To continue our story, everyone assumed that Taiga had cheated to win, and his enemies used that as yet another excuse to physically assault Taiga."
    l "We tried to defend Taiga back then, but unfortunately, they overpowered us with their brute strength."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p7_3c
    show hunter surprised2 at p7_3c
    voice audio.hunter_v_question3a1
    hu "They attacked you both too?! That’s awful..!"

    show eduard sigh2 at p7_2c
    voice audio.eduard_v_agree6b
    e "I know, right?! And then Taiga - bless him - tried to fight back, but that just made it worse. He accidentally really hurt one of those jerks!"

    show eduard angry2 at p7_2c
    e "They deserved it, but it was too late for Taiga at that point. Sir Goro was there and, oh my god did he start flipping out!"

    show yoichi confused1 at p7_6c
    voice audio.yoichi_v_agree9c
    yi "Oh, yeah… I kinda remember the old man raging and yelling that day. It was way worse than he was at the beach, too."

    show lee talking3 at p7_1c
    voice audio.lee_v_agree1c
    l "Indeed. And to make matters worse, Sir Goro was hosting some visitors from the surrounding city, who were quick to spread the incident throughout the town."

    show eduard annoyed2 at p7_2c
    voice audio.eduard_v_sad3
    e "Before we knew it, people were leaving the camp left and right…"

    show eduard angry4 at p7_2c
    e "And then it seemed like the ones who were left blamed every bad thing that happened on Taiga! Like he was the one who messed everything up!"

    show lee sigh2 at p7_1c
    voice audio.lee_v_sigh2
    l "We would constantly discover Taiga bandaged up and beaten, his body covered in marks and wounds.... "

    show lee sad3 at p7_1c
    l "We were certain that those bullies were assaulting him clandestinely, but he refused to allow us to inform the scoutmasters..."

    hide hunter_camp
    hide hunter surprised2
    show hunter2_camp at p7_3c
    show hunter2 sad6 at p7_3c
    voice audio.hunter_v_sad3
    hu "Poor Taiga… I had no idea that had all happened…"

    show keitaro2 thinking2 at p7_4c
    voice audio.keitaro_v_sympathy2
    k "Did nobody do anything to help him…?"

    show lee tired4 at p7_1c
    voice audio.lee_v_sad3a2
    l "Unfortunately, these antagonists were quite clever. They were rarely present at the same time as the scoutmasters, and therefore were never caught."
    l "One time, finally, when we were attacked alongside Taiga, Scoutmaster Yoshinori was able to finally witness the assault."

    show lee talking3 at p7_1c
    voice audio.lee_v_thinking2
    l "He immediately evicted the perpetrators, and apologized to Taiga for believing him to have committed the prior crimes."

    hide hunter2_camp
    hide hunter2 sad6
    show hunter_camp at p7_3c
    show hunter surprised3 at p7_3c
    voice audio.hunter_v_surprised1
    hu "So that’s why Scoutmaster Yoshi is so lenient with Taiga… He knew the truth?"

    show eduard talking2 at p7_2c
    voice audio.eduard_v_agree2b
    e "Yeah! We were there when he encouraged Taiga to get up and move past his bullies. Scoutmaster Yoshi saw that Taiga sincerely wanted to be a better person…"

    show lee talking1 at p7_1c
    voice audio.lee_v_conjunction2c
    l "It seemed that Scoutmaster Yoshinori would not allow Taiga to continue staying in the camp."
    l "He even forbade him from joining again at first, in order to spare him from the threat of the aggressors for his own good."

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_agree5b
    e "But Taiga begged Scoutmaster Yoshi for one more chance, begging to let him enlist again for the next summer…"

    show lee compassion1 at p7_1c
    voice audio.lee_v_compassion2b
    l "We promised to come with him and help however we could…"

    show eduard sigh2 at p7_2c
    voice audio.eduard_v_sigh2
    e "I thought this year would be different, and Taiga would get a fresh start, but things turned out so differently… Taiga’s behavior started to change, and he became how he is now…"
    e "And now, seeing Taiga like this… We couldn’t help but worry about him…"

    show eduard worry1 at p7_2c
    voice audio.eduard_v_scared5
    e "I’m afraid that now that he’s pushed even Lee and I away, he might do something stupid to hurt himself..!"
    e "No matter what we say, he just won’t listen to us."

    show eduard sad2 at p7_2c
    voice audio.eduard_v_request1b
    e "I know it's selfish to ask you for help, especially after all the harm Taiga has caused you and your friends... But we don't know who else to turn to..."
    e "We’re hoping that you can talk some sense into Taiga… "

    show lee sad2 at p7_1c
    voice audio.lee_v_thinking3a5
    l "We genuinely just want to get along with everyone else too… We’re tired of going along with Taiga’s whims. We don’t want him to destroy himself and let everyone hate him like this…"

    show eduard thinking1 at p7_2c
    voice audio.eduard_v_thinking2a
    e "He’s our dear friend, and I’m sure all of you can understand how it feels to see a friend struggling this hard…"

    show keitaro2 sad2 at p7_4c
    voice audio.keitaro_v_compassion7
    k "I understand... But as much as I want to help Taiga, I’m not sure if there’s anything I can do…"
    k "He hates me so much… I’m afraid he won’t listen, or worse, he’ll try and do something to hurt me too…"

    show eduard sigh1 at p7_2c
    voice audio.eduard_v_agree1d
    e "I can totally get that… After all the things he did and said to you, it’s only natural you’d feel that way after all…"

    show lee talking1 at p7_1c
    voice audio.lee_v_but1a3
    l "But when we were informed that Taiga’s expulsion was lifted due to your request, we knew you sought to aid Taiga as much as we do!"

    show keitaro2 thinking1 at p7_4c
    voice audio.keitaro_v_thinking4b
    k "If somebody had tried to understand Taiga after last year’s incident, he wouldn’t be the way he is now…"
    k "I think Taiga enrolled at Camp Buddy again for a reason… Maybe he wanted to redeem himself and hoped everyone would accept him… But he just doesn’t know how to make it happen…"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p7_4c
    show keitaro talking2 at p7_4c
    voice audio.keitaro_v_confident1
    k "But I can promise you that I will try to talk to him about all of this."

    show eduard compassion2 at p7_2c
    voice audio.eduard_v_gratitude4b
    e "T-Thank you, Keitaro! That means a lot to us...!"

    show lee shy2 at p7_1c
    voice audio.lee_v_apology3
    l "We were really wrong from the start to have judged you so negatively!"

    show hiro2 annoyed4 at p7_7c
    voice audio.hiro_v_confused1
    hi "I’m not sure about all of this… "

    show eduard relief4 at p7_2c
    voice audio.eduard_v_agree4b
    e "T-That’s okay. We can wait...! For now, we’ll be patient and let Taiga have time to think about what he’s done too..!"

    show keitaro compassion1 at p7_4c
    voice audio.keitaro_v_dontworry1
    k "I’m sure he’ll realize one day that all of us still care for him, despite everything he’s done!"

    show eduard compassion4 at p7_2c
    voice audio.eduard_v_celebrate6b
    e "How I wish that would happen!"

    show lee talking1 at p7_1c
    voice audio.lee_v_gratitude2
    l "Thank you for hearing our concerns, Keitaro. We apologize for imposing on you!"

    show keitaro compassion3 at p7_4c
    voice audio.keitaro_v_compassion9
    k "It’s alright, Eduard, Lee. I’m glad that you both trusted us with this."

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard compassion4
    with dissolve

    show hunter_camp at p5_1
    show hunter normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show yoichi_camp at p5_4
    show yoichi confused1 at p5_4
    show hiro2_camp at p5_5
    show hiro2 normal2 at p5_5
    with move

    voice audio.yoichi_v_doubt2
    yi "What the hell just happened with those two…?"

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at p5_3
    show natsumi2 surprised2 at p5_3
    voice audio.natsumi_v_agree8d
    n "Yeah...! To think that Eduard and Lee would approach us for help!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_1
    show hunter2 thinking1 at p5_1
    voice audio.hunter_v_thinking1
    hu "I guess they finally figured things out… I just wish they had realized this stuff sooner so things wouldn’t be so messed up in the first place."

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_5
    show hiro talking1 at p5_5
    voice audio.hiro_v_but1d1
    hi "But that still doesn’t change the fact that Taiga has caused so many problems for all of us!"

    hide natsumi2_camp
    hide natsumi2 surprised2
    show natsumi_camp at p5_3
    show natsumi sad2 at p5_3
    voice audio.natsumi_v_compassion7a
    n "That’s over now, Hiro. No one is going to be kicked out of the camp! Besides, isn’t this what Keitaro wanted for all of us?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree3
    k "You’re right, Natsumi! We’re finally starting to really get along with everyone! All that’s left is Taiga! "

    show keitaro grin1 at p5_2
    k "I guess it’s worth a shot if it means we can all have fun together for the rest of the summer!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_5
    show hiro2 tired1 at p5_5
    voice audio.hiro_v_yawn1d
    hi "*yawn* Anyway, guys… I think it finally hit me… I’m super sleepy now."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_hiro4
    n "Go ahead and lie down, Hiro! You deserve a rest after all the chores you’ve done today~"

    show hiro2 talking1 at p5_5
    voice audio.hiro_v_agree3g
    hi "Hnnn… Alright… "

    hide hiro2_camp
    hide hiro2 talking1
    with dissolve

    show yoichi tired1 at p5_4
    voice audio.yoichi_v_thinking1
    yi "Hmm… Guess I’ll take a quick nap too."

    hide yoichi_camp
    hide yoichi confused1
    with dissolve

    voice audio.hiro_v_hey4
    hi "Hey! Get away from me, Wolfboy! You have your own bed!"

    voice audio.yoichi_v_nyeh1a2
    yi "Nah, it stinks. I’m sleeping over here."

    voice audio.hiro_v_sigh3a
    hi "*sigh* Whatever... I’m too tired to even deal with you."

    show hunter2_camp at left
    show hunter2 normal1 at left
    show keitaro_camp at center
    show keitaro normal1 at center
    show natsumi_camp at right
    show natsumi laugh2 at right
    with move

    voice audio.natsumi_v_laugh2
    n "Haha, well, I guess it’s time to change the sheets again. Good thing I just finished with the laundry!"
    n "What about you, Hunter and Keitaro? Why don’t you two take it easy tonight?"

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Sure, Natsumi! I can just update my journal while relaxing!"

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at left
    show hunter surprised1 at left
    voice audio.hunter_v_surprised1
    hu "Oh, Keitaro! Can I draw pictures on it again? I'm still feeling really inspired from seeing all those paintings in the scoutmaster’s office!"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree2
    k "Of course, Hunter! Let’s update it together!"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day20hunter_afterjournal"
    $ journal_day = 13
    jump journal_start

    label day20hunter_afterjournal:

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)
        $ time_transition_sunset_to_night()

        scene bg_office_night_lightson with fade
        $ location = location_office
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play music summer_beetle_slow loop

        show goro_camp at left2
        show goro talking1 at left2
        show yuri_camp at right2
        show yuri normal1 at right2
        play sound doorknock
        $ renpy.pause (1.0, hard=True)
        voice audio.goro_v_comein1
        g "Come in."

        show goro_camp at p4_3
        show goro talking1 at p4_3
        show yuri_camp at p4_4
        show yuri normal1 at p4_4
        with move

        show yoshinori_camp at p4_2
        show yoshinori talking1 at p4_2
        show aiden_camp at p4_1
        show aiden normal1 at p4_1
        with dissolve

        voice audio.yoshinori_v_goodeve1a
        yo "Good evening, sir! Aiden’s here with me now! "

        show yoshinori sad1 at p4_2
        voice audio.yoshinori_v_apology1
        yo "We’re sorry if it took us a while. We had to take care of some mail along the way."

        show aiden confused1 at p4_1
        voice audio.aiden_v_thinking1
        a "Are we having a meeting about the camp’s bills again? Because I’ve already told y'all to cut down on the air-conditioning!"

        show goro talking7 at p4_3
        voice audio.goro_v_disagree2c
        g "No, this is about a separate matter."
        g "I’m just concerned with the state of the camp right now. If we don’t get more campers for the next summer season, this place is going to close."

        show yoshinori surprised1 at p4_2
        voice audio.yoshinori_v_surprised1b
        yo "Next summer season?! Does that mean-"

        show goro talking8 at p4_3
        voice audio.goro_v_agree6
        g "Yes, Yoshinori. I’ve decided to continue Camp Buddy for the foreseeable future. Therefore, this year will not be the last batch."

        show yoshinori surprised3 at p4_2
        voice audio.yoshinori_v_surprised3a
        yo "W-What?! R-Really?!"

        hide aiden_camp
        hide aiden talking4
        show aiden2_camp at p4_1
        show aiden2 surprised5 at p4_1
        voice audio.aiden_v_woah1
        a "Whoa!? Gramps, are you for real?! This is really great news! "
        a "What made you change your mind? I was so sure that it was time for me to pack my stuff after this term ended!"

        show yuri laugh2 at p4_4
        voice audio.yuri_v_giggle2
        yu "Haha! See, Dad? I told you they would like the surprise!"

        voice audio.yoshinori_v_yuri2
        yo "Yuri? You knew about this?"

        show yuri smile2 at p4_4
        voice audio.yuri_v_agree1a
        yu "Yes. Dad and I talked about it last night."

        hide goro_camp
        hide goro talking3
        show goro2_camp at p4_3
        show goro2 angry7 at p4_3
        voice audio.goro_v_ignored1
        g "Ehem…"
        g "I think you all might have completely neglected the very first thing I said this meeting."

        hide goro2_camp
        hide goro2 angry7
        show goro_camp at p4_3
        show goro confused2 at p4_3
        voice audio.goro_v_thinking2a
        g "To repeat, if we don’t get any new campers soon, we won’t be able to continue running the camp until next summer. "

        show yoshinori thinking1 at p4_2
        voice audio.yoshinori_v_conjunction8c
        yo "Well, the camp’s bills certainly aren’t getting any easier to manage. I can see where Sir Goro is coming from…"

        hide goro_camp
        hide goro confused2
        show goro2_camp at p4_3
        show goro2 talking7 at p4_3
        voice audio.goro_v_conjunction1a
        g "After some consideration, I’ve decided to be upfront with you all. So listen up."
        g "This camp is in a dire financial situation. The fact of the matter is that we have lost too many scouts and our reputation has plummeted too far down for us to reasonably expect to get more."

        show yoshinori confused4 at p4_2
        voice audio.yoshinori_v_thinking1
        yo "Is this because of the incident last year..?"

        hide goro2_camp
        hide goro2 talking7
        show goro_camp at p4_3
        show goro sigh2 at p4_3
        voice audio.goro_v_sigh3
        g "Believe it or not, that only played a small part in the current situation."
        g "As you may know, we have at least three branches of Camp Buddy including this one, with the other two managed by me and my business partners."

        hide goro_camp
        hide goro sigh2
        show goro2_camp at p4_3
        show goro2 talking4 at p4_3
        voice audio.goro_v_conjunction2a
        g "But those two other branches did not open for this year’s summer season."
        g "Our stockholders and sponsors have decided to end the contract, and any possibility of renewal."

        show yoshinori surprised3 at p4_2
        voice audio.yoshinori_v_confused1
        yo "W-What happened, sir?! I thought the other branches had been doing well all these years?!"

        show yuri talking2 at p4_4
        voice audio.yuri_v_conjunction5b
        yu "That’s not true, Yoshi… It’s the reason why Dad let me help you out here in the first place. It’s because the other branches have already closed down, including the one I used to work in."

        show aiden2 surprised2 at p4_1
        voice audio.aiden_v_surprised1b
        a "What? And all this time it sounded like this place was the worst-performing one… Just what the heck happened?!"

        hide goro2_camp
        hide goro2 talking4
        show goro_camp at p4_3
        show goro sigh1 at p4_3
        voice audio.goro_v_sigh3
        g "As shameful as it is to admit, it is due to my own mismanagement. I was not able to oversee these camps properly."
        g "It seems that my business partners did not share the same vision I had for Camp Buddy. And another part of the problem is that I wasn’t as enthusiastic as I used to be."

        show goro talking1 at p4_3
        voice audio.goro_v_thinking2b
        g "The lack of passion of the leaders and scoutmasters reflected the camps' performances, delivering an underwhelming experience for the campers."
        g "And this chain of negligence continued until our campers lost their interest, resulting in fewer and fewer recruits as the years went by."

        show goro talking1 at p4_3
        voice audio.goro_v_conjunction3d
        g "Last year was the last batch for the two other branches. Continuing to host those camps was no longer feasible."
        g "The main reason we had so many visitors last year at the event that you organized was because I was trying to convince our sponsors to help us continue our cause."

        show yoshinori sad2 at p4_2
        voice audio.yoshinori_v_conjunction6a
        yo "I failed at that moment and disappointed everyone…"

        hide goro_camp
        hide goro talking1
        show goro2_camp at p4_3
        show goro2 talking8 at p4_3
        voice audio.goro_v_yoshinori5
        g "We’ve already talked about this, Yoshinori. You did the best you could, even without my guidance!"
        g "What happened last year is not just your shortcoming. It’s mine as well. All of us are responsible for it."

        show yuri sad2 at p4_4
        voice audio.yuri_v_agree2a
        yu "That’s true… When Dad told me he was about to close down this branch as well, I just couldn’t let it end like that..!"
        yu "I knew I had to convince him not to give up on this dream."

        hide yoshinori_camp
        hide yoshinori sad2
        show yoshinori2_camp at p4_2
        show yoshinori2 talking2 at p4_2
        voice audio.yoshinori_v_sir1a1
        yo "Camp Buddy isn’t just your own dream anymore, sir! It’s ours too!"

        hide aiden2_camp
        hide aiden2 surprised2
        show aiden_camp at p4_1
        show aiden talking1 at p4_1
        voice audio.aiden_v_agree5d
        a "Right! And this place isn’t just our dream… It’s our home too!"

        voice audio.yoshinori_v_agree1b
        yo "We’re a family here… Nothing can take away our home from us!"

        hide goro2_camp
        hide goro2 talking8
        show goro_camp at p4_3
        show goro normal1 at p4_3
        g "..."

        hide goro_camp
        hide goro normal1
        show goro2_camp at p4_3
        show goro2 relief2 at p4_3
        voice audio.goro_v_impressed1b
        g "I have no words to describe how proud I am of all of you."

        show yuri compassion2 at p4_4
        voice audio.yuri_v_goro4b
        yu "Dad…"

        show goro2 talking2 at p4_3
        voice audio.goro_v_agree3b
        g "Alright! Listen up!"
        g "I’ve already made up my mind to continue Camp Buddy, and I’ve gathered you here for that reason!"

        show goro2 confident2 at p4_3
        voice audio.goro_v_expectation3
        g "We’re going to do whatever it takes to keep our home and make this family as big as we can!"
        g "We’ll have a comprehensive meeting first thing in the morning! I need all of you to have a clear mindset to come up with fresh ideas and a solid plan to achieve our goal! "

        show goro2 talking2 at p4_3
        voice audio.goro_v_question4
        g "Is that clear, my scoutmasters?!"

        show yoshinori2 talking2 at p4_2
        show yuri talking4 at p4_4
        show aiden talking2 at p4_1
        all "Yes, sir!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_cabin_night_lightson with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop
        play bgsound night loop

        show keitaro_camp at left
        show keitaro normal1 at left
        show hunter_camp at center
        show hunter normal1 at center
        show natsumi_camp at right
        show natsumi relief4 at right
        voice audio.natsumi_v_relief2
        n "Whew! Finally done cleaning our cabin!"

        show keitaro worry1 at left
        voice audio.keitaro_v_natsumi3
        k "Hey, Natsumi? You’ve been doing chores all day. Don't you wanna call it a day?"

        show hunter talking2 at center
        voice audio.hunter_v_agree4c1
        hu "Yeah, Natsumi… I thought you’d be finished by the time Keitaro and I finished writing and drawing…"

        show natsumi laugh2 at right
        voice audio.natsumi_v_laugh1
        n "Haha, I guess I really did do a lot today."

        show natsumi talking1 at right
        voice audio.natsumi_v_agree5a
        n "Alright! I’ll listen to you guys and get some rest! Let me just take a shower for a fresh and comfy sleep~"

        hide natsumi_camp
        hide natsumi talking1
        with dissolve

        show keitaro_camp at left2
        show keitaro smile2 at left2
        show hunter_camp at right2
        show hunter smile1 at right2
        with move

        voice audio.keitaro_v_laugh4
        k "Today was a really chill and peaceful day, wasn’t it?"

        voice audio.hunter_v_agree4c1
        hu "And we managed to spend a lot more time with each other and everyone else too!"

        show keitaro thinking2 at left2
        voice audio.keitaro_v_thinking5a
        k "Speaking of everyone, Hiro and Yoichi are still asleep over there. I guess it won’t hurt if they skip dinner for tonight."

        show hunter talking2 at right2
        voice audio.hunter_v_conjunction4d3
        hu "It looks like we got the rest of the night to ourselves then. Is there anything else you want to do tonight, Keitaro?"

        $ shuffle_menu()
        $ working = False
        menu:
            hu "It looks like we got the rest of the night to ourselves then. Is there anything else you want to do tonight, Keitaro?{fast}"
            "Let's get ourselves comfortable.":
                $ working = True
                $ score_hunter += 1
                show keitaro thinking2 at left2
                voice audio.keitaro_v_unsure3
                k "Maybe we can stay here and rest. We’ve had a pretty busy day, after all."

                show hunter talking1 at right2
                voice audio.hunter_v_agree4c
                hu "Yeah, you’re right. Maybe it’s best that we just relax for the night."

                show keitaro talking1 at left2
                voice audio.keitaro_v_rush3b
                k "Come on. Let’s go change into something more comfortable~"

                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                play sound clotheschanging
                $ renpy.pause (2.0, hard=True)

                scene bg_cabin_night_lightson with fade
                $ location = location_cabin
                show screen location
                show screen timeline
                show screen quick_menu

                show keitaro_sleep at left2
                show keitaro relief4 at left2
                show hunter_sleep at right2
                show hunter smile1 at right2
                voice audio.keitaro_v_relief5a
                k "Fwahhh! That feels much better… It’s always nice to hop into comfy clothes after such a busy day."

                show keitaro thinking2 at left2
                k "It's weird, though. Even after the whole day doing chores and spending time with everyone, I don't feel all that tired."

                show hunter talking1 at right2
                voice audio.hunter_v_surprised1
                hu "Oh. I wonder what else can we do then…"

                show keitaro talking1 at left2
                voice audio.keitaro_v_idea1
                k "Ah, I know! Why don’t you show me your sketchbook, Hunter?"
                k "We always talk about it, but I’ve never actually been able to look through it!"

                show hunter talking2 at right2
                voice audio.hunter_v_really1
                hu "R-Really? I guess we never have, have we…"

                show hunter smile1 at right2
                hu "But sure! I’d love to show you now, Keitaro. Let me just get it."

                show hunter_sleep at p9_9
                show hunter smile1 at p9_9
                with move

                show hunter_sleep at right2
                show hunter smile1 at right2
                with move

                show keitaro laugh2 at left2
                voice audio.keitaro_v_laugh1
                k "Haha! I’m really excited! This must be how you feel whenever you wanna see my journal."

                show hunter laugh1 at right2
                voice audio.hunter_v_keitaro2
                hu "Here, Keitaro! Mind if we look at it on your bed just like this morning?"

                show keitaro talking1 at left2
                voice audio.keitaro_v_sure1
                k "Sure, Hunter!"

                show keitaro_sleep at left3
                show keitaro talking1 at left3
                show hunter_sleep at right3
                show hunter laugh1 at right3
                with move

                hide hunter_sleep
                hide hunter laugh1
                show hunter2_sleep at right3
                show hunter2 talking2 at right3
                voice audio.hunter_v_doubt2
                play sound pageflip
                hu "Umm… Maybe we shouldn’t start with the first pages, Keitaro."
                hu "I’ve been drawing in this book for a long time now, so some of the old ones really aren’t that good…"

                show keitaro compassion1 at left3
                voice audio.keitaro_v_aww1
                k "Aww, don’t think of it like that, Hunter! It's just like old journal entries! They make for good memories~"
                k "Besides, everyone has to start somewhere. You should to see some of the first pictures I took!"

                show keitaro laugh2 at left3
                voice audio.keitaro_v_laugh1
                k "They all looked kinda like that picture Yoichi took way back when we started camp, haha!"

                hide hunter2_sleep
                hide hunter2 talking2
                show hunter_sleep at right3
                show hunter laugh2 at right3
                voice audio.hunter_v_laugh2
                hu "Hehe, I guess that’s a good point."

                show keitaro smile1 at left3
                voice audio.keitaro_v_conjunction1b
                k "So, are you gonna let me take a look at your old works now?"

                hide hunter_sleep
                hide hunter laugh2
                show hunter2_sleep at right3
                show hunter2 thinking1 at right3
                voice audio.hunter_v_doubt2
                hu "U-Umm… Okay then. Just promise me you won’t laugh…"

                show keitaro talking1 at left3
                voice audio.keitaro_v_ofcourse3
                k "Of course, Hunter~!"

                play sound pageflip
                hide hunter2_sleep
                hide hunter2 thinking1
                show hunter_sleep at right3
                show hunter thinking2 at right3
                hu "..."

                show keitaro amazed1 at left3
                voice audio.keitaro_v_amazed2
                k "Whoa…"

                hide hunter_sleep
                hide hunter thinking2
                show hunter_sleep_blush1 at right3
                show hunter worry1 at right3
                voice audio.hunter_v_err1b
                hu "Ahh… This is so embarrassing…"

                show keitaro awkward1 at left3
                voice audio.keitaro_v_surprised6
                k "They’re all… naked guys… "

                show hunter worry2 at right3
                voice audio.hunter_v_panic2
                hu "P-P-Please don’t get the wrong idea, K-Keitaro…!"
                hu "I was only drawing them when I started practicing basic anatomy…!"

                show keitaro grin1 at left3
                voice audio.keitaro_v_laugh4
                k "But it looks really cool, considering it’s your first work, Hunter!"
                k "It’s crazy to see how much you’ve improved since then!"

                show hunter shy1 at right3
                voice audio.hunter_v_gratitude2
                hu "T-Thanks…! But m-maybe we can move onto the next ones…!"

                play sound pageflip
                hide hunter_sleep_blush1
                hide hunter shy1
                show hunter_sleep at right3
                show hunter surprised1 at right3
                voice audio.hunter_v_surprised1
                hu "O-Oh! This is my first drawing of an actual scenery… I tried to draw my bedroom here."
                hu "The book I was reading told me to try and draw something familiar for a setting."

                show keitaro amazed1 at left3
                voice audio.keitaro_v_amazed2
                k "T-That’s your room?! It’s so big!!"

                show hunter confused1 at right3
                voice audio.hunter_v_confused2
                hu "Eh? R-Really? I guess that house was pretty large…"

                show hunter thinking2 at right3
                voice audio.hunter_v_thinking2
                hu "We didn’t live there long, though. Just a few months later, we moved on to another country."

                show keitaro talking2 at left3
                voice audio.keitaro_v_oh3
                k "Oh, right…! Well, at least you were able to save the memories of those places in paper!"

                show hunter smile1 at right3
                voice audio.hunter_v_agree5b
                hu "Yep! I actually was able to draw every room I’ve lived in so far!"

                show keitaro amazed2 at left3
                voice audio.keitaro_v_impressed1
                k "That’s so cool, Hunter! Now, I wanna see more!"

                show keitaro confused1 at left3
                voice audio.keitaro_v_thinking5b
                k "How about this section titled ‘BL’…?"

                show hunter surprised2 at right3
                show hunter_sweat1 at right3
                voice audio.hunter_v_surprised3a1
                hu "A-Ah, Keitaro! That’s not something you should-"

                play sound pageflip
                hide keitaro_sleep
                hide keitaro confused1
                show keitaro_sleep_blush1 at left3
                show keitaro surprised3 at left3
                voice audio.keitaro_v_panic3
                k "WAH, HUNTER!" with vpunch

                hide hunter_sweat1
                show hunter_sleep at p9_9
                show hunter worry1 at p9_9
                with move

                show hunter_sleep at right3
                show hunter worry1 at right3
                with move

                hide hunter_sleep
                hide hunter worry1
                show hunter_sleep_blush1 at right3
                show hunter worry1 at right3
                voice audio.hunter_v_surprised1
                hu "O-Okay, that’s all for now, Keitaro! Let’s go to sleep!"

                scene cg black with fade
                k "{i}I’m so happy I finally saw more of Hunter’s works!{/i}"
                k "{i}It really shows just how much his art was such a huge outlet for him growing up.{/i}"
            "Let's go for a walk!" if sidequest_felix == False:
                $ working = True
                $ sidequest_felix = True
                show keitaro thinking2 at left2
                voice audio.keitaro_v_thinking1
                k "Hmm… I’m not really sleepy yet…"
                k "How about we just pass the time outside?"

                show hunter talking2 at right2
                voice audio.hunter_v_agree2a
                hu "Sure, Keitaro. I don’t mind."

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (2.0, hard=True)

                scene bg_obstacle_night with fade
                $ location = location_training
                show screen location
                show screen timeline
                show screen quick_menu
                play music summer_beetle_slow loop
                play bgsound night loop

                show hunter_camp at left2
                show hunter smile1 at left2
                show keitaro_camp at right2
                show keitaro relief4 at right2
                voice audio.keitaro_v_relief5a
                k "Fwahh… The air here feels really cool and refreshing!"

                show hunter shy1 at left2
                voice audio.hunter_v_thinking1
                hu "I suddenly remember how lively this place was back when we all did the sportsfest."

                show keitaro talking1 at right2
                voice audio.keitaro_v_agree2
                k "Haha yeah, everyone was cheering so loud back then. It's so quiet now, though."

                voice audio.felix_v_seto7
                f "S-Seto, be quiet!!"

                voice audio.seto_v_felix2
                s "Haha, calm down, Felix. Nobody is out here anyway!"

                show hunter surprised3 at left2
                voice audio.hunter_v_surprised1
                hu "Did you hear that…?"

                show keitaro talking2 at right2
                voice audio.keitaro_v_agree4b
                k "Yeah, that sounded like Seto and Felix…"
                k "Are they swimming over there…?"

                show hunter confused2 at left2
                voice audio.hunter_v_thinking1
                hu "I guess… Should we go see?"

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                show keitaro confused1 at right2
                voice audio.keitaro_v_greeting4c
                k "Sure… Seto, Felix?"

                show hunter_camp at p4_1
                show hunter surprised1 at p4_1
                show keitaro_camp at p4_2
                show keitaro panic1 at p4_2
                with move

                show seto_naked at p4_3
                show seto surprised1 at p4_3
                show felix_naked_blush at p4_4
                show felix surprised2 at p4_4
                with dissolve

                play music opposites_attract loop
                show cg_fade at truecenter
                show fx_hunter_sidequest_felix at fx_pos with dissolve

                voice audio.felix_v_keitaro3
                f "W-What?! Keitaro?!"

                voice audio.keitaro_v_panic2
                k "Wahhh! Seto, Felix…! Why are you both naked?!"

                voice audio.seto_v_surprised4c
                s "Oh, crap!"

                hide cg_fade
                hide fx_hunter_sidequest_felix
                with dissolve

                voice audio.felix_v_surprised4a1
                f "I-It’s not what you think, Keitaro! S-Seto here wanted to swim, and we didn’t have our suits…"

                show seto worry2 at p4_3
                voice audio.seto_v_apology1c
                s "S-Sorry, guys… I thought I could come out here with Felix and practice swimming tonight in peace…"

                show hunter shy2 at p4_1
                voice audio.hunter_v_doubt3
                hu "W-Why didn’t you bring your suits, though…?"

                show seto shy6 at p4_3
                voice audio.seto_v_conjunction3a
                s "W-Well, this is more fun… The water feels better this way, anyway."

                show felix sigh3 at p4_4
                voice audio.felix_v_annoyed5b
                f "Oh my god, I’m gonna die of embarrassment now…"

                show keitaro laugh2 at p4_2
                voice audio.keitaro_v_laugh2
                k "Hahaha! I-I’m sorry. I just didn’t expect this."
                k "Especially from someone like you, Felix."

                hide hunter_camp
                hide hunter thinking2
                show hunter2_camp at p4_1
                show hunter2 talking1 at p4_1
                voice audio.hunter_v_agree4b1
                hu "Yeah, I agree. Back at the beach, you didn’t even want to touch the water."

                hide felix_naked_blush
                hide felix sigh3
                show felix_naked at p4_4
                show felix shy6 at p4_4
                voice audio.felix_v_conjunction2a
                f "W-Well, I started to understand what you guys were trying to tell me before."

                voice audio.felix_v_iunderstand2
                f "And you’re all right~ I won’t be able to enjoy anything if I just keep whining all the time…"

                show seto surprised1 at p4_3
                voice audio.seto_v_surprised3b
                s "Oh! I just got an idea! Why don’t you guys join us? "

                hide hunter2_camp
                hide hunter2 talking1
                show hunter_camp at p4_1
                show hunter worry1 at p4_1
                voice audio.hunter_v_err1a
                hu "A-Ah…"

                show keitaro compassion3 at p4_2
                voice audio.keitaro_v_compassion10
                k "I-It’s alright. I think we’re good. We’re just here to get some fresh air."

                show keitaro talking2 at p4_2
                k "Besides, it’s too cold for a swim at this time of night anyway. "

                show seto confused2 at p4_3
                voice audio.seto_v_confused1b
                s "Eh? The water’s just fine."
                s "But suit yourselves~"

                show seto talking1 at p4_3
                voice audio.seto_v_conjunction1c
                s "I’m actually trying to teach Felix here how to start swimming like a real pro!"

                show felix talking3 at p4_4
                voice audio.felix_v_oh1
                f "I can you show you guys all the strokes Seto’s taught me."

                show seto talking3 at p4_3
                voice audio.seto_v_felix1
                s "Oh, Felix! Show them the latest one you’ve learned!"

                show felix talking3 at p4_4
                voice audio.felix_v_agree2b
                f "The freestyle one..? S-Sure…!"

                play sound splash
                hide felix_naked
                hide felix talking3
                with moveoutright

                show keitaro amazed1 at p4_2
                voice audio.keitaro_v_amazed2
                k "W-Wow… I can’t believe I’m really seeing Felix swim so much better now."

                hide hunter_camp
                hide hunter worry1
                show hunter_camp_blush1 at p4_1
                show hunter worry2 at p4_1
                voice audio.hunter_v_denial4
                hu "B-But… it’s a little distracting that he’s doing it all naked…"

                show seto laugh2 at p4_3
                voice audio.seto_v_laugh1b
                s "Hehe, enjoying the view of Felix’s butt?"

                show felix_naked at p4_4
                show felix angry2 at p4_4
                with moveinright

                voice audio.felix_v_seto6
                f "H-Hey, Seto..!! I heard that…!"

                show keitaro smile2 at p4_2
                voice audio.keitaro_v_laugh4
                k "It’s really nice to see you not letting your shyness get in the way, Felix…"

                voice audio.felix_v_keitaro6
                f "I-It’s not like that at all, Keitaro…! Please stop looking at me like that..!"

                hide seto_naked
                hide seto laugh2
                show seto_naked_hard at p4_3
                show seto playful1 at p4_3
                voice audio.seto_v_laugh2d
                s "Hehe…"

                hide hunter_camp_blush1
                hide hunter worry2
                show hunter_camp_blush2 at p4_1
                show hunter surprised2 at p4_1
                voice audio.hunter_v_surprised3b1
                hu "S-Seto!! You’re—"

                hide felix_naked
                hide felix angry2
                show felix_naked_blush at p4_4
                show felix talking2 at p4_4
                voice audio.felix_v_seto10
                f "GAH! Seto, cover that up!! "

                scene cg black with fade
                k "{i}For a while, we stayed by the poolside, watching Seto and Felix swim together...{/i}"
                k "{i}It felt kind of strange watching those two swim naked. But by then, I was sure Felix had lost any shyness he might have had around us!{/i}"
            "Let's go look at the stars again!" if sidequest_yuri == False:
                $ working = True
                $ sidequest_yuri = True
                show keitaro thinking2 at left2
                voice audio.keitaro_v_thinking5a
                k "Hmm… I’m not really sleepy yet…"

                show keitaro confused1 at left2
                k "How about we just pass the time outside?"

                show keitaro compassion1 at left2
                voice audio.keitaro_v_well1
                k "I have a feeling it’s going to be a clear sky tonight. We can go see the stars again~"

                show hunter smile1 at right2
                voice audio.hunter_v_compliment2b
                hu "That’s a great idea, Keitaro. "

                show keitaro talking1 at left2
                voice audio.keitaro_v_rush1
                k "And I know just the place! Follow me."

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (2.0, hard=True)

                scene bg_pier_night with fade
                $ location = location_pier
                show screen location
                show screen timeline
                show screen quick_menu
                play music fireside loop
                play bgsound night loop

                show hunter_camp at left2
                show hunter smile1 at left2
                show keitaro_camp at right2
                show keitaro amazed2 at right2
                voice audio.keitaro_v_amazed1
                k "Woooow! Look at all the stars out here!"

                show hunter amazed1 at left2
                voice audio.hunter_v_wow1
                hu "They’re all so pretty… You can see them all reflecting off the lake, too."

                show keitaro compassion1 at right2
                voice audio.keitaro_v_agree4d
                k "Yeah, it’s really nice… and kind of romantic…"

                show keitaro_camp at right3
                show keitaro compassion1 at right3
                with move

                hide hunter_camp
                hide hunter amazed1
                show hunter_camp_blush1 at left2
                show hunter surprised3 at left2
                voice audio.hunter_v_keitaro5a
                hu "K-Keitaro…? What are you doing?"

                show keitaro compassion3 at right3
                voice audio.keitaro_v_oh4
                k "O-Oh, nothing…! I just thought, well… I wanted to hold your hand…"

                show hunter smile2 at left2
                voice audio.hunter_v_agree2a
                hu "Sure, I guess we can do that…"

                show hunter_camp_blush1 at left3
                show hunter smile2 at left3
                with move

                voice audio.yuri_v_heavybreathing3
                mys "*heavy breathing*"

                show keitaro surprised1 at right3
                voice audio.keitaro_v_surprised6
                k "D-Did you hear something…?"

                hide hunter_camp_blush1
                hide hunter smile2
                show hunter_camp at left3
                show hunter sigh1 at left3
                voice audio.hunter_v_yawn1c1
                hu "I don’t think so... *yawn*"

                show keitaro compassion1 at right3
                voice audio.keitaro_v_aww1
                k "Aww, feeling sleepy already, Hunter?"
                k "Here, lay your head on my shoulder~"

                show hunter shy2 at left3
                voice audio.hunter_v_agree2a
                hu "Okay…"

                show hunter smile2 at left3
                voice audio.hunter_v_laugh2
                hu "You’re so warm, Keitaro…"

                voice audio.yuri_v_heavybreathing4
                mys "*even heavier breathing*"

                show keitaro surprised1 at right3
                voice audio.keitaro_v_oh3
                k "T-There it is again!"
                k "I swear I’m hearing something…"

                show hunter shy3 at left3
                voice audio.hunter_v_thinking1
                hu "I-I think I heard it this time too…"

                hide keitaro_camp
                hide keitaro surprised1
                show keitaro2_camp at right3
                show keitaro2 thinking1 at right3
                voice audio.keitaro_v_greeting4c
                k "H-Hello? Is someone there…?"

                voice audio.yuri_v_takenaway5
                mys "Noooo… It’s just your imagination…"
                mys "They’re telling you to get nakeeeed… Explore each other’s bodies…"

                show keitaro2 confused1 at right3
                voice audio.keitaro_v_yuri5
                k "I-Is that you, Ms. Yuri?"

                show yuri2_camp at p9_9
                show yuri2 fangirl1 at p9_9
                with moveinright

                voice audio.yuri_v_apology1
                yu "Oh well! I guess I’ve been found out~ "
                yu "But don’t let that stop you two!"

                show yuri2_camp at center
                show yuri2 fangirl2 at center
                with move

                voice audio.yuri_v_kyaa2
                yu "Here, keep going! Just pretend like I’m not here!"

                show hunter worry2 at left3
                voice audio.hunter_v_surprised3b2
                hu "Wah…!"

                show hunter_camp at left
                show hunter worry1 at left
                show keitaro2_camp at right
                show keitaro2 worry1 at right
                with move

                hide hunter_camp
                hide hunter worry1
                show hunter2_camp at left
                show hunter2 worry1 at left
                voice audio.hunter_v_rush2
                hu "W-We should go, Keitaro…!"

                show yuri2 fangirl9 at center
                voice audio.yuri_v_heavybreathing2
                yu "O-Oh my! Don’t tell me you two are finally going to get it on back at your cabin?!"
                yu "Please be gentle with Hunter, Keitaro~! You know how delicate he is~!"

                show keitaro2 worry1 at right
                voice audio.keitaro_v_yuri5
                k "M-Ms. Yuri…!!"

                hide yuri2_camp
                hide yuri2 fangirl9
                show yuri_camp at center
                show yuri talking1 at center
                voice audio.yuri_v_insult3
                yu "Why don’t be shy, boys~ It's only normal for couples to do things like that!"

                hide hunter2_camp
                hide hunter2 worry1
                show hunter_camp at left
                show hunter worry1 at left
                voice audio.hunter_v_yuri3
                hu "Ms. Yuri, we’re not—"

                hide yuri_camp
                hide yuri talking1
                show yuri2_camp at center
                show yuri2 fangirl6 at center
                voice audio.yuri_v_kyaa2
                yu "KYAAAA!!! I can only imagine everything you two have done so far!!"

                show yuri2 fangirl4 at center
                voice audio.yuri_v_keitaro3
                yu "Keitaro, dear, have you been a gentle top? Or does Hunter really like it rough?"
                yu "How often have you been doing it? Every day? Every other day? I bet you two know all your favorite spots by now!"

                show yuri2 fangirl11 at center
                voice audio.yuri_v_telldetails1
                yu "Tell me all the details!!!"

                show keitaro2 shy1 at right
                voice audio.keitaro_v_hunter1
                k "Hunter, let’s go back to our cabin before Ms. Yuri explodes…!"

                show hunter shy3 at left
                voice audio.hunter_v_agree4c
                hu "Y-Yeah…!"

                hide hunter_camp
                hide hunter shy3
                hide keitaro2_camp
                hide keitaro2 shy1
                with dissolve

                show yuri2 fangirl6 at center
                voice audio.yuri_v_kyaa2
                yu "KYAAA!!! Go forth and make some gaybies!!!"

                scene cg black with fade
                k "{i}That might have been the first time I felt really embarrassed by Ms. Yuri’s antics.{/i}"
                k "{i}And it’s probably because I knew how guilty Hunter and I were of her fantasies about us.{/i}"
            "Let's have dinner!" if sidequest_aiden == False:
                $ working = True
                $ sidequest_aiden = True
                show keitaro confused1 at left2
                voice audio.keitaro_v_thinking1
                k "How about we have some dinner, Hunter?"

                show hunter talking1 at right2
                voice audio.hunter_v_surprised1
                hu "Oh, I don’t mind, Keitaro."

                show keitaro talking1 at left2
                voice audio.keitaro_v_rush2
                k "Alright! Let’s go to the mess hall then!"

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (2.0, hard=True)

                scene bg_messhall_night with fade
                $ location = location_messhall
                show screen location
                show screen timeline
                show screen quick_menu
                play music summer_beetle_slow loop
                play bgsound night loop

                show hunter_camp at left2
                show hunter confused2 at left2
                show keitaro_camp at right2
                show keitaro normal2 at right2
                voice audio.hunter_v_thinking1
                hu "Hmm… Looks like dinner service is already over. No one’s here. "

                show keitaro talking2 at right2
                voice audio.keitaro_v_oh4
                k "And the counter is already empty too. I guess we came in here too late, huh?"

                play sound dishes
                show keitaro surprised1 at right2
                show hunter surprised1 at left2
                k "...!"

                show hunter confused1 at left2
                voice audio.hunter_v_confused1
                hu "Did you hear that, Keitaro?"

                show keitaro talking2 at right2
                voice audio.keitaro_v_oh3
                k "Oh, that must be Sir Aiden in the kitchen!"

                show hunter thinking2 at left2
                voice audio.hunter_v_doubt2
                hu "Maybe we should go in there and ask him if there are any leftovers?"

                show keitaro talking1 at right2
                voice audio.keitaro_v_agree1
                k "Good call, Hunter!"

                show hunter_camp at left
                show hunter surprised1 at left
                show keitaro_camp at center
                show keitaro surprised1 at center
                with move

                show aiden_apron at p9_1
                show aiden relief2 at p9_1

                with dissolve

                voice audio.aiden_v_relief1
                a "Whew!"

                show aiden_apron at left
                show aiden surprised2 at left
                hide aiden_sweat1
                show hunter_camp at center
                show hunter surprised1 at center
                show keitaro_camp at right
                show keitaro surprised1 at right
                with move

                voice audio.aiden_v_woah1
                a "Whoa…! W-What are you dudes doing here? It’s late!"

                show hunter smile1 at center
                voice audio.hunter_v_surprised1
                hu "Oh, hi, Sir Aiden. We were just wondering if there were any leftovers for us to eat. "
                hu "Keitaro and I actually missed out on dinnertime."

                show aiden panic2 at left
                voice audio.aiden_v_surprised2b
                a "O-Oh! Right! Well, there are some leftovers in the kitchen I can heat for you guys…!"

                show hunter confused1 at center
                voice audio.hunter_v_worry3
                hu "Hm… You look exhausted, sir… Are you okay?"

                show aiden compassion4 at left
                voice audio.aiden_v_laugh1
                a "I-I’m good! Just a little worn out from all the chores. You know how hot it gets in that kitchen, after all! H-Hahaha…!!"

                show keitaro talking2 at right
                voice audio.keitaro_v_well1
                k "If that’s the case, sir, we can heat the leftovers instead!"

                show keitaro_camp at right2
                show keitaro talking2 at right2
                with move

                show aiden talking2 at left
                voice audio.aiden_v_wait1
                a "Whoa, whoa, whoa!" with vpunch

                show keitaro_camp at right
                show keitaro surprised1 at right
                with move

                a "I don’t think you should go in there right now, buddy!"

                show aiden thinking1 at left
                voice audio.aiden_v_thinking1
                a "It’s uh… "

                hide aiden_apron
                hide aiden thinking1
                show aiden2_apron at left
                show aiden2 compassion4 at left
                show aiden_sweat2 at left
                voice audio.aiden_v_laugh1
                a "…slippery! That’s right! I still need to clean up the floor! H-Hahaha!!"

                show hunter_camp at right2
                show hunter confused2 at right2
                with move

                voice audio.hunter_v_suspicious1
                hu "Is Sir Aiden really okay? I’ve never seen him this nervous…"

                show keitaro confused1 at right
                voice audio.keitaro_v_unsure2
                k "I’m not really sure, Hunter… Maybe he’s just too tired to think clearly…"

                show aiden2 worry1 at left
                show hunter worry1 at right2
                show keitaro worry1 at right
                voice audio.yoshinori_v_aiden2
                mys_yoshi "Aiden?"

                show keitaro surprised1 at right
                voice audio.keitaro_v_oh3
                k "Oh? Is someone else in the kitchen, sir?"

                hide aiden2_apron
                hide aiden2 worry1
                hide aiden_sweat2
                show aiden_apron at left
                show aiden surprised2 at left
                voice audio.aiden_v_surprised1a
                a "W-What? Of course not! Y-You poor dudes must be really hungry!"
                a "Let me go get your food real quick! Stay right here and don’t follow me, got it?!"

                show hunter talking2 at right2
                voice audio.hunter_v_yessir1i
                hu "Y-Yes, sir…"

                hide aiden_apron
                hide aiden surprised2
                with moveoutleft

                show hunter_camp at left2
                show hunter normal1 at left2
                show keitaro_camp at right2
                show keitaro surprised1 at right2
                with move

                hide keitaro_camp
                hide keitaro surprised1
                show keitaro2_camp at right2
                show keitaro2 thinking3 at right2
                voice audio.keitaro_v_thinking1
                k "Why do I feel like Sir Aiden is trying to hide something…?"

                show hunter talking2 at left2
                voice audio.hunter_v_err1b
                hu "And why did that voice inside the kitchen sound so familiar?"

                show hunter_camp at center
                show hunter normal1 at center
                show keitaro2_camp at right
                show keitaro2 thinking3 at right
                with move

                show aiden_apron at left
                show aiden talking1 at left
                with moveinleft

                voice audio.aiden_v_orderup1
                a "Here ya go, guys! I’ve packed it up for you so you could eat back in your cabin! "

                show keitaro2 talking2 at right
                voice audio.keitaro_v_amazed2
                k "T-That was fast…"

                hide aiden_apron
                hide aiden talking1
                show aiden2_apron at left
                show aiden2 talking1 at left
                voice audio.aiden_v_goodbye2
                a "Now, go, go! It’s way late and I’ve gotta close the mess hall!"

                show keitaro2_camp at p9_9
                show keitaro2 worry1 at p9_9
                show hunter_camp at p9_8
                show hunter worry1 at p9_8
                show aiden2_apron at p9_7
                show aiden2 talking1 at p9_7
                with move

                hide keitaro2_camp
                hide keitaro2 worry1
                hide hunter_camp
                hide hunter worry1
                with moveoutright

                show aiden2_apron at center
                show aiden2 talking1 at center
                with move

                hide aiden2_apron
                hide aiden2 talking1
                show aiden_apron at center
                show aiden relief2 at center
                voice audio.aiden_v_relief1
                a "Whew... That was freaking close…"

                voice audio.yoshinori_v_thinking1
                mys_yoshi "Is it safe to come out now?"

                show aiden talking3 at center
                voice audio.aiden_v_agree1a
                a "Yup! Coast is clear!"

                show aiden_apron at right2
                show aiden talking3 at right2
                with move

                show yoshinori_pants at left2
                show yoshinori sigh3 at left2
                voice audio.yoshinori_v_sigh1
                yo "*sigh* I told you, Aiden… It’s really not a good idea to do it in there."

                hide aiden_apron
                hide aiden talking3
                show aiden2_apron at right2
                show aiden2 playful3 at right2
                voice audio.aiden_v_yoshinori10
                a "Come on, Yoshi! It’s fun and you know it!"

                hide aiden2_apron
                hide aiden2 playful3
                show aiden_apron at right2
                show aiden playful4 at right2
                voice audio.aiden_v_scheming1
                a "Now where were we?"
            "Let's take a shower too!" if sidequest_natsumi == False:
                $ working = True
                $ sidequest_natsumi = True
                show keitaro confused1 at left2
                voice audio.keitaro_v_unsure3
                k "Maybe we can take a shower for now. We did spend most of the day wiping and mopping and all."

                show hunter smile1 at right2
                voice audio.hunter_v_compliment1c2
                hu "That’s a good idea, Keitaro. I could really use the cleanup myself."

                show keitaro talking1 at left2
                voice audio.keitaro_v_rush1
                k "Alright, let's go then!"

                $ renpy.music.stop(channel='music', fadeout = 3.0)
                $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
                hide screen location
                hide screen timeline
                hide screen quick_menu
                scene cg black with fade
                $ renpy.pause (2.0, hard=True)

                scene bg_bathroom_night_lightson with fade
                $ location = location_bathroom
                show screen location
                show screen timeline
                show screen quick_menu
                play music summer_beetle_slow loop
                play bgsound night loop

                show hunter_camp at left2
                show hunter smile1 at left2
                show keitaro_camp at right2
                show keitaro smile2 at right2
                voice audio.keitaro_v_laugh4
                k "I can't wait to get squeaky clean again. We're gonna sleep so comfy after this."

                voice audio.hunter_v_agree4b
                hu "I agree, Keitaro. I can’t wait to get out of this sweaty uniform!"

                show keitaro playful1 at right2
                voice audio.keitaro_v_scheming1b
                k "Hehe, me neither, Hunter. It means I get to see your cute body again."
                k "And… maybe play with your bouncy butt again..."

                hide hunter_camp
                hide hunter smile1
                show hunter_camp_blush1 at left2
                show hunter shy1 at left2
                voice audio.hunter_v_surprised3a
                hu "Wah, Keitaro. That's embarrassing..."

                show keitaro laugh1 at right2
                voice audio.keitaro_v_laugh2
                k "Haha, I can't help it. You're just so--"

                play sound scrub
                mys "*scrub* *scrub*"

                hide keitaro_camp
                hide keitaro laugh1
                show keitaro2_camp at right2
                show keitaro2 confused3 at right2
                voice audio.keitaro_v_surprised6
                k "Huh? What was that?"

                hide hunter_camp_blush1
                hide hunter shy1
                show hunter_camp at left2
                show hunter worry1 at left2
                voice audio.hunter_v_unsure5
                hu "I-I don't know, Keitaro. I think it's coming from inside the cubicle."

                hide keitaro2_camp
                hide keitaro2 confused3
                show keitaro_camp at right2
                show keitaro talking2 at right2
                voice audio.keitaro_v_rush1
                k "Let’s go check."

                show keitaro_camp at right
                show keitaro talking2 at right
                show hunter_camp at center
                show hunter worry1 at center
                with move

                play sound scrub
                mys "*scrub* *scrub* *scrub*"

                hide keitaro_camp
                hide keitaro talking2
                show keitaro2_camp at right
                show keitaro2 thinking1 at right
                voice audio.keitaro_v_greeting4c
                k "...H-Hello?"

                show hunter_camp at left
                show hunter surprised1 at left
                show keitaro2_camp at center
                show keitaro2 thinking1 at center
                with move

                show natsumi_soap at right
                show natsumi surprised3 at right
                show cg_fade at truecenter
                show fx_hunter_sidequest_natsumi at fx_pos
                with dissolve

                voice audio.natsumi_v_panic1
                n "Ah!"
                voice audio.keitaro_v_natsumi11
                k "N-Natsumi?!"

                hide cg_fade
                hide fx_hunter_sidequest_natsumi
                with dissolve

                voice audio.hunter_v_surprised1
                hu "O-Oh! That’s right! Natsumi said he was gonna take a shower…! How could we forget, Keitaro?"

                hide keitaro2_camp
                hide keitaro2 thinking1
                show keitaro_camp at center
                show keitaro awkward2 at center
                voice audio.keitaro_v_aah2
                k "Ah. Didn't you hear us come in, Natsumi?"

                hide natsumi_soap
                hide natsumi surprised3
                show natsumi2_soap at right
                show natsumi2 talking2 at right
                voice audio.natsumi_v_apology2a
                n "Oh, I'm sorry, you two. I did hear you guys come in, but I guess I was just so focused on cleaning the bathroom tiles!"

                show keitaro confused2 at center
                voice audio.keitaro_v_question7
                k "Wha-- Natsumi, you're still doing chores even now?"

                hide natsumi2_soap
                hide natsumi2 talking2
                show natsumi_soap at right
                show natsumi talking4 at right
                voice audio.natsumi_v_denial2
                n "O-Oh no, Keitaro. I was just soaping myself up when I noticed just how grimy the walls were!"
                n "And I also found that a drain was clogged with purple hair. I just couldn't let that go uncleaned! "

                hide keitaro_camp
                hide keitaro talking2
                show keitaro2_camp at center
                show keitaro2 sigh1 at center
                voice audio.keitaro_v_sigh5
                k "*sigh* Natsumi, that's still you working."

                show hunter talking2 at left
                voice audio.hunter_v_agree4d1
                hu "Yeah, Natsumi. You should really take a break for now and just finish your shower."

                show natsumi shy2 at right
                voice audio.natsumi_v_surprised2
                n "Oh… I guess you guys are right. It is quite late."
                n "Give me just five more minutes and I really will be done with this-"

                show keitaro2_camp at right
                show keitaro2 sigh1 at right
                with move

                show keitaro2_camp at left
                show keitaro2 sigh1 at left
                show hunter_camp at center
                show hunter normal1 at center
                with move

                hide keitaro2_camp
                hide keitaro2 sigh1
                show keitaro_camp at left
                show keitaro annoyed1 at left
                show natsumi awkward1 at right
                k "*takes scrubber away from Natsumi*"

                show keitaro talking2 at left
                voice audio.keitaro_v_disagree1
                k "Nope! I’ll be doing that. "

                show natsumi laugh1 at right
                voice audio.natsumi_v_laugh2
                n "Haha, I guess I don’t have a choice then."
                n "Now, what were you guys talking about? Did I hear someone call someone else cute?"

                show hunter surprised3 at center
                voice audio.hunter_v_surprised1
                hu "Oh! N-No, Natsumi. You must have misheard!"

                hide keitaro_camp
                hide keitaro talking2
                show keitaro2_camp at left
                show keitaro2 awkward1 at left
                voice audio.keitaro_v_agree2
                k "Y-Yeah, Natsumi. Now, why don't you wash up and we'll finish up what you started cleaning once you're done!"

                show natsumi talking1 at right
                voice audio.natsumi_v_gratitude2
                n "Thanks for looking out for me, you two."

                hide natsumi_soap
                hide natsumi talking1
                with dissolve

                show hunter relief2 at center
                voice audio.hunter_v_relief4a2
                hu "Phew! Good save, Keitaro!"

                show keitaro2 laugh1 at left
                voice audio.keitaro_v_laugh1
                k "Haha, thanks, Hunter. Now, let's help Natsumi with this last chore, so we can all rest!"

                show hunter smile1 at center
                voice audio.hunter_v_agree3a2
                hu "Alright, Keitaro!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day21_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
