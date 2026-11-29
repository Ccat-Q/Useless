label day63_taigage:
    $ day = timeline_day63
    $ day_num = "Day 63"
    $ time = timeline_timeday
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    emp "A month later… "
    scene bg_entrance_day with fade
    play music adventure loop
    play bgsound birds loop

    play sound busdoor
    show taiga3_casual2 at center
    show taiga normal3 at center

    show taiga3_casual2 at left
    show taiga normal3 at left
    with move

    show keitaro_casual3 at right
    show keitaro excited1 at right
    with dissolve

    voice audio.keitaro_v_taiga5
    k "Taiga! "

    show taiga3_casual2 at left2
    show taiga excited1 at left2
    show keitaro_casual3 at right2
    show keitaro excited1 at right2
    with move

    voice audio.taiga2_v_keitaro5b
    t "Hey, Keitaro! It’s been a while! "

    show keitaro amazed2 at right2
    voice audio.keitaro_v_amazed2
    k "It’s so good to see you again! You look handsome as always!"

    hide taiga3_casual2
    hide taiga excited1
    show taiga2_casual2 at left2
    show taiga2 shy1 at left2
    voice audio.taiga_v_annoyed4b
    t "Psh. You too, I guess…"

    show keitaro confused1 at right2
    voice audio.keitaro_v_compassion4
    k "So, how are things around here, Taiga?"

    hide taiga2_casual2
    hide taiga2 shy1
    show taiga3_casual2 at left2
    show taiga talking1 at left2
    voice audio.taiga2_v_relief1a
    t "Oh man, it’s been crazy busy – we’re all actually building a brand-new cabin from the ground up."

    show keitaro amazed2 at right2
    voice audio.keitaro_v_amazed1
    k "Whoa! That sounds like a huge project!"

    show taiga laugh1 at left2
    voice audio.taiga2_v_laugh2a
    t "Hehe, yeah it is. We gotta get ready though, since we got even more pre-registrations since the camp ended a month ago."

    show keitaro amazed1 at right2
    voice audio.keitaro_v_amazed4
    k "Wow, I can’t believe there’s even more recruits for next year! You guys really will stay busy till the term starts!"

    show taiga talking4 at left2
    voice audio.taiga2_v_agree3b
    t "Yeah, but it’s not as much fun without you here."

    show taiga compassion3 at left2
    voice audio.taiga_v_dummy1
    t "Tch… You made me wait so long to see you again – and phone calls don’t count for me, dummy!"

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, I can’t believe I missed hearing you call me that too~"

    show taiga talking1 at left2
    voice audio.taiga_v_apology1a
    t "Whatever, Keitaro!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh6
    k "Hahaha! I’m just kidding, Taiga~ "

    show keitaro talking2 at right2
    k "Oh, by the way, I got you something!"

    show taiga confused1 at left2
    voice audio.taiga2_v_confused1a
    t "Huh?"

    hide keitaro_casual3
    hide keitaro talking2
    show keitaro2_casual3 at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_well2
    k "I know it’s been a while, but I still feel guilty about reading your journal…"

    show taiga confused3 at left2
    voice audio.taiga_v_confused3b
    t "W-What? You’re still worrying about that?"

    hide keitaro2_casual3
    hide keitaro2 worry1
    show keitaro_casual3 at right2
    show keitaro compassion3 at right2
    voice audio.keitaro_v_agree4d
    k "Y-Yeah, and I thought, since we’re both gonna be back at camp next summer, we might have fun writing about it again!"

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with dissolve

    voice audio.keitaro_v_laugh4
    k "So, I got us some new journals! "
    k "I customized yours so that it would suit you more! "

    voice audio.taiga2_v_impressed1c
    t "Oh, that’s really cool, Keitaro! "

    voice audio.keitaro_v_conjunction2b
    k "I even found a green one for me! I thought it would be cool to write together sometimes."

    hide cg_fade
    hide fx_newjournal
    with dissolve

    show taiga excited2 at left2
    voice audio.taiga2_v_gratitude2a2
    t "Thanks, Keitaro! I have to get back into writing again, hehe."

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction1a
    k "Anyway, are you ready to go inside? I wanna see everything that’s changed!"

    show taiga talking2 at left2
    voice audio.taiga2_v_conjunction1c
    t "Ah, actually… I planned something else for us today."

    show keitaro confused1 at right2
    voice audio.keitaro_v_question3
    k "Oh? What is it?"

    hide taiga3_casual2
    hide taiga talking2
    show taiga2_casual2 at left2
    show taiga2 talking2 at left2
    voice audio.taiga2_v_conjunction3a
    t "Well… As soon as you told me you were gonna visit, I immediately asked for a day off from camp work."
    t "I was thinking we could go on a camping trip together… just the two of us."

    show taiga2 talking3 at left2
    voice audio.taiga2_v_conjunction4a
    t "I want us to go back to Buddy Falls and have a picnic there…"

    show keitaro compassion1 at right2
    voice audio.keitaro_v_oh4
    k "O-Oh…! Kinda like a date?"

    show taiga2 shy6 at left2
    voice audio.taiga2_v_agree3a
    t "Yeah, I guess you could put it that way…"
    t "I went ahead and packed everything in those bags, so we can leave whenever!"

    hide taiga2_casual2
    hide taiga2 shy6
    show taiga3_casual2 at left2
    show taiga talking1 at left2
    voice audio.taiga2_v_conjunction4a
    t "Aiden made the food for us, and Yoshi packed us a tent so we could stay overnight."
    t "You don’t have to worry about anything! You only have to bring yourself!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_amazed5
    k "Wah… I can’t believe you prepared so much for this… That sounds so fun, Taiga!"

    hide taiga3_casual2
    hide taiga talking1
    show taiga2_casual2 at left2
    show taiga2 thinking1 at left2
    voice audio.taiga2_v_thinking1c
    t "S-So, is that a yes?"

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree4c
    k "Of course! There’s no way I would say no!"

    hide taiga2_casual2
    hide taiga2 thinking1
    show taiga3_casual2 at left2
    show taiga excited1 at left2
    voice audio.taiga2_v_impressed2a
    t "Awesome! Ready to go then?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Haha, I’m ready! I have all my stuff here in my bag anyways!"

    show taiga talking4 at left2
    voice audio.taiga2_v_rush1c
    t "Let’s go! This is gonna be fun~!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Taiga and I began to catch up with each other during the hike to the falls. {/i}"
    k "{i}We talked about how my life and school had been going, while he updated me on everything that he and the scoutmasters had been working on for the last month.{/i}"
    k "{i}When we arrived at our destination, Buddy Falls was still as beautiful as I remembered!{/i}"
    k "{i}We had a romantic picnic together, and then went swimming right after… It was so much fun!{/i}"
    k "{i}But the best part was definitely going to the top of the falls and watching the sunset together!{/i}"
    k "{i}I feel so happy being together with Taiga... It makes me want to stay with him like this forever...{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_entrance_sunset with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_slow loop
    play bgsound birds loop

    show keitaro2_casual3 at left2
    show keitaro2 sad5 at left2
    show taiga3_casual2 at right2
    show taiga normal3 at right2
    voice audio.keitaro_v_sad2
    k "Aww, I can’t believe I have to leave already… The weekend went by so fast…"

    show taiga compassion3 at right2
    voice audio.taiga2_v_conjunction3a
    t "Well, we had tons of fun at least."
    t "And don’t worry, we can always do this again whenever you come back!"

    show taiga compassion2 at right2
    voice audio.taiga2_v_compassion2b
    t "I’ll make every date we have special!"
    t "So, you better make sure to visit me more often, you got that?!"

    hide keitaro2_casual3
    hide keitaro2 sad5
    show keitaro_casual3 at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww… Taiga… "
    k "You know, I never thought that the guy who hated my guts would end up as my boyfriend~"

    show taiga surprised1 at right2
    voice audio.taiga2_v_surprised2a
    t "G-Gah…! Remembering how I was at the beginning of last term always makes me cringe…"

    hide keitaro_casual3
    hide keitaro compassion3
    show keitaro2_casual3 at left2
    show keitaro2 playful1 at left2
    voice audio.keitaro_v_agree4d
    k "Yeah… you had quite the edgelord phase, Taiga."

    show taiga annoyed2 at right2
    voice audio.taiga2_v_keitaro5b
    t "Stop it, Keitaro! Damn, I’m getting goosebumps…"

    hide keitaro2_casual3
    hide keitaro2 playful1
    show keitaro_casual3 at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha!"

    show taiga talking4 at right2
    voice audio.taiga2_v_goodbye1a
    t "I hate to say this, but shouldn’t you be going now? You still have school tomorrow."

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah… I should head home before it gets dark…"

    show taiga thinking3 at right2
    voice audio.taiga2_v_thinking1c
    t "Before you do, come over here for a sec."

    show keitaro_casual3 at center
    show keitaro confused1 at center
    with move

    voice audio.keitaro_v_question1
    k "Hmm?"

    show taiga3_casual2 at center
    show taiga smile1 at center
    with move

    show taiga3_casual2 at right2
    show taiga smile1 at right2
    with move

    t "*kisses Keitaro on the lips*"

    hide keitaro_casual3
    hide keitaro confused1
    show keitaro_casual3_blush1 at center
    show keitaro panic2 at center
    voice audio.keitaro_v_aah2
    k "Wah… Taiga…"

    show taiga compassion2 at right2
    voice audio.taiga2_v_keitaro3a
    t "I love you, Keitaro."

    show keitaro compassion3 at center
    voice audio.keitaro_v_iloveyou2b
    k "I love you too, Taiga…"

    show taiga annoyed4 at right2
    voice audio.taiga_v_rush1a
    t "Now, get outta here!"

    hide keitaro_casual3_blush1
    hide keitaro compassion3
    show keitaro_casual3 at center
    show keitaro talking1 at center
    voice audio.keitaro_v_agree5a
    k "Haha, alright! Please don’t miss me too much~"

    show taiga talking4 at right2
    voice audio.taiga2_v_goodbye1b
    t "I’ll be waiting here. "
    t "Bye, Keitaro!"

    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    k "{i}As the months went by, I was able to keep my promise and spend lots of time at Camp Buddy with Taiga! {/i}"
    k "{i}Sometimes we would meet up outside camp to go on dates, like movies and eating at restaurants! We even managed to hang out with some of our friends too! {/i}"
    k "{i}We were having the time of our lives!{/i}"
    k "{i}Of course, time flies when you’re having fun. Before we knew it, it was summer vacation again! {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_alley_day with fade
    $ day = timeline_day01
    $ day_num = "Day 01"
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music old_friend loop
    play bgsound birds loop

    show keitaro_camp_camera2 at left2
    show keitaro talking1 at left2
    show taiga3_camp4 at right2
    show taiga smile1 at right2
    voice audio.keitaro_v_taiga2
    k "Taiga, you really didn't have to pick me up from my house. You could’ve just waited for me at camp."

    show taiga talking2 at right2
    voice audio.taiga2_v_hey1e
    t "Hey, you can’t tell me what I can or can’t do. This is your perk for having me as your boyfriend, so just enjoy it."
    t "And besides, you probably would've overslept again and missed the entire first day of camp if I hadn't come to get you."

    show keitaro talking2 at left2
    voice audio.keitaro_v_disagree2
    k "H-Hey! There's no way I'd be late for this! I've been looking forward to camp the whole year!"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree4a
    t "You were already in your uniform when I got there, so you must be excited."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4c
    k "Haha, yeah! I really missed seeing you in your camp outfit too! You look handsome as always~"

    hide taiga3_camp4
    hide taiga talking5
    show taiga2_camp4 at right2
    show taiga2 playful2 at right2
    voice audio.taiga_v_annoyed4c
    t "Psh. Flirt."

    show keitaro_camp_camera2 at p4_1
    show keitaro surprised1 at p4_1
    show taiga2_camp4 at p4_2
    show taiga2 playful2 at p4_2
    with move

    show kieran_casual at p4_4
    show kieran surprised4 at p4_4
    with dissolve

    hide taiga2_camp4
    hide taiga2 playful2
    show taiga3_camp4 at p4_2
    show taiga surprised1 at p4_2
    voice audio.kieran_v_taiga6b
    ki "Keitaro? T-Taiga? "

    show keitaro surprised3 at p4_1
    show taiga awkward1 at p4_2
    kta "!!!"

    show keitaro_camp_camera2 at left
    show keitaro surprised3 at left
    show taiga3_camp4 at center
    show taiga awkward1 at center
    show kieran_casual at right
    show kieran smile1 at right
    with move

    voice audio.taiga_v_keiran18
    t "Kieran! "

    show kieran laugh2 at right
    voice audio.kieran_v_laugh1b
    ki "I thought that was you two! It's been forever! "

    show keitaro talking1 at left
    voice audio.keitaro_v_greeting2
    k "It has! We didn't expect to run into you out here!"

    show kieran talking6 at right
    voice audio.kieran_v_agree8g
    ki "Yeah, I really thought I was seeing things, so I had to rub my eyes and make sure!"
    ki "And judging by you guys’ uniform, looks like you two are heading to Camp Buddy?"

    show keitaro talking2 at left
    voice audio.keitaro_v_agree3
    k "Yeah...! The term starts today!"

    show kieran talking3 at right
    voice audio.kieran_v_conjunction4a
    ki "I know! I passed by the camp entrance a while ago and there were tons of people!"

    show taiga confused1 at center
    voice audio.taiga2_v_thinking1d
    t "Where are you heading, though?"

    show kieran laugh2 at right
    voice audio.kieran_v_laugh1b
    ki "Hehe, why do you wanna know?"

    show taiga panic1 at center
    voice audio.taiga2_v_surprised2a
    t "Ack..!"

    show kieran grin1 at right
    voice audio.kieran_v_teasing1e
    ki "Haha, I’m just messing with you, Taiga!"
    ki "I'm actually on my way to the part-time job I got this summer!"

    show kieran confident3 at right
    voice audio.kieran_v_conjunction4a
    ki "I met someone who was nice enough to offer me some work a while back!"

    show kieran smile2 at right
    ki "And he’s really cute too!"

    show keitaro surprised2 at left
    k "...!"

    show taiga compassion3 at center
    voice audio.taiga2_v_conjunction2b
    t "Either way, congrats, Kieran."
    t "I’m really happy you’re doing well after everything."

    show kieran laugh1 at right
    voice audio.kieran_v_agree12i
    ki "Of course, Taiga… It’s different this time, remember?"

    show kieran talking3 at right
    voice audio.kieran_v_conjunction1e
    ki "Anyway, I'm running late so I have to get going! And I'm sure you two are ready to get to Camp Buddy as well!"

    show keitaro talking1 at left
    voice audio.keitaro_v_goodbye1
    k "Oh, right! Take care, Kieran! "

    show kieran talking6 at right
    voice audio.kieran_v_goodbye3d
    ki "See you two lovebirds later!"

    show taiga surprised1 at center
    voice audio.taiga2_v_surprised2a
    t "G-Gah…!"

    show kieran laugh2 at right
    voice audio.kieran_v_laugh3b
    ki "Hahaha! "

    hide kieran_casual
    hide kieran laugh2
    with dissolve

    show keitaro_camp_camera2 at left2
    show keitaro normal1 at left2
    show taiga3_camp4 at right2
    show taiga thinking1 at right2
    with move

    hide taiga3_camp4
    hide taiga thinking1
    show taiga2_camp4 at right2
    show taiga2 thinking1 at right2
    voice audio.taiga_v_sigh1
    t "So even Kieran knew about us...?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "I don't think he did back at camp, but now it's really obvious..."

    hide taiga2_camp4
    hide taiga2 thinking1
    show taiga3_camp4 at right2
    show taiga compassion3 at right2
    voice audio.taiga2_v_laugh2a
    t "It was good to see him again though. He looks like he finally moved on from everything!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah…! I could tell he’s really happy now! I’m glad everything worked out in the end!"

    show taiga talking4 at right2
    t "Me too."

    voice audio.taiga2_v_conjunction2b
    t "Anyway, we should hurry up! The opening ceremony starts in less than an hour! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "R-Right!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop
    play bgsound birds loop

    show keitaro_camp_camera2 at left2
    show keitaro amazed2 at left2
    show taiga3_camp4 at right2
    show taiga amazed2 at right2
    voice audio.keitaro_v_amazed2
    k "Kieran wasn't kidding… The place is jam-packed inside! Look at all these new people!"
    k "I think I see some new scoutmasters too!"

    show taiga amazed2 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah! We’ve got more staff now than before!"
    t "Thinking about how cramped it is here now, it kinda makes me miss the quiet and peaceful Camp Buddy last year. "

    show taiga smile1 at right2
    voice audio.taiga2_v_conjunction2c
    t "But on the bright side, having so many scouts just means that all of our hard work really paid off!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree3
    k "That’s what I thought too!"
    k "It makes me even more excited to know that this term is gonna be different and much more fun!"

    show keitaro_camp_camera2 at p4_1
    show keitaro normal1 at p4_1
    show taiga3_camp4 at p4_2
    show taiga normal1 at p4_2
    with move

    show chiaki_casual at p4_3
    show noah_casual at p4_4
    with dissolve

    ch "Come on, Noah, let's- Oh!"
    ch "Well, if it isn't Mr. Love-To-Rub and his friend! Long time no see~"

    hide taiga3_camp4
    hide taiga normal1
    show taiga_camp4 at p4_2
    show taiga surprised1 at p4_2
    voice audio.taiga2_v_surprised2a
    t "G-Gah! You’re that nosy cashier from before!"
    t "What the hell are you doing here?!"

    ch "Haha, did you forget already? You guys made this place sound so interesting that I thought I’d give it a try~"
    ch "Besides, it beats working at CocksCo!"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_agree1
    k "Oh yeah, I remember now! We met you during our fundraiser! Are you and your friend attending camp this summer?"

    ch "Why else do you think we’re here? Of course we are, thanks to you and that old man!"

    no "Yeah! Where is he, anyway? I wanna show him my latest work!"
    no "Plus, I bet he’ll let me spray-paint anything I want here!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh, you’re an artist?"

    no "Yup! I do graffiti! I’m gonna cover this whole place for sure!"

    hide taiga_camp4
    hide taiga surprised1
    show taiga3_camp4 at p4_2
    show taiga talking2 at p4_2
    voice audio.taiga2_v_disagree2c
    t "Bad idea, we just got rid of the vandalisms from before, you know."

    no "Well, you can’t stop me and Chiaki from painting wherever we like!"

    hide taiga3_camp4
    hide taiga talking2
    show taiga2_camp4 at p4_2
    show taiga2 sigh2 at p4_2
    voice audio.taiga_v_sigh1
    t "*sigh* And I thought we wouldn’t have troublemakers this year…"

    ch "Anyway, everyone’s already rushing to get their uniforms! I can’t wait to get mine already! "
    ch "Let’s go, Noah – we don’t wanna paint the camp in our birthday suits, do we?"

    no "G-Gah! Would they really make us do that?!"

    ch "Hahaha! Only one way to find out. "
    ch "It’s nice seeing ya both! Catch you guys later!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide chiaki_casual
    hide noah_casual
    with dissolve

    show keitaro_camp_camera2 at left2
    show keitaro normal1 at left2
    show taiga2_camp4 at right2
    show taiga2 normal2 at right2
    with move

    hide taiga2_camp4
    hide taiga2 normal2
    show taiga3_camp4 at right2
    show taiga normal3 at right2
    hide keitaro_camp_camera2
    hide keitaro normal1
    show keitaro2_camp_camera2 at left2
    show keitaro2 laugh1 at left2
    voice audio.keitaro_v_excited4c
    k "This year is gonna be… interesting."

    show taiga excited3 at right2
    voice audio.taiga2_v_excited2a
    t "You bet it is~ We're gonna have a great time!"
    t "Oh! I think I already see our friends inside too!"

    hide keitaro2_camp_camera2
    hide keitaro2 laugh1
    show keitaro_camp_camera2 at left2
    show keitaro excited1 at left2
    voice audio.keitaro_v_excited2
    k "Wah! I can’t wait to see everyone again!"

    show taiga laugh1 at right2
    voice audio.taiga2_v_rush2c
    t "Let’s go, Keitaro!"

    hide keitaro excited1
    hide taiga laugh1
    hide taiga3_camp4
    hide keitaro_camp_camera2
    hide screen location
    hide screen timeline
    hide screen quick_menu

    show cg taiga10 with dissolve

    $ renpy.music.stop(channel='music', fadeout = 5.0)
    voice audio.keitaro_vs27_line1
    k "It’s time for a new adventure in Camp Buddy!!!"

    window hide

    show cg taiga10:
        yalign 1.0 xalign 0.5
        linear 10 yalign 0.0

    $ renpy.music.stop(channel='music', fadeout = 9.0)
    $ renpy.pause(9, hard=True)
    scene cg white with dissolve
    $ renpy.pause(5, hard=True)

    $ persistent.routes_completed.append("taiga")
    $ renpy.save_persistent()

    scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
