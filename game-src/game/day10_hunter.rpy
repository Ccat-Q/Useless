label day10_hunter:
    show screen location
    show screen timeline
    show screen quick_menu
    scene cg black
    $ day = timeline_day10
    $ day_num = "Day 10"
    $ time = timeline_timeday
    $ location = location_cabin
    emp "{i}Two days later…{/i}"

    scene bg_cabin_day with fade
    play bgsound birds loop
    play music outdoors loop

    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show yoshinori_camp at p6_1
    show yoshinori talking1 at p6_1
    with move

    show natsumi_sleep at p6_2
    show natsumi talking2 at p6_2
    with dissolve

    voice audio.natsumi_v_guys1a
    n "Everyone, please wake up. The scoutmaster has an announcement!"

    show keitaro2_sleep at p6_3
    show keitaro2 tired1 at p6_3
    show hiro2_sleep at p6_4
    show hiro2 tired2 at p6_4
    show hunter2_sleep at p6_5
    show hunter2 tired1 at p6_5
    with dissolve

    voice audio.hunter_v_mnn1a3
    hu "Mnn…"

    show keitaro2 tired2 at p6_3
    voice audio.keitaro_v_natsumi4
    k "Huh? What’s going on, Natsumi?"

    show yoshinori talking1 at p6_1
    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, everyone! I’m here to make an announcement for today’s activity but…"

    show yoshinori confused3 at p6_1
    voice audio.yoshinori_v_thinking1
    yo "Err… Where is Yoichi?"

    show natsumi talking4 at p6_2
    voice audio.natsumi_v_yoichi2
    n "Yoichi, get up!"

    show yoichi_sleep at p6_6
    show yoichi angry1 at p6_6
    with dissolve

    voice audio.yoichi_v_angry2
    yi "Damn it! What the hell do you want?!"

    show natsumi angry2 at p6_2
    voice audio.natsumi_v_yoichi7
    n "Y-Yoichi…! You shouldn’t talk like that in front of the scoutmaster!"

    show yoshinori compassion3 at p6_1
    voice audio.yoshinori_v_laugh1
    yo "It’s alright, Natsumi. I know Yoichi isn’t a morning person."

    show yoshinori talking2 at p6_1
    voice audio.Yoshinori_v_conjunction1b
    yo "Anyways, I want you all to get dressed and head to the campgrounds for today’s activity!"

    show yoshinori talking1 at p6_1
    yo "I’ve planned something extra-special for everyone this morning!"

    show natsumi talking4 at p6_2
    voice audio.natsumi_v_agree7a
    n "Yes, sir! I’ll have everyone ready to go and out by the campgrounds in just a few minutes!"

    show yoshinori talking1 at p6_1
    voice audio.yoshinori_v_gratitude1
    yo "Thanks, Natsumi! I’ll head over to the other cabins and wake everyone else up!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show natsumi_sleep at p5_1
    show natsumi normal1 at p5_1
    show keitaro2_sleep at p5_2
    show keitaro2 normal1 at p5_2
    show hiro2_sleep at p5_3
    show hiro2 tired1 at p5_3
    show hunter2_sleep at p5_4
    show hunter2 tired1 at p5_4
    show yoichi_sleep at p5_5
    show yoichi angry2 at p5_5
    with move

    hide yoichi_sleep
    hide yoichi angry2
    show yoichi2_sleep at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_lame1
    yi "Ugh…. What lame activity does that scoutmaster have planned for us now?!"

    show hiro2 tired1 at p5_3
    voice audio.hiro_v_sad2
    hi "I wanna go back to sleep…"

    hide keitaro2_sleep
    hide keitaro2 normal1
    show keitaro_sleep at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_v_rush3c
    k "Come on, guys! I’m sure whatever Scoutmaster Yoshi has planned will be lots of fun!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "Keitaro is right! How about we all just follow scoutmaster’s orders and get ready for the day?"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at p5_3
    show hiro angry3 at p5_3
    voice audio.hiro_v_ugh2
    hi "Ugh… Come on, Wolfboy. You know they’re not gonna let us go back to sleep…"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_agree3c
    yi "Fine… You guys are such a pain in the ass. "

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    hide hiro_sleep
    hide hiro angry3
    with dissolve

    show natsumi_sleep at left
    show natsumi normal1 at left
    show keitaro_sleep at center
    show keitaro confused3 at center
    show hunter2_sleep at right
    show hunter2 normal1 at right
    with move

    voice audio.keitaro_v_guys1a
    k "You guys coming along?"

    show natsumi talking4 at left
    voice audio.natsumi_v_surprised1
    n "Oh! You and Hunter can go ahead. I’ll just tidy up these beds and then catch up to you guys."

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude3a
    k "Okay! Thanks for all the help, Natsumi."

    voice audio.keitaro_v_hunter1
    k "Come on, Hunter. Let’s go change into our uniforms!"

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at right
    show hunter worry2 at right
    voice audio.hunter_v_panic7a2
    hu "A-Ah, no!"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 confused3 at center
    voice audio.keitaro_v_surprised6
    k "Eh…?"

    show hunter worry1 at right
    voice audio.hunter_v_compassion1c
    hu "I-I mean… It’s fine. I’ll help Natsumi out with tidying up the beds too! Please go on ahead!"

    show keitaro2 normal2 at center
    voice audio.keitaro_v_agree5c
    k "Oh… Alright."

    hide keitaro2_sleep
    hide keitaro2 normal2
    with dissolve

    show natsumi_sleep at left2
    show natsumi talking4 at left2
    show hunter_sleep at right2
    show hunter worry1 at right2
    with move

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at left2
    show natsumi2 talking2 at left2
    voice audio.natsumi_v_hunter1
    n "Hunter…?"

    show hunter talking2 at right2
    voice audio.hunter_v_natsumi2
    hu "I-Is there something you need, Natsumi?"

    show natsumi2 confused1 at left2
    voice audio.natsumi_v_thinking3c
    n "You seem to be acting rather odd today… Did something happen between you and Keitaro?"
    n "I noticed you were pretty quiet last night as well."

    show hunter surprised2 at right2
    voice audio.hunter_v_disagree3
    hu "W-What?! Something between me and Keitaro? No! Of course not! Nothing happened…"

    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at left2
    show natsumi talking2 at left2
    voice audio.natsumi_v_unsure3
    n "Are you sure? You know you can tell me! "

    hide hunter_sleep
    hide hunter surprised2
    show hunter2_sleep at right2
    show hunter2 sad3 at right2
    hu "..."

    show natsumi compassion2 at left2
    voice audio.natsumi_v_compassion1
    n "I’m like your big brother here, right?"

    show hunter2 thinking1 at right2
    voice audio.hunter_v_agree5f
    hu "Y-Yes…"

    show natsumi talking2 at left2
    voice audio.natsumi_v_agree5a
    n "Then let’s hear it!"

    show hunter2 shy3 at right2
    voice audio.hunter_v_conjunction4b
    hu "W-Well… I…"

    show hunter2 worry1 at right2
    hu "To be honest… I’ve become really careful around Keitaro… Even more than usual, I mean."

    show natsumi talking2 at left2
    voice audio.natsumi_v_surprised2
    n "Oh… Why is that? From what I’ve seen, you’ve been doing so well with him these past few days. "

    show natsumi thinking2 at left2
    voice audio.natsumi_v_thinking1
    n "Is there something that’s made you more withdrawn around him in particular?"

    show hunter2 worry2 at right2
    voice audio.hunter_v_unsure1
    hu "M-Maybe I’m just not used to the kind of attention Keitaro is giving me…"

    show natsumi talking3 at left2
    voice audio.natsumi_v_unsure2
    n "Well, to be fair, this is your first time in a circle of friends. So, I think it’s only normal to feel that way."

    hide hunter2_sleep
    hide hunter2 worry2
    show hunter_sleep at right2
    show hunter confused3 at right2
    voice audio.hunter_v_denial5
    hu "B-But... it’s different from how he treats others… I’m not sure how to explain it or why he's like that with me in the first place…"

    show natsumi talking2 at left2
    voice audio.natsumi_v_compassion6a
    n "Hunter, you know that Keitaro's sincere with all of his words and actions. I’m sure that whatever he's said or done is just his way of show how much he likes you!"

    voice audio.hunter_v_confused3
    hu "L-Likes…? "

    show hunter confused3 at right2
    voice audio.hunter_v_doubt2
    hu "Y-You think he likes me?"

    show natsumi grin1 at left2
    voice audio.natsumi_v_agree4a
    n "Of course! He likes every one of us! "

    show hunter talking3 at right2
    voice audio.hunter_v_agree4a2
    hu "O-Oh… Right…"

    show natsumi compassion1 at left2
    voice audio.natsumi_v_compassion7b
    n "Just be yourself, Hunter. You don’t have to be shy with any of us! And especially not with Keitaro!"
    n "Try and be more comfortable around him. It lets Keitaro know that you appreciate what he does for you."

    show natsumi sad1 at left2
    n "Because at this point, I have to admit you may be giving off the impression that you’re avoiding him."

    show hunter surprised2 at right2
    voice audio.hunter_v_disagree3
    hu "N-No! I’m not avoiding him…! It’s just that I…"
    hu "I get nervous over thinking about what to say to him…"

    show hunter worry1 at right2
    voice audio.hunter_v_unsure1
    hu "I’m afraid that I might misunderstand and end up saying the wrong thing…."

    hide hunter_sleep
    hide hunter worry1
    show hunter2_sleep at right2
    show hunter2 sigh2 at right2
    voice audio.hunter_v_sigh3
    hu "I don’t want to lose my friends because of my carelessness…"

    show natsumi shy2 at left2
    voice audio.natsumi_v_request1
    n "Please don’t think like that, Hunter… That’s why we’re all friends with each other."

    show natsumi talking1 at left2
    voice audio.natsumi_v_compassion6c1
    n "You don’t have to think twice about showing who you really are! We’ll always be here no matter what!"

    show hunter2 sad3 at right2
    voice audio.hunter_v_apology6a4
    hu "I’m so sorry for being like this, Natsumi… "

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha! Don’t be sorry, Hunter. I understand. But please don’t let your thoughts bog you down."

    show natsumi talking1 at left2
    n "We do have an activity coming up. Maybe you should take that as an opportunity to spend time with Keitaro later."

    hide hunter2_sleep
    hide hunter2 sad3
    show hunter_sleep at right2
    show hunter talking2 at right2
    voice audio.hunter_v_agree2a
    hu "R-Right…"

    show hunter compassion3 at right2
    voice audio.hunter_v_gratitude1
    hu "Thank you, Natsumi."

    show natsumi smile1 at left2
    voice audio.natsumi_v_response3
    n "Aww~ My pleasure, Hunter!"

    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction1
    n "Anyway, I’m done tidying up these sheets. Should we go join them now?"

    show hunter smile1 at right2
    voice audio.hunter_v_agree5a
    hu "Y-Yes…!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound sfxloop_shower loop

    show keitaro_undie at left
    show keitaro awkward1 at left
    show hiro_undie at center
    show hiro tired2 at center
    show yoichi_undie at right
    show yoichi normal1 at right
    voice audio.hiro_v_ugh2
    hi "Ugh… I’m really not in the mood for an activity today…."

    show yoichi playful3 at right
    voice audio.yoichi_v_hah1
    yi "Heh. Good luck, guys. Imma find a way to sneak out of this one."

    show hiro angry1 at center
    voice audio.hiro_v_hey2
    hi "Hey! Don’t you dare bail out on us, Wolfboy!"

    hide yoichi_undie
    hide yoichi playful3
    show yoichi2_undie at right
    show yoichi2 angry2 at right
    voice audio.yoichi_v_apology5
    yi "Tell that to Frogboy and Twinkerbell! Those two are probably ditching this activity too like the cleanup the other day!"

    show hiro talking2 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, yeah, Keitaro! Don't think we forgot about that! You and Hunter have been a little off since then."
    hi "And speaking of which, I’m not sure if it’s just me, but… "

    hide hiro_undie
    hide hiro talking2
    show hiro2_undie at center
    show hiro2 confused2 at center
    voice audio.hiro_v_thinking3a
    hi "Has Hunter been acting a bit... different to you guys? He's just been so quiet, you know?"

    hide yoichi2_undie
    hide yoichi2 angry2
    show yoichi_undie at right
    show yoichi playful1 at right
    voice audio.yoichi_v_hah1
    yi "Hah! What else is new? "
    yi "Twinkerbell always has, like a quota of five words a day or something."

    show hiro2 angry3 at center
    voice audio.hiro_v_insult2
    hi "That’s not what I mean, stupid Wolfboy."
    hi "What I mean is, he's been much more open to us lately! Just like when he cheered for Keitaro the other day!"

    hide hiro2_undie
    hide hiro2 angry3
    show hiro_undie at center
    show hiro talking3 at center
    voice audio.hiro_v_thinking1
    hi "But last night, up until now. He’s just been… blank."

    hide yoichi_undie
    hide yoichi playful1
    show yoichi2_undie at right
    show yoichi2 tired1 at right
    voice audio.yoichi_v_annoyed2
    yi "Psh. Yeah, I guess he's just being more boring than usual."

    hide hiro_undie
    hide hiro talking3
    show hiro2_undie at center
    show hiro2 talking1 at center
    voice audio.hiro_v_confused1
    hi "What do you think, Keitaro? Do you know what’s up with Hunter? "

    $ shuffle_menu()
    $ working = False
    menu:
        hi "What do you think, Keitaro? Do you know what’s up with Hunter? {fast}"
        "I don't know how to say it.":
            $ working = True
            hide keitaro_undie
            hide keitaro normal1
            show keitaro2_undie at left
            show keitaro2 shy1 at left
            voice audio.keitaro_v_thinking1
            k "I don’t know how to say it, but…"
        "Nothing that I could think of.":
            $ working = True
            hide keitaro_undie
            hide keitaro normal1
            show keitaro2_undie at left
            show keitaro2 sad2 at left
            voice audio.keitaro_v_thinking4a
            k "N-Nothing that I could think of…"
        "I must have done something to make him upset.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_undie
            hide keitaro normal1
            show keitaro2_undie at left
            show keitaro2 sad4 at left
            voice audio.keitaro_v_thinking1
            k "I must have done something to make Hunter feel upset…"
        "I just got to third base with Hunter.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_undie
            hide keitaro normal1
            show keitaro2_undie at left
            show keitaro2 talking2 at left
            voice audio.keitaro_v_conjunction2a
            k "Actually… I…"

            show keitaro2 shy1 at left
            k "{i}(No, Keitaro! You can’t say that to them! Hunter will be so disappointed!){/i}"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_whatever3
    yi "Ugh! Does it even matter?! Maybe he’s just skipping meals or something! "
    yi "I mean, have you seen his body?! It's all skin and bones! If someone farted at him, he'd be blown into space!"

    hide hiro2_undie
    hide hiro2 talking1
    show hiro_undie at center
    show hiro laugh3 at center
    voice audio.hiro_v_laugh3a
    hi "Pfff… Yeah. Hunter really needs to eat more."
    hi "Meh, Wolfboy’s right… I was probably just thinking about it too much."

    show keitaro2 sad1 at left
    k "{i}(I guess I wasn’t the only one who noticed that Hunter has been acting distant…){/i}"
    k "{i}(Ah… I really screwed up…){/i}"

    show keitaro2_undie at p5_3
    show keitaro2 sad1 at p5_3
    show hiro_undie at p5_4
    show hiro laugh3 at p5_4
    show yoichi2_undie at p5_5
    show yoichi2 angry1 at p5_5
    with move

    show hunter_camp_cap_blush2 at p5_1
    show hunter surprised1 at p5_1
    show natsumi_camp at p5_2
    show natsumi angry2 at p5_2
    with dissolve

    voice audio.natsumi_v_guys1a
    n "Hey! Why aren’t you guys in your uniforms yet?!"

    voice audio.hunter_v_surprised3e
    hu "W-Wah…!"

    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Stop acting surprised, Twinkerbell. You’ve already seen everyone’s junk here."

    show hunter shy3 at p5_1
    voice audio.hunter_v_surprised4c
    hu "A-Ah… I… "

    hide hiro_undie
    hide hiro laugh3
    show hiro2_undie at p5_4
    show hiro2 confused3 at p5_4
    voice audio.hiro_v_compassion1a
    hi "You okay, Hunter? You’ve been stuttering more than usual the past few days."

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_agree4a
    n "Hunter’s fine, guys! It’s just, we really need to hurry up and get ready. Everyone’s already assembled outside."
    n "Isn’t that right, Hunter?"

    show hunter talking2 at p5_1
    voice audio.hunter_v_agree5a
    hu "Y-Yes…! T-That’s right…!"

    show hiro2 annoyed2 at p5_4
    voice audio.hiro_v_suspicious1
    hi "Are you sure? I really smell something fishy."

    hide yoichi2_undie
    hide yoichi2 annoyed2
    show yoichi_undie at p5_5
    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah2
    yi "That’s your breath, Torch-head."

    hide hiro2_undie
    hide hiro2 annoyed2
    show hiro_undie at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_panic4
    hi "Wah! Take that back, Wolfboy!"

    show natsumi angry2 at p5_2
    voice audio.natsumi_v_rush2
    n "Come on, guys! Enough with the stalling! Seriously! We don’t want to be late for today’s activity!"
    n "Go, go! Get changed!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show yoshinori_camp at p4_1
    show yoshinori talking1 at p4_1
    show yuri_camp at p4_2
    show yuri normal1 at p4_2
    show goro_casual at p4_3
    show goro normal1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4
    voice audio.yoshinori_v_assemble1
    yo "Alright! Now that everyone is assembled, I want you all to listen up. We have something special planned for today!"
    yo "After the spectacular reception of the sportsfest, I wanted to keep our streak going with yet another engaging activity!"

    show yoshinori laugh1 at p4_1
    voice audio.yoshinori_v_scout1d1
    yo "We’re going to have a badge-earning activity!"
    yo "I have here a list of possible badges you can earn! Each of the badges corresponds to certain tasks or good deeds you have to do in order for you to earn them!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_excited2
    a "Yoshi has been working on these extra-special badges just for you guys!"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_right1
    yo "Ah, yes! These badges are carefully hand-crafted, definitely one of a kind!"
    yo "You campers don’t have to worry about the category of the tasks since I’ve made sure we’ve got a badge for each of your varying interests!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_conjunction4a
    yo "There’s no failing in this activity! I just want you all to discover yourselves better and be rewarded for the effort you exert!"
    yo "What’s amazing is you get to keep the badges that you earn even after your program here in Camp Buddy!"

    hide goro_casual
    hide goro normal1
    show goro2_casual at p4_3
    show goro2 talking5 at p4_3
    voice audio.goro_v_assemble1b
    g "I want to make a small announcement too before we proceed with the activity!"
    g "Scoutmaster Yoshinori is doing his best to give all of you the greatest possible experience from this summer camp program! "

    show goro2 angry2 at p4_3
    voice audio.goro_v_request4
    g "Don’t you dare let him down and give it your best shot!"
    g "Keep in mind that I will be observing this activity with my full attention!"

    show yoshinori surprised2 at p4_1
    voice audio.yoshinori_v_goro3
    yo "Sir...!"

    show aiden2 surprised4 at p4_4
    voice audio.aiden_v_impressed2
    a "Wow, Gramps! That probably was the nicest thing you’ve ever said to Yoshi."

    hide goro2_casual
    hide goro2 angry2
    show goro_casual at p4_3
    show goro angry9 at p4_3
    voice audio.goro_v_annoyed2b
    g "I told you. Stop calling me Gramps!"
    g "Don’t you have something to do?!"

    show aiden2 surprised3 at p4_4
    voice audio.aiden_v_agree1a
    a "Oh yeah!"

    hide aiden2_camp
    hide aiden2 surprised3
    show aiden_camp at p4_4
    show aiden grin2 at p4_4
    voice audio.aiden_v_conjunction1a
    a "Alright, everyone! For those who are interested in earning badges through athletic and physical activities, follow me!"

    hide aiden_camp
    hide aiden grin2
    with dissolve

    show yuri talking3 at p4_2
    voice audio.yuri_v_confident2
    yu "And for those who lean more into creative activities, just follow me!"

    hide yuri_camp
    hide yuri talking3
    with dissolve

    hide yoshinori_camp
    hide yoshinori surprised2
    show yoshinori2_camp at p4_1
    show yoshinori2 talking1 at p4_1
    voice audio.yoshinori_v_campers1c
    yo "Campers! Take your time deciding which of these special badges you want to earn! Your choices have to be based on what individually defines you!"
    yo "Your scoutmasters will be waiting for each of you!"

    show yoshinori2 grin1 at p4_1
    voice audio.yoshinori_v_goodbye3a
    yo "Dismissed!"

    hide yoshinori2_camp
    hide yoshinori2 grin1
    hide goro_casual
    hide goro angry9
    with dissolve

    show hunter_camp_cap at center
    show hunter confused2 at center
    with dissolve

    hu "{i}(Natsumi said that I should use this activity to spend some time with Keitaro.){/i}"
    hu "{i}(Looking back, I may have really given off the impression that I was avoiding him or something...){/i}"
    hu "{i}(I should try to pair up with him for this activity so I can try and clear things up…){/i}"

    show hunter_camp_cap at p5_1
    show hunter confused2 at p5_1
    with move

    show natsumi_camp at p5_2
    show natsumi normal2 at p5_2
    show keitaro_camp at p5_3
    show keitaro excited1 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_amazed1
    k "Wow! My first chance to earn a special badge!! I’m so excited! "

    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_unsure1
    yi "Seriously? You guys are actually interested in this? Lame!"

    show natsumi talking3 at p5_2
    voice audio.natsumi_v_yoichi6
    n "Oh come on, Yoichi! I’m sure there’s a fun activity here! Even for you!"
    n "Let’s take a look at the badge collection manual… "

    show natsumi talking4 at p5_2
    voice audio.natsumi_v_surprised1
    n "Oh? What’s this? A muscle badge? "

    show yoichi2 confused1 at p5_5
    voice audio.yoichi_v_confused1
    yi "A muscle badge, huh?"

    show natsumi playful1 at p5_2
    voice audio.natsumi_v_surprised2
    n "Oh, I thought you weren’t interested, Yoichi~ These are “lame” activities, after all."

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p5_5
    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_rage3
    yi "It’s not like I’m doing this to earn that stupid piece of cloth. I’m doing this to work out!"
    yi "You guys could learn a thing or two from me. You’re all skinny as hell."

    show natsumi smile1 at p5_2
    voice audio.natsumi_v_unsure1d
    n "Oh, well you can get whatever badge you want as long as you participate, Yoichi."
    n "There's lots of badges to earn anyway! Take this cooking badge for example-"

    show hiro talking1 at p5_4
    voice audio.hiro_v_surprised1a
    hi "Oh, a cooking badge! I’m gonna work on that one for sure!"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh1
    k "That totally suits you, Hiro!"

    show hiro talking2 at p5_4
    voice audio.hiro_v_rush3
    hi "Wanna come with me, Keitaro? We can earn that badge together!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_sure2
    k "O-Oh, sure thing, Hiro."

    show hunter surprised1 at p5_1
    hu "...!"

    show hunter talking1 at p5_1
    voice audio.hunter_v_wait3
    hu "Wait! Keitaro!"

    show keitaro confused1 at p5_3
    voice audio.keitaro_v_hunter4
    k "Yes, Hunter…?"

    show hunter confused2 at p5_1
    voice audio.hunter_v_thinking2
    hu "C-Can you really cook? "

    show hiro laugh3 at p5_4
    voice audio.hiro_v_laugh3a
    hi "Pfft! Did you just throw shade at Keitaro?"

    hide hunter_camp_cap
    hide hunter confused2
    show hunter2_camp_cap at p5_1
    show hunter2 worry1 at p5_1
    voice audio.hunter_v_disagree1
    hu "N-No…! I mean-"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hehe4
    yi "Hehe… You ain’t gonna let that just slide, right Frogboy? "

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at p5_3
    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_guys1c
    k "I-I’m sure Hunter didn’t mean anything like that, guys."

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_yeah1
    n "Yeah! I think Hunter is just saying that maybe Keitaro can earn a badge that better represents himself."
    n "Isn’t that right, Hunter?"

    show hunter2 talking2 at p5_1
    voice audio.hunter_v_agree1a
    hu "A-Ah… yes. Sorry if it came out kind of wrong…"

    hide hiro_camp
    hide hiro laugh3
    show hiro2_camp at p5_4
    show hiro2 compassion2 at p5_4
    voice audio.hiro_v_well2
    hi "Well, I'm just saying! It's still up to Keitaro."

    show yoichi talking3 at p5_5
    voice audio.yoichi_v_goodbye2
    yi "Looks like you lame-os are gonna take some time deciding, so I’ll catch y’all later!"

    hide yoichi_camp
    hide yoichi talking3
    with dissolve

    hide hiro2_camp
    hide hiro2 compassion2
    show hiro_camp at p5_4
    show hiro laugh1 at p5_4
    voice audio.hiro_v_laugh2
    hi "Haha! I’ll go on ahead too! If anyone’s interested in joining me, just hit me up, okay?"

    hide hiro_camp
    hide hiro laugh1
    with dissolve

    show hunter2_camp_cap at left
    show hunter2 talking2 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show keitaro2_camp at right
    show keitaro2 normal1 at right
    with move

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at left
    show hunter confused2 at left
    hu "{i}(Why was I nervous to see Keitaro go with Hiro…?){/i}"
    hu "{i}(I’m getting flustered again for no reason!){/i}"
    hu "{i}(Relax, Hunter. Just act natural.){/i}"

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at center
    show natsumi2 thinking3 at center
    voice audio.natsumi_v_thinking1
    n "Hmm… I see a limited-edition swim badge on here! Maybe I could go and try to earn that one!"

    show hunter_camp_cap at p5_3
    show hunter confused2 at p5_3
    show natsumi2_camp at p5_4
    show natsumi2 thinking3 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 normal1 at p5_5
    with move

    show felix_camp at p5_1
    show felix normal1 at p5_1
    show seto_camp at p5_2
    show seto talking2 at p5_2
    with dissolve

    voice audio.seto_v_surprised3d
    s "Oh, you’re thinking about doing the swimming activity, Natsumi?"
    s "Lemme tag along!"

    hide natsumi2_camp
    hide natsumi2 thinking3
    show natsumi_camp at p5_4
    show natsumi talking1 at p5_4
    voice audio.natsumi_v_surprised1
    n "Oh, Seto and Felix!"

    show felix talking4 at p5_1
    voice audio.felix_v_greeting2b
    f "Hello, everyone!"

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_felix1
    n "What about you, Felix? Which activities are you interested in?"

    show felix confused1 at p5_1
    voice audio.felix_v_thinking1b
    f "Hmmm… I’m not really interested in any of these sports activities."
    f "But I guess I could try some of the more creative ones?"

    show felix confused2 at p5_1
    voice audio.felix_v_unsure1
    f "I should go ask Scoutmaster Yuri which ones she can recommend."

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree5a
    n "Ah, then Seto and I should go head on over to Scoutmaster Aiden for our swimming badge!"

    show natsumi laugh1 at p5_4
    voice audio.natsumi_v_goodbye1
    n "See you guys later!"

    show seto laugh1 at p5_2
    voice audio.seto_v_laugh1b
    s "Have fun!"

    show natsumi_camp at p4_3
    show natsumi compassion2 at p4_3
    with move

    n "*whisper* Don't forget what I said: Just be yourself, okay Hunter?"

    hide natsumi_camp
    hide natsumi compassion2
    hide felix_camp
    hide felix confused2
    hide seto_camp
    hide seto talking2
    with dissolve

    show hunter_camp_cap at left2
    show hunter normal1 at left2
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    with move

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at left2
    show hunter2 normal1 at left2
    hu "..."

    k "..."

    show hunter2 shy1 at left2
    voice audio.hunter_v_keitaro2
    hu "S-So… Keitaro…"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_hunter4
    k "Yes, Hunter?"

    hide hunter2_camp_cap
    hide hunter2 shy1
    show hunter_camp_cap at left2
    show hunter compassion2 at left2
    voice audio.hunter_v_doubt1
    hu "H-Have you decided what badge you want to try to earn?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction2b
    k "Ah. I did, actually. You were right. I should try to get a badge that represents something I’m really interested in."
    k "…So, I think I’m going for the photography badge!"

    show hunter compassion3 at left2
    voice audio.hunter_v_surprised2
    hu "O-Oh! Yes, of course Keitaro! I shouldn’t have asked something so obvious…"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_compassion10
    k "Oh don’t worry about it, Hunter! If you didn’t ask, I would’ve just let myself go off and get a cooking badge with Hiro, haha!"

    show hunter shy1 at left2
    voice audio.hunter_v_agree4e
    hu "Y-Yeah…"

    show hunter shy3 at left2
    hu "..."

    hide keitaro_camp
    hide keitaro compassion3
    show keitaro2_camp at right2
    show keitaro2 awkward1 at right2
    k "{i}(Ah… Hunter is really trying hard to have a normal conversation with me…){/i}"
    k "{i}(Maybe I should ask him directly to try and get this awkward air off of us…){/i}"

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_hunter10
    k "Umm… Hunter?"

    show hunter sad2 at left2
    voice audio.hunter_v_agree5f
    hu "Y-Yes…?"

    show keitaro2 thinking3 at right2
    voice audio.keitaro_v_thinking1
    k "Before I go do my activity… I wanted to ask…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Before I go do my activity… I wanted to ask…{fast}"
        "Is everything okay between us?":
            $ working = True
            $ score_hunter += 2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_compassion6
            k "Is everything okay between us, Hunter...?"
            k "I mean… I can’t help but feel like something has been really off… "

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_well2
            k "I just want you to know, you can talk to me about anything... even after what happened the other day…."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_thinking4c
            k "I’m worried that you might be mad at me because of it…"
        "Are you still thinking about what happened between us?":
            $ working = True
            $ score_hunter += 1
            show keitaro2 confused3 at right2
            voice audio.keitaro_v_thinking4a
            k "A-Are you still thinking about what happened after the sportsfest?"

            show keitaro2 sad2 at right2
            voice audio.keitaro_v_well2
            k "Ever since that day… I can’t help but feel like something has been really off with us…"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_thinking4c
            k "I’m worried that you might be mad at me because of what I did…"
        "Is there something wrong?":
            $ working = True
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_compassion6
            k "Is there something wrong, Hunter?"

            show hunter surprised2 at left2
            voice audio.hunter_v_surprised3b1
            hu "A-Ah…! What do you mean…?"

            show keitaro2 worry2 at right2
            voice audio.keitaro_v_conjunction1a
            k "It’s just… I noticed that you’ve been a bit off just talking to me the past few days."

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_thinking4c
            k "I’m worried that you might be mad at me…"
        "Why are you avoiding me?":
            $ working = True
            $ score_hunter -= 2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_sigh5
            k "Why are you avoiding me, Hunter?"

            show hunter surprised3 at left2
            voice audio.hunter_v_disagree3
            hu "N-No, Keitaro...! I’m not avoiding you at all…!"

            show keitaro2 sad4 at right2
            voice audio.keitaro_v_but2
            k "But... it's just, you’ve been kind of off when talking to me the past few days."
            k "I’m worried that you might be mad at me…"
    show hunter worry1 at left2
    voice audio.hunter_v_keitaro5b
    hu "I-I’m not mad at you, Keitaro… Though I’m really sorry if you felt I was…"

    show hunter sad6 at left2
    voice audio.hunter_v_thinking1
    hu "I’ve just felt… confused since that day…"
    hu "I don't know why but I started feeling nervous around you, not knowing how to approach or respond to you like I used to..."

    show hunter sigh2 at left2
    voice audio.hunter_v_sigh1
    hu "That's why... until I figured out what's going on with me, I knew I had to be more careful with my actions and words. Especially if they were to you, Keitaro..."

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_isee2
    k "I see..."

    hide hunter_camp_cap
    hide hunter sigh2
    show hunter2_camp_cap at left2
    show hunter2 sad2 at left2
    voice audio.hunter_v_apology6a3
    hu "I'm really sorry again, Keitaro... You must be disappointed at me for acting this way-"

    show keitaro2_camp at center
    show keitaro2 playful1 at center
    with move

    k "*pinches Hunter cheek*"

    hide hunter2_camp_cap
    hide hunter2 sad2
    show hunter_camp_cap_blush1 at left2
    show hunter pain2 at left2
    voice audio.hunter_v_pain1
    hu "Oww...!"

    show keitaro2_camp at right2
    show keitaro2 playful1 at right2
    with move

    hide keitaro2_camp
    hide keitaro2 playful1
    show keitaro_camp at right2
    show keitaro smile1 at right2
    voice audio.keitaro_v_laugh4
    k "Haha… You know that’s not true, right? I could never feel that way about you."

    hide keitaro_camp
    hide keitaro smile1
    show keitaro2_camp at right2
    show keitaro2 compassion1 at right2
    k "You’re always so nice to me, and I wasn't careful with you back then. So, I should be the one saying sorry…"

    hide hunter_camp_cap_blush1
    hide hunter pain2
    show hunter_camp_cap at left2
    show hunter shy1 at left2
    voice audio.hunter_v_keitaro6a
    hu "Ah… Keitaro…"

    hide keitaro2_camp
    hide keitaro2 compassion1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_but1
    k "But I really do understand though…. And I’m just glad you’re not mad at me…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_gratitude1
    k "Thank you for telling me, Hunter. I really appreciate it."

    show hunter relief4 at left2
    voice audio.hunter_v_relief4c3
    hu "Whew… I’m so glad we cleared this up…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_rush2
    k "For now, how about we get started with our activity? I’m sure you’re excited to get your own badge too!"

    show hunter talking2 at left2
    voice audio.hunter_v_agree1b
    hu "Ah, you’re right, Keitaro…! Everyone's already started with theirs."

    if nature_hunter == True:
        show keitaro thinking2 at right2
        voice audio.keitaro_v_thinking5a
        k "You must be going for the drawing badge, right?"

        show hunter shy2 at left2
        voice audio.hunter_v_agree5a
        hu "Y-Yes… It’s one of the few things I know I can do."

        show keitaro talking1 at right2
        voice audio.keitaro_v_agree3
        k "You should go for it! We both know how amazing you are at drawing!"
        k "I bet whatever you draw will really impress the scoutmasters!"

        show hunter compassion4 at left2
        voice audio.hunter_v_agree3a2
        hu "T-Thank you, Keitaro."

        show keitaro thinking2 at right2
        voice audio.keitaro_v_thinking5a
        k "So… will you draw a landscape like you did in our Nature Day activity?"

        show hunter talking2 at left2
        voice audio.hunter_v_disagree2
        hu "I don’t do that type of drawing too often, actually…"
        hu "I just thought that it fit the theme of the activity that time."

        show keitaro talking2 at right2
        voice audio.keitaro_v_oh1
        k "Of course! That makes sense. So what do you usually like to draw?"

        show hunter talking3 at left2
        voice audio.hunter_v_conjunction4b1
        hu "W-Well, I love drawing people the most…"
        hu "I’ve been practicing to make them as realistic as I can for a while now."

        show keitaro amazed1 at right2
        voice audio.keitaro_v_impressed2
        k "That’s so cool! You’ll have to show me when you draw someone!"
    if nature_hunter == False:
        show keitaro thinking2 at right2
        voice audio.keitaro_v_thinking5a
        k "What badge do you plan on getting?"

        show hunter talking2 at left2
        voice audio.hunter_v_conjunction4b1
        hu "W-Well… The drawing badge sounds like fun…"

        show keitaro surprised1 at right2
        voice audio.keitaro_v_surprised7
        k "Eh?! You know how to draw, Hunter?"

        show hunter shy1 at left2
        voice audio.hunter_v_agree1a
        hu "Y-Yes… "

        show keitaro amazed1 at right2
        voice audio.keitaro_v_impressed2
        k "That’s so cool! I had no idea you knew how to draw!"
        k "Do you have any of your works on you, right now?"

        show hunter talking2 at left2
        voice audio.hunter_v_agree4c
        hu "Y-Yeah…! I have my sketchbook here…"

        show keitaro surprised1 at right2
        voice audio.keitaro_v_oh3
        k "Oh! Can I take a peek?"

        show hunter talking1 at left2
        voice audio.hunter_v_agree3d1
        hu "S-Sure, Keitaro."

        show keitaro_camp at center
        show keitaro amazed2 at center
        with move

        voice audio.keitaro_v_amazed1
        k "Wooooooow! Those are amazing, Hunter!"
        k "I had no idea you were this talented!!"

        show hunter excited1 at left2
        voice audio.hunter_v_excited4
        hu "Y-You like them…?"

        show keitaro talking1 at center
        voice audio.keitaro_v_agree2
        k "Absolutely! I’m surprised you haven’t shown these to everyone yet – they’ll be so impressed!"
        k "Ah! I wish I knew how to draw like this too!"

        show cg_fade at truecenter
        show fx_hunter2 at fx_pos with dissolve
        play music fireside_fast loop
        voice audio.hunter_v_conjunction4b1
        hu "I-It’s not that difficult, Keitaro..!"
        hu "If y-you want, I can teach you how..!"

        voice audio.hunter_v_conjunction2c
        hu "A-And, I have more sketches to show you back at the cabin that you might like!"

        voice audio.hunter_v_surprised2
        hu "Oh! And I can try drawing your face too if you want!"
        hu "It won’t take long!"

        voice audio.keitaro_v_laugh1
        k "Hahaha! Take it easy, Hunter!"

        voice audio.hunter_v_panic5
        hu "Ah! I’m sorry! I just got really excited! "

        hide cg_fade
        hide fx_hunter2
        with dissolve

        show hunter shy3 at left2
        voice audio.hunter_v_apology6a3
        hu "It’s just that… I don’t really know anyone else who appreciates the things I can do…"

        show keitaro_camp at right2
        show keitaro talking1 at right2
        with move

        voice audio.keitaro_v_hunter3
        k "That’s why I’m here, Hunter!"

        show hunter smile1 at left2
        voice audio.hunter_v_gratitude1
        hu "T-Thank you, Keitaro!"
        hu "I promise I’ll draw a good portrait of you too!"

        show keitaro surprised1 at right2
        voice audio.keitaro_v_surprised9
        k "Eh? You don’t have to do that! Hahaha!"

        show keitaro smile1 at right2
        k "But I’d love to see more of what you can do!"

        show keitaro talking1 at right2

        k "At the end of the day, why don’t you show me your drawings? I’d love to see them!"

    show hunter talking2 at left2
    voice audio.hunter_v_agree2d
    hu "S-Sure, Keitaro… I guess we should go see the scoutmasters for now and proceed with our activity."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, you’re right! I guess I’ll really have to start looking for a good subject for my photography badge! It’s not gonna earn itself!"
    k "I’ll see you soon, alright Hunter?"

    voice audio.hunter_v_agree2a
    hu "O-Okay!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hu "{i}I'm so glad Keitaro and I were finally able to clear things up! {/i}"
    hu "{i}I guess I can still show him how much I appreciate him by putting in a little effort and drawing that portrait of him like I promised!{/i}"
    hu "{i}I'm really going to put my heart into making sure I draw the best portrait of him as I possibly can!{/i}"
    hu "{i}Maybe I should go ask Ms. Yuri if I can do that for today’s activity.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show yuri_camp at left2
    show yuri normal1 at left2
    show hunter2_camp_cap at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_yuri4
    hu "Excuse me, Ms. Yuri?"

    show yuri talking1 at left2
    voice audio.yuri_v_hunter5a
    yu "Oh, Hunter! I thought I’d be seeing you soon!"
    yu "Have you thought about what badge you wanted to earn?"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at right2
    show hunter talking2 at right2
    voice audio.hunter_v_agree4b
    hu "Yes… I thought it might be a good idea to try and earn a drawing badge…"

    show yuri talking4 at left2
    voice audio.yuri_v_surprised1b
    yu "Oh! That’s an excellent idea!"
    yu "I’ve got some art materials here that you can use."

    show hunter thinking2 at right2
    voice audio.hunter_v_thinking1
    hu "Are there any specific rules to follow to earn the badge, Ms. Yuri?"

    show yuri talking1 at left2
    voice audio.yuri_v_disagree5a2
    yu "It’s art! There are no rules! Just draw whatever you like! Art is best expressed through the strokes of one’s heart, the hues of every emotion~"
    yu "Is there anything in particular you wanted to draw?"

    hide hunter_camp_cap
    hide hunter thinking2
    show hunter2_camp_cap at right2
    show hunter2 shy3 at right2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well… Yes, I do…"

    show yuri excited1 at left2
    voice audio.yuri_v_surprised1b
    yu "Oooh, what is it? I might be able to help you expressing it."

    show hunter2 thinking1 at right2
    voice audio.hunter_v_doubt3
    hu "Umm… I’m not sure how to say this but… it’s something I really like looking at?"

    show yuri compassion1 at left2
    voice audio.yuri_v_sad2c
    yu "D’awww~ That’s adorable! Does this 'something' happen to be a 'someone'?"

    show hunter2 shy3 at right2
    voice audio.hunter_v_agree5a
    hu "Y-Yes—"

    hide yuri_camp
    hide yuri compassion1
    show yuri2_camp at left2
    show yuri2 fangirl8 at left2
    voice audio.yuri_v_kyaa1
    yu "KYAAAAAAAAAAA~ My little cinnamon roll is developing a crush!~"

    show hunter2 worry2 at right2
    voice audio.hunter_v_disagree4
    hu "I-It’s not like that, Ms. Yuri… I just wanted to—"

    show yuri2 fangirl1 at left2
    voice audio.yuri_v_compassion3a
    yu "No need to explain, Hunter~ I know exactly what you need!"

    hide yuri2_camp
    hide yuri2 fangirl1
    show yuri_camp at left2
    show yuri talking1 at left2
    voice audio.yuri_v_goodbye2a
    yu "Now, run along and transfer ‘his’ beautiful face onto this sketchpad of yours!"
    yu "Tootle-loo~"

    hide yuri_camp
    hide yuri talking1
    with dissolve

    show hunter2_camp_cap at center
    show hunter2 worry2 at center
    with move

    hide hunter2_camp_cap
    hide hunter2 worry2
    show hunter_camp_cap at center
    show hunter thinking2 at center
    voice audio.hunter_v_suspicious2
    hu "How did Ms. Yuri know I was planning on drawing Keitaro…?"
    hu "..."

    show hunter smile2 at center
    voice audio.hunter_v_laugh3
    hu "I guess that’s not really important for now… I should just get started with this drawing!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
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
    play music fireside loop
    play bgsound birds loop

    show hunter2_camp_cap at center
    show hunter2 thinking1 at center
    hu "*sketch* *sketch*"

    voice audio.hunter_v_mnn1b
    hu "Hnn… It’s really hard to sketch something based on memory alone…"
    hu "*sketch* *sketch* *sketch*"

    show hunter2 thinking2 at center
    voice audio.hunter_v_thinking1
    hu "His hair should go this way…"
    hu "*sketch* *sketch*"

    show hunter2 compassion2 at center
    voice audio.hunter_v_laugh2
    hu "And I think a little more tweaking around the eyes and the lips…"

    $ renpy.pause (1.0, hard=True)
    hu "..."

    hide hunter2_camp_cap
    hide hunter2 compassion2
    show hunter2_camp_cap_blush1 at center
    show hunter2 smile2 at center
    voice audio.hunter_v_laugh1
    hu "Keitaro is really handsome…"

    hide hunter2_camp_cap_blush1
    hide hunter2 smile2
    show hunter_camp_cap at center
    show hunter surprised1 at center
    voice audio.hunter_v_surprised4b
    hu "AH! What am I thinking?! "

    show hunter smile1 at center
    hu "I should focus on making this sketch look as much like him as possible."

    show hunter sigh2 at center
    voice audio.hunter_v_sigh3
    hu "*sigh* If only Keitaro was actually here. I could look at him while I draw…"
    hu "But then… he might catch me, and that would be so weird for him…"

    show hunter worry2 at center
    voice audio.hunter_v_panic1
    hu "…At this rate, I’ll never be able to finish thi—"

    show hunter_camp_cap at right2
    show hunter worry2 at right2
    with move

    show keitaro_camp at left2
    show keitaro talking1 at left2
    with dissolve

    voice audio.keitaro_v_greeting2
    k "Hi, Hunter!"

    show hunter surprised1 at right2
    voice audio.hunter_v_keitaro1
    hu "K-Keitaro! W-What are you doing here?!"

    show keitaro awkward1 at left2
    voice audio.keitaro_v_well2
    k "This is our cabin, Hunter… And I was looking for you!"

    show hunter surprised2 at right2
    voice audio.hunter_v_really1
    hu "Y-You were…?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah! Have you decided what you're drawing for the activity?"

    show hunter shy2 at right2
    voice audio.hunter_v_conjunction4a1
    hu "K-Kind of…"

    show keitaro amazed1 at left2
    voice audio.keitaro_v_impressed1
    k "Oh, cool! Can I see?"

    show hunter angry1 at right2
    voice audio.hunter_v_disagree3
    hu "No!!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "Ack!"

    show hunter surprised2 at right2
    voice audio.hunter_v_apology6a5
    hu "W-Wahh! I’m sorry, Keitaro… I didn’t mean to scream at you…! "

    show hunter shy1 at right2
    voice audio.hunter_v_conjunction4b1
    hu "I-It’s just… the drawing isn’t ready yet…"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, it’s okay! I understand, sorry for catching you off guard like that! I’ll be more careful next time!"

    show keitaro talking1 at left2
    k "You can show it to me when you’re more comfortable."

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction1b3
    hu "A-Anyway… W-Why were you looking for me, Keitaro? "

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh yeah! I was trying to find a good subject for my photography badge."
    k "I usually just take pictures of natures and stuff… I rarely take pictures of people. And I was thinking this might be a perfect time to change that."

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Is it okay if I use you as my photography subject?"

    show hunter surprised2 at right2
    voice audio.hunter_v_surprised3a
    hu "W-What…? Why me? "

    show keitaro compassion2 at left2
    voice audio.keitaro_v_oh4
    k "Oh…! It’s just, I thought I would be able to take really good shots if you were the model. You’re so refreshing to look at~"
    k "Also, I think everyone else is too busy with their activities. I know they wouldn’t agree if I ever asked them to do something like this…"

    show keitaro talking3 at left2
    voice audio.keitaro_v_but1
    k "But if you’re not comfortable with it, it’s okay too, Hunter! You know you can tell me. "

    show hunter talking2 at right2
    voice audio.hunter_v_surprised2
    hu "Oh! Is that so, Keitaro?"

    show hunter shy1 at right2
    voice audio.hunter_v_dontmind1
    hu "If it’s going to help you with your activity, then I guess I don’t mind…"

    show keitaro excited1 at left2
    voice audio.keitaro_v_doubt3
    k "R-Really?! That’s great, Hunter!"

    show hunter shy3 at right2
    voice audio.hunter_v_mnn1b1
    hu "I might get nervous, though… I've never been a model for a photo before…"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry! You don’t have to do anything! Just continue what you’re doing and pretend I’m not here."
    k "Sometimes stolen shots make for the best vibes! Plus, the ambience in this room will make the picture look really good too~"

    show hunter talking1 at right2
    voice audio.hunter_v_agree3d1
    hu "A-Alright, Keitaro…"

    show hunter_camp_cap at right
    show hunter talking1 at right
    show keitaro_camp at left
    show keitaro compassion3 at left
    with move

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at right
    show hunter2 smile2 at right
    hu "{i}(This is my chance to draw him without being so obvious about it…){/i}"
    hu "{i}(I have a clear view of Keitaro’s face…){/i}"

    play sound camerashot
    hide keitaro_camp
    hide keitaro compassion3
    show keitaro_camp_blush1 at left
    show keitaro wink1 at left
    k "{i}(Wow… Hunter looks so passionate…){/i}"
    k "{i}(His focus on his sketching is so sharp. He looks so much more in his element when he's like this…){/i}"
    k "{i}(I should take this chance to take as many pictures of him as I can…){/i}"

    play sound camerashot
    hide keitaro_camp_blush1
    hide keitaro wink1
    show keitaro_camp at left
    show keitaro talking1 at left
    voice audio.keitaro_v_hunter3
    k "How’s your drawing coming along?"

    hide hunter2_camp_cap
    hide hunter2 smile2
    show hunter_camp_cap at right
    show hunter shy1 at right
    voice audio.hunter_v_doubt1
    hu "A-Ah… It’s not done yet… Though I’m just adding some final touches…"

    show keitaro compassion2 at left
    voice audio.keitaro_v_laugh4
    k "Hehe, you seem really focused on this piece, huh Hunter?"

    show hunter worry1 at right
    voice audio.hunter_v_surprised2
    hu "Oh… I’m sorry! Do I look too serious in your shots?"

    show keitaro talking1 at left
    voice audio.keitaro_v_disagree3c
    k "No, not at all! I can really see how much you love your work! It’s great!"
    k "I can't help but be curious to see what you're drawing there."

    show keitaro thinking2 at left
    voice audio.keitaro_v_thinking5a
    k "I've been wondering why you don't want to show me yet. It must be pretty special, huh?"

    hide hunter_camp_cap
    hide hunter worry1
    show hunter2_camp_cap_blush1 at right
    show hunter2 shy1 at right
    voice audio.hunter_v_conjunction4b1
    hu "Well…"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh3
    k "Oh! I just thought of something, Hunter! "

    show keitaro grin2 at left
    k "Let’s trade works when you finish yours! My photo for your drawing! How does that sound?"

    show keitaro_camp at p6_1
    show keitaro surprised1 at p6_1
    show hunter2_camp_cap_blush1 at p6_6
    show hunter2 shy1 at p6_6
    with move

    show yuri_camp at p6_3
    show yuri normal1 at p6_3
    show natsumi_swim at p6_4
    show natsumi sigh1 at p6_4
    with dissolve

    hide hunter2_camp_cap_blush1
    hide hunter2 shy1
    show hunter_camp_cap at p6_6
    show hunter surprised1 at p6_6
    voice audio.natsumi_v_sigh4
    n "Do I really have to, Scoutmaster Yuri?"

    show yuri talking1 at p6_3
    voice audio.yuri_v_agree2a
    yu "Of course you do! The less you wear, the faster you can swim! Isn’t that how it works?"

    show natsumi sad1 at p6_4
    voice audio.natsumi_v_thinking1
    n "I-I guess… I’m just not sure if I have any smaller suits here that could fit my-"

    show keitaro talking1 at p6_1
    voice audio.keitaro_v_greeting1
    k "Hello there, Ms. Yuri and Natsumi!"

    show keitaro_camp at p4_1
    show keitaro talking1 at p4_1
    show yuri_camp at p4_2
    show yuri talking4 at p4_2
    show natsumi_swim at p4_3
    show natsumi sad1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter normal1 at p4_4
    with move

    voice audio.yuri_v_surprised1b
    yu "Ooh~! Look what we have here~! You lovebirds really can't be apart from each other for a minute, can you?"
    yu "I thought Keitaro here is supposed to be working for his photography badge?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_agree2
    k "I am, Ms. Yuri. But I couldn’t find a good subject outside so I thought it would be a good idea to use Hunter here as my model."

    hide yuri_camp
    hide yuri talking4
    show yuri2_camp at p4_2
    show yuri2 fangirl2 at p4_2
    voice audio.yuri_v_heavybreathing2
    yu "Hngh! You’re 'using' him?!"

    show keitaro awkward1 at p4_1
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway, Natsumi… Why are you here in your swimsuit with Ms. Yuri? I thought you were doing your activity with Seto?"

    show natsumi compassion1 at p4_3
    voice audio.natsumi_v_unsure1b
    n "Well, I was about to jump into the pool, but Scoutmaster Yuri passed by us and told me to wear a smaller swimsuit like Seto’s…"

    hide yuri2_camp
    hide yuri2 fangirl2
    show yuri_camp at p4_2
    show yuri angry5 at p4_2
    voice audio.yuri_v_agree1e3
    yu "Of course! You can’t swim properly if you’re going to overdress yourself in those jammers!"

    show natsumi relief1 at p4_3
    voice audio.natsumi_v_agree2a
    n "Y-Yes, Scoutmaster Yuri…"

    show yuri talking2 at p4_2
    voice audio.yuri_v_conjunction5e2
    yu "Ahem, as for you two… how’s the progress so far?"

    show hunter talking2 at p4_4
    voice audio.hunter_v_yuri2
    hu "I just finished with mine, Ms. Yuri…"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Ah! Me too! I think I have enough pictures!"

    show yuri talking1 at p4_2
    voice audio.yuri_v_surprised1b
    yu "Ooh~! Can I see?!"

    show yuri_camp at left2
    show yuri excited1 at left2
    with move

    voice audio.yuri_v_surprised2b
    yu "Oh, wow! The angle, expression, and lighting are really good here, Keitaro! I’m impressed!"
    yu "This picture really speaks a thousand words! You’ve really captured Hunter’s calming and soothing expression!"

    show yuri_camp at p4_2
    show yuri excited1 at p4_2
    with move

    show natsumi talking1 at p4_3
    voice audio.natsumi_v_yeah1
    n "Oh, yeah…! This looks like a photo you'd find in magazines!"

    show yuri talking2 at p4_2
    voice audio.yuri_v_thinking1
    yu "Have you shown this to Hunter, Keitaro? "

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Ah! Not yet, Ms. Yuri! But we did agree to show our works to each other once we were done!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_hunter4
    k "Are you ready to trade yours now, Hunter?"

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p4_4
    show hunter2 shy3 at p4_4
    show hunter_sweat2 at p4_4
    voice audio.hunter_v_doubt2
    hu "U-Umm… Well…"
    hu "I don’t think I…"

    show keitaro worry1 at p4_1
    voice audio.keitaro_v_compassion5
    k "Eh? What’s wrong?"

    show hunter2 sad1 at p4_4
    hu "..."

    show yuri talking2 at p4_2
    voice audio.yuri_v_keitaro5
    yu "Keitaro, dear, why don’t you head over to Scoutmaster Yoshi?"
    yu "Show him this photo and tell him that I approved of it. You’ve already earned your photography badge with this!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_doubt3
    k "W-What? Really?! "

    show natsumi grin1 at p4_3
    voice audio.natsumi_v_celebrate1
    n "Congratulations, Keitaro!"

    show keitaro amazed1 at p4_1
    voice audio.keitaro_v_impressed2
    k "Cool! My first badge!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_gratitude2
    k "I’ll head over to him right away! Thanks, Ms. Yuri!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show yuri_camp at left
    show yuri worry1 at left
    show natsumi_swim at center
    show natsumi sad1 at center
    show hunter2_camp_cap at right
    show hunter2 sad1 at right
    hide hunter_sweat2
    with move

    hide hunter2_camp_cap
    hide hunter2 sad1
    show hunter_camp_cap at right
    show hunter shy2 at right
    hu "..."

    show yuri worry2 at left
    voice audio.yuri_v_counsel4c
    yu "What’s wrong, sweetie? Why won’t you show Keitaro your drawing?"

    show hunter shy3 at right
    voice audio.hunter_v_conjunction4e
    hu "Well… that's because... it’s actually a drawing of him… "

    show natsumi amazed1 at center
    voice audio.natsumi_v_doubt1
    n "Wow, really?! I’ve never really seen your art before, Hunter! Can we have a look?"

    show hunter shy2 at right
    voice audio.hunter_v_agree2a
    hu "S-Sure… It might be best to show it to you guys first so that I can fix any mistakes before I give it to him…"

    show cg_fade at truecenter
    show fx_hunter3 at fx_pos with dissolve

    voice audio.natsumi_v_amazed2
    n "What?! Hunter, did you really draw this?! It looks amazing!"

    voice audio.yuri_v_agree1b
    yu "I agree~! This is really well made! Hunter, you've got such a bright future ahead of you in art!"

    voice audio.natsumi_v_confused3d
    n "And what did you mean by fixing any mistakes? I don’t think I can find any! This is really good!"

    voice audio.hunter_v_thinking4
    hu "I-It’s just a sketch, though…"

    voice audio.natsumi_v_doubt1
    n "Seriously? This already looks like a masterpiece to me. Keitaro looks so handsome here!"

    hide cg_fade
    hide fx_hunter3
    with dissolve

    show natsumi confused2 at center
    voice audio.natsumi_v_confused2a
    n "So tell me, Hunter. Why didn’t you show this to Keitaro before?"
    n "I heard you two even agreed to trade works! So, why take it back at the last moment?"

    show hunter worry2 at right
    voice audio.hunter_v_thinking4
    hu "I know I promised Keitaro I'd draw him a portrait… He even saw me getting excited about it…"
    hu "But I suddenly realized… maybe I'm doing too much and trying too hard to impress him…"

    show natsumi talking2 at center
    voice audio.natsumi_v_unsure3
    n "You saw how excited Keitaro was to see your drawing, right? I’m sure he’ll love it, especially if it's something as extraordinary as this!"
    n "I think even the idea is quite thoughtful. If someone drew me, I know I’d be super grateful."

    show hunter worry1 at right
    voice audio.hunter_v_denial1
    hu "But… Keitaro and I are just friends, aren’t we…?"

    hide hunter_camp_cap
    hide hunter worry1
    show hunter2_camp_cap at right
    show hunter2 worry1 at right
    hu "He might think that I’m desperate for his attention if I decide to show this to him..."

    show yuri sad3 at left
    voice audio.yuri_v_hunter3c
    yu "Hunter, dear… Why would you think that way?"

    show natsumi sad1 at center
    voice audio.natsumi_v_yuri6
    n "Ah, Ms. Yuri…! Hunter didn’t mean anything bad by what he said. He just-"

    show yuri compassion3 at left
    voice audio.yuri_v_counsel2a
    yu "Think about it, Hunter. If you were able to show this to us, why wouldn’t you be able to show it to Keitaro?"
    yu "If you really see Keitaro as a friend, shouldn’t you believe in him more?"

    show yuri thinking1 at left
    voice audio.yuri_v_suspicious1
    yu "Unless... you actually believe he’s no different from someone who would think of you the way you're so scared of being thought of..."

    show hunter2 worry2 at right
    voice audio.hunter_v_disagree1
    hu "No, Ms. Yuri… I don’t think Keitaro is like that…"

    show yuri talking5 at left
    voice audio.yuri_v_conjunction5a
    yu "There's your answer then~!"
    yu "There’s no reason to hesitate when you have nothing but good intentions, especially if it’s for someone you value."

    show yuri compassion1 at left
    voice audio.yuri_v_goodbye2b
    yu "Now, run along and give Keitaro this gift you worked so hard to make."

    hide hunter2_camp_cap
    hide hunter2 worry2
    show hunter_camp_cap at right
    show hunter shy1 at right
    voice audio.hunter_v_agree3d2
    hu "A-Alright… "

    show hunter compassion3 at right
    voice audio.hunter_v_gratitude3
    hu "T-Thank you, Ms. Yuri, Natsumi… I’ll go find Keitaro and give this drawing to him…!"

    hide hunter_camp_cap
    hide hunter compassion3
    with dissolve

    show yuri_camp at left2
    show yuri smile1 at left2
    show natsumi_swim at right2
    show natsumi amazed1 at right2
    with move

    voice audio.natsumi_v_impressed2
    n "W-Wow, Scoutmaster Yuri! How were you able to convince Hunter like that?"

    show yuri talking2 at left2
    voice audio.yuri_v_conjunction5a
    yu "That boy just needs a little encouragement! Nothing will change if we let him think it’s okay to stay inside his bubble!"
    yu "Besides, it’s adorable to witness someone as precious as Hunter discover his path of pure infatuation!"

    show natsumi confused2 at right2
    voice audio.natsumi_v_confused3a
    n "H-Huh? What do you mean, Ms. Yuri?"

    show yuri laugh1 at left2
    voice audio.yuri_v_giggle1
    yu "Oh, nothing~!"

    show yuri talking1 at left2
    voice audio.yuri_v_conjunction1
    yu "Anyway, Natsumi! Don’t think I forgot why I brought you here! Go get changed!"

    show yuri angry1 at left2
    yu "I’m not going to let you work on that activity if I can’t see more skin on you!"

    hide natsumi_swim
    hide natsumi confused2
    show natsumi2_swim at right2
    show natsumi2 awkward1 at right2
    show natsumi_sweat2 at right2
    voice audio.natsumi_v_agree5a
    n "R-Right…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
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
    play bgsound birds loop

    show hunter_camp_cap at center
    show hunter normal1 at center
    with moveinright

    play sound paperfalling
    show taiga_camp at center
    show taiga angry1 at center
    with vpunch

    show hunter_camp_cap at right
    show hunter pain1 at right
    show taiga_camp at left
    show taiga angry1 at left
    with move

    voice audio.hunter_v_pain4
    hu "O-Ow!"

    voice audio.taiga2_v_hey1f
    t "H-Hey! Watch where you’re going! "

    $ renpy.pause (1.0, hard=True)
    hide taiga_camp
    hide taiga angry1
    show taiga3_camp at left
    show taiga surprised3 at left
    voice audio.taiga_v_surprised2b
    t "Huh? What’s this?"

    show cg_fade at truecenter
    show fx_hunter3 at fx_pos with dissolve
    play music where_am_i loop

    voice audio.taiga_v_scheming1
    t "Aww, how sweet~"

    voice audio.taiga_v_annoyed2b
    t "Didn’t know you could draw, Princess."

    hide cg_fade
    hide fx_hunter3
    with dissolve

    hide hunter_camp_cap
    hide hunter pain1
    show hunter2_camp_cap at right
    show hunter2 worry1 at right
    show taiga playful1 at left
    voice audio.hunter_v_taiga4f1
    hu "T-Taiga… Can I please have that back…?"

    hide taiga3_camp
    hide taiga playful1
    show taiga2_camp at left
    show taiga2 talking1 at left
    voice audio.taiga_v_whatdoyoumean3
    t "What? Can’t I give a little bit of critique first? You are an artist, right?"
    t "I mean, you guys were so nice to me back at the sportsfest. It’s only fair I pay you back for it."

    hide hunter2_camp_cap
    hide hunter2 worry1
    show hunter_camp_cap at right
    show hunter sad2 at right
    voice audio.hunter_v_taiga4b
    hu "T-Taiga… "

    hide taiga2_camp
    hide taiga2 talking1
    show taiga3_camp at left
    show taiga playful2 at left
    voice audio.taiga_v_conjunction3b
    t "Now, if you’ll excuse me. Why don’t I give your drawing a little ‘constructive’ criticism?"
    t "Hmm… Yeah, I guess you got his features right. You even didn’t forget to add that bandage he always wears for who knows what reason."

    hide taiga3_camp
    hide taiga playful2
    show taiga2_camp at left
    show taiga2 relief2 at left
    voice audio.taiga_v_heh4
    t "Why the effort, though? You wanna impress him that bad? "

    show hunter sad1 at right
    hu "..."

    hide taiga2_camp
    hide taiga2 relief2
    show taiga3_camp at left
    show taiga compassion6 at left
    voice audio.taiga_v_conjunction4a2
    t "Not sure if you noticed, but... your so-called friends really look down on you. "
    t "Especially, Keitaro. He pities you so much that he hangs around you just to make you feel better. "

    show hunter worry1 at right
    voice audio.hunter_v_disagree3
    hu "T-That can’t be true…"

    show taiga surprised3 at left
    voice audio.taiga_v_surprised2b
    t "Haven’t you ever wondered why they still keep you around even though you’re really shy and quiet?"
    t "Some people just make friends with those who they think are lesser than them so they can feel a liiiiittle better about themselves."

    show taiga relief2 at left
    voice audio.taiga2_v_conjunction3b
    t "Pretty sure you’re smart enough to know what I’m saying, yeah?"

    hide hunter_camp_cap
    hide hunter worry1
    show hunter2_camp_cap at right
    show hunter2 sad3 at right
    hu "..."

    show taiga compassion4 at left
    voice audio.taiga2_v_hey1g
    t "Hey. I’m just trying to help you, alright? Whether you believe me or not is up to you."

    show taiga3_camp at center
    show taiga talking2 at center
    with move

    hide taiga3_camp
    hide taiga talking2
    show taiga2_camp at center
    show taiga2 thinking5 at center
    voice audio.taiga2_v_thinking2c
    t "But just between you and me, I don’t think Keitaro is into you."
    t "And if you show him this drawing? Keitaro might just think you’re creepy as hell."

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga3_camp at center
    show taiga playful1 at center
    voice audio.taiga2_v_boastful1a
    t "But of course, he’s not gonna say that to your face."
    t "So if I were you, I’d put my talents somewhere else and stop wasting my time with people who use me."

    show taiga3_camp at left
    show taiga playful1 at left
    with move

    t "Don’t forget what I said, okay?"

    show taiga talking5 at left
    voice audio.taiga2_v_goodbye2b
    t "See ya! "

    hide taiga3_camp
    hide taiga talking5
    with dissolve

    show hunter2_camp_cap at center
    show hunter2 sad3 at center
    with move

    hide hunter2_camp_cap
    hide hunter2 sad3
    show hunter_camp_cap at center
    show hunter sad5 at center
    hu "..."

    hide hunter_camp_cap
    hide hunter sad5
    with dissolve

    show keitaro_camp at center
    show keitaro talking2 at center
    with dissolve

    voice audio.keitaro_v_surprised7
    k "Eh? Was that Hunter just now…?"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_pier_day with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music spring_bunny_slow loop

    show hunter2_camp_cap at center
    show hunter2 sad4 at center
    voice audio.hunter_v_sniffcry1a
    hu "*sniff*"

    $ renpy.pause (1.0, hard=True)
    show hunter2 sigh2 at center
    voice audio.hunter_v_sigh5a2
    hu "M-Maybe Taiga was right… Maybe everyone is just pitying me… "
    hu "Even Keitaro… "

    show hunter2 sad1 at center
    voice audio.hunter_v_sniffcry1b
    hu "I knew him being so nice to me was too good to be true…"
    hu "I mean… I’m not even that interesting to begin with… "

    show hunter2 angry3 at center
    hu "If he hangs around me just because he feels bad for me, then it makes sense…"
    hu "And this drawing… What’s he gonna do with it anyway?"

    hide hunter2_camp_cap
    hide hunter2 angry3
    show hunter_camp_cap at center
    show hunter angry3 at center
    voice audio.hunter_v_angry6b
    hu "This is just a piece of trash…"

    play sound crumple
    hu "*crumples the drawing*"
    hu "*throws the paper away*"

    show hunter sad6 at center
    voice audio.hunter_v_sniffcry1c
    hu "*sobs*"

    show hunter_camp_cap at right2
    show hunter surprised4 at right2
    with move

    show keitaro_camp at left2
    show keitaro talking2 at left2
    with dissolve

    voice audio.keitaro_v_hunter1
    k "Hunter! There you are!"
    k "I thought I saw you come this way!"

    show hunter worry1 at right2
    voice audio.hunter_v_surprised4c
    hu "A-Aah... Keitaro…"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_whatsgoingon1
    k "What’s going on? Are you crying? What happened?! "

    show hunter sad6 at right2
    voice audio.hunter_v_keitaro6e
    hu "K-Keitaro… I…"
    hu "I-It’s nothing...! I have to go!"

    hide hunter_camp_cap
    hide hunter sad6
    with dissolve

    show keitaro angry1 at left2
    voice audio.keitaro_v_wait2
    k "Hunter, wait!"

    show keitaro confused3 at left2
    voice audio.keitaro_v_surprised6
    k "H-Huh…? Is that…?"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny_slow loop

    show hunter2_camp_cap at center
    show hunter2 sad4 at center
    voice audio.hunter_vsu2_line1
    hu "*sniff* *sniff*"

    show hunter2 sad6 at center
    voice audio.hunter_vsu2_line2
    hu "Taiga was right… I don’t deserve to have friends like them… or any friends in the first place…"

    show hunter2 worry2 at center
    voice audio.hunter_vsu2_line3
    hu "I knew I shouldn’t have tried to get to know them in the first place…"

    show hunter2 sad2 at center
    voice audio.hunter_vsu2_line4
    hu "Especially Keitaro…"

    show hunter2 angry1 at center
    voice audio.hunter_vsu2_line5
    hu "I’m such an idiot!"

    show hunter2_camp_cap at right2
    show hunter2 surprised1 at right2
    with move

    show keitaro_camp_wet at left2
    show keitaro surprised1 at left2
    with dissolve

    voice audio.keitaro_vsu2_line1
    k "H-Hunter! There you are!"

    hide hunter2_camp_cap
    hide hunter2 surprised1
    show hunter_camp_cap at right2
    show hunter surprised1 at right2
    hu "...!"

    show hunter sad2 at right2
    voice audio.hunter_vsu2_line6
    hu "K-Keitaro?! Why are you soaking wet?"

    hide keitaro_camp_wet
    hide keitaro talking2
    show keitaro2_camp_wet at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_vsu2_line2
    k "Well, I saw something floating in the water right next to where you were on the docks…"

    show keitaro2 confused2 at left2
    voice audio.keitaro_vsu2_line3
    k "It looked like it might have been something from your sketchbook, so I went to get it."

    play sound crumple
    show cg_fade at truecenter
    show fx_hunter3b at fx_pos with dissolve

    voice audio.keitaro_vsu2_line4
    k "D-Did you make this, Hunter…?"

    hu "..."

    voice audio.keitaro_vsu2_line5
    k "I can’t think of anyone who could draw something like this but you."

    voice audio.keitaro_vsu2_line6
    k "This is amazing, Hunter. "

    voice audio.keitaro_vsu2_line7
    k "Is this why you were crying?"

    hu "..."

    voice audio.keitaro_vsu2_line8
    k "P-Please, Hunter. Tell me what’s wrong…"

    hide cg_fade
    hide fx_hunter3b
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hunter sad6 at right2
    voice audio.hunter_vsu2_line7
    hu "K-Keitaro… I’m so sorry…"

    show hunter sigh2 at right2
    voice audio.hunter_vsu2_line8
    hu "I-I just thought that I wasn’t good enough…"

    show hunter sad6 at right2
    voice audio.hunter_vsu2_line9
    hu "That I didn’t deserve friends like you because I’m shy... and quiet… and dull…"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "That I didn’t deserve friends like you because I’m shy... and quiet… and dull…{fast}"
        "After all this time, you still think like that?":
            play music fireside loop
            $ working = True
            $ score_hunter -= 2
            hide keitaro2_camp_wet
            hide keitaro2 confused2
            show keitaro_camp_wet at left2
            show keitaro worry1 at left2
            voice audio.keitaro_vsu2_line9a
            k "After all this time, you still think like that?"
        "You're not as dull as you think.":
            play music fireside loop
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_camp_wet
            hide keitaro2 confused2
            show keitaro_camp_wet at left2
            show keitaro sad2 at left2
            voice audio.keitaro_vsu2_line9b
            k "You’re not as dull as you think, Hunter."

            hide keitaro_camp_wet
            hide keitaro sad2
            show keitaro2_camp_wet at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_vsu2_line10b
            k "I-I mean… Sure, you’re shy and quiet but neither of those are bad things…"
        "No one deserves to be alone.":
            play music fireside loop
            $ working = True
            $ score_hunter += 1
            hide keitaro2_camp_wet
            hide keitaro2 confused2
            show keitaro_camp_wet at left2
            show keitaro sad2 at left2
            voice audio.keitaro_vsu2_line9c
            k "No one deserves to be alone, Hunter…"

            show keitaro worry1 at left2
            voice audio.keitaro_vsu2_line10c
            k "And you know it wasn’t just your decision to be friends with us too…"

            show keitaro compassion1 at left2
            voice audio.keitaro_vsu2_line11c
            k "Sure, you're shy and quiet, but neither of those things are bad."
        "But that's not the reason we're friends with you.":
            play music fireside loop
            $ working = True
            $ score_hunter += 2
            hide keitaro2_camp_wet
            hide keitaro2 confused2
            show keitaro_camp_wet at left2
            show keitaro worry1 at left2
            voice audio.keitaro_vsu2_line9d
            k "But that’s not the reason we’re friends with you, Hunter."

            show keitaro sad5 at left2
            voice audio.keitaro_vsu2_line10d
            k "Sure, you're shy and quiet, but neither of those things are bad."

            show keitaro talking3 at left2
            voice audio.keitaro_vsu2_line11d
            k "You're also kind, selfless, creative, and mature when you need to be."

            show keitaro compassion3 at left2
            voice audio.keitaro_vsu2_line12d
            k "And all of those things are what makes you interesting and fun to be with~!"
    show hunter worry2 at right2
    hu "...!"

    hide keitaro2_camp_wet
    hide keitaro2 worry1
    show keitaro_camp_wet at left2
    show keitaro confused3 at left2
    voice audio.keitaro_vsu2_line13
    k "I have to wonder why you suddenly had all these negative feelings about yourself and why it made you hide something so thoughtful from me..."
    voice audio.keitaro_vsu2_line14
    k "And to even go as far as throwing it away… "

    show hunter sad5 at right2
    hu "..."

    show keitaro compassion2 at left2
    voice audio.keitaro_vsu2_line15
    k "But I’m glad I jumped into that lake to get it back for you…"

    show keitaro compassion3 at left2
    voice audio.keitaro_vsu2_line16
    k "If I hadn’t, I would have never seen this amazing portrait you’ve made for me…"
    voice audio.keitaro_vsu2_line17
    k "Now, it all makes sense why you were too shy to show it to me earlier…"

    show hunter sigh2 at right2
    voice audio.hunter_vsu2_line10
    hu "I was so afraid that I'd creep you out because I made something for you because you were nice to me…"

    show keitaro confused3 at left2
    voice audio.keitaro_vsu2_line18
    k "Eh? I would have never thought that way! Especially not about you!"

    show keitaro talking1 at left2
    voice audio.keitaro_vsu2_line19
    k "Like I said before, there isn't anything that would make me think badly about you."
    voice audio.keitaro_vsu2_line20
    k "Ever since we met, I’m always excited to spend time with you and get to know you more!"

    show hunter compassion1 at right2
    voice audio.hunter_vsu2_line11
    hu "T-That’s all I wanted too…"

    show keitaro talking1 at left2
    voice audio.keitaro_vsu2_line21
    k "That’s why I'm hoping you can let me in to see who you really are, Hunter."

    show keitaro compassion3 at left2
    voice audio.keitaro_vsu2_line22
    k "You and I are friends, and I really care about you…"

    show hunter compassion3 at right2
    voice audio.hunter_vsu2_line12
    hu "T-Thank you, Keitaro…"

    show hunter compassion5 at right2
    voice audio.hunter_vsu2_line13
    hu "A-And… I’d like you to know… that I care about you too…"

    show keitaro_camp_wet at p5_4
    show keitaro awkward1 at p5_4
    show hunter_camp_cap at p5_5
    show hunter shy2 at p5_5
    with move

    show hiro_camp at p5_1
    show hiro angry1 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    with dissolve

    voice audio.hiro_v_hey2
    hi "There you are, you two! We were looking everywhere for you!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_doubt3a1
    yi "What the hell happened to you, Frogboy?! Why are you soaked? "

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_compassion4
    n "And… is Hunter alright? His eyes are so red and swollen!"

    show hiro worry1 at p5_1
    voice audio.hiro_v_worry1
    hi "What’s going on here, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "What’s going on here, Keitaro?{fast}"
        "Hunter was crying.":
            $ working = True
            $ score_hunter -= 1
            show keitaro talking2 at p5_4
            voice audio.keitaro_v_oh3
            k "Oh! Hunter was crying because his drawing fell into the lake."

            show hunter shy2 at p5_5
            hu "...!"

            show keitaro compassion1 at p5_4
            voice audio.keitaro_v_well2
            k "So, I jumped in to make sure it wouldn’t get ruined!"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at p5_2
            show yoichi2 confused1 at p5_2
            voice audio.yoichi_v_confused1
            yi "Huh? Why were you guys there in the first place? "

            show natsumi angry2 at p5_3
            voice audio.natsumi_v_yoichi2
            n "That’s not the issue here, Yoichi! "
            n "Keitaro could’ve gotten seriously hurt!"

            show keitaro talking2 at p5_4
            voice audio.keitaro_v_oh3
            k "Oh! I’m fine, Natsumi! I’m not hurt at all!"

            show natsumi thinking1 at p5_3
            voice audio.natsumi_v_thinking2a
            n "But what about Hunter’s drawing? "
            n "He must’ve been so upset that it got wet…"

            show hunter compassion3 at p5_5
            voice audio.hunter_v_compassion1b
            hu "I-It’s fine, Natsumi… really."
        "Story time.":
            $ working = True
            show keitaro compassion3 at p5_4
            voice audio.keitaro_v_guys1a
            k "Story time, everybody!"

            voice audio.keitaro_v_well1
            k "So! I was just leaving the scoutmaster’s office when I saw Hunter heading to the docks, so I followed."

            show keitaro talking2 at p5_4
            k "He told me he had a drawing to show me, but just when he was about to hand it to me…"

            show keitaro laugh2 at p5_4
            k "A bunch of birds suddenly attacked me and then I fell into the lake along with Hunter’s drawing!"

            show hunter shy1 at p5_5
            hu "...!"

            show hiro laugh1 at p5_1
            voice audio.hiro_v_laugh1
            hi "Hahahaha! That’s so you, Keitaro!"

            show natsumi surprised2 at p5_3
            voice audio.natsumi_v_worry4b
            n "Oh no! You didn’t get hurt, did you Keitaro?"

            show yoichi angry1 at p5_2
            voice audio.yoichi_v_what3
            yi "What?! You guys can’t seriously believe that! Even a kid can come up with a better story than that!"

            show natsumi angry4 at p5_3
            voice audio.natsumi_v_yoichi2
            n "That’s not the issue here, Yoichi!"
            n "Also, what about Hunter’s drawing? "

            show natsumi thinking3 at p5_3
            voice audio.natsumi_v_thinking3a
            n "Wasn’t that the one he showed me and Ms. Yuri earlier?"

            show hunter compassion2 at p5_5
            voice audio.hunter_v_compassion1d
            hu "Y-Yeah… But it’s alright… I can always make another one."
        "Hunter's drawing fell into the lake.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at p5_4
            voice audio.keitaro_v_well1
            k "I just got out of the scoutmaster’s office when I saw Hunter heading to the docks, so I followed."
            k "He told me he had a drawing to show me, but just when he was about to hand it to me…"

            show keitaro sigh1 at p5_4
            voice audio.keitaro_v_sigh5
            k "It got caught in a breeze that blew it straight into the lake."
            k "So, I jumped in to make sure it wouldn’t get ruined."

            show keitaro wink1 at p5_4
            k "*winks at Hunter*"

            hide hunter_camp_cap
            hide hunter compassion5
            show hunter_camp_cap_blush1 at p5_5
            show hunter surprised3 at p5_5
            hu "...!"

            show natsumi surprised2 at p5_3
            voice audio.natsumi_v_worry4b
            n "Oh, no! Wasn’t that drawing the one he showed me and Ms. Yuri earlier?"

            hide hunter_camp_cap_blush1
            hide hunter surprised3
            show hunter_camp_cap at p5_5
            show hunter compassion2 at p5_5
            voice audio.hunter_v_compassion1d
            hu "Y-Yeah… But it’s alright… I can always make another one."
        "I tripped and fell into the lake.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at p5_4
            voice audio.keitaro_v_well1
            k "I was just leaving the scoutmaster’s office when I saw Hunter heading to the docks, so I followed."
            k "He told me he had a drawing to show me, but just when he was about to hand it to me…"

            show keitaro sigh1 at p5_4
            voice audio.keitaro_v_sigh5
            k "I tripped and fell into the lake, taking Hunter’s drawing along with me!"

            hide hunter_camp_cap
            hide hunter compassion5
            show hunter_camp_cap_blush1 at p5_5
            show hunter surprised3 at p5_5
            hu "...!"

            show hiro laugh3 at p5_1
            voice audio.hiro_v_laugh3c
            hi "Pfft!! That’s so you, Keitaro!"

            show yoichi laugh3 at p5_2
            voice audio.yoichi_v_happy1
            yi "Hahaha, just because I call you Frogboy, doesn't mean you have to take it literally, you know!"

            show natsumi surprised3 at p5_3
            voice audio.natsumi_v_worry4b
            n "Oh, no! You didn’t get hurt, did you, Keitaro?"

            show keitaro compassion3 at p5_4
            voice audio.keitaro_v_compassion11
            k "I’m fine~! Though I kinda splashed some lakewater into Hunter’s eyes too; that’s why his eyes are so sore."
            k "Isn’t that right, Hunter?"

            hide hunter_camp_cap_blush1
            hide hunter surprised3
            show hunter_camp_cap at p5_5
            show hunter compassion3 at p5_5
            voice audio.hunter_v_agree4d1
            hu "Y-Yeah… Haha…"

            show natsumi talking4 at p5_3
            voice audio.natsumi_v_surprised1
            n "Oh, but what about Hunter’s drawing?"

            show hunter compassion2 at p5_5
            voice audio.hunter_v_compassion1d
            hu "It’s alright… I can always make another one."

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at p5_2
    show yoichi confused1 at p5_2
    voice audio.yoichi_v_confused1
    yi "What’s this drawing you guys are talking about, anyway? Are you gonna show us or not?"

    show hunter compassion2 at p5_5
    voice audio.hunter_v_doubt1
    hu "A-Ah… Here…"

    show cg_fade at truecenter
    show fx_hunter3b at fx_pos with dissolve

    voice audio.yoichi_v_hah1
    yi "Hah! That’s Frogboy, isn’t it?"

    voice audio.hiro_v_amazed2
    hi "Wow! It looks exactly like Keitaro! Did you really draw this all by yourself, Hunter?!"

    voice audio.hunter_v_agree5f
    hu "Y-Yes..."

    voice audio.natsumi_v_worry4b
    n "It’s a shame it got wet… but I’m glad it’s not completely ruined!"
    n "It would have been terrible if this got messed up before Keitaro got the chance to see it!"

    hide cg_fade
    hide fx_hunter3b
    with dissolve

    show hunter compassion3 at p5_5
    voice audio.hunter_v_really1
    hu "Y-You guys really think so?"

    show hiro talking2 at p5_1
    voice audio.hiro_v_agree4c
    hi "We know so! "

    show hunter laugh1 at p5_5
    voice audio.hunter_v_laugh2
    hu "T-Then… maybe I should draw us as a group next time!"

    show hiro amazed1 at p5_1
    voice audio.hiro_v_surprised1b
    hi "Oh! That’d be so cool! I wonder what a drawn version of me would look like?"

    show yoichi annoyed1 at p5_2
    voice audio.yoichi_v_sarcastic2
    yi "A human torch. Duh!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_hey2
    hi "HEY! At least, I won’t look like a stray dog like you!"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_compassion7c
    n "Don’t argue now, you two. Hunter’s having his moment."

    show hunter compassion3 at p5_5
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Natsumi… I’m just so thankful to have all of you guys supporting me… It really means a lot…"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww~ Of course we do, Hunter! It’s like I said this morning: we’re like a family here. "

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p5_2
    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_annoyed2
    yi "Tch. You don’t have to say it all lame like that, Mr. Perfect."
    yi "But yeah… I guess you can call us your buds, Twinkerbell."

    show hiro talking2 at p5_1
    voice audio.hiro_v_agree4c
    hi "Yeah! Keitaro and I are super glad we got to meet all of you guys!"

    show hiro laugh1 at p5_1
    voice audio.hiro_v_laugh1
    hi "It’s been so much fun spending time with everyone!"

    show hunter smile1 at p5_5
    voice audio.hunter_v_gratitude2
    hu "T-Thank you, guys… "

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_surprised1
    n "Oh, by the way… speaking of drawing, the scoutmasters wanted me to give this to you, Hunter."

    show cg_fade at truecenter
    show fx_badge_art at fx_pos with dissolve

    voice audio.hunter_v_surprised1
    hu "O-Oh! Is this..?"

    voice audio.natsumi_v_agree3a
    n "That’s right! Your very own drawing badge, handmade by Scoutmaster Yoshi!"

    voice audio.hunter_v_denial4
    hu "B-But… I didn’t get to show him my drawing."

    voice audio.natsumi_v_laugh2
    n "Haha! Don’t worry, Ms. Yuri already saw it! And she made sure to tell Scoutmaster Yoshi everything she loved about it! "

    voice audio.hunter_v_gratitude2
    hu "Thank you…"
    hu "I’ve never gotten an award for my drawings… "

    voice audio.natsumi_v_unsure2
    n "Well, now you have! You deserved it, Hunter!"

    hide cg_fade
    hide fx_badge_art
    with dissolve

    show hiro talking2 at p5_1
    voice audio.hiro_v_laugh2
    hi "Speaking of badges, I got mine too!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_2
    show yoichi confident3 at p5_2
    voice audio.yoichi_v_hah1
    yi "Hah! So did I, but mine’s much better than yours or Mr. Perfect’s."
    yi "Muscles are much better than whatever useless badges you two got!"

    show keitaro laugh2 at p5_4
    voice audio.keitaro_v_laugh2
    k "Haha, well, it sounds like you guys had fun!"
    k "I actually got my badge from Scoutmaster Yoshi too."

    show cg_fade at truecenter
    show fx_badge_photo at fx_pos with dissolve

    voice audio.keitaro_v_laugh4
    k "I got it a while ago at the scoutmaster’s office! "

    voice audio.keitaro_v_conjunction2b
    k "Hunter was actually the model for my pictures! He made them look really professional~"

    voice audio.hunter_v_keitaro4
    hu "A-Ah… Keitaro… That’s embarrassing…"

    voice audio.keitaro_v_laugh2
    k "Haha, sorry, Hunter! It’s true, though!"

    hide cg_fade
    hide fx_badge_photo
    with dissolve

    show natsumi amazed1 at p5_3
    voice audio.natsumi_v_celebrate1
    n "It’s so nice to finally have our badges in the end! We did a great job today!"
    n "Especially Hunter! For showing us his hidden talent~"

    show natsumi smile1 at p5_3
    voice audio.natsumi_v_laugh2
    n "We’re looking forward to that group drawing, okay Hunter?"

    show hunter smile1 at p5_5
    voice audio.hunter_v_agree2d
    hu "Y-Yes, Natsumi…! I’ll do my best! Thank you again, everyone…!"

    show yoichi confident2 at p5_2
    voice audio.yoichi_v_annoyed2
    yi "Psh. Don’t sweat it, Twinkerbell."

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p5_1
    show hiro2 annoyed2 at p5_1
    voice audio.hiro_v_sarcastic2
    hi "What do you mean ‘don’t sweat it’? You did nothing but argue with everyone!"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_angry2b
    n "Now, now… You two aren’t planning to bicker like this until the sun sets, are you?"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_oh3
    k "Oh, yeah! I still have to dry this drawing, so I can keep it in my journal!"

    show hunter excited1 at p5_5
    voice audio.hunter_v_excited4
    hu "You’d really put that in your journal, Keitaro…?"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_agree2
    k "Of course! This is really important to me!"

    show keitaro smile2 at p5_4
    voice audio.keitaro_v_gratitude3a
    k "Thank you again, Hunter~!"

    show hunter compassion2 at p5_5
    voice audio.hunter_v_response1
    hu "Y-You’re welcome…"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_argh1
    yi "GAH! Would you two just get a room already?! Won’t be long ‘til Twinkerbell here gets ‘wet’ as well!"

    show hunter surprised3 at p5_5
    voice audio.hunter_v_surprised1
    hu "Oh, that’s right! Keitaro, you need to get changed!"

    show hunter worry1 at p5_5
    voice audio.hunter_v_apology1
    hu "I’m so sorry you got soaked because of me!"
    hu "P-Please let me get you some new clothes! O-Or at least a towel!"

    show hunter worry2 at p5_5
    voice audio.hunter_v_thinking4
    hu "If you want, I can get you a hot shower running!"
    hu "I-"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_compassion11
    k "It’s alright, Hunter! I’m fine! I can just go and change my clothes."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_everyone1a
    n "How about we all change clothes as well? Today’s activities are done, anyway!"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_okay1
    k "Okay!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hu "{i}Taiga was wrong. They are my friends!{/i}"
    hu "{i}I don’t know why I even doubted them and myself in the first place…{/i}"
    hu "{i}I’ll be more confident with them all from now on!{/i}"
    hu "{i}And maybe… I’ll be confident enough to tell Keitaro…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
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

    show hiro_sleep at p5_1
    show hiro normal1 at p5_1
    show yoichi2_sleep at p5_2
    show yoichi2 normal1 at p5_2
    show natsumi_sleep at p5_3
    show natsumi talking1 at p5_3
    show keitaro_sleep at p5_4
    show keitaro normal1 at p5_4
    show hunter_sleep at p5_5
    show hunter normal1 at p5_5
    voice audio.natsumi_v_agree5a
    n "Okay, now that we’re all prepped and comfy, I think we should—"

    show keitaro pain1 at p5_4
    voice audio.keitaro_v_sick3a
    k "Achoo!!"

    show yoichi2 playful1 at p5_2
    voice audio.yoichi_v_hehe4
    yi "Way to kill the moment, Frogboy."

    hide keitaro_sleep
    hide keitaro pain1
    show keitaro2_sleep at p5_4
    show keitaro2 confused2 at p5_4
    voice audio.keitaro_v_apology2
    k "Ah…! S-Sorry! I couldn’t help it! My nose got stuffy all of a sudden."

    show natsumi shy1 at p5_3
    voice audio.natsumi_v_worry4b
    n "Oh no! I hope you’re not getting sick… you should have changed clothes right away!"

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at p5_4
    show keitaro laugh1 at p5_4
    voice audio.keitaro_v_laugh2
    k "Haha, don’t worry, Natsumi, it was just a sneeze! I’m sure I’m fine."

    show natsumi thinking1 at p5_3
    voice audio.natsumi_v_rush3
    n "It’s best that we call it a night! The activity really took a toll on us."
    n "Let’s all go ahead and rest!"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_sure1
    k "Sure, Natsumi!"

    show yoichi2 tired1 at p5_2
    voice audio.yoichi_v_whatever1
    yi "I’m out."

    hide hiro_sleep
    hide hiro normal1
    show hiro2_sleep at p5_1
    show hiro2 tired2 at p5_1
    voice audio.hiro_v_yawn1d
    hi "*yawn* See you guys tomorrow."

    hide hiro2_sleep
    hide hiro2 tired2
    hide yoichi2_sleep
    hide yoichi2 tired1
    hide natsumi_sleep
    hide natsumi thinking1
    with dissolve

    show keitaro_sleep at left2
    show keitaro talking1 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    with move

    voice audio.keitaro_v_hunter3
    k "Guess we should sleep too, Hunter. We’ve both had a busy day after all."

    show hunter smile1 at right2
    voice audio.hunter_v_goodnight1a2
    hu "Ah, right! Good night!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ renpy.pause (1.5, hard=True)
    $ time_transition_night_to_day()

    jump day11_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
