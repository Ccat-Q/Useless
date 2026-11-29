label day19_yoichi:
    $ day = timeline_day19
    $ day_num = "Day 19"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show yoichi_sleep at center
    show yoichi annoyed1 at center
    voice audio.yoichi_v_annoyed2
    yi "Tch... I have no idea where this was taken..."

    show yoichi angry5 at center
    voice audio.yoichi_v_apology2
    yi "And how the hell did that asshole even get this angle?!"

    show yoichi angry1 at center
    voice audio.yoichi_v_argh1
    yi "GRAHHH! This is so frustrating!"

    show yoichi_sleep at left2
    show yoichi angry1 at left2
    with move

    show natsumi_sleep at right2
    show natsumi angry2 at right2
    with dissolve

    voice audio.natsumi_v_yoichi2
    n "Yoichi! Why are you shouting so early?! You'll get us all in trouble!"

    show yoichi angry1 at left2
    voice audio.yoichi_v_rage4
    yi "Shut up, Mr. Perfect! I'm trying to figure this photo out, unlike all of you! "

    show yoichi_sleep at left
    show yoichi angry1 at left
    show natsumi_sleep at center
    show natsumi angry2 at center
    with move

    show hunter2_sleep at right
    show hunter2 tired2 at right
    with dissolve

    voice audio.hunter_v_mnn1a1
    hu "Mnnn.... Yoichi is the first one awake? That's a surprise..."

    show natsumi confused2 at center
    voice audio.natsumi_v_thinking2a
    n "Have you found anything out yet, Yoichi?"

    show yoichi angry1 at left
    voice audio.yoichi_v_grr2
    yi "No! There aren’t any clues on this damn photo anywhere!"

    show yoichi angry5 at left
    voice audio.yoichi_v_argh1
    yi "I swear, I'm about to tear this stupid thing into shreds!"

    show yoichi_sleep at p4_2
    show yoichi angry5 at p4_2
    show natsumi_sleep at p4_3
    show natsumi confused2 at p4_3
    show hunter2_sleep at p4_4
    show hunter2 tired2 at p4_4
    with move

    show hiro_sleep at p4_1
    show hiro angry1 at p4_1
    with dissolve

    voice audio.hiro_v_hey2
    hi "Don't you dare, Wolfboy! It was hard enough getting it last night. I don't want you ruining the one lead we all risked so much for!"

    show hiro talking1 at p4_1
    voice audio.hiro_v_ugh2
    hi "Here. Just let me see."

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_whatever2
    yi "Be my guest. Not like you'll find anything!"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p4_1
    show hiro2 confused3 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmmm.... hmmm....."

    show hiro2 confused1 at p4_1
    hi "..."

    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Heh. You can't find anything either."

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p4_1
    show hiro angry1 at p4_1
    voice audio.hiro_v_shush2c
    hi "S-Shut it, Wolfboy! I'm still looking!"

    show yoichi playful1 at p4_2
    voice audio.yoichi_v_sigh2
    yi "Just admit that you're as stupid as the rest of us!"

    show hiro angry4 at p4_1
    voice audio.hiro_v_angry3
    hi "Grr... Are you telling me getting this stupid picture was just a waste of time?!"

    hide hunter2_sleep
    hide hunter2 tired2
    show hunter_sleep at p4_4
    show hunter talking1 at p4_4
    voice audio.hunter_v_wait3
    hu "W-Wait a second, guys. Let me look at it... Maybe there's something you're missing..."

    show hunter surprised1 at p4_4
    voice audio.hunter_v_confused3
    hu "Huh... Look at this! There are a few numbers on the back of the photo..."

    show hunter confused3 at p4_4
    voice audio.hunter_v_thinking2
    hu "I wonder if they mean anything."

    show natsumi surprised3 at p4_3
    voice audio.natsumi_v_question3b
    n "W-What? Let me see that!"

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_surprised1
    n "These aren’t just random numbers! This is the time when the picture was taken! It says 7:03 AM."

    show hunter talking2 at p4_4
    voice audio.hunter_v_confused3
    hu "But… is this information still relevant? We already know the picture was taken in the morning, right? "

    show natsumi talking2 at p4_3
    voice audio.natsumi_v_thinking1
    n "Hmm… Should we go out and look for more clues then?"

    hide hiro_sleep
    hide hiro angry4
    show hiro2_sleep at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_thinking1
    hi "Uhh… I guess we have to now that we know the picture isn’t enough evidence…"

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at p4_4
    show hunter2 talking1 at p4_4
    voice audio.hunter_v_agree1b
    hu "It’s the only action we can take for now… But where should we even start looking?"

    show hiro2 angry1 at p4_1
    voice audio.hiro_v_well1
    hi "Well… We can all agree Taiga is the only one with the motive to frame Keitaro. If we go see what he’s up to, we might just learn something important!"

    show natsumi talking4 at p4_3
    voice audio.natsumi_v_rush1
    n "It’s worth a shot! Let’s go!"

    show hunter2_sleep at p5_5
    show hunter2 normal1 at p5_5
    show natsumi_sleep at p5_4
    show natsumi surprised1 at p5_4
    show hiro2_sleep at p5_3
    show hiro2 angry1 at p5_3
    show yoichi_sleep at p5_2
    show yoichi surprised1 at p5_2
    with move

    hide hiro2_sleep
    hide hiro2 angry1
    show hiro_sleep at p5_3
    show hiro angry5 at p5_3
    voice audio.hiro_v_yoichi1
    hi "Oh, no you don’t! You stay here, Wolfboy!"

    show yoichi angry6 at p5_2
    voice audio.yoichi_v_what2
    yi "What?! Why can’t I go?!"

    show hiro talking3 at p5_3
    voice audio.hiro_v_ugh2
    hi "The minute we go out there, I’m sure you’ll only blow our cover and mess things up again. So, stay here and leave it to the pros!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_what3
    yi "What?! "

    voice audio.hiro_v_hmph2
    hi "Just because you’re helping us clear Keitaro’s name doesn’t mean you’re off the hook, you know!"

    show yoichi angry5 at p5_2
    voice audio.yoichi_v_grr2
    yi "You stubborn, little—"

    hide natsumi_sleep
    hide natsumi surprised1
    show natsumi2_sleep at p5_4
    show natsumi2 talking2 at p5_4
    voice audio.natsumi_v_conjunction2
    n "A-Actually Yoichi… I think it is best that you stay here and watch Keitaro for us."

    show natsumi2 talking3 at p5_4
    n "He needs someone to watch him and make sure he takes his medicine."

    show hiro surprised3 at p5_3
    voice audio.hiro_v_panic3
    hi "W-What?! We can’t leave Keitaro with him! "

    show yoichi confident3 at p5_2
    voice audio.yoichi_v_hiro8
    yi "Either I’m watching Keitaro or I’m going with you! Make up your mind, Torch-head!"

    show hiro pout2 at p5_3
    voice audio.hiro_v_angry3
    hi "Grr…. I don’t want you doing either!"

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at p5_5
    show hunter talking2 at p5_5
    voice audio.hunter_v_hiro5
    hu "Hiro… I think it’s only fair that we trust Keitaro to Yoichi…"

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at p5_5
    show hunter2 talking3 at p5_5
    voice audio.hunter_v_thinking2
    hu "Yoichi already made up for his mistakes, and he’s helped us a lot... There’s no reason we can’t leave Keitaro with him."

    hide yoichi_sleep
    hide yoichi confident3
    show yoichi2_sleep at p5_2
    show yoichi2 playful3 at p5_2
    voice audio.yoichi_v_hah2
    yi "Hah! That moment when Twinkerbell acts more mature than you, Torch-head~"

    show hiro annoyed1 at p5_3
    voice audio.hiro_v_hmph1
    hi "Hmph! Fine. "
    hi "I’ll go solve this case in no time, and then come back here before you can do anything creepy to Keitaro!"

    hide natsumi2_sleep
    hide natsumi2 talking3
    show natsumi_sleep at p5_4
    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree5a
    n "Alright, Yoichi! Since you’re in charge of Keitaro, I need you to check his temperature regularly, and make sure you change the towel on his head every five minutes."
    n "His medicine is right over there – make sure to give to him one tablet before his morning meal right when he wakes up."

    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_agree1
    yi "Yeah, yeah, whatever… Medical mumbo jumbo…"

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p5_4
    show natsumi2 sigh1 at p5_4
    voice audio.natsumi_v_sigh2
    n "*sigh* Now, I don’t want to leave you with Keitaro either…"

    hide natsumi2_sleep
    hide natsumi2 sigh1
    hide hiro_sleep
    hide hiro annoyed1
    hide hunter2_sleep
    hide hunter2 talking3
    show yoichi2_sleep at p5_5
    show yoichi2 annoyed1 at p5_5
    with moveoutright

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rush3
    yi "Just go already!"

    play sound doorclose
    show yoichi_sleep at right2
    show yoichi confused1 at right2
    with move

    show keitaro_sleep_blush1 at left2
    show keitaro relief2 at left2
    with dissolve

    voice audio.yoichi_v_thinking1
    yi "Hmm…"

    show yoichi_sleep at center
    show yoichi pout1 at center
    with move

    yi "*stares*"

    hide yoichi_sleep
    hide yoichi pout1
    show yoichi_sleep_blush1 at center
    show yoichi annoyed1 at center
    yi "..."

    hide yoichi_sleep_blush1
    hide yoichi annoyed1
    show yoichi2_sleep_blush2 at center
    show yoichi2 shy4 at center
    voice audio.yoichi_v_angry4
    yi "Damn it…"

    show yoichi2 sigh1 at center
    voice audio.yoichi_v_sigh2
    yi "*sigh* "

    hide yoichi2_sleep_blush2
    hide yoichi2 sigh1
    show yoichi2_sleep at center
    show yoichi2 thinking2 at center
    voice audio.yoichi_v_thinking1
    yi "Now, what did that stupid Mr. Perfect say I should do again…?"

    show yoichi2 talking2 at center

    yi "Oh, right. Towels."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg black with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    k "H-Hnn…"

    show cg yoichi7_1 with fade
    voice audio.yoichi_vsy7_line1
    yi "Oh, you’re awake."

    voice audio.keitaro_vsy7_line1
    k "Y-Yoichi…! W-What are you doing…? "

    show cg yoichi7_2 with Dissolve(0.25)
    voice audio.yoichi_vsy7_line2
    yi "What does it look like I’m doing? I’m taking care of you, DUH!"

    voice audio.keitaro_vsy7_line2
    k "Why is… my body covered with wet towels…?"

    show cg yoichi7_3 with Dissolve(0.25)
    voice audio.yoichi_vsy7_line3
    yi "Isn’t that what you do to sick people?"

    voice audio.keitaro_vsy7_line3
    k "B-But… you didn’t put one on my forehead… The one place you’re supposed to…"

    show cg yoichi7_4 with Dissolve(0.25)
    voice audio.yoichi_vsy7_line4
    yi "Well, sorry! Do I look like a doctor to you?"

    voice audio.yoichi_vsy7_line5
    yi "You should be glad that I’m looking out for you!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "You should be glad that I’m looking out for you!{fast}"
        "I'm sorry.":
            $ working = True
            $ score_yoichi -= 1
            voice audio.keitaro_vsy7_line4a1
            k "I’m sorry, Yoichi."

            show cg yoichi7_5 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6a1
            yi "S-Stop saying stupid crap like that and just get better, idiot!"

            voice audio.keitaro_vsy7_line5
            k "Hehe… Alright, Yoichi…"
        "Thank you.":
            $ working = True
            voice audio.keitaro_vsy7_line4b1
            k "Thank you, Yoichi."

            show cg yoichi7_5 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6a1
            yi "S-Stop saying stupid crap like that and just get better, idiot!"

            voice audio.keitaro_vsy7_line5
            k "Hehe… Alright, Yoichi…"
        "That's so sweet of you.":
            $ working = True
            $ score_yoichi += 1
            voice audio.keitaro_vsy7_line4c1
            k "Thank you, Yoichi."

            voice audio.keitaro_vsy7_line4c2
            k "That’s so sweet of you…"

            show cg yoichi7_6 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6b1
            yi "Ghh! "

            show cg yoichi7_7 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6b2
            yi "S-Stop saying stupid crap like that and just get better, idiot!"

            voice audio.keitaro_vsy7_line5
            k "Hehe… Alright, Yoichi…"
        "What a handsome nurse...":
            $ working = True
            $ score_yoichi += 1
            voice audio.keitaro_vsy7_line4d1
            k "Thank you, Yoichi."

            voice audio.keitaro_vsy7_line4d2
            k "I’m so lucky to have such a handsome nurse taking care of me!"

            show cg yoichi7_6 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6b1
            yi "Ghh! "

            show cg yoichi7_7 with Dissolve(0.25)
            voice audio.yoichi_vsy7_line6b2
            yi "S-Stop saying stupid crap like that and just get better, idiot!"

            voice audio.keitaro_vsy7_line5
            k "Hehe… Alright, Yoichi…"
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

    show yoichi2_sleep at left2
    show yoichi2 confused3 at left2
    show keitaro2_sleep at right2
    show keitaro2 tired1 at right2
    voice audio.yoichi_v_soo1a
    yi "S-So…? How are you feeling?"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_thinking4b
    k "Not great, but I’m feeling better than yesterday…"

    hide yoichi2_sleep
    hide yoichi2 confused3
    show yoichi_sleep at left2
    show yoichi talking1 at left2
    voice audio.yoichi_v_conjunction1a2
    yi "Well, that’s good."
    $ renpy.pause (1.0, hard=True)

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_yoichi5
    k "By the way, Yoichi…"

    voice audio.keitaro_v_thinking2
    k "Are you and Hiro alright…?"

    hide yoichi_sleep
    hide yoichi talking1
    show yoichi2_sleep at left2
    show yoichi2 confused1 at left2
    voice audio.yoichi_v_confused1
    yi "Huh? Of course, we are. Why do you ask?"

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_well2
    k "Well, it seemed like you two were mad at each other yesterday… I wanna apologize if he’s being—"

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_compassion1b
    yi "Nah, we’re good. You don’t have to worry about that anymore. We’ve already had our talk."

    hide keitaro2_sleep
    hide keitaro2 worry3
    show keitaro_sleep at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Ahh, that’s great then… "

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "I know Hiro can make a big deal out of things after all…"

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_yeah1
    yi "Yeah, he can be pretty immature sometimes, but he’s trying his best."

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_compassion1a2
    yi "But like I said, don’t worry about it. You should just focus on getting better. "

    show keitaro talking3 at right2
    voice audio.keitaro_v_agree5c
    k "A-Ahh, right…"
    $ renpy.pause (1.0, hard=True)

    hide keitaro_sleep
    hide keitaro talking3
    show keitaro2_sleep at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_apology2
    k "I want to say sorry for causing so much trouble too, Yoichi… "

    show keitaro2 shy1 at right2
    voice audio.keitaro_v_thinking4c
    k "It’s really embarrassing… you had to carry me back to the camp."

    hide yoichi2_sleep
    hide yoichi2 talking1
    show yoichi_sleep at left2
    show yoichi panic1 at left2
    voice audio.yoichi_v_what3
    yi "H-Huh? How did you know that?"

    show keitaro2 shy4 at right2
    voice audio.keitaro_v_well1
    k "Well, the guys already filled me in about what happened after I passed out…"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking4b
    k "It’s kinda sad I didn’t see you all day yesterday…"

    show keitaro2 laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "But I’m really happy that you’re the first person I get to see today."

    hide yoichi_sleep
    hide yoichi panic1
    show yoichi2_sleep_blush2 at left2
    show yoichi2 annoyed3 at left2
    yi "..."

    hide yoichi2_sleep_blush2
    hide yoichi2 annoyed3
    show yoichi_sleep at left2
    show yoichi angry3 at left2
    voice audio.yoichi_v_conjunction1d
    yi "W-Well, they told me I had to take care of you, so it’s not like I had a choice anyway!"

    hide keitaro2_sleep
    hide keitaro2 laugh2
    show keitaro_sleep at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha! Of course, Yoichi!"

    hide yoichi_sleep
    hide yoichi angry3
    show yoichi2_sleep at left2
    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_thinking4b
    yi "A-Although, if you need anything at all… just tell me, alright?"

    show keitaro awkward1 at right2
    voice audio.keitaro_v_well1
    k "Well, my back is pretty sore from lying down for so long… I could really use a massage!"

    show yoichi2 tired1 at left2
    voice audio.yoichi_v_annoyed2
    yi "Psh, really now? I’m the one who carried you back to camp! I’m the one who needs a rub-down!"

    hide keitaro_sleep
    hide keitaro awkward1
    show keitaro2_sleep at right2
    show keitaro2 shy1 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah, s-sorry… I thought you said I could ask for anythi-"

    hide yoichi2_sleep
    hide yoichi2 tired1
    show yoichi_sleep at left2
    show yoichi pout1 at left2
    voice audio.yoichi_v_agree6a
    yi "Turn around."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_surprised7
    k "E-Eh?"

    show yoichi confused3 at left2
    voice audio.yoichi_v_conjunction1a1
    yi "Your back isn’t going to massage itself."

    show keitaro2 talking1 at right2
    voice audio.keitaro_v_agree5c
    k "A-Ah, r-right…"

    show yoichi talking3 at left2
    voice audio.yoichi_v_apology2
    yi "Take off your clothes. I’ll put some balm on your back and chest."

    show keitaro2 sad2 at right2
    voice audio.keitaro_v_mnn1a
    k "Hnn… I can barely move, Yoichi… Can you do it for me…?"

    hide yoichi_sleep
    hide yoichi talking3
    show yoichi_sleep_blush1 at left2
    show yoichi panic2 at left2
    yi "...!"

    show yoichi sigh2 at left2
    voice audio.yoichi_v_agree3c
    yi "F-Fine."


    $ foreplay_bg = "cabin"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Yoichi"
    $ label_afterforeplay = "afterforeplay_d19_yoichi"
    $ foreplay_costume_char1 = "sleep"
    $ foreplay_costume_char2 = "sleep"
    jump foreplay

label afterforeplay_d19_yoichi:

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

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music warm_touch loop

    show yoichi_sleep at left2
    show yoichi talking1 at left2
    show keitaro2_undie_blush1 at right2
    show keitaro2 relief1 at right2
    voice audio.yoichi_v_agree8c2
    yi "Alright, we’re done!"

    hide keitaro2_undie_blush1
    hide keitaro2 relief1
    show keitaro_undie_blush1 at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_doubt2
    k "W-What?!"

    show yoichi talking3 at left2

    yi "Yeah, you asked for a massage and I gave it to you."

    hide keitaro_undie_blush1
    hide keitaro surprised1
    show keitaro2_undie_blush1 at right2
    show keitaro2 sad4 at right2
    voice audio.keitaro_v_aww2
    k "Aww…"

    show yoichi annoyed1 at left2
    voice audio.yoichi_v_what2
    yi "What? Were you expecting something more?"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "What? Were you expecting something more?{fast}"
        "Let's go all the way.":
            $ working = True
            $ score_yoichi += 2
            hide keitaro2_undie_blush1
            hide keitaro2 sad4
            show keitaro_undie_blush1 at right2
            show keitaro playful1 at right2
            voice audio.keitaro_v_perv1a
            k "Let’s go all the way, Yoichi…"

            show yoichi laugh3 at left2
            voice audio.yoichi_v_happy2
            yi "Hahaha! And I thought I was the naughty one here. Finally stepping up today, huh?"

            hide keitaro_undie_blush1
            hide keitaro playful1
            show keitaro2_undie_blush1 at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_well2
            k "W-Well… We already kinda started anyway… And my fever’s not helping me feel any less warm either…"

            show yoichi playful3 at left2
            voice audio.yoichi_v_hehe1
            yi "Using the sick card to get what you want, eh? Classic. "

            voice audio.keitaro_v_mnn1b
            k "Mmnn… Come on, Yoichi…"

            show yoichi talking2 at left2
            voice audio.yoichi_v_agree9a2
            yi "Hell yeah! I’m gonna ‘come’ on you. But you gotta work a little and help me get off too, you know!"
        "Massage me down there too...":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 playful1 at right2
            voice audio.keitaro_v_perv1a
            k "Massage me down there too, Yoichi…"

            show yoichi laugh3 at left2
            voice audio.yoichi_v_happy2
            yi "Hahaha! And I thought I was the naughty one here. Finally stepping up today, huh?"

            show keitaro2 talking1 at right2
            voice audio.keitaro_v_well2
            k "W-Well… We already kinda started anyway… And my fever’s not helping me feel any less warm either…"

            show yoichi playful3 at left2
            voice audio.yoichi_v_hehe1
            yi "Using the sick card to get what you want, eh? Classic. "

            voice audio.keitaro_v_mnn1b
            k "Mmnn… Come on, Yoichi…"

            show yoichi talking2 at left2
            voice audio.yoichi_v_agree9a2
            yi "Hell yeah, I’m gonna ‘come’ on you~ But you gotta work a little and help me get off too, you know!"
        "I need 'medicine.'":
            $ working = True
            show keitaro2 tired2 at right2
            voice audio.keitaro_v_mnn1b
            k "Nnh… I need medicine…"

            show yoichi playful1 at left2
            voice audio.yoichi_v_hehe1
            yi "Oh I’m gonna inject you with ‘medicine’ alright."
        "Serve me 'breakfast'...":
            $ working = True
            $ score_yoichi -= 1
            show keitaro2 sad5 at right2
            voice audio.keitaro_v_thinking4b
            k "I’m hungry… Serve me some breakfast…"

            show yoichi playful1 at left2
            voice audio.yoichi_v_hah1
            yi "Heh! Hope you don’t mind having my sausage again then."
    hide yoichi_sleep
    hide yoichi playful1
    hide yoichi talking2
    show yoichi2_sleep at left2
    show yoichi2 playful3 at left2
    voice audio.yoichi_v_hah1
    yi "Since you’re sick and all, I’ll serve my meat right to your face~!"

    scene cg black with fade
    k "{i}From behind, Yoichi climbed onto the bed, crawling all the way down to my crotch, placing his hips right on top of my face.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg black with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music opposites_attract loop

    jump day19_yoichi_6

label day19_aftersxyoichi:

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

    if minigame_success == True:
        show keitaro2_sleep at left2
        show keitaro2 tired1 at left2
        show yoichi_sleep at right2
        show yoichi relief4 at right2
        voice audio.yoichi_v_annoyed5c
        yi "Ugh, that felt so fucking good. "

        show yoichi relief2 at right2
        voice audio.yoichi_v_relief2
        yi "Man, I’ve never felt this horny in my entire life."

        show yoichi playful1 at right2
        voice audio.yoichi_v_hehe1
        yi "Who knew taking it in would be that awesome?!"

        show yoichi playful3 at right2
        voice audio.yoichi_v_hah2
        yi "Hah! Your dick is the perfect size, Keitaro! It just glides right in so easily!"

        hide yoichi_sleep
        hide yoichi playful3
        show yoichi2_sleep at right2
        show yoichi2 grin1 at right2
        voice audio.yoichi_v_happy2
        yi "I needed a release like that so freaking bad!"

        show yoichi2 smile1 at right2
        yi "P-Plus, it’s way better when I’m doing it with you, 'cause, you know…"

        show yoichi2 confused3 at right2
        voice audio.yoichi_v_confused1
        yi "H-Huh…?"
        voice audio.keitaro_v_snore1a
        k "Zzz…Zzzzz…"

        hide yoichi2_sleep
        hide yoichi2 confused3
        show yoichi_sleep at right2
        show yoichi laugh3 at right2
        voice audio.yoichi_v_happy2
        yi "Haha! I must’ve made him feel so good that it knocked him out!"

        show yoichi playful3 at right2
        voice audio.yoichi_v_hah2
        yi "Heh! Can’t be helped! Anyone would’ve passed out if they got that kind of service from me!"
        yi "W-Well, I guess I’d better get a towel and clean this up… Don’t want Mr. Perfect yelling at me later for this."
    else:
        show keitaro2_sleep at left2
        show keitaro2 tired1 at left2
        show yoichi_sleep at right2
        show yoichi relief4 at right2
        voice audio.yoichi_v_annoyed5c
        yi "Ugh, that felt so good. "

        hide yoichi_sleep
        hide yoichi relief4
        show yoichi2_sleep at right2
        show yoichi2 playful3 at right2
        voice audio.yoichi_v_hah1
        yi "I needed a release like that so freaking bad…"

        show yoichi2 playful1 at right2
        voice audio.yoichi_v_hehe1
        yi "P-Plus, it’s way better when I’m doing it with you, cause, you know…"

        show yoichi2 confused3 at right2
        voice audio.yoichi_v_confused1
        yi "H-Huh…?"

        voice audio.keitaro_v_snore1a
        k "Zzz…ZZZzz…."

        hide yoichi2_sleep
        hide yoichi2 confused3
        show yoichi_sleep at right2
        show yoichi laugh3 at right2
        voice audio.yoichi_v_happy2
        yi "Haha! Passing out after getting your milk, huh?"

        show yoichi talking2 at right2
        yi "You must be really tired, huh Keitaro? "

        show yoichi playful3 at right2
        voice audio.yoichi_v_hah2
        yi "Heh… I made you do so much so early in the morning, after all."

        show yoichi talking1 at right2
        voice audio.yoichi_v_conjunction1d
        yi "Oh well~! Better go clean all this mess up."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music warm_touch loop

    show keitaro2_sleep at left2
    show keitaro2 tired1 at left2
    show yoichi_camp at right2
    show yoichi relief4 at right2
    voice audio.yoichi_v_relief1
    yi "There… Is that clean enough? "

    hide yoichi_camp
    hide yoichi relief4
    show yoichi2_camp_blush1 at right2
    show yoichi2 shy1 at right2
    yi "..."

    show yoichi2 confident2 at right2
    voice audio.yoichi_v_thinking1
    yi "I hope you feel better soon."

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
    play music adventure loop

    show hiro2_camp at right
    show hiro2 confused1 at right
    show hunter2_camp at center
    show hunter2 thinking1 at center
    show natsumi2_camp at left
    show natsumi2 thinking1 at left
    voice audio.hiro_v_thinking3a
    hi "Hmm…"
    hu "..."

    show natsumi2 sigh1 at left
    voice audio.natsumi_v_sigh3
    n "I think we’ve hit a dead end… What do we do now, Hiro?"

    show hiro2_camp at p4_3
    show hiro2 confused1 at p4_3
    show hunter2_camp at p4_2
    show hunter2 thinking1 at p4_2
    show natsumi2_camp at p4_1
    show natsumi2 sigh1 at p4_1
    with move

    show yoichi_camp at p4_4
    show yoichi talking2 at p4_4
    with dissolve

    voice audio.yoichi_v_hey2
    yi "Hey, losers!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_3
    show hiro angry3 at p4_3
    voice audio.hiro_v_hey2
    hi "H-Hey! Why are you here?! Aren’t you supposed to be taking care of Keitaro?"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p4_4
    show yoichi2 talking3 at p4_4
    voice audio.yoichi_v_compassion1c
    yi "Chill. I’m just here to take a break."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    voice audio.natsumi_v_yoichi4
    n "Yoichi, did you give Keitaro his medicine?"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p4_4
    show yoichi talking2 at p4_4
    voice audio.yoichi_v_agree9a1
    yi "Yup! He literally 'drank' it all the way down!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Oh, that’s good. Are you going to grab him something to eat while you’re here too?"

    show yoichi laugh2 at p4_4
    voice audio.yoichi_v_happy2
    yi "Haha! No need for that. I’ve already 'fed' him a lot of meat too."

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_surprised1
    hu "Oh, then maybe you’re here to eat? You can join us if you want."

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_disagree2
    yi "Nah, I already 'ate' a lot too. I told you. I’m just taking a break."

    hide hiro_camp
    hide hiro angry3
    show hiro2_camp at p4_3
    show hiro2 confused1 at p4_3
    voice audio.hiro_v_suspicious1
    hi "What’s with that tone, Wolfboy? You sound awfully suspicious… "

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p4_4
    show yoichi2 playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "Pfft! You’re just jealous that you weren’t there to take care of Keitaro."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_3
    show hiro angry4 at p4_3
    voice audio.hiro_v_angry3
    hi "Grr! You probably just took a nap instead of watching him! Admit it!"

    hide yoichi2_camp
    hide yoichi2 playful3
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_whatever1
    yi "Whatever, Torch-head!"

    show hiro pout1 at p4_3
    voice audio.hiro_v_hmph2
    hi "Hmph!"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_4
    show yoichi2 talking3 at p4_4
    voice audio.yoichi_v_soo1b
    yi "So, did you guys get any leads on the photo thingy?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_1
    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_unsure1
    n "Unfortunately, we’re still kind of stuck there…"

    show hunter shy3 at p4_2
    voice audio.hunter_v_agree4b1
    hu "Yeah, we followed Taiga around to see if he was doing anything suspicious."

    show hunter thinking2 at p4_2
    voice audio.hunter_v_thinking2
    hu "We’ve observed his daily routine, and it was surprisingly normal."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree3a
    n "Yeah, we even saw him in the shower, but he didn’t do anything out of the ordinary…"

    show hiro laugh3 at p4_3
    voice audio.hiro_v_laugh1
    hi "Haha! His willy is way smaller than mine!"

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_disagree3a
    n "I don't think so, Hiro... Taiga's looked like it was about the same size as Keitaro’s! "

    show hunter talking2 at p4_2
    voice audio.hunter_v_agree1a
    hu "Yeah… And wasn’t Keitaro’s a bit bigger than yours? I remember from when we took a bath together…"

    show hiro panic2 at p4_3
    voice audio.hiro_v_panic3
    hi "What?! No way!"

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_doubt1
    yi "What the hell?! Did you guys seriously just follow him around to compare dick sizes?!"

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_apology5
    yi "Bunch of pervs."

    show natsumi shy1 at p4_1
    voice audio.natsumi_v_disagree2
    n "O-Of course not! We weren’t there just to look at that, Yoichi!"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_conjunction2
    n "Actually, after his shower, we saw Taiga grab some kind of book!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_agree4b1
    hu "Yeah, that really surprised me… I didn’t think Taiga was much of a reader."

    hide hiro_camp
    hide hiro panic2
    show hiro2_camp at p4_3
    show hiro2 sigh3 at p4_3
    voice audio.hiro_v_sigh1
    hi "*sigh* Unfortunately, I don’t think that helps us out at all…"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_1
    show natsumi2 thinking2 at p4_1
    voice audio.natsumi_v_thinking1
    n "M-Maybe he’s actually innocent…?"

    show hunter confused3 at p4_2
    voice audio.hunter_v_confused2
    hu "And Keitaro is guilty? I don’t believe that."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p4_4
    show yoichi sigh1 at p4_4
    voice audio.yoichi_v_sigh2
    yi "I can’t believe you guys seriously didn’t learn anything today!"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at p4_3
    show hiro angry1 at p4_3
    voice audio.hiro_v_rush4
    hi "Oh, come on. It’s not like you could have done any better!"

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_apology5
    yi "Pfft! Of course I could!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_3
    show hiro2 annoyed2 at p4_3
    voice audio.hiro_v_sarcastic1
    hi "Oh yeah? What would you have done then?"

    show yoichi talking1 at p4_4
    voice audio.yoichi_v_conjunction1a2
    yi "Well, at least I know the picture was already taken! Do you really expect him to do something suspicious so long after?"

    show natsumi2 thinking1 at p4_1
    voice audio.natsumi_v_thinking1
    n "Hmm… Yoichi has a point… I don’t see why Taiga would make a move now…"

    show natsumi2 talking4 at p4_1
    voice audio.natsumi_v_doubt4a
    n "Maybe we should look at this from a different perspective…"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p4_4
    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "Have you actually tried asking anyone in the camp what they were doing at the exact time it says on the picture?"

    voice audio.yoichi_v_conjunction1a2
    yi "You know, like actually investigate."

    show hunter amazed1 at p4_2
    voice audio.hunter_v_amazed1
    hu "That’s a good idea! Maybe someone saw something that morning. Someone who can give us an actual clue about our suspect!"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    voice audio.natsumi_v_agree3a
    n "Then we’ll figure out exactly what happened during the time the picture was taken! "

    voice audio.natsumi_v_thinking3c
    n "The information we gather might not be arranged perfectly, but we can put the pieces together ourselves!"

    hide hiro2_camp
    hide hiro2 annoyed2
    show hiro_camp at p4_3
    show hiro panic2 at p4_3
    voice audio.hiro_v_panic4
    hi "What?! Don’t you guys think it’ll look suspicious if we just go around asking people something like that?! "

    hide hunter_camp
    hide hunter amazed1
    show hunter2_camp at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_v_conjunction4d1
    hu "Well… it’s the only chance we’ve got, Hiro. If you have any better ideas, we’re all ears…"

    show hiro pout2 at p4_3
    voice audio.hiro_v_hmph2
    hi "Hmph. Fine. I guess we don’t have any other choice."

    voice audio.hunter_v_agree3b2
    hu "Alright, then it’s settled! Let’s ask everyone we can think of if they know anything!"

    show hunter2 thinking2 at p4_2
    voice audio.hunter_v_thinking1
    hu "I’ll try to take notes along the way."

    show natsumi amazed1 at p4_1
    voice audio.natsumi_v_amazed3
    n "I’m impressed, Yoichi! We wouldn’t have been able to figure this out if it wasn’t for you!"

    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh2
    yi "I really didn’t expect you guys to be this dumb…"

    hide hiro_camp
    hide hiro pout2
    show hiro2_camp at p4_3
    show hiro2 pout2 at p4_3
    voice audio.hiro_v_hmph2
    hi "Hmph! I could’ve thought of that too! "

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_rush4d
    yi "Oh, come on, Torch-head~ Just admit that I’m smarter than you~"

    show natsumi talking4 at p4_1
    voice audio.natsumi_v_rush3
    n "Ah! Let’s not waste any more time and try to get this done early – we don’t want Sir Goro to finalize his decision and expel Keitaro while we’re on our investigation!"

    hide hunter2_camp
    hide hunter2 thinking2
    show hunter_camp at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_agree1a
    hu "That’s right! Let’s go!"

    hide hiro2_camp
    hide hiro2 pout2
    show hiro_camp at p4_3
    show hiro talking1 at p4_3
    voice audio.hiro_v_thinking1
    hi "So, where do we go first?"

    show natsumi talking3 at p4_1
    voice audio.natsumi_v_thinking1
    n "Remember, we need to ask people cautiously! There’s no use in pointing fingers at them and raising suspicion!"

    jump day19_investigationyoichi

label day19_kitchenyoichi:
    $ working = True
    $ inv_aiden = True
    $ inv_left -= 1
    show hiro talking2 at p4_3
    voice audio.hiro_v_idea1
    hi "Oh! I have an idea! Why don’t we go and ask Bro-Aiden? "
    hi "He’s usually awake before everyone else! He might have even come across our suspect!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_compliment1b
    n "I think that’s a good idea, Hiro! Sir Aiden usually wakes up at the same time as Scoutmaster Yoshi!"
    n "I’m positive that he knows what happened during the morning! "

    show hunter talking3 at p4_2

    hu "If that’s the case, then we should head to the kitchen."

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree2a
    hi "Yup! He’s probably working in the kitchen right now."

    voice audio.hiro_v_rush3
    hi "Come on guys, let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro_camp at p5_3
    show hiro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 smile2 at p5_5
    voice audio.aiden_v_impressed3a
    a "Oh! Look what we have here~"
    a "You boys hungry?"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p5_3
    show hiro2 smile2 at p5_3
    voice audio.hiro_v_disagree2
    hi "Not really, bro!"
    hi "We just wanted to ask you some questions."

    show aiden2 confused2 at p5_5
    voice audio.aiden_v_confused1a
    a "Questions? About what?"

    show hiro2 confused1 at p5_3
    voice audio.hiro_v_thinking1
    hi "It’s actually about what happened back at the beach. "

    show aiden2 surprised1 at p5_5
    voice audio.aiden_v_surprised3a
    a "Yikes! You mean all the drama when we left? That was a heck of a scene, wasn't it?"
    a "I haven’t seen Gramps that mad in a long time! "

    hide aiden2_apron2
    hide aiden2 surprised1
    show aiden_apron2 at p5_5
    show aiden thinking1 at p5_5
    voice audio.aiden_v_conjunction1b
    a "Anyways, what is it you wanted to ask me about?"

    show hiro2 talking1 at p5_3
    voice audio.hiro_v_conjunction2c
    hi "Well… We wanted to know if you noticed anything weird in the morning before that incident happened… "
    hi "Specifically around 7:00 AM."

    hide aiden_apron2
    hide aiden thinking1
    show aiden2_apron2 at p5_5
    show aiden2 thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Hmm… That’s a pretty specific question."
    a "I was probably just making breakfast around then…"

    show aiden2 confused1 at p5_5
    voice audio.aiden_v_suspicious1
    a "Why did you want to ask about that, anyway?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_3
    show hiro talking1 at p5_3
    voice audio.hiro_v_thinking1
    hi "I-It’s just that… we really think that Keitaro was framed! Somebody else took the picture and is trying to blame Keitaro for it!"

    show aiden2 surprised2 at p5_5
    voice audio.aiden_v_surprised2b
    a "Ohh, so that’s what’s going on here! "
    a "You guys are having a little investigation, huh? That’s really cute! "

    show hiro sad1 at p5_3
    voice audio.hiro_v_aiden9
    hi "We’re serious, bro! I really don’t want Keitaro to leave the camp like this!"
    hi "We know that nobody will believe us if we don’t have any proof, so we’re trying to get some answers!"

    show aiden2 compassion2 at p5_5
    voice audio.aiden_v_sad1
    a "Aww~ Don’t worry, boys! Your big bro Aiden is on your side! I knew from the start that Keitaro would never do something like that! "
    a "But, as much as I want to defend him from Gramps, I don’t have any proof either, you guys."

    hide aiden2_apron2
    hide aiden2 compassion2
    show aiden_apron2 at p5_5
    show aiden thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Getting that old man to stop one of his tirades isn’t exactly easy."
    a "He’s probably in the middle of his midlife crisis, anyways!"

    show natsumi awkward1 at p5_1
    voice audio.natsumi_v_aiden1
    n "S-Sir Aiden!"

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "HAH! Buttcheeks has a point though – the old man really doesn’t know how to relax!"

    show aiden grin2 at p5_5
    voice audio.aiden_v_compassion2a
    a "Don’t worry, Natsumi! I’m just kidding around!"

    voice audio.aiden_v_conjunction1a
    a "Anyway, how do you all plan to sort this mess out?"

    hide hiro_camp
    hide hiro sad1
    show hiro2_camp at p5_3
    show hiro2 talking1 at p5_3
    voice audio.hiro_v_conjunction2a
    hi "Well... we’re trying to go around the camp, asking anyone who might have seen something."
    hi "I’m sure we’ll figure things out once we’ve gathered enough clues!"
    hi "That’s why we wanted to ask you what you saw that morning!"

    show aiden talking5 at p5_5
    voice audio.aiden_v_agree3d
    a "Oh. Alright… "

    hide aiden_apron2
    hide aiden talking5
    show aiden2_apron2 at p5_5
    show aiden2 thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Hmm… Let me see if I can still remember anything…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_day sepia with dissolve
    play music beachside_day loop

    show yoshinori_naked sepia at left2
    show yoshinoria surprised1 sepia at left2
    show aiden2_naked sepia at right2
    show aiden2a tired1 sepia at right2
    voice audio.yoshinori_v_aiden1
    yo "Aiden, wake up. We still need to prepare breakfast for the campers."

    show aiden2a talking4 sepia at right2
    voice audio.aiden_v_sigh4a
    a "Hnghh… Five more minutes, Yoshi…"

    hide yoshinori_naked sepia
    hide yoshinoria surprised1 sepia
    show yoshinori2_naked sepia at left2
    show yoshinori2a talking2 sepia at left2
    voice audio.yoshinori_v_surprised3a
    yo "It’s 7:00 AM! You’re already late!"

    show aiden2a surprised3 sepia at right2
    voice audio.aiden_v_surprised1a
    a "S-Seven what…?"
    a "7:00 AM?!"

    show aiden2a surprised5 sepia at right2
    voice audio.aiden_v_woah1
    a "Whoa! We’re already late for today’s breakfast! Gramps is gonna be so mad about this!"

    hide yoshinori2_naked sepia
    hide yoshinori2a talking2 sepia
    show yoshinori_naked sepia at left2
    show yoshinoria sad2 sepia at left2
    voice audio.yoshinori_v_apology1
    yo "I’m sorry… This is probably my fault for not letting you get enough sleep last night."

    show aiden2a smile2 sepia at right2
    voice audio.aiden_v_compassion1a
    a "Hehe, it’s alright."
    a "I’ll be off now!"

    show yoshinoria talking2 sepia at left2
    voice audio.yoshinori_v_surprised1a
    yo "W-Wait! Put some clothes on at least!"

    show aiden2a compassion4 sepia at right2
    voice audio.aiden_v_oops1c
    a "Whoops! "

    show cg_blur
    show natsumi_camp at p5_1
    show natsumi awkward1 at p5_1
    show hunter2_camp at p5_2
    show hunter2 awkward1 at p5_2
    show hiro2_camp at p5_3
    show hiro2 awkward1 at p5_3
    show yoichi_camp at p5_4
    show yoichi surprised1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 smile2 at p5_5
    with dissolve

    voice audio.yoichi_v_doubt1
    yi "What the heck, Buttcheeks? Are you sure this story has anything to do with what we’re asking you about?!"

    show hunter2 shy2 at p5_2
    voice audio.hunter_v_really1
    hu "A-And you slept naked… beside Scoutmaster Yoshi?"

    hide aiden2_apron2
    hide aiden2 smile2
    show aiden_apron2 at p5_5
    show aiden annoyed3 at p5_5
    voice audio.aiden_v_angry1
    a "Hey! I worked really ‘hard’ the night before that! It was too hot to wear anything in that tent!"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_whatever3
    yi "Whatever! Will you just hurry up with your story?"

    show aiden laugh2 at p5_5
    voice audio.aiden_v_conjunction1b
    a "Oh, right! Haha! Now going back to that morning…"

    hide natsumi_camp
    hide natsumi awkward1
    hide hunter2_camp
    hide hunter2 shy2
    hide hiro2_camp
    hide hiro2 awkward1
    hide yoichi2_camp
    hide yoichi2 annoyed2
    hide aiden_apron2
    hide aiden laugh2
    hide cg_blur
    with dissolve

    scene bg_beach_day_tent sepia with dissolve
    show aiden_apron2 sepia at right2
    show aidena thinking1 sepia at right2
    show yoshinoria_camp sepia at left2
    show yoshinoria confident1 sepia at left2
    a "{i}(As soon as Yoshi and I were prepped, we headed straight to the campfire site.){/i}"

    voice audio.aiden_v_thinking1
    a "Hmm… The campfire has already burned out. We’re gonna need some fresh firewood before I can get started with cooking!"

    voice audio.yoshinori_v_compassion2a
    yo "Oh, I chopped some extra pieces yesterday – I’ll go get them for you!"

    show aidena smile2 sepia at right2
    voice audio.aiden_v_agree2b
    a "Sure, Yoshi! Thanks for the help!"

    hide yoshinoria_camp sepia
    hide yoshinoria confident1 sepia
    with dissolve

    show aiden_apron2 sepia at center
    show aidena grin1 sepia at center
    with move

    voice audio.aiden_v_agree3m
    a "Alright, I should start prepping the ingredients while I’m at it."

    show taiga2_sleep sepia at right2
    show taiga2a shy1 sepia at right2
    with moveinright

    show aiden_apron2 sepia at left2
    show aidena surprised5 sepia at left2
    with move

    voice audio.aiden_v_taiga1
    a "Whoa, Taiga! Slow down! You’re up early! What’s up?"

    show taiga2a shy2 sepia at right2
    voice audio.taiga2_v_thinking1d
    t "Oh… Ummm… "

    hide aiden_apron2 sepia
    hide aidena surprised5 sepia
    show aiden2_apron2 sepia at left2
    show aiden2a confused1 sepia at left2
    voice audio.aiden_v_worry1b
    a "Is there anything I can help you with?"

    show taiga2a thinking1 sepia at right2
    voice audio.taiga_v_i1
    t "I, uh... just wanted to know when breakfast would be ready! "

    show taiga2a compassion6 sepia at right2
    voice audio.taiga_v_agree1b
    t "Yeah, that's it!"
    t "Is it soon? I'm super hungry!"

    show aiden2a worry2 sepia at left2
    voice audio.aiden_v_apology2
    a "Oh, sorry buddy. I’m still prepping the ingredients!"

    show aiden2a smile2 sepia at left2
    a "It’ll be done soon, though!"

    show aiden2a talking1 sepia at left2
    voice audio.aiden_v_idea1
    a "Why don't you go ahead and wake everyone up?"
    a "I should be done by then!"

    show taiga2a talking5 sepia at right2
    voice audio.taiga_v_agree2b
    t "R-Right…! Sure! Thanks!"

    hide taiga2_sleep sepia
    hide taiga2a talking5 sepia
    with dissolve

    show aiden2_apron2 sepia at center
    show aiden2a thinking4 sepia at center
    with move

    voice audio.aiden_v_thinking1
    a "Hmm... He seems to be in a hurry."

    show aiden2a grin2 sepia at center
    voice audio.aiden_v_conjunction2a
    a "I guess he’s probably really hungry."
    a "I should get some breakfast prepped quick!"

    show aiden2a confused2 sepia at center
    voice audio.aiden_v_confused1a
    a "E-Eh…? What’s that…?"

    show aiden2_apron2 sepia at p5_5
    show aiden2a confused2 sepia at p5_5
    with move

    hide aiden2_apron2 sepia
    hide aiden2a grin2 sepia
    show aiden_apron2 sepia at p5_5
    show aidena surprised4 sepia at p5_5
    voice audio.aiden_v_thinking2
    a "A bag…?"
    a "What’s this doing out here…? "

    show aidena normal1 sepia at p5_5
    voice audio.aiden_v_conjunction2b
    a "Oh, well. I guess I should just give it to Yoshi to find out who it belongs to."
    a "Someone must’ve left it outside by mistake."

    show yoshinoria_camp sepia at left2
    show yoshinoria talking1 sepia at left2
    with dissolve

    voice audio.yoshinori_v_aiden4
    yo "Hey, Aiden. Here’s the firewood you needed."

    show aiden_apron2 sepia at right2
    show aidena smile2 sepia at right2
    with move

    voice audio.aiden_v_gratitude1
    a "Oh thanks, Yoshi!"

    voice audio.aiden_v_conjunction1b
    a "By the way, Yoshi! Someone left this bag out here… I’m not sure who it belongs to though!"

    show yoshinoria thinking1 sepia at left2
    voice audio.yoshinori_v_thinking1
    yo "That’s weird… I didn’t see this here last night when I checked on everyone…"

    show aidena grin1 sepia at right2
    voice audio.aiden_v_request1
    a "Either way, can you take care of it? I’m sure someone will be looking for it sooner or later."

    show yoshinoria talking3 sepia at left2
    voice audio.yoshinori_v_compassion2a
    yo "Sure thing, Aiden! I was about to do some morning patrol work too!"

    voice audio.aiden_v_confident2
    a "Alright! I’ll just call everyone when it’s time for breakfast!"

    show yoshinoria talking1 sepia at left2
    voice audio.yoshinori_v_agree6a
    yo "Got it!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_kitchen_day with dissolve

    show natsumi_camp at p5_1
    show natsumi thinking1 at p5_1
    show hunter2_camp at p5_2
    show hunter2 thinking1 at p5_2
    show hiro2_camp at p5_3
    show hiro2 confused1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 thinking4 at p5_5
    voice audio.aiden_v_conjunction2b
    play music warm_touch loop
    a "And that’s about it…"
    a "I really don’t know what happened after that since I was already focused on cooking breakfast."

    show hiro2 confused2 at p5_3
    voice audio.hiro_v_thinking3a
    hi "The bag that you found, Bro-Aiden. Was Taiga the one holding it?"

    show aiden2 thinking3 at p5_5
    voice audio.aiden_v_disagree2
    a "I don’t think so… He wasn’t carrying anything as far as I remember!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_2
    show hunter confused3 at p5_2
    voice audio.hunter_v_thinking1
    hu "Taiga seemed pretty strange in Sir Aiden’s story…"

    show yoichi angry3 at p5_4
    voice audio.yoichi_v_agree4
    yi "Yeah, but it doesn’t prove anything! This is going nowhere!"

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_comeon2
    n "Don’t think like that, Yoichi! I’m sure we’ll be able to figure this out!"

    show aiden2 sad4 at p5_5
    voice audio.aiden_v_apology2
    a "I’m sorry I couldn’t give you the answers you needed… That’s really everything I can remember…"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p5_3
    show hiro compassion3 at p5_3
    voice audio.hiro_v_relief1
    hi "Ah! Don’t worry, Bro-Aiden! We’re lucky we have you as a witness!"
    hi "I’m sure this is part of the big puzzle we’re trying to solve!"

    hide aiden2_apron2
    hide aiden2 sad4
    show aiden_apron2 at p5_5
    show aiden talking1 at p5_5
    voice audio.aiden_v_agree3b
    a "Alright! If you boys don’t mind then, I’ll get back to work!"

    show hiro smile2 at p5_3
    voice audio.hiro_v_gratitude2
    hi "Ah, that’s right..! Thanks for giving us your time, bro! See you later then!"

    show aiden grin1 at p5_5
    voice audio.aiden_v_goodbye1
    a "Good luck with your investigation! Seeya!"

    hide aiden_apron2
    hide aiden grin1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    show hunter_camp at p4_2
    show hunter confused3 at p4_2
    show hiro_camp at p4_3
    show hiro smile2 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry3 at p4_4
    with move

    jump day19_afterinvyoichi

label day19_messhallyoichi:
    $ working = True
    $ inv_edlee = True
    if inv_left < 4:
        hide natsumi_camp
        hide natsumi smile2
        hide natsumi talking1
        hide natsumi agree1
        show natsumi2_camp at p4_1
        show natsumi2 thinking2 at p4_1
        voice audio.natsumi_v_thinking1
        n "How about we check the mess hall? I’m sure everyone’s still having breakfast there!"

        show yoichi annoyed1 at p4_4
        yi "Weren’t we just there a while ago?"

        show hiro talking2 at p4_3
        voice audio.hiro_v_agree1
        hi "Well, no use complaining about it now, Wolfboy! There’s bound to be somebody there who can help us! "

        show natsumi2 talking1 at p4_1
        voice audio.natsumi_v_agree5a
        n "Alright, let’s go!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_messhall_day_crowd with fade
        $ location = location_messhall
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop
        play bgsound messhall loop

        show natsumi_camp at p4_1
        show natsumi normal1 at p4_1
        show hunter_camp at p4_2
        show hunter normal1 at p4_2
        show hiro_camp at p4_3
        show hiro normal1 at p4_3
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4

    $ inv_left -= 1
    show natsumi_camp at p8_5a
    show natsumi normal1 at p8_5a
    show hunter_camp at p8_6a
    show hunter normal1 at p8_6a
    show hiro_camp at p8_7a
    show hiro awkward2 at p8_7a
    show yoichi_camp at p8_8a
    show yoichi normal1 at p8_8a
    with move

    show lee_camp at p8_1a
    show lee normal2 at p8_1a
    show eduard_camp at p8_2a
    show eduard normal1 at p8_2a
    with dissolve

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p8_8a
    show yoichi2 playful1 at p8_8a
    voice audio.yoichi_v_hah1
    yi "I think we found our targets! Look at those two dunderheads over there!"
    yi "Those two are always hanging around our suspect."
    yi "If anyone’s gonna know what that twerp’s been up to, it’s them, right? "

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p8_6a
    show hunter2 thinking2 at p8_6a
    voice audio.hunter_v_doubt2
    hu "Ummm… Wouldn’t that be a bad idea…?"
    hu "I mean… they’re Taiga’s closest friends. I’m not sure if we can even get any information from them that would get Taiga in trouble."

    show hiro talking1 at p8_7a
    voice audio.hiro_v_agree4c
    hi "Yeah! I bet they’ll even lie to us just to save Taiga’s ass!"

    show natsumi confident1 at p8_5a
    voice audio.natsumi_v_confident1
    n "Don’t worry, Hiro! It’s pretty easy to spot a liar."
    n "This is the perfect opportunity to ask Eduard and Lee, since Taiga doesn’t seem to be around them."

    show natsumi grin1 at p8_5a
    n "If they try to cover up for Taiga, they’ll only become accessories to the crime!"

    show hiro talking3 at p8_7a
    voice audio.hiro_v_agree3a
    hi "Alright, but you go talk to them. I don’t want to deal with those two."

    show natsumi grin3 at p8_5a
    voice audio.natsumi_v_relief1
    n "Leave it to me!"

    show natsumi_camp at p8_3a
    show natsumi talking1 at p8_3a
    with move

    voice audio.natsumi_v_greeting3b
    n "Good morning, Eduard and Lee!"

    show eduard annoyed2 at p8_2a
    voice audio.eduard_v_response2
    e "Eww… Why are you talking to us?"

    show natsumi surprised1 at p8_3a
    voice audio.natsumi_v_surprised1
    n "Oh! I just needed a minute of your time, if that’s alright."

    show eduard confused4 at p8_2a
    voice audio.eduard_v_confused4a
    e "Huh? Are you seriously that desperate to find new friends? "

    show natsumi talking2 at p8_3a
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, it won’t take long! I just want to ask you guys a few questions, and I’ll be on my way!"

    show eduard angry4 at p8_2a
    voice audio.eduard_v_agree3b
    e "Fineee. What do you want?"

    show natsumi talking1 at p8_3a
    voice audio.natsumi_v_conjunction8c
    n "Do the two of you happen to know anything about what happened back at the beach?"

    show lee confident3 at p8_1a
    voice audio.lee_v_thinking1
    l "He’s most assuredly asking about Keitaro’s misdeed."

    show eduard surprised1 at p8_2a
    voice audio.eduard_v_omg1
    e "Oh, my god. You really had the nerve to ask us about that?!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p8_3a
    show natsumi2 thinking3 at p8_3a
    voice audio.natsumi_v_agree1a
    n "I just wanted to—"

    show eduard annoyed1 at p8_2a
    voice audio.eduard_v_disagree3
    e "Nope! Nuh-uh! We don’t know anything, byeeeee~!"

    show natsumi2_camp at p8_5a
    show natsumi2 sad1 at p8_5a
    with move

    show hiro playful1 at p8_7a
    voice audio.hiro_v_boastful1
    hi "See? I told you."

    show natsumi2 sad2 at p8_5a
    voice audio.natsumi_v_unsure1c
    n "W-Well, at least we tried…?"
    n "You were right, Hiro. There really was no point in asking these guys."

    show natsumi2 thinking2 at p8_5a
    voice audio.natsumi_v_thinking3a
    n "They probably helped Taiga take the picture, and are trying to cover for him…"

    show lee_camp at p6_1
    show lee angry1 at p6_1
    show eduard_camp at p6_2
    show eduard annoyed2 at p6_2
    show natsumi2_camp at p6_3
    show natsumi2 thinking2 at p6_3
    show hunter2_camp at p6_4
    show hunter2 thinking2 at p6_4
    show hiro_camp at p6_5
    show hiro playful1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 playful1 at p6_6
    with move

    voice audio.eduard_v_hashtag1a
    e "Umm, excuse me?! We’re still right here!"
    e "We can totally hear you badmouthing us!"

    show eduard angry2 at p6_2
    voice audio.eduard_v_rage3
    e "How dare you accuse us of such things!"

    show lee thinking2 at p6_1
    voice audio.lee_v_thinking2
    l "Hmmm… Given the fact that Keitaro is about to face expulsion due to his own mischief…"

    show lee confident4 at p6_1
    voice audio.lee_v_unimpressed1
    l "They must have become desperate and are seeking to pass the blame onto anyone!"

    show hiro angry5 at p6_5
    voice audio.hiro_v_ugh2
    hi "Just admit it! You three were behind this! "

    show eduard angry5 at p6_2
    voice audio.eduard_v_celebrate2
    e "Oh my god! I can’t believe what I’m hearing! "
    e "There’s no one else in this camp who has a camera to take that picture of Sir Goro!"

    show natsumi2 talking2 at p6_3
    voice audio.natsumi_v_but3
    n "But it’s also possible that someone else used Keitaro’s camera."

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_angry2
    e "So, you’re saying we stole Keitaro’s camera, and it just magically appeared back in your tent along with that embarrassing photo?"

    show natsumi2 panic1 at p6_3
    voice audio.natsumi_v_disagree1
    n "N-no… That’s not what we meant—"

    show natsumi2 angry2 at p6_3
    voice audio.natsumi_v_suspicious1
    n "W-Wait! How did you two know about the photo and Keitaro's missing camera…?"
    n "I could’ve sworn you guys weren’t there when it all happened."

    show eduard playful2 at p6_2
    voice audio.eduard_v_doubt1
    e "Duh?! Taiga gave us the news, you dummy!"

    show lee talking2 at p6_1
    voice audio.lee_v_agree1c
    l "That scandal was already widespread news around the camp. So, it’s only normal that Taiga would receive information about it."

    show natsumi2 angry1 at p6_3
    n "..."

    show eduard laugh5 at p6_2
    voice audio.eduard_v_laugh2
    e "It’s no wonder Sir Goro was so angry at you guys! "

    show lee talking1 at p6_1
    voice audio.lee_v_agree1a
    l "Indeed. It’s only natural that lawbreakers should be punished!"
    l "You are all just wasting your time. You should accept your punishment and move on."

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p6_3
    show natsumi serious1 at p6_3
    voice audio.natsumi_v_conjunction1
    n "Can we at least ask you one more question…?"

    show eduard sigh2 at p6_2
    voice audio.eduard_v_sigh5
    e "Ugh… You guys just don’t know when to give up, do you? "

    show lee sigh4 at p6_1
    voice audio.lee_v_sigh3
    l "Let’s just get it over with, Eduard. I don’t want these nincompoops trailing us all day begging for answers. "

    show natsumi talking3 at p6_3
    voice audio.natsumi_v_thinking2a
    n "All we want to know is, do you two remember anything from around 7:00 AM that day?"

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_surprised2d
    e "Like, why would anyone be up at 7:00 AM? I don’t even-"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at p6_6
    show yoichi angry6 at p6_6
    voice audio.yoichi_v_surprised2a
    yi "JUST ANSWER THE GODDAMN QUESTION!" with vpunch

    show eduard surprised2 at p6_2
    voice audio.eduard_v_surprised1d
    e "Okay, okay, sheesh! Your questions are too specific!"
    e "I’m having a hard time remembering what happened then exactly, but I’ll try…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_day sepia
    play music beachside_day loop
    show lee_sleep sepia at left2
    show leea tired1 sepia at left2
    show eduard_sleep sepia at right2
    show eduarda relief5 sepia at right2
    show eduard_cucumber3 sepia at right2
    with dissolve

    e "{i}(Umm… So… Lee and I were sleeping oh-so peacefully in our tent around then, until my bop morning alarm rang…){/i}"

    play sound fancyalarm
    emp "*alarm ringing*"

    voice audio.eduard_v_impressed1
    e "Oh, goody~ It’s already 7:00 AM~ Time to take off this moisturizing mud mask~"

    hide eduard_cucumber3 sepia
    show eduard_cucumber2 sepia at right2
    show eduarda sad4 sepia at right2
    voice audio.eduard_v_doubt3
    e "Oh? Taiga’s not here? He’s up quite early~ "
    e "Oh, well. Maybe he just went to the bathroom."

    hide eduard_cucumber2 sepia
    show eduard_cucumber1 sepia at right2
    show eduarda smile2 sepia at right2
    voice audio.eduard_v_conjunction2c
    e "Anyway~"

    hide eduard_cucumber1 sepia
    with dissolve
    show eduarda relief3 sepia at right2
    voice audio.eduard_v_celebrate10a
    e "Yasss, queen! Guess who’s gonna have baby-butt-soft cheeks today~"

    voice audio.eduard_v_celebrate7a
    e "Me, gurrrlll~"

    show cg_blur
    show lee_camp at p6_1
    show lee normal2 at p6_1
    show eduard_camp at p6_2
    show eduard annoyed2 at p6_2
    show natsumi_camp at p6_3
    show natsumi sad6 at p6_3
    show hunter_camp at p6_4
    show hunter normal2 at p6_4
    show hiro_camp at p6_5
    show hiro normal2 at p6_5
    show yoichi_camp at p6_6
    show yoichi annoyed1 at p6_6
    with dissolve

    voice audio.natsumi_v_confused1b
    n "I-I’m sorry, but… does this have anything to do with the question?"

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_thinking2c
    e "Ummm… Who’s telling the story here?"
    n "..."
    e "I thought so."

    show eduard talking1 at p6_2
    voice audio.eduard_v_conjunction2c
    e "Now, where was I?"
    e "Oh, yeah. Mud mask~"

    hide lee_camp
    hide lee normal2
    hide eduard_camp
    hide eduard talking1
    hide natsumi_camp
    hide natsumi sad6
    hide hunter_camp
    hide hunter normal2
    hide hiro_camp
    hide hiro normal2
    hide yoichi_camp
    hide yoichi annoyed1
    hide cg_blur
    with dissolve

    show eduarda laugh3 sepia at right2
    voice audio.eduard_v_agree5b
    e "There we go~ My skin feels so light and exfoliated!"
    e "Now, I just need to put on some essence and I’m done~"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_messhall_day_crowd with dissolve
    play music warm_touch loop

    show lee_camp at p6_1
    show lee normal2 at p6_1
    show eduard_camp at p6_2
    show eduard talking2 at p6_2
    show natsumi_camp at p6_3
    show natsumi serious1 at p6_3
    show hunter_camp at p6_4
    show hunter normal2 at p6_4
    show hiro_camp at p6_5
    show hiro normal2 at p6_5
    show yoichi_camp at p6_6
    show yoichi angry2 at p6_6
    with dissolve

    voice audio.eduard_v_thinking2b
    e "After I applied some essence, I went back to sleep."
    n "..."
    e "..."

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at p6_3
    show natsumi2 confused2 at p6_3
    voice audio.natsumi_v_conjunction6
    n "…And?"

    show eduard annoyed3 at p6_2
    voice audio.eduard_v_confused4a
    e "That’s it."

    show yoichi angry6 at p6_6
    voice audio.yoichi_v_annoyed5e1
    yi "I’M GONNA KILL THESE SHI—"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p6_3
    show natsumi angry2 at p6_3
    voice audio.natsumi_v_yoichi1
    n "C-Calm down, Yoichi! "

    show eduard angry4 at p6_2
    voice audio.eduard_v_doubt2
    e "I just told you what you asked! Jeez!"

    show hiro angry3 at p6_5
    voice audio.hiro_v_ugh2
    hi "Ugh. Let’s just go, Natsumi… We’re only wasting our time here…"

    show natsumi talking2 at p6_3
    voice audio.natsumi_v_wait5
    n "W-Wait… What about you, Lee?"

    show lee talking3 at p6_1
    voice audio.lee_v_sigh3
    l "As Eduard stated, I was sleeping peacefully at the time."
    l "I was unaware of any strange occurrences."

    show eduard relief4 at p6_2
    voice audio.eduard_v_agree1b
    e "Tuh-rue~! Lee was still sound asleep while I was doing my beauty routine."

    show lee tired2 at p6_1
    voice audio.lee_v_agree1c
    l "Yeah, you were so distracted, you even stepped on my foot!"

    show eduard angry5 at p6_2
    voice audio.eduard_v_surprised2c
    e "What?! No, I did not! My perfect pedicures would be ruined if I missed a step!"
    e "It must’ve been Taiga who stepped on your foot when he went outside!"

    show natsumi talking4 at p6_3
    voice audio.natsumi_v_wait3
    n "W-Wait… What time did Taiga step on your foot, Lee?"

    show lee talking3 at p6_1
    voice audio.lee_v_doubt1
    l "I don’t know. I didn’t have my glasses on, and it was still a bit dark outside…"
    l "Though, if I estimate it with my body clock, it must have been around 6:30 AM."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p6_3
    show natsumi2 thinking1 at p6_3
    voice audio.natsumi_v_thinking3a
    n "Don’t you guys think it’s rather odd that Taiga wasn’t in your tent from 6:00 AM to 7:00 AM?"

    show eduard angry6 at p6_2
    voice audio.eduard_v_unimpressed2
    e "So? He has a huge bladder. Big deal."

    show hiro confused2 at p6_5
    voice audio.hiro_v_thinking3a
    hi "Hmm… Something seems strange…"

    show natsumi2 talking2 at p6_3
    voice audio.natsumi_v_conjunction8b
    n "Did you at least happen to see if Taiga was carrying anything when he left your tent?"
    n "More importantly, what time did he come back to your tent?"

    show eduard angry3 at p6_2
    voice audio.eduard_v_omg2
    e "UGHH!! You people are giving me a headache! Just stop this game of twenty questions already and let us have our lunch in peace!"
    e "We already told you we had nothing to do with it!"

    show lee talking1 at p6_1
    voice audio.lee_v_eduard6
    l "Eduard, let’s just go change tables. Taiga might think we’re plotting with them if he sees us."

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard angry3
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 talking2 at p4_1
    show hunter_camp at p4_2
    show hunter normal2 at p4_2
    show hiro_camp at p4_3
    show hiro sigh1 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry6 at p4_4
    with move

    voice audio.hiro_v_sigh1
    hi "*sigh* I told you talking to them would be a waste of time…"

    hide yoichi_camp
    hide yoichi angry6
    show yoichi2_camp at p4_4
    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5b1
    yi "What kind of answers did you expect from them, anyway?"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_conjunction2
    n "Actually, I think we were able to get a good chunk of information from them!"

    show hiro annoyed2 at p4_3
    voice audio.hiro_v_unimpressed2
    hi "I wouldn’t believe them that easy, Natsumi… They might just be lying to get away with all of it!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_confident1
    hu "I don’t think they were lying… The way they were talking makes it sound like they really didn’t have anything to do with it."

    voice audio.natsumi_v_agree3a
    n "That is true. The way they’ve described the morning didn’t sound off to me at all, either."
    n "From the information that we’ve collected… we can now confirm that Taiga was outside his tent by the time it happened."

    show natsumi confident1 at p4_1
    voice audio.natsumi_v_happy2b
    n "That’s strong enough evidence to prove Taiga was at the crime scene!"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    show hiro talking1 at p4_3
    voice audio.hiro_v_compliment1a
    hi "I guess you’re onto something, Natsumi."

    jump day19_afterinvyoichi

label day19_dontknowyoichi:
    $ working = True
    $ inv_yoshi = True
    $ inv_left -= 1
    hide yoichi_camp
    hide yoichi annoyed1
    hide yoichi talking1
    show yoichi2_camp at p4_4
    show yoichi2 thinking1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "Hmm… I’m not sure where to go."

    hide hunter_camp
    hide hunter thinking2
    hide hunter normal1
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 talking1 at p4_2
    voice audio.hunter_v_doubt2
    hu "How about we just go and ask Scoutmaster Yoshi himself?"
    hu "Knowing him, he probably won’t be too bothered about us investigating…"

    show yoichi2 annoyed4 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, do we really have to go and talk to him?"

    show natsumi surprised1 at p4_1
    voice audio.natsumi_v_surprised2
    n "Ehh…? Are you and Scoutmaster Yoshi still fighting?"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_disagree2
    yi "No, but he's just gonna be acting all weird around me right now!"

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "I don't wanna deal with him trying to suck up to me!"

    show natsumi talking3 at p4_1
    voice audio.natsumi_v_isee2
    n "I-I see… But don’t you think he might know something really important?"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_4
    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh2
    yi "*sigh* If you guys still want to ask him, be my guest."

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_thinking1
    n "Now that I think about it… wouldn’t Scoutmaster Yoshi disapprove of us scheming against another scout?"

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at p4_2
    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction1a1
    hu "Well… we’re not exactly scheming. We’re just trying to prove that Keitaro didn’t take the picture!"

    show natsumi panic1 at p4_1
    voice audio.natsumi_v_but3
    n "But he’ll be suspicious when he sees we have the picture, won’t he?!"

    show natsumi sigh3 at p4_1
    voice audio.natsumi_v_sigh4
    n "We can’t afford to let Scoutmaster Yoshi know about any of this…!"

    show natsumi shy1 at p4_1
    voice audio.natsumi_v_worry4b
    n "If he finds out about what we did last night… *shivers* I don’t even want to think about what kind of punishment we’ll get then!"

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_unsure4
    yi "You gotta be kidding me… We don’t have to show him the photo at all, stupid! "
    yi "We just have to ask him what he was doing back then, like we planned!"

    show hiro confused2 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Hmm… Wolfboy does have a point. Scoutmaster Yoshi might actually know something. He usually wakes up early after all!"

    show natsumi thinking3 at p4_1
    voice audio.natsumi_v_but4
    n "B-But, if Scoutmaster Yoshi did see something, he would’ve defended Keitaro, right?"

    show hiro confident2 at p4_3
    voice audio.hiro_v_boastful2
    hi "That’s why we’re investigating! We gotta know everyone’s perspective!"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p4_2
    show hunter2 thinking2 at p4_2
    voice audio.hunter_v_natsumi2
    hu "Natsumi? Do you know where Scoutmaster Yoshi is?"

    hide natsumi_camp
    hide natsumi thinking3
    show natsumi2_camp at p4_1
    show natsumi2 awkward3 at p4_1
    voice audio.natsumi_v_thinking2b
    n "You guys are really making this hard for me…"

    show hunter2 shy3 at p4_2
    voice audio.hunter_v_err1a1
    hu "Come on. We’re doing this for Keitaro, aren’t we? The more we ask around, the better our chances are of saving him."

    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "*sigh* I really don’t have a choice, do I?"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_unsure1
    n "Well, according to his schedule, he has a cleaning cycle for each part of the camp…"
    n "Like on Mondays, he cleans the office… while on Tuesdays, he cleans the pier—"

    show yoichi angry6 at p4_4
    voice audio.yoichi_v_omg2
    yi "OH, FOR GOD’S SAKE! JUST TELL US WHERE HE IS!" with vpunch

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi panic1 at p4_1
    voice audio.natsumi_v_panic1
    n "H-He should be at the obstacle course today…"

    hide yoichi_camp
    hide yoichi angry6
    show yoichi2_camp at p4_4
    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_apology3
    yi "Now that wasn’t so hard, was it?"

    hide natsumi_camp
    hide natsumi panic1
    show natsumi2_camp at p4_1
    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hiro talking2 at p4_3
    voice audio.hiro_v_rush3
    hi "Okay, let’s go check there then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop

    show natsumi_camp at p6_1
    show natsumi awkward1 at p6_1
    show hunter_camp at p6_2
    show hunter talking1 at p6_2
    show hiro_camp at p6_3
    show hiro normal1 at p6_3
    show yoichi_camp at p6_4
    show yoichi normal2 at p6_4
    show yoshinori_camp at p6_6
    show yoshinori angry3 at p6_6
    voice audio.hunter_v_surprised1
    hu "T-there he is! "

    show hunter talking1 at p6_2
    voice audio.hunter_v_yoshinori1
    hu "Scoutmaster Yoshi!"

    show natsumi_camp at p5_1
    show natsumi angry2 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro_camp at p5_3
    show hiro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed4 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori surprised1 at p5_5
    with move

    voice audio.yoshinori_v_surprised4a
    yo "Oh, you guys, what brings you—"

    show yoshinori surprised3 at p5_5
    voice audio.yoshinori_v_yoichi4
    yo "A-Ah… Yoichi… I…"

    show yoshinori talking5 at p5_5
    yo "Sir Goro told me everything and I wanted to—"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_4
    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_rage3
    yi "S-Shut it! I’m already over it!"

    show yoichi2 angry3 at p5_4
    yi "Besides, we’re here to ask you about something else. "

    show yoshinori talking6 at p5_5
    voice audio.yoshinori_v_agree4a
    yo "A-Alright… What is it then? "

    show yoichi2 talking1 at p5_4
    voice audio.yoichi_v_thinking3
    yi "What were you doing at 7:00 in the morning when that picture of the old man was taken?"

    show natsumi angry1 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi..! That’s too straightforward...!"

    show yoshinori serious1 at p5_5
    voice audio.yoshinori_v_isee1
    yo "Oh... So it’s about that…"

    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_sarcastic2
    yi "Of course, it’s about that! I don’t want Keitaro to be expelled!"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_conjunction2c
    yo "Well… Yuri and I allowed Keitaro to keep his camera with him even during activities—"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_ignored2
    yi "Do you seriously believe Keitaro would do something like that?!"

    show yoshinori talking5 at p5_5
    voice audio.yoshinori_v_conjunction4a
    yo "Honestly, I don’t want to believe it. I don’t think Keitaro would ever do something like that."

    show yoichi2 angry3 at p5_4
    voice audio.yoichi_v_sigh2
    yi "That’s because he didn’t! He was framed!"

    show yoshinori surprised1 at p5_5
    voice audio.yoshinori_v_surprised3a
    yo "Framed? Who among the campers would go that far to get Keitaro in trouble?"

    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_sarcastic2
    yi "DUH! It has to be that stupid red-head!"

    show yoshinori talking4 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "You mean Mr. Akatora? Well... Now that you mention it, Taiga didn't really seem to get along with Keitaro well…"

    voice audio.yoshinori_v_but1
    yo "But pointing fingers at him without any evidence is not acceptable either."

    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_celebrate4a
    yi "Just tell us what we wanna know and we’ll leave!"

    voice audio.yoshinori_v_thinking1
    yo "Hmmm… So you’re all conducting an investigation to prove Keitaro’s innocence."

    voice audio.yoichi_v_annoyed5a2
    yi "Way to point out the obvious! "
    yi "You think we’re just gonna stand around while our friend’s in danger?"

    show yoshinori laugh2 at p5_5
    voice audio.yoshinori_v_laugh1
    yo "Haha… Very well then."

    show yoichi2 angry4 at p5_4
    voice audio.yoichi_v_confused1
    yi "Huh?! What’s so funny?!"

    show yoshinori compassion1 at p5_5
    voice audio.yoshinori_v_conjunction8a
    yo "N-Nothing, I just can’t believe I’m hearing this from you, Yoichi."
    yo "To see you would all go this far for Keitaro… it just shows how much you’ve really learned here in Camp Buddy."

    show yoshinori excited1 at p5_5
    yo "I can’t help but be proud of how much you’ve matured, Yoichi."

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction4a
    yo "To be quite honest, I’ve been thinking of how I can convince Sir Goro to withdraw Keitaro’s expulsion…"

    show yoshinori talking3 at p5_5
    yo "Right now, I don’t have any strong evidence or proof that would prove he’s innocent… "

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at p5_5
    show yoshinori2 talking1 at p5_5
    voice audio.yoshinori_v_compassion2a
    yo "But now that I see the four of you taking action, I give you my full support!"

    show yoichi2 talking4 at p5_4
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah! Save your cheesy speech and just tell us what you know!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p5_5
    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_request2
    yo "Alright. Here’s how my morning went that day…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_scoutmaster_day sepia with dissolve
    play music beachside_day loop

    show yoshinoria_camp sepia at left2
    show yoshinoria smile1 sepia at left2
    show yuri_camp sepia at right2
    show yuria normal1 sepia at right2
    yo "{i}(I was on my way to Sir Goro and Yuri’s tent to deposit a lost item Aiden found somewhere near the campfire that morning.){/i}"

    voice audio.yoshinori_v_panic1
    yo "Pardon my intrusion."

    show yuria talking1 sepia at right2
    voice audio.yuri_v_greeting2
    yu "Oh good morning, Yoshi! "

    show yoshinoria grin2 sepia at left2
    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning!"

    voice audio.yuri_v_thinking2
    yu "Is breakfast ready?"

    show yoshinoria talking1 sepia at left2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, not yet. Aiden has just started cooking it."

    hide yuri_camp sepia
    hide yuria talking1
    show yuri2a_camp sepia at right2
    show yuri2a fangirl5 sepia at right2
    voice audio.yuri_v_giggle1
    yu "Woke up late, huh? That’s a rare sight! I bet you and Aiden really got busy last night!"

    show yoshinoria laugh2 sepia at left2
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! There you go with your humor again, Yuri."

    show yuri2a fangirl4 sepia at right2
    voice audio.yuri_v_question1
    yu "I’m serious. Did you top him as usual?"

    show cg_blur
    show natsumi_camp at p5_1
    show natsumi awkward1 at p5_1
    show hunter_camp at p5_2
    show hunter confused1 at p5_2
    show hiro_camp at p5_3
    show hiro awkward2 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed1 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_yoshinori3
    n "S-Scoutmaster Yoshi… I think we’re getting a little sidetracked…"

    show yoshinori confident1 at p5_5
    voice audio.yoshinori_v_surprised4a
    yo "Oh! I was just telling it exactly how it happened!"

    show natsumi sigh1 at p5_1
    voice audio.natsumi_v_sigh3
    n "*sigh* That does sound just like something Scoutmaster Yuri would say…"

    show yoshinori talking3 at p5_5
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying…"

    hide natsumi_camp
    hide natsumi sigh1
    hide hunter_camp
    hide hunter awkward1
    hide hiro_camp
    hide hiro awkward1
    hide yoichi_camp
    hide yoichi awkward1
    hide yoshinori_camp
    hide yoshinori talking3
    hide cg_blur
    with dissolve

    show yoshinoria normal1 sepia at left2
    hide yuri2a_camp sepia
    hide yuri2a fangirl4 sepia
    show yuri_camp sepia at right2
    show yuria normal1 sepia at right2
    voice audio.yuri_v_thinking2
    yu "So, what brings you here, Yoshi?"

    show yoshinoria talking1 sepia at left2

    yo "Oh, I was just looking for your dad."

    show yuria talking1 sepia at right2
    voice audio.yuri_v_surprised1b
    yu "Well, he went out a while ago to change into his old scoutmaster uniform!"
    yu "He’s been having trouble putting it on recently."

    show yuria laugh2 sepia at right2
    voice audio.yuri_v_giggle2
    yu "I think he got fatter, hehe."

    show yoshinoria thinking1 sepia at left2
    voice audio.yoshinori_v_disagree2
    yo "I-I don’t think he got fatter, Yuri… Sir Goro has just grown quite a few more muscles."

    show yuria thinking1 sepia at right2
    voice audio.yuri_v_thinking1
    yu "I told him to go to the tailor to have a new one made already. But he really likes that old one."

    show yuria sigh1 sepia at right2
    voice audio.yuri_v_sigh1
    yu "*sigh* Men at his age can get really sentimental."

    show yuri_camp sepia at right
    show yuria sigh1 sepia at right
    show yoshinoria_camp sepia at left
    show yoshinoria thinking1 sepia at left
    with move

    show goro_camp sepia at center
    show goroa talking7 sepia at center
    with dissolve

    voice audio.goro_v_ignored1
    g "Hey, I’m not that old…"

    show yuria surprised1 sepia at right
    voice audio.yuri_v_giggle2
    yu "Oh hey, Dad! Hihi~!"

    hide goro_camp sepia
    hide goroa talking7 sepia
    show goro2_camp sepia at center
    show goro2a talking2 sepia at center
    voice audio.goro_v_rush1b
    g "What brings you here, Yoshinori?"

    show yoshinoria talking2 sepia at left
    voice audio.yoshinori_v_goro1
    yo "Sir! I just wanted to deposit this lost item for safekeeping!"

    show goro2a confused2 sepia at center
    voice audio.goro_v_confused3b
    g "You’re the scoutmaster here, are you not? You can take care of this matter on your own."

    show yoshinoria surprised2 sepia at left
    voice audio.yoshinori_v_thinking1
    yo "O-Oh… Umm…"

    show yuria talking2 sepia at right
    voice audio.yuri_v_goro1c
    yu "Come on, Dad! I’m sure Yoshi here is just acknowledging your presence here as superior. Just like the good old days!"

    show goro2a sigh2 sepia at center
    voice audio.goro_v_sigh3
    g "*sigh* Would you all stop using the word ‘old’ already?"

    show yuria talking1 sepia at right
    voice audio.yuri_v_conjunction3
    yu "Anyways, let’s see that bag, Yoshi! Maybe I know who it belongs to!"

    show yuri_camp sepia at center
    show yuria surprised1 sepia at center
    show goro2_camp sepia at right
    show goro2a sigh2 sepia at right
    with move

    voice audio.yuri_v_surprised1b
    yu "Oh! Isn’t this Keitaro’s camera?"

    show yoshinoria talking1 sepia at left
    voice audio.yoshinori_v_agree4a
    yo "You’re right. That is his camera."

    show goro2a surprised4 sepia at right
    voice audio.goro_v_confused3a
    g "What's the meaning of this? Did I not make it clear that no gadgets are allowed on this trip?"

    show yoshinoria thinking1 sepia at left
    voice audio.yoshinori_v_thinking1
    yo "I uhh…"

    show yuria talking1 sepia at center
    voice audio.yuri_v_conjunction5a
    yu "Well, you see, Dad... We kinda made an exception for this gadget since it wouldn't affect our activities here negatively!"
    yu "And besides, Keitaro only uses this camera for his creative imagination."

    show yoshinoria talking2 sepia at left
    voice audio.yoshinori_v_agree4a
    yo "That’s right, sir! We believe all the pictures he takes serve to give all the campers fond memories of their experiences here!"

    hide goro2_camp sepia
    hide goro2a surprised4 sepia
    show goro_camp sepia at right
    show goroa talking8 sepia at right
    voice audio.goro_v_thinking2a
    g "Hmm… As long as it doesn’t become a distraction, then I guess it’s alright."

    voice audio.yuri_v_conjunction2
    yu "Anyway! Yoshi, why don’t you return this to Keitaro? We’ll catch up when breakfast is ready!"

    show yoshinoria smile1 sepia at left
    voice audio.yoshinori_v_agree6a
    yo "Sure! If you’ll excuse me."

    scene bg_beach_day_tent sepia with fade
    show yoshinoria_camp sepia at center
    show yoshinoria relief4 sepia at center

    voice audio.yoshinori_v_gratitude2
    yo "Whew… Yuri saved me again back there…"
    yo "Now, time to return this camera…"

    show yoshinoria confused1 sepia at center
    voice audio.yoshinori_v_thinking1
    yo "Let’s see… Where’s Keitaro’s tent…"

    show yoshinoria_camp sepia at right
    show yoshinoria confused2 sepia at right
    with move

    voice audio.yoshinori_v_isee1
    yo "Oh... Everyone still’s asleep… I guess I can let these boys rest a little longer since breakfast isn’t ready yet."
    yo "So, I’ll just put it in its bag and place it over here…"

    show yoshinoria normal1 sepia at right
    voice audio.yoshinori_v_agree6e
    yo "There we go! Now, time to continue my morning patrol!"

    show yoshinoria_camp sepia at right2
    show yoshinoria talking1 sepia at right2
    with move

    show aiden_apron2 sepia at left2
    show aidena normal1 sepia at left2
    with dissolve

    voice audio.yoshinori_v_aiden1
    yo "Mmm~ Smells good, Aiden! Is breakfast ready?"

    show aidena confident2 sepia at left2
    voice audio.aiden_v_wait2
    a "Almost!"

    show aidena thinking1 sepia at left2
    voice audio.aiden_v_thinking1
    a "Did you take care of the bag I gave you?"

    show yoshinoria talking1 sepia at right2
    voice audio.yoshinori_v_agree2b
    yo "Yup! Turns out that was Keitaro’s camera bag. He must've left it when we were swimming last night."

    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, want me to wake the scouts up? Looks like you're already setting up the plates."

    show aidena relief6 sepia at left2
    voice audio.aiden_v_surprised2b
    a "Oh, no need for that! I already asked Taiga to do that a little while ago!"

    show yoshinoria confused1 sepia at right2
    voice audio.yoshinori_v_confused4c1
    yo "Really? That's odd. I wonder why the scouts are still asleep then…"

    show aidena surprised5 sepia at left2
    voice audio.aiden_v_surprised1b
    a "W-What?! So that means nobody’s awake yet?!"
    a "Jeez, they must be really tired from last night!"

    show aidena talking3 sepia at left2
    voice audio.aiden_v_conjunction2a
    a "Well since breakfast is already done... could you go and wake them up for me?"

    show yoshinoria grin2 at right2
    voice audio.yoshinori_v_agree6a
    yo "No problem, Aiden!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_obstacle_day with dissolve
    play music warm_touch loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hunter_camp at p5_2
    show hunter normal2 at p5_2
    show hiro_camp at p5_3
    show hiro normal2 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed1 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori talking1 at p5_5

    voice audio.yoshinori_v_thinking1
    yo "I think that’s all I can remember from that morning."
    yo "When I was headed towards your tent to wake you up, it seems that you guys were already awake and laughing."

    voice audio.yoichi_v_surprised2b
    yi "Well, that was useless!" with vpunch
    yi "You didn’t even see our suspect!"

    show hunter talking2 at p5_2
    voice audio.hunter_v_denial1
    hu "But there was a really important part in Scoutmaster Yoshi’s story!"
    hu "We now know that the camera was not in Keitaro’s possession during the time the picture was taken!"

    show yoshinori smile1 at p5_5
    voice audio.yoshinori_v_compassion1b
    yo "I’m glad I was able to help. If you guys don’t need anything else, I’ll continue cleaning around here."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "R-Right… T-Thank you, Scoutmaster Yoshi! We really appreciate your help!"

    show yoshinori grin1 at p5_5
    voice audio.yoshinori_v_response1
    yo "Thank you boys again for what you’re doing…"
    yo "It just goes to show how important Keitaro is to all of you and the camp."

    show natsumi smile1 at p5_1
    voice audio.natsumi_v_laugh4d
    n "It’s truly our pleasure, sir! We’ll do our best with the investigation!"

    show natsumi grin1 at p5_1
    voice audio.natsumi_v_gratitude1
    n "We’ll be on our way now, sir! Thank you so much again for your time!"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_agree6a
    yo "Alright. I’ll take my leave too then!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi grin1 at p4_1
    show hunter_camp at p4_2
    show hunter talking2 at p4_2
    show hiro_camp at p4_3
    show hiro normal2 at p4_3
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    with move

    jump day19_afterinvyoichi

label day19_campgroundyoichi:
    $ working = True
    $ inv_seto = True
    $ inv_left -= 1
    hide hunter_camp
    hide hunter thinking2
    hide hunter normal1
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "I think I saw Felix and Seto walk by just a while ago…"
    hu "Maybe they’re still around? We could ask them."

    show hunter2 talking2 at p4_2
    hu "If I remember correctly, their tent was the closest to Sir Goro’s tent."
    hu "They might know something about the incident."

    show hiro talking2 at p4_3

    hi "Good idea, Hunter! Let’s go ask them then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campfence_day with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound birds loop

    show felix_camp at p8_1a
    show felix normal2 at p8_1a
    show seto_camp at p8_2a
    show seto normal2 at p8_2a
    show natsumi_camp at p8_5a
    show natsumi normal1 at p8_5a
    show hunter_camp at p8_6a
    show hunter normal1 at p8_6a
    show hiro_camp at p8_7a
    show hiro talking1 at p8_7a
    show yoichi_camp at p8_8a
    show yoichi normal1 at p8_8a

    voice audio.hiro_v_hey2
    hi "There they are! Seto! Felix!"

    show felix_camp at p6_1
    show felix normal2 at p6_1
    show seto_camp at p6_2
    show seto talking3 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter normal1 at p6_4
    show hiro_camp at p6_5
    show hiro talking1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with move

    voice audio.seto_v_greeting1c
    s "Oh, hey guys! "
    s "We heard what happened with Keitaro…"

    show felix talking1 at p6_1
    voice audio.felix_v_compassion1c
    f "And we heard what happened to you too, Yoichi…"
    f "It must have been so stressful having everyone accuse you like that…"

    show yoichi annoyed1 at p6_6
    voice audio.yoichi_v_annoyed2
    yi "Psh. Forget about it, Snowball. It’s not like it’s the end of the world, anyways."

    show yoichi angry3 at p6_6
    yi "Besides, the old man and I already settled everything between us."
    yi "Now, we just have to change his mind about Keitaro too."

    show felix talking2 at p6_1
    voice audio.felix_v_thinking2c
    f "Ahh… Keitaro…"

    show felix surprised1 at p6_1
    f "I was so surprised that he followed you like that… Especially when he was already facing expulsion…"

    show felix talking5 at p6_1
    voice audio.felix_v_thinking1b
    f "I wish I was that brave… You must really mean so much to him, Yoichi."

    show yoichi talking4 at p6_6
    voice audio.yoichi_v_conjunction1a1
    yi "W-Well, I owe him a lot! Clearing his name is the least I could do."

    show felix talking6 at p6_1
    voice audio.felix_v_iunderstand2
    f "Ahh… I see. "

    show seto talking3 at p6_2
    voice audio.seto_v_conjunction1c
    s "Anyways, you guys looked like you needed something from us?"

    show hunter talking1 at p6_4
    voice audio.hunter_v_surprised1
    hu "Oh, right! We were wondering if you could help us."

    show seto confused2 at p6_2
    voice audio.seto_v_doubt1d
    s "Oh? With what?"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p6_4
    show hunter2 thinking1 at p6_4
    voice audio.hunter_v_doubt1
    hu "We think that Keitaro might have been framed for taking that picture, and we’re trying to help clear his name."

    show felix confused2 at p6_1
    voice audio.felix_v_confused1
    f "Framed, huh? I guess I wasn’t the only one who thought that too."

    show felix angry4 at p6_1
    voice audio.felix_v_disagree2d
    f "I don’t believe Keitaro would pull a prank like that, especially on the camp president."

    show felix talking2 at p6_1
    voice audio.felix_v_agree1c
    f "But… since he was hanging out with Yoichi so much, I thought it was all just fun and games…"

    show seto talking2 at p6_2
    voice audio.seto_v_agree3b
    s "Yeah… It did seem really weird that Keitaro was the one who took that embarrassing picture…"

    show hunter2 confused1 at p6_4
    voice audio.hunter_v_mnn1c1
    hu "We were hoping that you two might know something that could help us figure out what really happened…"

    show seto sad4 at p6_2
    voice audio.seto_v_thinking2a
    s "We’d love to help you guys out, but we really don’t know anything about it…"
    s "Our tent is really far from you guys."

    hide hunter2_camp
    hide hunter2 confused1
    show hunter_camp at p6_4
    show hunter talking2 at p6_4
    voice audio.hunter_v_suspicious2
    hu "Did you two notice anything suspicious around 7:00 AM on our third day back at the beach?"

    show seto panic2 at p6_2
    voice audio.seto_v_confused2c
    s "7:00 AM…? I was probably still asleep that early!"

    show felix awkward1 at p6_1
    voice audio.felix_v_thinking1a
    f "Me too…"

    show felix talking1 at p6_1
    voice audio.felix_v_unsure3
    f "The last thing I remember was falling asleep waiting on Seto to finish playing his game…"

    show hunter talking2 at p6_4
    voice audio.hunter_v_isee1
    hu "Ahh… I see…"

    show felix sad7 at p6_1
    voice audio.felix_v_apology1
    f "Sorry we’re not much help, guys… Maybe if Seto here wasn’t playing games all night long we would’ve woken up earlier."

    show seto annoyed2 at p6_2
    voice audio.seto_v_angry4b
    s "Hey, it’s not my fault! There’s always some steamy action going on in the game, and it’s not like you can stop in the middle of a scene!"
    s "Plus, every time a scene ends, there’s an even better one waiting after, so I have to keep playing!"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p6_4
    show hunter2 thinking2 at p6_4
    voice audio.hunter_v_doubt1
    hu "From what we observed in the photo, we know your tent was right next to Sir Goro’s tent…"

    show hunter2 talking2 at p6_4
    voice audio.hunter_v_conjunction1b1
    hu "The angle from where the photo was taken could only come from behind your tent…"
    hu "Are you sure you guys didn’t notice anything around that time?"

    show seto thinking1 at p6_2
    voice audio.seto_v_conjunction3c
    s "Well… I did hear a strange sound while I was outside. It sounded like a camera shot. I thought it was just from my game, but I guess it wasn’t."

    show felix surprised1 at p6_1
    voice audio.felix_v_surprised3b
    f "What? I thought you were already asleep when the picture was taken…? Why were you outside?"

    show seto panic1 at p6_2
    voice audio.seto_v_denial3
    s "W-What?! N-No, I mean, I wasn’t outside, but I- well, I was just umm…."

    show felix sad1 at p6_1
    voice audio.felix_v_worry2b
    f "Oh no… Could it be that you were actually the one who took that photo, Seto?! "

    show seto angry2 at p6_2
    voice audio.seto_v_disagree2c
    s "W-What? No, I didn’t! "

    show felix angry2 at p6_1
    voice audio.felix_v_surprised1c
    f "How could you do something like that to Keitaro, Seto?!"

    show seto panic2 at p6_2
    voice audio.seto_v_doubt2c
    s "Come on! What would I get for framing Keitaro in the first place? I mean, we get along really well!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p6_6
    show yoichi2 angry3 at p6_6
    voice audio.yoichi_v_hah1
    yi "Maybe that’s just what you want us to think!"

    show seto panic1 at p6_2
    voice audio.seto_v_disagree3c
    s "I swear, I didn’t do anything!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p6_4
    show hunter talking1 at p6_4
    voice audio.hunter_v_sarcastic4
    hu "Is there something you’re not telling us…?"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_conjunction1e
    yi "Don’t tell me this little punk is the one who framed Keitaro?!"

    voice audio.seto_v_disagree4d
    s "N-No way, I wouldn’t do that!"

    show felix angry4 at p6_1
    voice audio.felix_v_seto5
    f "Seto… Just tell us the truth then! If you don’t, you’re gonna seem really guilty!"

    show seto sigh1 at p6_2
    voice audio.seto_v_sigh1
    s "*sigh*"
    s "Alright, alright! You caught me… Sheesh! I was just trying to help you guys; you didn’t have to go full bad cop on me!"

    show seto talking4 at p6_2
    voice audio.seto_v_thinking2d
    s "I swear I didn’t take that picture! But I was also outside that time because… well…"

    voice audio.yoichi_v_rush4b
    yi "Just spill the beans already!"

    show seto talking4 at p6_2
    voice audio.seto_v_sigh1
    s "Look. The game I was playing was reaching its climax, and I couldn’t fall asleep 'cause of this stupid boner I had…"
    s "So, I had to go outside and ‘take care’ of it, if you know what I mean."

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p6_4
    show hunter2 shy3 at p6_4
    voice audio.hunter_v_surprised1
    hu "Oh."

    show seto sigh2 at p6_2
    voice audio.seto_v_sigh5
    s "Ugh… This is embarrassing…"

    show natsumi smile2 at p6_3
    voice audio.natsumi_v_unsure1d
    n "Well, that is perfectly understandable! Masturbation is part of a healthy morning routine!"

    hide hiro_camp
    hide hiro panic1
    show hiro2_camp at p6_5
    show hiro2 talking1 at p6_5
    voice audio.hiro_v_natsumi4
    hi "You just made it a lot more awkward, Natsumi."

    hide hunter2_camp
    hide hunter2 shy3
    show hunter_camp at p6_4
    show hunter talking2 at p6_4
    voice audio.hunter_v_wait3
    hu "H-Hold on… You mentioned that you heard a camera sound before, right?"

    show seto talking1 at p6_2
    voice audio.seto_v_agree3d
    s "Y-Yeah, I was just umm… doing my business when I heard it."

    show hunter talking1 at p6_4
    voice audio.hunter_v_scheming3
    hu "Could you tell us exactly what you remember?"

    show seto panic2 at p6_2
    voice audio.seto_v_doubt2d
    s "S-Seriously? You wanna know how I wanked?"

    show hunter angry4 at p6_4
    voice audio.hunter_v_disagree3
    hu "No! Not that! I meant the sound you heard."

    show seto talking1 at p6_2
    voice audio.seto_v_conjunction3a
    s "Oh, r-right… Well…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_beach3_day sepia with dissolve
    play music beachside_day loop

    show seto_sleep sepia at center
    show setoa thinking3 sepia at center
    s "{i}(After getting to the climax of the game I was playing, I really couldn’t help myself and needed to find a private place to do my business…){/i}"

    voice audio.seto_v_thinking1b
    s "Hmm… Let’s see…"
    s "Maybe the bushes over there will work…"

    show seto_sleep sepia at p5_1
    show setoa thinking3 sepia at p5_1
    with move

    hide seto_sleep sepia
    hide setoa thinking3 sepia
    show seto_naked_hard sepia at p5_1
    show setoa playful2 sepia at p5_1
    with dissolve


    s "I sure hope no one sees me here…"

    voice audio.seto_v_sigh7
    s "Haa…"
    s "A-Aah… Almost there…"

    show cg_blur
    show felix_camp at p6_1
    show felix angry1 at p6_1
    show seto_camp at p6_2
    show seto normal2 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter shy1 at p6_4
    show hiro2_camp at p6_5
    show hiro2 awkward2 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with dissolve

    voice audio.hunter_v_doubt2
    hu "Umm… Seto? You don’t have to explain this much to us… "

    show felix angry2 at p6_1
    voice audio.felix_v_annoyed5b
    f "I’m more concerned about why you had to do it in the bushes!"
    f "What if you were bitten by insects while doing that…?"

    show felix sigh1 at p6_1
    voice audio.felix_v_sigh2
    f "A-And, it could’ve been you who got caught doing something embarrassing in the photo!"

    show seto annoyed3 at p6_2
    voice audio.seto_v_confused2c
    s "What? You want me to just jack off beside you while you sleep, Felix?"

    show felix shy1 at p6_1
    voice audio.felix_v_denial2c
    f "N-No… I mean…"

    show seto annoyed1 at p6_2
    voice audio.seto_v_impatient1c
    s "It’s already embarrassing just admitting all of this, so would you all just let me finish my story?"

    show hunter talking2 at p6_4
    voice audio.hunter_v_agree3d1
    hu "R-Right… Please carry on."

    hide cg_blur
    hide felix_camp
    hide felix angry1
    hide seto_camp
    hide seto normal2
    hide natsumi_camp
    hide natsumi normal1
    hide hunter_camp
    hide hunter shy1
    hide hiro2_camp
    hide hiro2 awkward2
    hide yoichi_camp
    hide yoichi normal1
    with dissolve

    show setoa pain1 sepia at p5_1
    voice audio.seto_v_surprised3g
    s "Hnnghh!"

    hide seto_naked_hard sepia
    hide setoa pain1 sepia
    show seto_sleep sepia at p5_1
    show setoa smile2 sepia at p5_1
    with dissolve

    voice audio.seto_v_relief2e
    s "Whew… Glad that’s taken care of…"

    play sound camerashot
    show setoa thinking4 sepia at p5_1
    voice audio.seto_v_confused1c
    s "H-Huh…? What was that sound…?"

    show setoa panic1 sepia at p5_1
    voice audio.seto_v_surprised4a
    s "Crap! I gotta clean this up before someone sees me!"

    show seto_sleep sepia at center
    show setoa panic1 sepia at center
    with move

    show taiga_sleep sepia at center
    show taigaa angry2 sepia at center
    with vpunch

    show seto_sleep sepia at left2
    show setoa surprised2 at left2
    show taiga_sleep sepia at right2
    show taigaa angry2 sepia at right2
    with move

    voice audio.seto_v_surprised2b
    s "Wha!"

    voice audio.taiga2_v_hey1f
    t "Hey! Watch where you’re going!"

    show setoa confused2 sepia at left2
    voice audio.seto_v_taiga6
    s "T-Taiga? What are you doing here?"

    show taigaa surprised3 sepia at right2
    voice audio.taiga_v_surprised2b
    t "I should be asking you that! "
    t "And why are you sweating so much? "

    show setoa panic1 sepia at left2
    voice audio.seto_v_surprised3d
    s "Oh this? Well… You see…"

    show setoa angry3 sepia at left2
    voice audio.seto_v_angry4b
    s "Wait a minute! You haven’t answered my question yet! Why are you here in the first place?! Your tent is waaaay over on the other side! And you’re sweating just as much as I am!"

    show taigaa confident4 sepia at right2
    voice audio.taiga_v_conjunction2c
    t "Obviously, I’m out here to do some morning exercises! Scoutmaster Yoshi gave me a special activity a while ago to jog along the shore, and I just happened to pass by here."

    show setoa talking3 sepia at left2
    voice audio.seto_v_surprised3d
    s "O-Oh… R-Right! I was doing some exercises as well…"

    show taigaa annoyed2 sepia at right2
    voice audio.taiga2_v_annoyed1b
    t "Ugh, everyone in this camp is fucking weird."

    hide taiga_sleep sepia
    hide taigaa annoyed2 sepia
    with dissolve

    show seto_sleep sepia at center
    show setoa confused6 sepia at center
    with move

    voice audio.seto_v_thinking3c
    s "W-What was that all about…?"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_campfence_day with dissolve
    play music warm_touch loop

    show felix_camp at p6_1
    show felix shy1 at p6_1
    show seto_camp at p6_2
    show seto talking2 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter shy1 at p6_4
    show hiro2_camp at p6_5
    show hiro2 awkward2 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    voice audio.seto_v_thinking2b
    s "T-That’s about it…"
    s "After that, I went straight back to our tent and fell asleep!"

    show seto talking6 at p6_2
    voice audio.seto_v_conjunction1c
    s "The next thing I knew, you guys were showing me that picture."
    s "If you guys still aren’t convinced that I didn’t take that picture then I don’t know how else I would explain it."

    show hunter talking1 at p6_4
    voice audio.hunter_v_agree3a
    hu "I think the testament you gave us is more than enough."

    hide hiro2_camp
    hide hiro2 awkward2
    show hiro_camp at p6_5
    show hiro talking2 at p6_5
    voice audio.hiro_v_gratitude1
    hi "Yeah, Seto! Thanks for cooperating with us!"

    show seto compassion3 at p6_2
    voice audio.seto_v_relief1d
    s "Well, it’s not like you guys gave me much of a choice…"
    s "But I can’t blame you… I know you just wanted to help your friend out."

    show felix smile2 at p6_1
    voice audio.felix_v_conjunction1b
    f "I hope we were able to help a bit with the investigation you guys are doing…"

    show hunter talking3 at p6_4
    voice audio.hunter_v_agree1b
    hu "Yes, I’m sure this information will be useful one way or another."

    show seto talking3 at p6_2
    voice audio.seto_v_amazed3
    s "Cool! If you’ll excuse me, I'm gonna head back to my cabin..."
    s "I think I might have left my PnesP on."

    show seto talking2 at p6_2
    voice audio.seto_v_felix3
    s "You coming with me, Felix?"

    show felix talking4 at p6_1
    voice audio.felix_v_agree4a
    f "S-Sure..!"

    show felix grin2 at p6_1
    voice audio.felix_v_goodbye2c
    f "See you guys again..! Bye!"

    hide seto_camp
    hide seto talking2
    hide felix_camp
    hide felix grin2
    with dissolve

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter smile1 at p4_2
    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    with move

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 relief1 at p4_3
    voice audio.hiro_v_relief5
    hi "Phew! For a second there, I thought Seto was lying to us."

    show yoichi confident2 at p4_4
    voice audio.yoichi_v_hunter6e
    yi "You’re pretty good at this detective stuff, Twinkerbell!"
    yi "You really squeezed everything out of that Tech-geek!"

    show hunter compassion5 at p4_2
    voice audio.hunter_v_gratitude3
    hu "T-Thanks, Yoichi. I just wanted to help clear Keitaro’s name too…"
    hu "Although, I wouldn’t have been able to admit something like that if I were in his shoes…"

    jump day19_afterinvyoichi

label day19_investigationyoichi:
    $ shuffle_menu()
    $ working = False
    menu:
        yi "{i}(Hmm... We should check...){fast}{/i}"
        "Kitchen." if inv_aiden == False:
            jump day19_kitchenyoichi
        "Mess Hall." if inv_edlee == False:
            jump day19_messhallyoichi
        "I don't know." if inv_yoshi == False:
            jump day19_dontknowyoichi
        "Campgrounds." if inv_seto == False:
            jump day19_campgroundyoichi

label day19_afterinvyoichi:
    if inv_left == 3:
        hide hiro_camp
        hide hiro smile2
        hide hiro talking1
        hide hiro normal2
        hide hiro grin1
        show hiro2_camp at p4_3
        show hiro2 confused1 at p4_3
        voice audio.hiro_v_confused1
        hi "So… what do you guys think?"

        show hunter talking2 at p4_2
        voice audio.hunter_v_doubt1
        hu "I think we still need to gather more information."

        show natsumi talking3 at p4_1
        voice audio.natsumi_v_agree3a
        n "I agree… There could still be more people we can ask about this."

        show hunter thinking2 at p4_2
        voice audio.hunter_v_thinking4
        hu "Hearing from just one witness isn't enough evidence to justify our speculations about Taiga…"

        hide hiro2_camp
        hide hiro2 confused1
        show hiro_camp at p4_3
        show hiro normal1 at p4_3
        show yoichi normal1 at p4_4
        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree5a
        n "Alright! Now where do we go next?"

        jump day19_investigationyoichi
    if inv_left == 2:
        show yoichi talking1 at p4_4
        voice audio.yoichi_v_soo1a
        yi "You guys think that we’ve heard enough?"

        hide hiro2_camp
        hide hiro2 relief1
        show hiro_camp at p4_3
        show hiro angry1 at p4_3
        voice audio.hiro_v_disagree1
        hi "No! It’s still not enough! We don’t have anything that really pins Taiga down yet…"

        show natsumi talking2 at p4_1
        voice audio.natsumi_v_conjunction4
        n "However… Taiga was in both of their stories… We seem to be getting somewhere…"

        show hiro talking1 at p4_3
        voice audio.hiro_v_agree4c
        hi "Yeah… But what they said about Taiga doesn’t really add up either…"

        hide hunter_camp
        hide hunter confused3
        hide hunter talking2
        hide hunter compassion5
        show hunter2_camp at p4_2
        show hunter2 talking2 at p4_2
        voice audio.hunter_v_unsure5
        hu "Maybe we still need to investigate further…"

        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree3a
        n "You’re right, Hunter!"

        hide hunter2_camp
        hide hunter2 talking2
        show hunter_camp at p4_2
        show hunter normal1 at p4_2
        show yoichi talking1 at p4_4
        voice audio.yoichi_v_agree8b2
        yi "Alright, so where do we go this time?"

        jump day19_investigationyoichi

    if inv_left == 1:
        show natsumi thinking3 at p4_1
        voice audio.natsumi_v_question1
        n "Any thoughts yet…?"

        hide hiro_camp
        hide hiro normal1
        hide hiro normal2
        hide hiro talking1
        hide hiro grin1
        show hiro2_camp at p4_3
        show hiro2 talking1 at p4_3
        voice audio.hiro_v_conjunction2a
        hi "Well… Everything seems to be falling in place except for everyone’s testimonies about Taiga…"

        hide yoichi_camp
        hide yoichi normal1
        hide yoichi annoyed1
        show yoichi2_camp at p4_4
        show yoichi2 talking4 at p4_4
        voice audio.yoichi_v_sarcastic3
        yi "That proves who our culprit really is then! Case closed!"

        show natsumi talking3 at p4_1
        voice audio.natsumi_v_wait4
        n "Not just yet, Yoichi! I think we still have to interrogate one last witness to connect all the evidence we have!"

        hide hiro2_camp
        hide hiro2 talking1
        show hiro_camp at p4_3
        show hiro talking2 at p4_3
        voice audio.hiro_v_agree4e
        hi "I guess it won’t hurt to do that!"

        show hunter confident1 at p4_2
        voice audio.hunter_v_confident3
        hu "We’re so close to solving this case…"
        hu "I think we’re just one step away from having the full picture!"

        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree3a
        n "Hunter’s right. I think we just need something to fit all the stories together!"

        hide yoichi2_camp
        hide yoichi2 talking4
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4
        show hunter thinking2 at p4_2
        voice audio.hunter_v_thinking1
        hu "Hmmm… Is there anywhere else we haven’t checked yet?"

        if inv_aiden == False and inv_edlee == True and inv_yoshi == True and inv_seto == True:
            jump day19_kitchenyoichi
        elif inv_aiden == True and inv_edlee == False and inv_yoshi == True and inv_seto == True:
            jump day19_messhallyoichi
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == False and inv_seto == True:
            jump day19_dontknowyoichi
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == True and inv_seto == False:
            jump day19_campgroundyoichi

    hide hiro2_camp
    hide hiro2 relief1
    show hiro_camp at p4_3
    show hiro confident1 at p4_3
    voice audio.hiro_v_thinking3a
    hi "I think we’ve asked enough people!"

    hide hiro_camp
    hide hiro confident1
    show hiro2_camp at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_thinking1
    hi "Although we might need a little bit of thinking to put all the pieces together."
    hi "Once we do that, we'll have concrete evidence to prove that Keitaro was innocent!"

    show yoichi grin1 at p4_4

    yi "And then, we’ll finally be able to pin that little brat down!"

    show hunter talking3 at p4_2
    voice audio.hunter_v_scheming1
    hu "I wrote everything down, too… Why don’t we go and take a look at it?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_3
    show hiro confident2 at p4_3
    voice audio.hiro_v_agree3a
    hi "Alright! We should discuss this somewhere no one can see or hear us."

    show hunter talking1 at p4_2
    voice audio.hunter_v_agree1c
    hu "Right…! We can’t let anyone else know, especially Keitaro!"

    show natsumi grin3 at p4_1
    voice audio.natsumi_v_followme2
    n "I think I know just the perfect place. Guys, follow me!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro relief1 at center
    k "{i}(Fwah! I’m feeling a lot better now that I’ve had some rest.){/i}"
    show keitaro confused1 at center
    k "{i}(Hm… that’s weird. Yoichi isn’t here, and no one else has come back yet.){/i}"
    k "{i}(They’re probably all finishing up an activity right about now. I guess it’s a good time to update my journal while it’s quiet then!){/i}"

    hide keitaro_sleep
    hide keitaro relief1
    hide keitaro confused1


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day19yoichi_afterjournal"
    $ journal_day = 9
    jump journal_start

    label day19yoichi_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene bg_cabin_day with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop
        play bgsound birds loop

        show aiden_camp at center
        show aiden talking2 at center
        voice audio.aiden_v_keitaro2
        a "Rise and shine, Keitar- Oh! You’re already awake. Just in time for your medicine!"

        show aiden_camp at left2
        show aiden talking2 at left2
        with move

        show keitaro_sleep at right2
        show keitaro worry1 at right2
        with dissolve

        voice audio.keitaro_v_oh4
        k "Oh hey, Sir Aiden! I just got up a little while ago, haha! I think I might have missed a lot of the day, though…"

        show aiden talking1 at left2
        voice audio.aiden_v_compassion2a
        a "It’s alright. You need all the rest you can get."

        show aiden_camp at center
        show aiden thinking1 at center
        with move

        voice audio.aiden_v_thinking1
        a "Hmm, your head doesn’t feel as hot, but let’s check your temperature just to be sure!"

        play sound thermometer
        show aiden thinking1 at center
        voice audio.aiden_v_conjunction1a
        a "So, how are you feeling today?"

        hide keitaro_sleep
        hide keitaro worry1
        show keitaro2_sleep at right2
        show keitaro2 talking1 at right2
        voice audio.keitaro_v_conjunction2b
        k "I actually feel a lot better than yesterday, sir."

        hide aiden_camp
        hide aiden thinking3
        show aiden2_camp at center
        show aiden2 talking1 at center
        voice audio.aiden_v_conjunction2b
        a "Well~ That’s good. You gave us quite the scare, passing out from a fever like that!"

        show aiden2 playful4 at center
        voice audio.aiden_v_scheming2
        a "But your friends have been taking good care of you around the clock! Especially Yoichi!"

        hide keitaro2_sleep
        hide keitaro2 talking1
        show keitaro_sleep at right2
        show keitaro talking2 at right2
        voice audio.keitaro_v_yessir1a
        k "Yes, sir! Yoichi has been watching over me since morning. But he must’ve left when I fell asleep earlier."

        show aiden2 amazed1 at center
        voice audio.aiden_v_impressed1
        a "It’s crazy – in all my time working here, I’ve never seen Yoichi get close to someone like you!"

        hide aiden2_camp
        hide aiden2 amazed1
        show aiden_camp at center
        show aiden laugh2 at center
        voice audio.aiden_v_laugh1
        a "Heck, seeing him be gentle and caring with you like this must mean he cares about you a lot!"

        show keitaro panic1 at right2
        voice audio.keitaro_v_aah2
        k "A-Ahh…"

        play sound thermometer
        show aiden surprised1 at center
        voice audio.aiden_v_surprised2b
        a "Oh, would you look at that! Your fever is all gone! "

        show aiden_camp at left2
        show aiden surprised1 at left2
        with move

        hide aiden_camp
        hide aiden surprised1
        show aiden2_camp at left2
        show aiden2 thinking5 at left2
        voice audio.aiden_v_thinking1
        a "You can stop taking your medicine for now, but you need to eat something! Your body’s gotta repair itself, after all~ "

        show keitaro talking2 at right2
        voice audio.keitaro_v_agree3
        k "R-Right! Maybe I can catch up with everyone! I bet they’re still having breakfast in the mess hall!"

        show aiden2 thinking3 at left2
        voice audio.aiden_v_surprised1a
        a "Breakfast?! Sorry, sport. But it’s already noon! Your friends just finished with their lunch a while ago! "

        show keitaro panic1 at right2
        voice audio.keitaro_v_doubt1
        k "W-What? Really?"

        show aiden2 talking1 at left2
        voice audio.aiden_v_agree1a
        a "Yeah! And after they ate, they started going around asking people what they knew about that picture that made Gramps go nuts!"

        show keitaro panic2 at right2
        voice audio.keitaro_v_panic2
        k "W-What? Why would they do that…?"

        hide aiden2_camp
        hide aiden2 talking1
        show aiden_camp at left2
        show aiden talking4 at left2
        voice audio.aiden_v_conjunction2a
        a "Well, it sounds like Yoichi and your friends really believe you didn't take that picture! So, they must be trying to find some evidence!"

        show keitaro confused3 at right2
        voice audio.keitaro_v_thinking4a
        k "D-Do you know where they are now, sir?"

        show aiden thinking1 at left2
        voice audio.aiden_v_thinking1
        a "Hmm… I’m not really sure! They only stopped by the kitchen for a minute, asked me a few questions and then ran off! I didn’t see where they headed after!"

        hide keitaro_sleep
        hide keitaro confused3
        show keitaro2_sleep at right2
        show keitaro2 sigh1 at right2
        voice audio.keitaro_v_isee2
        k "…I see."

        show aiden talking1 at left2
        voice audio.aiden_v_conjunction1a
        a "Speaking of which! I should head back to the mess hall and check on lunch – feel free to stop by and get something to eat later!"

        voice audio.aiden_v_goodbye1
        a "It’s about time you start moving around anyway! Seeya!"

        hide keitaro2_sleep
        hide keitaro2 sigh1
        show keitaro_sleep at right2
        show keitaro talking2 at right2
        voice audio.keitaro_v_yessir1a
        k "Y-Yes, sir!"

        hide aiden_camp
        hide aiden talking1
        with dissolve

        show keitaro_sleep at center
        show keitaro talking2 at center
        with move

        hide keitaro_sleep
        hide keitaro talking1
        show keitaro2_sleep at center
        show keitaro2 worry2 at center
        k "{i}(T-They were trying to clear my name…){/i}"
        k "{i}(If Sir Goro finds out what they're doing, he might expel all of them!){/i}"
        k "{i}(I gotta go find them quick…!){/i}"

        show keitaro2_sleep at left2
        show keitaro2 worry2 at left2
        with move

        show yoshinori_camp at right2
        show yoshinori normal1 at right2
        with dissolve

        voice audio.yoshinori_v_keitaro2
        yo "Hello, Keitaro!"

        hide keitaro2_sleep
        hide keitaro2 worry2
        show keitaro_sleep at left2
        show keitaro talking2 at left2
        voice audio.keitaro_v_yoshinori1
        k "S-Scoutmaster Yoshi!"

        show yoshinori talking3 at right2
        voice audio.yoshinori_v_surprised4a
        yo "Oh! Looks like you’re feeling a lot better now, huh?"

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_thinking1
        yo "I just saw Aiden outside, and he told me that you’ve recovered! I rushed over here right away to see you myself."

        show keitaro worry3 at left2
        voice audio.keitaro_v_apology1
        k "Scoutmaster Yoshi…! I’m really sorry about everything that’s happened!"

        show keitaro sad4 at left2
        voice audio.keitaro_v_thinking4b
        k "I know it was wrong for me to run away from the beach to go after Yuki and Yoichi all by myself… I just wanted to—"

        show yoshinori sad1 at right2
        voice audio.yoshinori_v_keitaro6
        yo "K-Keitaro, calm down."

        hide keitaro_sleep
        hide keitaro sad4
        show keitaro2_sleep at left2
        show keitaro2 sad5 at left2
        voice audio.keitaro_v_thinking4a
        k "Please feel free to punish me however you see fit… Just please don’t be too hard on Yoichi…"

        show yoshinori compassion1 at right2
        voice audio.yoshinori_v_laugh2
        yo "Still as selfless as ever, huh? "

        show yoshinori thinking1 at right2
        voice audio.yoshinori_v_conjunction7b
        yo "You’ve been knocked out for a while now, so I guess you’ve missed a lot. Yoichi must not have told you anything yet either."

        show keitaro2 confused2 at left2
        voice audio.keitaro_v_confused2
        k "T-Told me what…?"

        show yoshinori talking6 at right2
        voice audio.yoshinori_v_request1
        yo "It’s a long story. Sit down with me for a moment."

        scene cg black with fade
        k "{i}Scoutmaster Yoshi told me everything that had happened since yesterday…{/i}"
        k "{i}I’m really happy that Sir Goro has changed his mind about Yoichi and Yuki…{/i}"
        k "{i}But… I guess it only makes sense that he would still expel me because of that picture… {/i}"

        scene bg_cabin_day with fade
        show keitaro2_sleep at left2
        show keitaro2 worry1 at left2
        show yoshinori_camp at right2
        show yoshinori talking5 at right2
        voice audio.yoshinori_v_conjunction2a
        yo "I’m sure your friends didn’t tell you immediately since they knew you’d be worried over it."

        show yoshinori talking3 at right2
        yo "But I can assure you that they are doing their best to fix things."

        show keitaro2 thinking1 at left2
        k "..."

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_oh4
        k "S-So, that’s why they’re trying to clear my name… "

        show yoshinori sad6 at right2
        voice audio.yoshinori_v_conjunction4a
        yo "Actually Keitaro, I can’t just sit by knowing that you’re getting expelled either."

        show yoshinori talking5 at right2
        voice audio.yoshinori_v_thinking1
        yo "Your friends are sure it was Mr. Akatora who took that photograph…"

        show yoshinori confused3 at right2
        voice audio.yoshinori_v_confused2
        yo "What exactly happened between you two that would cause him to frame you like this…?"

        show keitaro2 sad6 at left2
        voice audio.keitaro_v_well2
        k "Well… He was pretty upset with me when I made him apologize at the sportsfest…"

        show keitaro2 thinking2 at left2
        voice audio.keitaro_v_thinking4a
        k "A-Although, he apologized again and said he wanted to be friends back at the beach…"

        show yoshinori talking6 at right2
        voice audio.yoshinori_v_isee1
        yo "I see…"

        show yoshinori talking5 at right2
        voice audio.yoshinori_v_agree6b
        yo "Then I’m going to ask you something, Keitaro. And I want you to answer honestly."

        show yoshinori confused3 at right2
        voice audio.yoshinori_v_thinking1
        yo "Did you have something to do with that photo?"

        show keitaro2 sad4 at left2
        voice audio.keitaro_v_disagree3c
        k "N-No, sir… I really don’t know anything about it…"

        hide yoshinori_camp
        hide yoshinori confused3
        show yoshinori2_camp at right2
        show yoshinori2 relief4 at right2
        voice audio.yoshinori_v_relief1
        yo "That’s a relief… I wanted to confirm with you for sure before I did anything else."

        show keitaro2 worry1 at left2
        voice audio.keitaro_v_well1
        k "I-I know it’s hard to believe, sir… It’s my camera that took the picture after all… "

        show yoshinori2 confident1 at right2
        voice audio.yoshinori_v_compassion2a
        yo "Don’t worry, Keitaro. I believe you… I just have to figure out the right thing to say to Sir Goro that will change his mind regarding your expulsion."

        hide keitaro2_sleep
        hide keitaro2 worry1
        show keitaro_sleep at left2
        show keitaro talking2 at left2
        voice audio.keitaro_v_gratitude1
        k "T-Thank you, Scoutmaster Yoshi… but you shouldn’t have to stress about it so much… If anything, I should be the one to explain everything to him."

        show keitaro worry3 at left2
        voice audio.keitaro_v_thinking5c
        k "I haven’t talked to him since the whole incident at the beach after all… He must think I’ve been trying to hide from him…"

        hide yoshinori2_camp
        hide yoshinori2 confident1
        show yoshinori_camp at right2
        show yoshinori sigh3 at right2
        voice audio.yoshinori_v_sigh1
        yo "*sigh* That’s true… He would probably expel you instantly, knowing that you’re all better now…"

        show keitaro talking3 at left2
        voice audio.keitaro_v_well2
        k "Well, at least I’ll have tried then…"

        show yoshinori sad2 at right2
        voice audio.yoshinori_v_thinking1
        yo "I just wish he wasn’t so unreasonable when he’s angry like this…"

        hide keitaro_sleep
        hide keitaro talking3
        show keitaro2_sleep at left2
        show keitaro2 sad2 at left2
        voice audio.keitaro_v_conjunction2c
        k "I can understand why, though… If I were in Sir Goro’s shoes, I would’ve probably done the same thing…"

        show keitaro2 worry1 at left2
        k "He’s the camp president, and we all should respect him… He doesn’t deserve to be humiliated like that in front of everyone…"

        show keitaro2 thinking1 at left2
        voice audio.keitaro_v_thinking5a
        k "It’s also his responsibility to make decisions that he thinks are best for the camp."

        show yoshinori amazed1 at right2
        voice audio.yoshinori_v_amazed3
        yo "I can’t believe that, even after all this mess, you’re still looking out for others."

        show yoshinori compassion1 at right2
        voice audio.yoshinori_v_keitaro6
        yo "You’re one hell of a camper, Keitaro."

        show yoshinori talking3 at right2
        voice audio.yoshinori_v_conjunction8c
        yo "Well, if you want to go and see Sir Goro, I’ll come with you and support you. That’s the least I can do for you as your scoutmaster."

        hide keitaro2_sleep
        hide keitaro2 thinking1
        show keitaro_sleep at left2
        show keitaro talking2 at left2
        voice audio.keitaro_v_yessir1c
        k "Y-Yes, sir! I really want to speak to Sir Goro and settle this once and for all!"

        show yoshinori talking1 at right2
        voice audio.yoshinori_v_ignored2
        yo "Very well, then. Let’s go!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ time_transition_day_to_sunset()

        scene bg_pier_day with fade
        $ location = location_pier
        show screen location
        show screen timeline
        show screen quick_menu
        play music adventure loop
        play bgsound sfxloop_lake loop

        show yoichi_camp at p4_1
        show yoichi normal1 at p4_1
        show natsumi_camp at p4_2
        show natsumi talking1 at p4_2
        show hunter_camp at p4_3
        show hunter normal2 at p4_3
        show hiro_camp at p4_4
        show hiro normal1 at p4_4

        voice audio.natsumi_v_agree5a
        n "Alright! Let’s lay out all the information we’ve gathered!"
        n "We should arrange the events in chronological order! We all know that the picture was taken at 7:03 AM, right?"

        hide natsumi_camp
        hide natsumi talking1
        show natsumi2_camp at p4_2
        show natsumi2 thinking3 at p4_2
        voice audio.natsumi_v_thinking1
        n "Based on everyone’s testimonies, Eduard and Lee’s story seemed to have occurred first out of all the events!"
        n "Now, what did they say that could have been important?"

        $ shuffle_menu()
        $ working = False
        menu:
            n "Now, what did they say that could have been important?{fast}"
            "They said nothing important!":
                $ working = True
                $ score_yoichi -= 1
                show yoichi confused1 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Spaghetti-boy and Four-eyes said nothing important at all! "

                show hiro angry3 at p4_4
                voice audio.hiro_v_ugh2
                hi "Weren’t you paying attention to what Eduard told us, Wolfboy?"

                show hiro angry1 at p4_4
                voice audio.hiro_v_hmph2
                hi "He mentioned that Taiga went out of their tent that morning!"

                hide yoichi_camp
                hide yoichi confused1
                show yoichi2_camp at p4_1
                show yoichi2 angry1 at p4_1
                voice audio.yoichi_v_apology2
                yi "Hmph! It’s not my fault those dorks kept saying a bunch of useless crap!"

                hide natsumi2_camp
                hide natsumi2 thinking3
                show natsumi_camp at p4_2
                show natsumi talking2 at p4_2

                n "And it was around 6:30 AM to be specific!"
            "Something about getting a facial.":
                $ working = True
                $ score_yoichi -= 1
                hide yoichi_camp
                hide yoichi normal1
                show yoichi2_camp at p4_1
                show yoichi2 playful1 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Something about Spaghetti-boy getting a facial."

                show hiro tired1 at p4_4
                voice audio.hiro_v_annoyed1
                hi "Eww! That’s gross!"

                hide hunter_camp
                hide hunter normal2
                show hunter2_camp at p4_3
                show hunter2 talking1 at p4_3
                voice audio.hunter_v_doubt2
                hu "I think Yoichi was talking about Eduard and his morning beauty routine…"

                hide hiro_camp
                hide hiro tired1
                show hiro2_camp at p4_4
                show hiro2 talking1 at p4_4
                voice audio.hiro_v_surprised1b
                hi "Oh."

                hide natsumi2_camp
                hide natsumi2 thinking3
                show natsumi_camp at p4_2
                show natsumi talking4 at p4_2
                voice audio.natsumi_v_conjunction2
                n "What’s more important to point out is the time Eduard mentioned when Taiga went out of their tent that day!"

                show natsumi confident1 at p4_2
                n "And that was around 6:30 AM!"
            "Taiga took a piss!":
                $ working = True
                show yoichi confident2 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Taiga went out to take a piss!"

                hide natsumi2_camp
                hide natsumi2 thinking4
                show natsumi_camp at p4_2
                show natsumi talking4 at p4_2
                voice audio.natsumi_v_agree3a
                n "Exactly! But Eduard mentioned a specific time when Taiga went out of their tent!"

                show natsumi confident1 at p4_2
                n "And it was around 6:30 AM to be specific!"
            "Taiga was outside during the time the picture was taken!":
                $ working = True
                $ score_yoichi += 1
                show yoichi confident3 at p4_1
                voice audio.yoichi_v_apology5
                yi "Taiga was outside during the time the picture was taken!"

                hide natsumi2_camp
                hide natsumi2 thinking3
                show natsumi_camp at p4_2
                show natsumi talking4 at p4_2
                voice audio.natsumi_v_agree3a
                n "Exactly! It was around 6:30 AM to be specific!"
        hide hunter2_camp
        hide hunter2 talking1
        show hunter_camp at p4_3
        show hunter talking1 at p4_3
        voice audio.hunter_v_agree1c
        hu "That’s right… Eduard said that Taiga was still outside at 7:00 AM… The time fits since the photo was shot at that exact moment."

        hide natsumi_camp
        hide natsumi talking2
        hide natsumi confident1
        hide natsumi talking4
        show natsumi2_camp at p4_2
        show natsumi2 talking2 at p4_2
        voice audio.natsumi_v_but3
        n "But… Eduard never mentioned Taiga coming back… So, that means he finished his routine before Taiga returned."

        hide hiro_camp
        hide hiro angry1
        hide hiro normal1
        show hiro2_camp at p4_4
        show hiro2 talking1 at p4_4
        voice audio.hiro_v_sooo4
        hi "That means the only ones who could’ve seen Taiga that morning are the ones who were outside their tents! "

        show hunter talking2 at p4_3
        voice audio.hunter_v_surprised1
        hu "That’s where we can connect Seto’s story. "
        hu "He went outside to do his… business. And while he was at it, he heard something…"

        $ shuffle_menu()
        $ working = False
        menu:
            hu "He went outside to do his… business. And while he was at it, he heard something…{fast}"
            "Snowball's whining.":
                $ working = True
                $ score_yoichi -= 1
                hide yoichi2_camp
                hide yoichi2 annoyed2
                show yoichi_camp at p4_1
                show yoichi playful1 at p4_1
                voice audio.yoichi_v_hah1
                yi "It’s gotta be the sound of Snowball’s whining!"

                hide hunter_camp
                hide hunter talking2
                show hunter2_camp at p4_3
                show hunter2 talking2 at p4_3
                voice audio.hunter_v_disagree3
                hu "N-No, Yoichi…"

                hide hiro2_camp
                hide hiro2 talking1
                show hiro_camp at p4_4
                show hiro angry1 at p4_4
                voice audio.hiro_v_rush4
                hi "Come on, Wolfboy! Be serious! Even I remember what he was doing then!"

                hide hunter2_camp
                hide hunter2 talking2
                show hunter_camp at p4_3
                show hunter thinking2 at p4_3
                voice audio.hunter_v_thinking1
                hu "Based on my notes, Seto heard a sound similar to a camera shot."
            "His own orgasm.":
                $ working = True
                $ score_yoichi -= 1
                hide yoichi2_camp
                hide yoichi2 annoyed2
                show yoichi_camp at p4_1
                show yoichi playful3 at p4_1
                voice audio.yoichi_v_hah2
                yi "It’s gotta be the sound of him cumming!"

                hide hunter_camp
                hide hunter talking2
                show hunter2_camp at p4_3
                show hunter2 talking2 at p4_3
                voice audio.hunter_v_doubt2
                hu "I don’t think that information helps with what we’re talking about, Yoichi…"

                hide hiro2_camp
                hide hiro2 talking1
                show hiro_camp at p4_4
                show hiro angry1 at p4_4
                voice audio.hiro_v_rush4
                hi "Come on, Wolfboy! Be serious!"

                hide hunter2_camp
                hide hunter2 talking2
                show hunter_camp at p4_3
                show hunter thinking2 at p4_3
                voice audio.hunter_v_thinking1
                hu "Based on my notes, Seto heard a sound similar to a camera shot."
            "A beep.":
                $ working = True
                hide yoichi2_camp
                hide yoichi2 annoyed2
                show yoichi_camp at p4_1
                show yoichi talking1 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Tech-geek heard a beep! Definitely coming from his video game!"

                hide hunter_camp
                hide hunter talking2
                show hunter2_camp at p4_3
                show hunter2 talking2 at p4_3
                voice audio.hunter_v_conjunction4a2
                hu "Well… that was what he initially thought…"
                hu "Until he mentioned that what he heard was a sound similar to a camera shot."
            "A snap.":
                $ working = True
                $ score_yoichi += 1
                hide yoichi2_camp
                hide yoichi2 annoyed2
                show yoichi_camp at p4_1
                show yoichi confident3 at p4_1
                voice audio.yoichi_v_apology6
                yi "Tech-geek heard a snap! It’s gotta be the sound of Keitaro’s camera taking a picture!"

                show hunter talking2 at p4_3
                voice audio.hunter_v_agree1c
                hu "That’s right!"

        hide natsumi2_camp
        hide natsumi2 talking2
        show natsumi_camp at p4_2
        show natsumi talking3 at p4_2
        voice audio.natsumi_v_conjunction8c
        n "After being startled by the sound, Seto rushed back, and that’s when he bumped into Taiga."
        n "Even though Seto didn’t say a specific time, I think it’s safe to assume that the time Taiga and Seto met was immediately after Taiga took the photo."

        show natsumi talking2 at p4_2
        voice audio.natsumi_v_theresmore2
        n "Now, based on Seto’s testament… Taiga told him that the reason he was outside was because Scoutmaster Yoshi gave him a morning exercise activity."

        hide hiro2_camp
        hide hiro2 talking1
        show hiro_camp at p4_4
        show hiro angry5 at p4_4
        voice audio.hiro_v_hmph2
        hi "That’s all just a lie!"

        hide natsumi_camp
        hide natsumi talking2
        show natsumi2_camp at p4_2
        show natsumi2 confused2 at p4_2
        voice audio.natsumi_v_confused2b
        n "H-Huh? Why is that…?"

        show hiro annoyed2 at p4_4
        voice audio.hiro_v_ugh2
        hi "Don’t you remember Bro-Aiden’s story?"

        $ shuffle_menu()
        $ working = False
        menu:
            hi "Don’t you remember Bro-Aiden’s story?{fast}"
            "The one where they slept naked together?":
                $ working = True
                $ score_yoichi -= 1
                show yoichi playful3 at p4_1
                voice audio.yoichi_v_hah2
                yi "Sheriff Brokeback and Buttcheeks slept naked together."

                show hiro angry3 at p4_4
                voice audio.hiro_v_insult1
                hi "That’s not what I’m talking about, you idiot!"

                hide hiro_camp
                hide hiro angry3
                show hiro2_camp at p4_4
                show hiro2 angry1 at p4_4
                voice audio.hiro_v_unimpressed2
                hi "And why would that be important to what we’re discussing here?"

                show hiro2 annoyed4 at p4_4
                voice audio.hiro_v_hmph2
                hi "I was talking about the time Bro-Aiden and Scoutmaster Yoshi woke up."

                show hiro2 talking1 at p4_4
                voice audio.hiro_v_thinking3a
                hi "They said that they woke up at the same time, around 7:00 AM."
            "Sheriff Brokeback as a lumberjack.":
                $ working = True
                $ score_yoichi -= 1
                show yoichi playful3 at p4_1
                voice audio.yoichi_v_hah2
                yi "Sheriff Brokeback roleplayed as a lumberjack and gave Buttcheeks his wood."

                show hiro panic2 at p4_4
                voice audio.hiro_v_panic3
                hi "That sounds wrong in every way…"

                hide hiro_camp
                hide hiro panic2
                show hiro2_camp at p4_4
                show hiro2 angry1 at p4_4
                voice audio.hiro_v_unimpressed2
                hi "And why would that be important to what we’re discussing here?"

                show hiro2 annoyed4 at p4_4
                voice audio.hiro_v_hmph2
                hi "I was talking about the time Bro-Aiden and Scoutmaster Yoshi woke up."

                show hiro2 talking1 at p4_4
                voice audio.hiro_v_thinking3a
                hi "They said that they woke up at the same time, around 7:00 AM."
            "They woke up the same time Taiga went out!":
                $ working = True
                show yoichi talking1 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Sheriff Brokeback and Buttcheeks both woke up at the same time Taiga went out!"

                show hiro angry1 at p4_4
                voice audio.hiro_v_disagree1
                hi "No! That would be around 6:30 AM, and they woke up at 7:00 AM!"
            "They woke up the same time the picture was taken!":
                $ working = True
                $ score_yoichi += 1
                show yoichi annoyed1 at p4_1
                voice audio.yoichi_v_sarcastic1
                yi "Sheriff Brokeback and Buttcheeks both woke up at the same time the picture was taken!"

                show hiro talking2 at p4_4
                voice audio.hiro_v_agree2a
                hi "Yup! And that was around 7:00 AM as well!"

        hide hiro2_camp
        hide hiro2 talking1
        show hiro_camp at p4_4
        show hiro angry1 at p4_4
        voice audio.hiro_v_conjunction2c
        hi "That would mean that Scoutmaster Yoshi couldn’t have given Taiga an order that morning. They just woke up!"

        hide hunter2_camp
        hide hunter2 talking2
        show hunter_camp at p4_3
        show hunter talking2 at p4_3
        voice audio.hunter_v_agree1a
        hu "That’s right… And they still needed to put on their uniforms too! I doubt that they were able to get changed in just three minutes."

        hide natsumi2_camp
        hide natsumi2 confused2
        show natsumi_camp at p4_2
        show natsumi talking3 at p4_2
        voice audio.natsumi_v_thinking3a
        n "This really shows that Taiga’s alibi doesn’t fit within any of the time frames."

        show yoichi confident2 at p4_1
        voice audio.yoichi_v_hah2
        yi "It’s obvious that he’s lying! We already know that it’s him! Let’s tell the old man already!"

        show natsumi annoyed2 at p4_2
        voice audio.natsumi_v_yoichi6
        n "Yoichi… Let’s finish assembling the statements before we jump to conclusions, alright?"
        n "But we're definitely getting close to proving Taiga's guilt without a doubt!"

        hide yoichi_camp
        hide yoichi confident2
        show yoichi2_camp at p4_1
        show yoichi2 annoyed4 at p4_1
        voice audio.yoichi_v_whatever3
        yi "Ughh… Whatever."

        show natsumi talking2 at p4_2
        voice audio.natsumi_v_agree5a
        n "Finally, let’s bring up Scoutmaster Yoshi’s testament! It was about- "

        $ shuffle_menu()
        $ working = False
        menu:
            n "Finally, let’s bring up Scoutmaster Yoshi’s testament! It was about-{fast}"
            "Goro and his mid-life crisis.":
                $ working = True
                $ score_yoichi -= 1
                hide yoichi2_camp
                hide yoichi2 annoyed4
                show yoichi_camp at p4_1
                show yoichi playful1 at p4_1
                voice audio.yoichi_v_hah1
                yi "The old man having a mid-life crisis."

                show hiro angry1 at p4_4
                voice audio.hiro_v_rush4
                hi "Come on, Wolfboy! Enough with the jokes already! I really want to get this over with!"

                show natsumi talking2 at p4_2
                voice audio.natsumi_v_thinking1
                n "What I meant was when Sir Aiden found a bag."

                show hunter talking1 at p4_3
                voice audio.hunter_v_agree1a
                hu "That’s right, and he asked Scoutmaster Yoshi to deposit it with Sir Goro."
            "Goro and a bag.":
                $ working = True
                hide yoichi2_camp
                hide yoichi2 annoyed4
                show yoichi_camp at p4_1
                show yoichi talking3 at p4_1
                voice audio.yoichi_v_thinking1
                yi "That old geezer found a bag!"

                hide natsumi_camp
                hide natsumi talking2
                show natsumi2_camp at p4_2
                show natsumi2 sad6 at p4_2
                voice audio.natsumi_v_thinking2c
                n "It wasn’t Sir Goro who found the bag, Yoichi…"

                hide natsumi2_camp
                hide natsumi2 sad6
                show natsumi_camp at p4_2
                show natsumi talking2 at p4_2
                voice audio.natsumi_v_conjunction2
                n "It was Sir Aiden who found the bag and asked Scoutmaster Yoshi to take care of it."

                show natsumi talking3 at p4_2

                n "Scoutmaster Yoshi then deposited the bag immediately with Sir Goro!"
            "Sheriff Brokeback and a bag.":
                $ working = True
                hide yoichi2_camp
                hide yoichi2 annoyed4
                show yoichi_camp at p4_1
                show yoichi talking3 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Sheriff Brokeback found a bag!"

                hide hunter_camp
                hide hunter talking2
                show hunter2_camp at p4_3
                show hunter2 talking1 at p4_3
                voice audio.hunter_v_doubt2
                hu "I don’t think it was Scoutmaster Yoshi who found the bag, Yoichi…"

                hide hunter2_camp
                hide hunter2 talking1
                show hunter_camp at p4_3
                show hunter talking1 at p4_3
                hu "It was Sir Aiden who found the bag and asked Scoutmaster Yoshi to deposit it with Sir Goro."
            "Buttcheeks and a bag.":
                $ working = True
                $ score_yoichi += 1
                hide yoichi2_camp
                hide yoichi2 annoyed4
                show yoichi_camp at p4_1
                show yoichi confident3 at p4_1
                voice audio.yoichi_v_thinking1
                yi "Buttcheeks found a bag!"

                show natsumi grin1 at p4_2
                voice audio.natsumi_v_agree3a
                n "Right! And he asked Scoutmaster Yoshi to deposit it with Sir Goro."

        hide yoichi_camp
        hide yoichi playful1
        hide yoichi talking3
        hide yoichi confident3
        show yoichi2_camp at p4_1
        show yoichi2 confused3 at p4_1
        voice audio.yoichi_v_confused1
        yi "But what does the bag have to do with anything?"

        hide natsumi_camp
        hide natsumi grin1
        hide natsumi talking2
        hide natsumi talking3
        show natsumi2_camp at p4_2
        show natsumi2 thinking2 at p4_2
        voice audio.natsumi_v_thinking2a
        n "It’s not just any normal bag, Yoichi. It’s Keitaro’s camera bag!"
        n "Don’t you remember Scoutmaster Yoshi’s side of the story? He told us that he and Ms. Yuri discovered Keitaro’s camera inside the bag."

        hide hunter_camp
        hide hunter talking1
        hide hunter talking2
        show hunter2_camp at p4_3
        show hunter2 thinking2 at p4_3
        voice audio.hunter_v_scheming2
        hu "And if we backtrack a little from Sir Aiden’s story, don’t you think it’s weird that that bag suddenly popped out of nowhere after his encounter with Taiga?"

        hide yoichi2_camp
        hide yoichi2 confused3
        show yoichi_camp at p4_1
        show yoichi angry4 at p4_1
        voice audio.yoichi_v_grr4
        yi "That sneaky little runt! He must’ve panicked and just threw it on the ground when he saw Buttcheeks!"

        show hunter2 talking2 at p4_3
        voice audio.hunter_v_doubt2
        hu "Sir Aiden probably didn’t notice it and just assumed it was there the entire night."

        show natsumi2 thinking1 at p4_2
        voice audio.natsumi_v_thinking1
        n "Let’s see... If we put everything together… Taiga got up really early and left."
        n "Lee estimated it around 6:30 AM when Taiga stepped on him by accident. While Eduard assumed that Taiga was going to the toilet…"

        hide hunter2_camp
        hide hunter2 talking2
        show hunter_camp at p4_3
        show hunter angry2 at p4_3
        voice audio.hunter_v_surprised1
        hu "…Then Taiga took the picture, and on his way back, he bumped into Seto!"
        hu "Taiga then lied and told Seto he was doing a special activity for Scoutmaster Yoshi…"

        show hiro angry1 at p4_4

        hi "…Who wasn’t even awake yet! "

        show natsumi2 talking4 at p4_2
        voice audio.natsumi_v_conjunction3a
        n "And when he was heading back, he was seen by Sir Aiden, and that’s when he panicked and dropped the camera near the campfire area!"

        show yoichi angry1 at p4_1
        voice audio.yoichi_v_annoyed5b1
        yi "He even made that lame excuse, asking if breakfast was ready!"

        show yoichi angry3 at p4_1
        yi "And he ignored Buttcheeks’ order to wake everyone up since he was trying to get away as fast as he could!"

        show hiro angry5 at p4_4
        voice audio.hiro_v_agree3h
        hi "Then that settles it! Taiga is guilty!"

        hide natsumi2_camp
        hide natsumi2 talking4
        show natsumi_camp at p4_2
        show natsumi talking4 at p4_2
        voice audio.natsumi_v_agree3a
        n "It’s true. The times all fit together…. But the problem is, even after all that, we still don’t have anything solid to show as evidence."
        n "Worst case scenario is we’ll have to bring all the witnesses and have them declare their testimonies again in front of Sir Goro. All of Taiga’s lies will be exposed, proving Keitaro’s innocence once and for all."

        hide hunter_camp
        hide hunter angry2
        show hunter2_camp at p4_3
        show hunter2 thinking1 at p4_3
        voice audio.hunter_v_thinking2
        hu "How do we know he’ll even listen to us try and explain all of this?"

        show yoichi angry6 at p4_1
        voice audio.yoichi_v_hah1
        yi "I guess it’s time to confront the little bastard himself!"
        yi "Let's see him weasel his way out of this one after we show him how much dirt we've got on him!"

        voice audio.yoichi_v_rush4e
        yi "We’ll corner the little runt and grill him until he confesses!"

        show hiro angry4 at p4_4
        voice audio.hiro_v_agree4e
        hi "For once, I agree with Wolfboy! We have the full story now, so there’s no way Taiga can lie to us anymore!"
        hi "Let’s go and pay him a visit!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_campsite_sunset with fade
        $ location = location_campsite
        show screen location
        show screen timeline
        show screen quick_menu
        play music where_am_i loop

        show hunter_camp at p6_1
        show hunter angry1 at p6_1
        show natsumi_camp at p6_2
        show natsumi angry1 at p6_2
        show yoichi_camp at p6_3
        show yoichi angry1 at p6_3
        show hiro_camp at p6_4
        show hiro talking1 at p6_4
        show taiga2_camp at p6_6
        show taiga2 normal2 at p6_6
        voice audio.hiro_vs23_line1
        hi "There he is!"

        show hunter_camp at p5_1
        show hunter angry1 at p5_1
        show natsumi_camp at p5_2
        show natsumi angry1 at p5_2
        show yoichi_camp at p5_3
        show yoichi angry1 at p5_3
        show hiro_camp at p5_4
        show hiro talking1 at p5_4
        show taiga2_camp at p5_5
        show taiga2 talking5 at p5_5
        with move

        voice audio.taiga_vs23_line1
        t "Oh hey, guys! Eduard and Lee told me all of you were pretty busy today."

        show taiga2 thinking2 at p5_5
        voice audio.taiga_vs23_line2
        t "Hmm… Looks like someone’s missing from your group…"

        hide taiga2_camp
        hide taiga2 thinking2
        show taiga_camp at p5_5
        show taiga excited1 at p5_5
        voice audio.taiga_vs23_line3
        t "Oh, I know! Keitaro isn't with you guys! Hm... I wonder why?"

        show yoichi angry6 at p5_3
        voice audio.yoichi_vs23_line1
        yi "Cut the crap! We know what you did back at the beach!"

        show taiga panic1 at p5_5
        voice audio.taiga_vs23_line4
        t "Me? What did I do? I’ve been as nice as I possibly can to all of you!"

        show yoichi angry1 at p5_3
        voice audio.yoichi_vs23_line2
        yi "We know you’re the one who took that photo of Gramps!"

        show taiga angry2 at p5_5
        voice audio.taiga_vs23_line5
        t "Whoa, whoa, whoa! Hold on a second! Why are you guys suddenly blaming me?"

        show natsumi angry2 at p5_2
        voice audio.natsumi_vs23_line1
        n "There’s no point in defending yourself, Taiga. We’ve asked everyone, and all leads point back to you."
        voice audio.natsumi_vs23_line2
        n "Also, there’s nobody else in the camp who has any motive to hurt Keitaro like that!"

        show hunter angry1 at p5_1
        voice audio.hunter_vs23_line1
        hu "We know that you stole Keitaro’s camera, took the picture the next morning, and tried put it back in our tent!"

        voice audio.hunter_vs23_line2
        hu "You thought quickly and dropped it in plain sight so the scoutmasters would just report it as a missing item!"

        show taiga surprised2 at p5_5
        voice audio.taiga_vs23_line6
        t "What? I don’t know what you’re talking about!"
        voice audio.taiga_vs23_line7
        t "Can’t you just accept the fact that Keitaro isn’t really who you think he is?!"

        show hiro angry4 at p5_4
        voice audio.hiro_vs23_line2
        hi "Just tell us the truth already! All of the people here in the camp know that Keitaro wouldn’t be able to do something like that!"

        show hiro angry1 at p5_4
        voice audio.hiro_vs23_line3
        hi "Why don’t you just tell the scoutmasters what really happened!? "

        show taiga angry2 at p5_5
        voice audio.taiga_vs23_line8
        t "This is fucking stupid! Keitaro does something wrong and everyone is there to defend him?!"

        show hunter angry4 at p5_1
        voice audio.hunter_vs23_line3
        hu "I-It’s because Keitaro is our friend...! A-And he didn’t even do anything wrong in the first place…!"

        show taiga panic4 at p5_5
        voice audio.taiga_vs23_line9
        t "Did you just say friend?! That little shit hasn’t done anything special ever since camp started, yet everyone thinks he’s the king of everything!"
        voice audio.taiga_vs23_line10
        t "This whole camp was better off without him!!!"

        show hiro angry5 at p5_4
        voice audio.hiro_vs23_line4
        hi "Stop changing the subject and just admit that you’re the one who took the photo!"

        show taiga angry2 at p5_5
        voice audio.taiga_vs23_line11
        t "Fuck you! You guys think you’re so smart just because you managed a stupid, little investigation."

        show taiga playful1 at p5_5
        voice audio.taiga_vs23_line12
        t "Well, guess what! Nobody in this stupid camp will ever believe you!"
        voice audio.taiga_vs23_line13
        t "So what if I took that picture, what was your plan? To get me to go grovel in front of Goro and say I’m sorry?"

        show taiga playful2 at p5_5
        voice audio.taiga_vs23_line14
        t "That old fart has already made his decision! I don’t think that dusty brain of his has the capacity to have second thoughts."

        show taiga excited2 at p5_5
        voice audio.taiga_vs23_line15
        t "And besides, I won’t go confessing anything to his ancient ass in a million years!"

        voice audio.goro_vs23_line1
        g "You don’t have to confess anything. I’ve already heard enough."

        show hunter_camp at p7_1d
        show hunter angry4 at p7_1d
        show natsumi_camp at p7_2d
        show natsumi angry2 at p7_2d
        show yoichi_camp at p7_3d
        show yoichi angry1 at p7_3d
        show hiro_camp at p7_4d
        show hiro angry5 at p7_4d
        show taiga_camp at p7_5d
        show taiga panic1 at p7_5d
        with move

        show goro_camp at p7_6d
        show goro angry1 at p7_6d
        show keitaro2_camp at p7_7d
        show keitaro2 awkward1 at p7_7d
        with dissolve

        show taiga panic4 at p7_5d
        voice audio.taiga_vs23_line16
        t "S-Shit…!"

        show taiga panic3 at p7_5d
        voice audio.taiga_vs23_line17
        t "I-It’s not what you think! W-We’re just play—"

        show goro angry2 at p7_6d
        voice audio.goro_vs23_line2
        g "Enough! I don’t want to hear another word from you."

        show goro angry8 at p7_6d
        voice audio.goro_vs23_line3
        g "In my office."

        hide taiga_camp
        hide taiga panic3
        show taiga2_camp at p7_5d
        show taiga2 angry7 at p7_5d
        voice audio.taiga_vs23_line18
        t "B-But…"

        hide goro_camp
        hide goro angry8
        show goro2_camp at p7_6d
        show goro2 angry5 at p7_6d
        voice audio.goro_vs23_line4
        g "NOW!!!" with vpunch

        hide taiga2_camp
        hide taiga2 angry7
        with dissolve

        show keitaro2 worry1 at p7_7d
        voice audio.keitaro_vs23_line1
        k "T-Taiga, I-"

        show goro2 angry8 at p7_6d
        voice audio.goro_vs23_line5
        g "Let me deal with him from here, Mr. Nagame. "

        show goro2 talking7 at p7_6d
        voice audio.goro_vs23_line6
        g "In the meantime, I'd like all of you to go back to your cabin."

        show keitaro2 sad2 at p7_7d
        voice audio.keitaro_vs23_line2
        k "Y-Yes, sir..."

        hide hunter_camp
        hide hunter angry4
        hide natsumi_camp
        hide natsumi angry2
        hide yoichi_camp
        hide yoichi angry1
        hide hiro_camp
        hide hiro angry5
        hide keitaro2_camp
        hide keitaro2 sad2
        with dissolve

        show goro2_camp at center
        show goro2 talking7 at center
        with move

        hide goro2_camp
        hide goro2 talking7
        show goro_camp at center
        show goro sigh2 at center
        voice audio.goro_vs23_line7
        g "*sigh* Yoshinori was right all along…"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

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
        play bgsound night loop
        play music time_to_get_some_rest loop

        show natsumi2_camp at p5_1
        show natsumi2 awkward1 at p5_1
        show hiro2_camp at p5_2
        show hiro2 normal2 at p5_2
        show keitaro2_camp at p5_3
        show keitaro2 shy4 at p5_3
        show hunter_camp at p5_4
        show hunter normal1 at p5_4
        show yoichi_camp at p5_5
        show yoichi normal1 at p5_5
        voice audio.keitaro_v_thinking3
        k "Let me get this straight… You guys snuck into the scoutmaster’s office, stole the confiscated photo, and then interrogated everyone in the camp?!"

        show hiro2 awkward1 at p5_2
        voice audio.hiro_v_conjunction2b
        hi "W-Well, yeah… If you put it that way…"

        show keitaro2 worry1 at p5_3
        voice audio.keitaro_v_angry2
        k "You guys could have gotten into so much trouble!"

        show natsumi2 sad6 at p5_1
        voice audio.natsumi_v_unsure1
        n "You know why we had to do it, Keitaro… "

        show hunter talking2 at p5_4
        voice audio.hunter_v_encourage2
        hu "We knew from the start that you wouldn’t do something like that, so we had to do something to prove to the scoutmasters you were innocent."
        hu "I’m quite relieved we were able to clear your name in the end…"

        show natsumi2 talking2 at p5_1
        voice audio.natsumi_v_agree3a
        n "We wouldn’t have been able to stand it if we had let you get expelled for something you didn’t do, after all."

        show yoichi talking1 at p5_5
        voice audio.yoichi_v_agree9a1
        yi "Yeah! This camp wouldn’t be fun at all without you around!"

        hide hiro2_camp
        hide hiro2 awkward1
        show hiro_camp at p5_2
        show hiro grin2 at p5_2
        voice audio.hiro_v_agree1
        hi "Wolfboy is right, Keitaro! Can’t you just be happy that you aren’t getting expelled?"

        hide keitaro2_camp
        hide keitaro2 worry1
        show keitaro_camp at p5_3
        show keitaro sigh2 at p5_3
        voice audio.keitaro_v_sigh5
        k "*sigh* Alright, fine… "

        show keitaro compassion3 at p5_3
        voice audio.keitaro_v_gratitude1
        k "I really appreciate what you all have done for me. Thank you all for caring so much. "
        k "But before you guys do anything risky like that, tell me first. Alright?"

        show keitaro laugh2 at p5_3
        voice audio.keitaro_v_laugh4
        k "I can’t let you guys have all the fun."

        show hiro laugh3 at p5_2

        hi "Haha! Of course! Next time we kick butt, I’ll let you know for sure! "

        show hunter laugh2 at p5_4
        voice audio.hunter_v_laugh2
        hu "I’m just glad to see you smiling again, Keitaro."

        show yoichi relief1 at p5_5
        voice audio.yoichi_v_hehe2
        yi "It’s about time! That emo look doesn’t suit you, Keitaro!"

        hide natsumi2_camp
        hide natsumi2 talking2
        show natsumi_camp at p5_1
        show natsumi talking2 at p5_1
        voice audio.natsumi_v_thinking2a
        n "I’m curious. Why were you with Sir Goro, Keitaro?"

        show keitaro talking1 at p5_3
        voice audio.keitaro_v_well1
        k "Well, Scoutmaster Yoshi came by to visit me earlier… He explained everything that had happened while I was sick."

        show keitaro thinking2 at p5_3
        voice audio.keitaro_v_thinking5a
        k "After I had heard everything, I wanted to go and talk to Sir Goro to explain my side of the story..."
        k "At first Scoutmaster Yoshi was against the idea, but I convinced him that it was the right thing to do."

        show keitaro talking2 at p5_3
        voice audio.keitaro_v_well2
        k "When we went to talk to him, Sir Goro was as furious as you’d expect."

        hide keitaro_camp
        hide keitaro talking2
        show keitaro2_camp at p5_3
        show keitaro2 thinking1 at p5_3
        voice audio.keitaro_v_thinking1
        k "It actually got heated for a while… but then Scoutmaster Yoshi somehow calmed Sir Goro down."
        k "Scoutmaster Yoshi had already started suspecting Taiga, and Sir Goro wanted to go ask Taiga if the accusations were true… "

        show keitaro2 talking2 at p5_3
        voice audio.keitaro_v_but2
        k "So he asked me to go find you guys… But when we did, you were all already confronting him."

        hide hunter_camp
        hide hunter laugh2
        show hunter2_camp at p5_4
        show hunter2 talking2 at p5_4
        voice audio.hunter_v_soo1c
        hu "So, what do you think will happen to Taiga now that he’s proven guilty of all this…?"

        show keitaro2 worry2 at p5_3
        voice audio.keitaro_v_well2
        k "I hope nothing too bad… "

        hide yoichi_camp
        hide yoichi relief1
        show yoichi2_camp at p5_5
        show yoichi2 annoyed1 at p5_5
        voice audio.yoichi_v_confused1
        yi "Are you for real? After all he put us through, you’re still worried about him?"

        hide hiro_camp
        hide hiro laugh3
        show hiro2_camp at p5_2
        show hiro2 sigh1 at p5_2
        voice audio.hiro_v_sigh3b
        hi "*sigh* Why am I even surprised? This is Keitaro we’re talking about…"

        show keitaro2 awkward2 at p5_3
        voice audio.keitaro_v_apology2
        k "I’m sorry. I know you all put in a lot of effort to expose Taiga, but I just can’t help but feel bad for him…"

        hide yoichi2_camp
        hide yoichi2 annoyed1
        show yoichi_camp at p5_5
        show yoichi angry1 at p5_5
        voice audio.yoichi_v_annoyed5b1
        yi "If you ask me, they should’ve sent him packing already!"
        yi "That little shit has done nothing but cause trouble the entire time he’s been here!"

        hide hiro2_camp
        hide hiro2 sigh1
        show hiro_camp at p5_2
        show hiro sigh2 at p5_2
        voice audio.hiro_v_exhale1a
        hi "Jeez, Keitaro really is a saint… There’s no way I could have that much patience."

        show natsumi_camp at p6_1
        show natsumi talking2 at p6_1
        show hiro_camp at p6_2
        show hiro annoyed3 at p6_2
        show keitaro2_camp at p6_3
        show keitaro2 awkward2 at p6_3
        show hunter2_camp at p6_4
        show hunter2 talking2 at p6_4
        show yoichi_camp at p6_5
        show yoichi angry1 at p6_5
        with move

        show yoshinori_camp at p6_6
        show yoshinori talking2 at p6_6
        with dissolve

        voice audio.yoshinori_v_goodeve1a
        yo "Good evening, scouts!"

        voice audio.yoshinori_v_keitaro5
        yo "Keitaro, if you don’t mind, can you come with me?"

        show yoshinori talking2 at p6_6

        yo "Sir Goro wants to speak with you again."

        voice audio.yoichi_v_unsure1
        yi "You gotta be kidding me! We already proved that Keitaro didn't do it, didn't we?!"

        show yoichi angry5 at p6_5
        voice audio.yoichi_v_angry3
        yi "I'll come convince him myself if I have to, dammit!"

        show yoshinori smile1 at p6_6
        voice audio.yoshinori_v_disagree2
        yo "N-No! Don’t worry, Yoichi. It’s nothing like that."

        show yoshinori talking5 at p6_6
        voice audio.yoshinori_v_conjunction8a
        yo "I’ll let Keitaro fill you in on the details after Sir Goro speaks with him, alright?"

        hide yoichi_camp
        hide yoichi angry5
        show yoichi2_camp at p6_5
        show yoichi2 talking4 at p6_5
        voice audio.yoichi_v_annoyed2
        yi "Tch. Fine... But if Keitaro comes back here upset, you’ll all have to deal with me!"

        show yoshinori talking3 at p6_6
        voice audio.yoshinori_v_ignored2
        yo "Now, Keitaro, if you don’t mind, please come with me."

        hide keitaro2_camp
        hide keitaro2 awkward2
        show keitaro_camp at p6_3
        show keitaro talking2 at p6_3
        voice audio.keitaro_v_yessir1c
        k "Yes, sir."

        hide keitaro_camp
        hide keitaro talking2
        hide yoshinori_camp
        hide yoshinori talking3
        with dissolve

        show natsumi_camp at p4_1
        show natsumi talking2 at p4_1
        show hiro_camp at p4_2
        show hiro annoyed3 at p4_2
        show hunter2_camp at p4_3
        show hunter2 talking2 at p4_3
        show yoichi2_camp at p4_4
        show yoichi2 angry1 at p4_4
        with move

        hide hiro_camp
        hide hiro annoyed3
        show hiro2_camp at p4_2
        show hiro2 worry1 at p4_2
        voice audio.hiro_v_sigh3b
        hi "I really hope they’re not doing anything bad to Keitaro…"

        show natsumi compassion1 at p4_1
        voice audio.natsumi_v_disagree3a
        n "You heard Scoutmaster Yoshi; it won’t be anything like that.…"
        n "Although I do have to admit, I’m worried as well…"

        show hunter2 talking2 at p4_3
        voice audio.hunter_v_thinking2
        hu "I hope everything turns out okay…"

        show yoichi2 annoyed4 at p4_4
        voice audio.yoichi_v_apology5
        yi "You better be alright, Keitaro…"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_office_night_lightson with fade
        $ location = location_office
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music summer_beetle_slow loop

        play sound doorknock
        show taiga2_camp at right2
        show taiga2 shy1 at right2
        show goro_camp at left2
        show goro talking1 at left2
        voice audio.goro_vs24_line1
        g "That must be them. Come in."

        show taiga2_camp at p4_4
        show taiga2 shy1 at p4_4
        show goro_camp at p4_3
        show goro talking1 at p4_3
        with move

        show keitaro2_camp at p4_1
        show keitaro2 normal2 at p4_1
        show yoshinori_camp at p4_2
        show yoshinori talking1 at p4_2
        with dissolve

        voice audio.yoshinori_vs24_line1
        yo "Hello, sir! I’ve brought Mr. Nagame like you asked."

        hide keitaro2_camp
        hide keitaro2 normal2
        show keitaro_camp at p4_1
        show keitaro surprised3 at p4_1
        k "{i}(Taiga!){/i}"

        show keitaro normal2 at p4_1
        voice audio.keitaro_vs24_line1
        k "G-Good evening, sir…"

        show goro talking2 at p4_3
        voice audio.goro_vs24_line2
        g "I’ve been speaking to Mr. Akatora here, and it’s clear to me now that you didn’t take the photo we accused you of taking."

        show goro talking7 at p4_3
        voice audio.goro_vs24_line3
        g "You shouldn’t have taken the punishment onto yourself for everyone else, though."

        hide goro_camp
        hide goro talking7
        show goro2_camp at p4_3
        show goro2 talking5 at p4_3
        voice audio.goro_vs24_line4
        g "I didn’t bring you here to give you a lecture. I want to let you know that my decision to expel you has been lifted."

        show keitaro talking1 at p4_1
        voice audio.keitaro_vs24_line2
        k "T-Thank you, sir…!"

        show goro2 angry8 at p4_3
        voice audio.goro_vs24_line5
        g "I will instead be expelling Mr. Akatora. His reckless behavior this year, as well as his record from last year, proves that he’s unfit to be a camper here."

        show taiga2 sad4 at p4_4
        t "..."

        hide keitaro_camp
        hide keitaro talking1
        show keitaro2_camp at p4_1
        show keitaro2 worry1 at p4_1
        voice audio.keitaro_vs24_line3
        k "Y-You’re expelling Taiga?"

        hide goro2_camp
        hide goro2 angry8
        show goro_camp at p4_3
        show goro talking8 at p4_3
        voice audio.goro_vs24_line6
        g "That’s right. He has already caused so much trouble at this camp this year. If he is allowed to stay here, he will only disrupt the camp further."

        show keitaro2 worry3 at p4_1
        voice audio.keitaro_vs24_line4
        k "S-Sir… If I may? I don’t think Taiga should be kicked out."
        voice audio.keitaro_vs24_line5
        k "I think you should give him another chance."

        show taiga2 worry1 at p4_4
        t "...!"

        hide goro_camp
        hide goro talking8
        show goro2_camp at p4_3
        show goro2 confused3 at p4_3
        voice audio.goro_vs24_line7
        g "What are you saying, boy? "

        show goro2 talking5 at p4_3
        voice audio.goro_vs24_line8
        g "You do realize that if it weren’t for what he did, you wouldn’t have faced expulsion."
        voice audio.goro_vs24_line9
        g "Why do you possibly think that he shouldn’t be expelled?"

        show keitaro2 worry1 at p4_1
        voice audio.keitaro_vs24_line6
        k "W-Well… I know what Taiga did was wrong. And I am upset that we aren’t really the friends I thought we were…"

        hide keitaro2_camp
        hide keitaro2 worry1
        show keitaro_camp at p4_1
        show keitaro talking2 at p4_1
        voice audio.keitaro_vs24_line7
        k "But… if we kick him out of the camp, he’ll never learn anything..."

        show yoshinori talking5 at p4_2
        voice audio.yoshinori_vs24_line2
        yo "I have to agree with Keitaro, sir."

        show goro2 surprised4 at p4_3
        voice audio.goro_vs24_line10
        g "Do you seriously want this boy to stay here after all he’s done? He has caused so much trouble for you and everyone else."

        show yoshinori talking2 at p4_2
        voice audio.yoshinori_vs24_line3
        yo "I am their leader; it is my duty to teach my scouts and guide them to do the right thing. "
        voice audio.yoshinori_vs24_line4
        yo "Taiga wouldn’t have done this in the first place if I had done my job properly…"

        hide yoshinori_camp
        hide yoshinori talking2
        show yoshinori2_camp at p4_2
        show yoshinori2 talking3 at p4_2
        voice audio.yoshinori_vs24_line5
        yo "Forcing him out of the camp would just mean I gave up on him. I believe it’s still worth giving him another chance!"

        hide keitaro_camp
        hide keitaro talking2
        show keitaro2_camp at p4_1
        show keitaro2 talking1 at p4_1
        voice audio.keitaro_vs24_line8
        k "And besides, everybody deserves a second chance right, Taiga? "

        show taiga2 sad1 at p4_4
        t "..."

        hide goro2_camp
        hide goro2 surprised4
        show goro_camp at p4_3
        show goro talking7 at p4_3
        voice audio.goro_vs24_line11
        g "You surprise me, Mr. Nagame. I wouldn’t expect you to defend and forgive this boy after everything he’s done to you."

        show goro talking2 at p4_3
        voice audio.goro_vs24_line12
        g "Perhaps I was wrong about you, after all."
        voice audio.goro_vs24_line13
        g "You really are a shining example of what a scout should be."

        hide keitaro2_camp
        hide keitaro2 talking1
        show keitaro_camp at p4_1
        show keitaro talking1 at p4_1
        voice audio.keitaro_vs24_line9
        k "T-Thank you, sir…"

        show goro talking8 at p4_3
        hide yoshinori2_camp
        hide yoshinori2 talking3
        show yoshinori_camp at p4_2
        show yoshinori compassion1 at p4_2
        voice audio.goro_vs24_line14
        g "The same goes for you, Yoshinori."
        voice audio.goro_vs24_line15
        g "This boy is proof that you have guided your scouts well, and that at least some of them have learned what it means to be a good camper."

        show goro talking9 at p4_3
        voice audio.goro_vs24_line16
        g "I will respect both of your wishes, as I believe it’s only fitting that the one most affected by his mischief should decide his punishment."
        voice audio.goro_vs24_line17
        g "Let me be clear, though - this is your last chance, Mr. Akatora."

        show goro angry8 at p4_3
        voice audio.goro_vs24_line18
        g "If you wish to stay in this camp, I insist you apologize to Mr. Nagame right here."

        show taiga2 sad4 at p4_4
        t "..."

        show goro annoyed2 at p4_3
        voice audio.goro_vs24_line19
        g "Well? What will it be, boy? "

        show taiga2 shy4 at p4_4
        voice audio.taiga_vs24_line1
        t "I-I’m s-sorry…"

        hide keitaro_camp
        hide keitaro talking1
        show keitaro2_camp at p4_1
        show keitaro2 sad2 at p4_1
        voice audio.keitaro_vs24_line10
        k "Taiga…"

        hide goro_camp
        hide goro annoyed2
        show goro2_camp at p4_3
        show goro2 talking9 at p4_3
        voice audio.goro_vs24_line20
        g "Now, go back to your cabin and think about what you’ve done. Be thankful that Mr. Nagame here is kind enough to give you another chance."
        voice audio.goro_vs24_line21
        g "I’ll be here watching you to make sure you don’t stir up any more trouble. You’re dismissed."

        show taiga2 angry7 at p4_4
        voice audio.taiga_vs24_line2
        t "Tch… "

        hide taiga2_camp
        hide taiga2 angry7
        with dissolve

        show keitaro2_camp at left
        show keitaro2 normal2 at left
        show yoshinori_camp at center
        show yoshinori normal1 at center
        show goro2_camp at right
        show goro2 talking4 at right
        with move

        hide keitaro2_camp
        hide keitaro2 normal2
        show keitaro_camp at left
        show keitaro normal2 at left
        voice audio.goro_vs24_line22
        g "My previous scouts would have thought about nothing but revenge for the actions Mr. Akatora committed against you."
        voice audio.goro_vs24_line23
        g "And the dedication your friends showed in standing up for you and never giving into pressure is admirable."

        show goro2 talking5 at right
        voice audio.goro_vs24_line24
        g "It’s been a very long time since we’ve seen something like that in this camp..."
        voice audio.goro_vs24_line25
        g "You truly remind me of how things used to be when I was still a scoutmaster myself."

        show goro2 talking6 at right
        voice audio.goro_vs24_line26
        g "I now see what Yoshinori here sees in you. He made the right decision to take you in."

        show goro2 talking3 at right
        voice audio.goro_vs24_line27
        g "Thank you for behaving so responsibly. You have my formal apology for the accusation I made against you and all the trouble that came with it."
        voice audio.goro_vs24_line28
        g "In addition, be sure to thank your friends. If they hadn't pursued this, I would have never known what really happened."

        show goro2 talking2 at right
        voice audio.goro_vs24_line29
        g "Their dedication to you as their friend is quite commendable."

        show keitaro talking1 at left
        voice audio.keitaro_vs24_line11
        k "Thank you too, sir! I apologize for all the trouble we’ve caused!"

        show goro2 talking9 at right
        voice audio.goro_vs24_line30
        g "Yoshinori, I’d like you to resume the activities first thing in the morning. We are not letting this issue halt your productive streak so far."

        hide yoshinori_camp
        hide yoshinori normal1
        show yoshinori2_camp at center
        show yoshinori2 talking2 at center
        voice audio.yoshinori_vs24_line6
        yo "Yes, sir!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_campsite_night_lightson with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop

        show taiga3_camp at center
        show taiga angry6 at center
        voice audio.taiga_v_wtf4
        t "What the fuck does that little shit think he’s doing?!"

        show taiga angry5 at center
        voice audio.taiga_v_rage3
        t "Dammit! He’s looking down on me again just like everyone else here does!"
        t "Why did he still want me here?! "

        show taiga angry3 at center
        voice audio.taiga_v_angry3a
        t "Grrr… He probably just wants to see me suffer! "
        t "Y-Yeah! That’s probably it! "

        show taiga playful2 at center
        voice audio.taiga_v_scheming2
        t "Well two can play at that game, Keitaro! I’m not done with you yet!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day20_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
