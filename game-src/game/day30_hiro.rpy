label day30_hiro:
    $ day = timeline_day30
    $ day_num = "Day 30"
    $ time = timeline_timenight
    $ location = location_cabin
    scene bg_cabin_night_lightson with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music warm_touch loop
    play bgsound night loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hiro2_camp at p5_2
    show hiro2 tired3 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.hiro_v_relief4
    hi "Fwaahh! I’m so tired… That was the longest week ever!"

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yeah, but it went so much better than we all expected! Everyone worked so hard to save the camp!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "It’s been a long time since I’ve seen Sir Goro so happy. The whole place has never felt more alive."

    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Heh, yeah. Compare this place to last year, and you wouldn’t even recognize it."

    show hunter laugh1 at p5_4
    voice audio.hunter_v_laugh1
    hu "I guess you could say everything changed after Keitaro and Hiro arrived."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "The two of you coming to the camp has really helped us all out!"

    show hiro2 compassion2 at p5_2
    voice audio.hiro_v_sad1
    hi "Aww, guys. Don’t say that – we all did our best to get the camp back up and running."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree4b
    k "Hiro’s right! We wouldn’t have been able to do it if it wasn’t for all of us."

    show natsumi_camp at p6_2
    show natsumi talking1 at p6_2
    show hiro2_camp at p6_3
    show hiro2 compassion2 at p6_3
    show keitaro_camp at p6_4
    show keitaro talking1 at p6_4
    show hunter_camp at p6_5
    show hunter laugh1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 playful1 at p6_6
    with move

    show yoshinori_camp at p6_1
    show yoshinori talking1 at p6_1
    with dissolve

    voice audio.yoshinori_v_greeting3b
    yo "Hello, everyone! The day isn’t over quite yet!"

    hide hiro2_camp
    hide hiro2 compassion2
    show hiro_camp at p6_3
    show hiro talking1 at p6_3
    voice audio.hiro_v_yoshinori1
    hi "Oh, Scoutmaster Yoshi! What’s up?"

    show yoshinori talking3 at p6_1
    yo "Yuri wants you all to gather at the mess hall. She has prepared a special little surprise for everyone!"

    show yoichi2 annoyed1 at p6_6
    voice audio.yoichi_v_insult1
    yi "And you just spoiled it, stupid!"

    show natsumi talking4 at p6_2
    voice audio.natsumi_v_agree7a
    n "Yes, sir! I’ll get everyone over there immediately! "

    show yoshinori grin2 at p6_1
    voice audio.yoshinori_v_impressed5a
    yo "Great! Don’t make her wait too long!"

    hide yoshinori_camp
    hide yoshinori grin2
    with dissolve

    show natsumi_camp at p5_1
    show natsumi talking4 at p5_1
    show hiro_camp at p5_2
    show hiro talking1 at p5_2
    show keitaro_camp at p5_3
    show keitaro talking1 at p5_3
    show hunter_camp at p5_4
    show hunter laugh1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    with move

    hide hunter_camp
    hide hunter laugh1
    show hunter2_camp at p5_4
    show hunter2 thinking2 at p5_4
    voice audio.hunter_v_suspicious1
    hu "I wonder what kind of surprise it’s going to be."

    show hiro excited1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh, maybe it’s a welcome party! Maybe one of those guys from before joined the camp!"

    show natsumi laugh2 at p5_1
    voice audio.natsumi_v_laugh2
    n "Haha, I don’t think so, Hiro… Usually the scoutmasters would have me do a tour for any new recruits beforehand. Plus, it’s Ms. Yuri who’s organized the event this time."

    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, this better not be some lame arts and crafts activity or something like that."

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Yoichi! I’m sure whatever it is will be fun!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_rush2
    k "Let’s go find out!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_night_lightson with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound night loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Ughhh… I can barely walk, so why are they forcing us into some lame activity?"

    show hiro talking3 at p5_2
    voice audio.hiro_v_rush4
    hi "Come on, Wolfboy – what if there’s some good food in there? That ought to make you happy, right?"

    show yoichi sniff1 at p5_5
    voice audio.yoichi_v_sniff1
    yi "*sniff sniff* Now that you mention it, I do smell something nice…"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_agree8b2
    yi "Alright. Guess I’ll drag myself over there…"

    show natsumi_camp at p8_1
    show natsumi normal1 at p8_1
    show hiro_camp at p8_2
    show hiro talking3 at p8_2
    show keitaro_camp at p8_3
    show keitaro normal1 at p8_3
    show hunter_camp at p8_4
    show hunter normal2 at p8_4
    show yoichi_camp at p8_5
    show yoichi annoyed1 at p8_5
    with move

    show eduard_camp at p8_6
    show eduard normal2 at p8_6
    show taiga3_camp at p8_7
    show taiga confident2 at p8_7
    show lee_camp at p8_8
    show lee normal1 at p8_8
    with dissolve

    voice audio.taiga_v_greeting1b
    t "Hey, dweebs!"

    show keitaro surprised2 at p8_3
    voice audio.keitaro_v_taiga5
    k "T-Taiga!"

    show hiro angry1 at p8_2
    voice audio.hiro_v_hey2
    hi "Hey! Why are you calling us names again?!"

    show taiga3_camp at p8_7
    show taiga talking2 at p8_7
    voice audio.taiga2_v_compassion3a
    t "Chill, Hiro~ I was just messing with y’all!"
    t "Old habits die hard, you know. So, you guys are headed to the mess hall too?"

    show lee talking1 at p8_8
    voice audio.lee_v_greeting3
    l "We’ve been informed that an unexpected gathering has been prepared for us!"

    show eduard talking1 at p8_6
    voice audio.eduard_v_agree2b
    e "Yeah~ Taiga was so excited for it that we had to rush out the door! My makeup isn’t even fully finished."

    show keitaro talking1 at p8_3
    voice audio.keitaro_v_agree4b
    k "We're really excited and curious too!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p8_2
    show hiro2 talking3 at p8_2
    voice audio.hiro_v_thinking3a
    hi "Scoutmaster Yoshi seemed really eager for us to find out about it too."

    show taiga laugh1 at p8_7
    voice audio.taiga2_v_rush1a
    t "Let’s go check it out then! We’ll figure it out together!"

    show natsumi laugh3 at p8_1
    voice audio.natsumi_v_laugh2
    n "Taiga is so nice now… It’s so strange!"

    show yoichi talking1 at p8_5
    voice audio.yoichi_v_agree9a1
    yi "Yeah, no way am I used to it yet – not even after a week!"

    show eduard confident1 at p8_6
    voice audio.eduard_v_agree1b
    e "Trueee, but I much prefer this new Taiga~ He is just the sweetest!"

    show lee grin1 at p8_8
    voice audio.lee_v_excited1
    l "The new Taiga is much more reasonable and eager to engage in discussions, indeed."

    hide taiga3_camp
    hide taiga talking1
    show taiga2_camp at p8_7
    show taiga2 shy6 at p8_7
    voice audio.taiga_v_edlee5
    t "G-Guys! You’re making it sound like I’m a horrible person… A guy can change, right? "
    t "I promised to Keitaro and to all of you that I’m doing my best to make up for everything, after all!"

    show keitaro talking1 at p8_3
    voice audio.keitaro_v_agree2
    k "Right! And it’s way more fun when all of us get along like this~"

    hide hiro2_camp
    hide hiro2 talking3
    show hiro_camp at p8_2
    show hiro talking2 at p8_2
    voice audio.hiro_v_rush3
    hi "Come on. Enough chit-chat! Let’s go figure out what the surprise is!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro amazed2 at p5_3
    show hunter_camp at p5_4
    show hunter normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal2 at p5_5
    voice audio.keitaro_v_amazed1
    k "Oh, wow! Everything is set up so pretty! Look at all these decorations!"

    show hiro amazed1 at p5_2
    voice audio.hiro_v_impressed2
    hi "Cool! Everyone’s here too! I’ve never seen the mess hall this lively before!"

    voice audio.yuri_v_giggle2
    yu "Hihihihi…"

    hide hunter_camp
    hide hunter normal2
    show hunter2_camp at p5_4
    show hunter2 confused1 at p5_4
    voice audio.hunter_v_wait3
    hu "Wait… I know that laugh…"

    show natsumi_camp at p6_2
    show natsumi surprised1 at p6_2
    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show keitaro_camp at p6_4
    show keitaro surprised1 at p6_4
    show hunter2_camp at p6_5
    show hunter2 surprised1 at p6_5
    show yoichi_camp at p6_6
    show yoichi surprised1 at p6_6

    show yuri_costume at p6_1
    show yuri talking1 at p6_1
    voice audio.yuri_v_greeting2
    yu "Helloooo, boys~" with vpunch

    show keitaro surprised2 at p6_4
    voice audio.keitaro_v_panic3
    k "W-Wha?! Ms. Yuri! What are you wearing?!"

    show yuri laugh2 at p6_1
    voice audio.yuri_v_giggle2
    yu "Hihi~! To celebrate our successful campaign, we’ve decided to throw everyone a little party!"
    yu "And in the spirit of the season, I’ve decided to make it a Halloween costume party!"

    show yoichi angry5 at p6_6
    voice audio.yoichi_v_unsure3
    yi "You’ve gotta be kidding me! Halloween is still three months away, you crazy lady!"

    show yuri talking1 at p6_1
    voice audio.yuri_v_conjunction1
    yu "There’s a whole box of costumes made and ready over there. Once you pick one you like, you can get changed and enjoy the party!"

    show yuri fangirl1 at p6_1
    voice audio.yuri_v_kyaa1
    yu "KYAAAH! I wonder what delightful little costumes you’ll put on!"
    yu "Whoever has the best costume will get a special reward from me!"

    show yoichi angry2 at p6_6
    voice audio.yoichi_v_disagree1
    yi "No way am I gonna play your little games! I’m not part of your delusional fantasy!"

    show yuri angry1 at p6_1
    voice audio.yuri_v_insult3
    yu "Ah, ah, ah~ Mr. Yukimura! Everyone is here to have a good time, so you need to show a bright smile for me tonight~"
    yu "And may I remind you that what I have here is a real whip and chain?"

    show yoichi tired2 at p6_6
    voice audio.yoichi_v_cringe1c2
    yi "Ggghhh!!! You just made every hair on my body stand on end!"

    show natsumi amazed1 at p6_2
    voice audio.natsumi_v_impressed2
    n "Oh, wow Ms. Yuri! These costumes are really well made!"
    n "Did the camp just have these on hand? I’ve never seen them before…"

    show natsumi thinking2 at p6_2
    voice audio.natsumi_v_thinking3a
    n "Where did you get all of these?"

    show yuri wink2 at p6_1
    voice audio.yuri_v_laugh1c3
    yu "Erm… Ahehe, you don’t have to know where I got them!"
    yu "Just have fun, and start dressing up!"

    show yuri_costume at p6_4
    show yuri grin2 at p6_4
    show natsumi_camp at p6_1
    show natsumi thinking2 at p6_1
    show hiro_camp at p6_2
    show hiro surprised1 at p6_2
    show keitaro_camp at p6_3
    show keitaro surprised1 at p6_3
    with move

    voice audio.yuri_v_keitaro3
    yu "Pssst! Keitaro dear, be sure and take lots of pictures, alright? Hihihi!"

    show keitaro talking1 at p6_3
    voice audio.keitaro_v_agree5a
    k "A-Alright, Ms. Yuri."

    show yuri_costume at p6_1
    show yuri grin2 at p6_1
    show natsumi_camp at p6_2
    show natsumi thinking2 at p6_2
    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show keitaro_camp at p6_4
    show keitaro talking1 at p6_4
    with move

    show yuri fangirl1 at p6_1
    voice audio.yuri_v_laugh1c1
    yu "Ohoho, I’ll be leaving you five to get changed now. But everyone had better be in costume the minute I get back…"
    yu "…including you, Mr. Yukimura. Bye now!"

    play sound whipcrack
    show yuri confident2 at p6_1
    voice audio.yuri_v_laugh2a2
    yu "Ohhohohoho~"

    hide yuri_costume
    hide yuri confident2
    with dissolve

    show natsumi_camp at p5_1
    show natsumi surprised1 at p5_1
    show hiro_camp at p5_2
    show hiro surprised1 at p5_2
    show keitaro_camp at p5_3
    show keitaro surprised1 at p5_3
    show hunter2_camp at p5_4
    show hunter2 surprised1 at p5_4
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    with move

    show yoichi panic2 at p5_5
    voice audio.yoichi_v_vomit1a
    yi "That crazy lady scares me sometimes…"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at p5_4
    show hunter talking1 at p5_4
    voice audio.hunter_v_surprised1
    hu "Oh! I didn’t know stuff like this creeps Yoichi out."

    show hiro laugh3 at p5_2
    voice audio.hiro_v_laugh2
    hi "Haha! Serves you right for being such a downer, Wolfboy! "
    hi "Now, I wonder what costume I should choose."

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_unsure1d
    n "Well, Ms. Yuri did provide us with lots of different costumes and materials… It looks like there's enough to make your own too!"
    n "Although, I’ll probably just use a premade one myself."

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p5_4
    show hunter2 thinking1 at p5_4
    voice audio.hunter_v_suspicious2
    hu "Hmmm… I’m not too sure what I should wear, either…"
    hu "What are you guys gonna put on?"

    show keitaro excited1 at p5_3
    voice audio.keitaro_v_oh3
    k "Oh! I think it’ll be fun if we don’t tell each other what we’re going to wear!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi laugh3 at p5_1
    voice audio.natsumi_v_laugh3
    n "Haha! Keitaro sure loves surprises~!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_celebrate2
    hi "That sounds like fun! "

    show hiro talking1 at p5_2
    voice audio.hiro_v_idea5
    hi "Oh! I already have an idea for mine! "

    hide hiro_camp
    hide hiro talking1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi laugh2 at p4_1
    show keitaro_camp at p4_2
    show keitaro excited1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 thinking1 at p4_3
    show yoichi_camp at p4_4
    show yoichi panic2 at p4_4
    with move

    hide yoichi_camp
    hide yoichi panic2
    show yoichi2_camp at p4_4
    show yoichi2 annoyed4 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "Geez, he’s way more excited than he should be…"

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_yoichi2
    n "Come on, Yoichi! Don’t fight it! You’ll get a whipping if you don’t get changed!"

    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_agree8b1
    yi "Alright, fine… Let’s just go already."

    hide natsumi_camp
    hide natsumi angry2
    hide yoichi2_camp
    hide yoichi2 sigh1
    with dissolve

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p4_3
    show hunter surprised1 at p4_3
    voice audio.hunter_v_wait3
    hu "H-Hey! Wait for me, guys! I don’t know what to choose either!"

    hide hunter_camp
    hide hunter surprised1
    with dissolve

    show keitaro_camp at center
    show keitaro excited1 at center
    with move

    hide keitaro_camp
    hide keitaro excited1
    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmmm… Now what should I wear…?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show keitaro_costume at center
    show keitaro compassion3 at center
    voice audio.keitaro_v_aww2
    k "Aww, this costume reminds me of when I used to play baseball~"
    k "I used to really like playing… Hiro was even on a team with me for a few years!"

    show keitaro smile1 at center
    voice audio.keitaro_v_laugh6
    k "Maybe I should start playing again?"

    play sound whistle
    show keitaro surprised2 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh? What is that?"

    show keitaro_costume at right2
    show keitaro surprised2 at right2
    with move

    show natsumi_costume at left2
    show natsumi angry1 at left2
    with dissolve

    voice audio.natsumi_v_annoyed1
    n "Freeze, citizen! You’re under arrest for being too adorable!"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_natsumi3
    k "Aww, Natsumi! That outfit is perfect for you!"
    k "You look so good in a police uniform! It’ll fit you around the camp too!"

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha, thank you Keitaro! I’m trying to get in character too – I want to see if I can win whatever that special prize is that Ms. Yuri mentioned!"
    n "Come on out too, Yoichi! Show Keitaro your costume!"

    show natsumi_costume at left
    show natsumi laugh1 at left
    show keitaro_costume at center
    show keitaro compassion3 at center
    with move

    show yoichi_costume at right
    show yoichi annoyed3 at right
    with dissolve

    voice audio.yoichi_v_annoyed5a2
    yi "Don’t. Say. A word."

    show natsumi compassion1 at left
    voice audio.natsumi_v_aww1
    n "Aww, why not Yoichi? You look cute in that! It really suits you!"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree4b
    k "Yeah! It really matches your personality, Yoichi!"

    show yoichi annoyed1 at right
    voice audio.yoichi_v_rage3
    yi "S-Shut up…"
    yi "At least now that crazy lady won’t come after me with those whips… *shiver*"

    show yoichi worry1 at right
    voice audio.yoichi_v_cringe1c1
    yi "Geehhh... Just the thought of it creeps the hell out of me...!"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "So, where is everyone else? I haven’t seen Hiro or Hunter yet…"

    show yoichi angry2 at right
    voice audio.yoichi_v_apology1
    yi "Beats me. "

    show keitaro confused2 at center
    voice audio.keitaro_v_unsure2
    k "Maybe they need some help with their costumes?"

    voice audio.hiro_v_hey2
    hi "Did somebody say help?!"

    show natsumi_costume at p4_1
    show natsumi laugh1 at p4_1
    show keitaro_costume at p4_2
    show keitaro confused2 at p4_2
    show yoichi_costume at p4_4
    show yoichi angry2 at p4_4
    with move

    show hiro_costume at p4_3
    show hiro talking2 at p4_3
    with dissolve

    voice audio.hiro_v_superhiro1c
    hi "Super Hiro! To the rescue! What seems to be the problem here, officer?"
    hi "Is this monster wolf attacking this cute and innocent baseball player?"

    show hiro angry5 at p4_3
    voice audio.hiro_v_confident2
    hi "Fear not! I will save you from the clutches of that foul beast!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_laugh1
    n "Hahaha, you’re hilarious, Hiro! I wasn’t expecting a super hero costume!"

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_hiro8
    yi "Let me guess… you’re the Amazing Torch-head?"

    show hiro angry3 at p4_3
    voice audio.hiro_v_disagree1
    hi "N-No! Weren’t you listening?!"

    show hiro confident2 at p4_3
    voice audio.hiro_v_keitaro1
    hi "Keitaro, tell Wolfboy here who I’m dressing up as!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Keitaro, tell Wolfboy here who I’m dressing up as!{fast}"
        "Power Bottom Ranger!":
            $ working = True
            $ score_hiro -= 1
            show keitaro laugh3 at p4_2
            voice audio.keitaro_v_laugh4
            k "It’s Power Bottom Ranger!"

            show hiro confused1 at p4_3
            voice audio.hiro_v_question3
            hi "P-Power bottom…?"

            show yoichi laugh1 at p4_4
            voice audio.yoichi_v_happy1
            yi "PFFT..! HAHAHA!!!"

            show hiro angry1 at p4_3
            hi "Keitaro, didn’t you recognize it?! I’m dressing up as Super Jirou!"

            show keitaro surprised1 at p4_2
            voice audio.keitaro_v_oh3
            k "O-Oh..!! We used to watch that cartoon all the time when we were little!"

            show hiro sigh3 at p4_3
            voice audio.hiro_v_sigh1
            hi "*sigh* I thought you’d recognize it…"
        "The Amazing Torch-head!":
            $ working = True
            show keitaro laugh3 at p4_2
            voice audio.keitaro_v_laugh4
            k "It’s the Amazing Torch-head!"

            show hiro angry1 at p4_3
            voice audio.hiro_v_disagree1
            hi "No, Keitaro! That’s exactly what Wolfboy said..!"
            hi "Keitaro, didn’t you recognize it?! I’m dressing up as Super Jirou!"

            show keitaro surprised1 at p4_2
            voice audio.keitaro_v_oh3
            k "O-Oh..!! We used to watch that cartoon all the time when we were little!"

            show hiro sigh3 at p4_3
            voice audio.hiro_v_sigh1
            hi "*sigh* I thought you’d recognize it…"
        "Super Hiro!":
            $ score_hiro += 1
            $ working = True
            show keitaro talking1 at p4_2
            voice audio.keitaro_v_thinking1
            k "It’s Super Hiro just like you said!"

            show hiro confused1 at p4_3
            voice audio.hiro_v_thinking3a
            hi "But can you guess where I got inspired from?"

            show keitaro surprised3 at p4_2
            voice audio.keitaro_v_oh3
            k "Oh, oh, oh! I know! You look exactly like Super Jirou!"

            show keitaro laugh2 at p4_2
            voice audio.keitaro_v_laugh1
            k "We used to watch that cartoon all the time when we were little!"

            show hiro talking2 at p4_3
            voice audio.hiro_v_agree4c
            hi "That’s right! I knew you’d recognize it!"
        "Super Jirou!":
            $ working = True
            $ score_hiro += 2
            show keitaro_costume at p4_2
            show keitaro excited2 at p4_2
            voice audio.keitaro_v_oh3
            k "I know exactly where you got inspired from, Hiro!"
            k "It’s Super Jirou!"

            show keitaro laugh2 at p4_2
            voice audio.keitaro_v_laugh1
            k "We used to watch that cartoon all the time when we were little!"

            show hiro_costume at p4_3
            show hiro talking2 at p4_3
            voice audio.hiro_v_agree4c
            hi "That’s right! I knew you’d recognize it!"

    show keitaro amazed1 at p4_2
    voice audio.keitaro_v_amazed2
    k "I’m surprised Ms. Yuri had a Super Jirou costume in her stash!"

    show hiro grin1 at p4_3
    voice audio.hiro_v_disagree3
    hi "Oh, she didn’t! I made the extra details myself from the extra materials!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_conjunction2
    hi "Anyway, come on! Let’s get some food already~ My mouth has been watering since I got in here!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_wait2
    k "Wait just a minute, Hiro! Hunter isn’t here yet! "

    show natsumi confused1 at p4_1
    voice audio.natsumi_v_surprised2
    n "Oh, right – I wonder what’s taking him so long."

    show hiro awkward2 at p4_3
    voice audio.hiro_v_conjunction2a
    hi "Well… I thought I might have overheard Ms. Yuri in our bathroom…"
    hi "There were a lot of weird noises coming out from there…"

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "Umm… Should we go and check on him, then…?"

    show keitaro normal1 at p4_2
    voice audio.keitaro_v_sure2
    k "S-Sure thing."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom_night_lightson with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show keitaro_costume at p4_1
    show keitaro normal1 at p4_1
    show hiro_costume at p4_2
    show hiro talking1 at p4_2
    show yoichi_costume at p4_3
    show yoichi normal1 at p4_3
    show natsumi_costume at p4_4
    show natsumi normal1 at p4_4
    voice audio.hiro_v_hey2
    hi "Heeey! Hunter, are you done yet? I’m starving, and we can’t eat without you!"

    voice audio.hunter_v_doubt4
    hu "Ummm… P-Please go without me…"

    show natsumi shy2 at p4_4
    voice audio.natsumi_v_compassion4
    n "What’s wrong, Hunter? Is everything alright in there?"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_rush3b
    k "We’re all really excited to see your costume."

    voice audio.hunter_v_disagree3
    hu "N-No! I can’t go out looking like this…"

    show natsumi awkward1 at p4_4
    voice audio.natsumi_v_question3b
    n "L-Like what…?"

    voice audio.hunter_v_sigh3
    hu "M-Ms. Yuri forced me into an embarrassing costume… She said it looked good on me but…"

    show yoichi angry1 at p4_3
    voice audio.yoichi_v_confused1
    yi "You’re embarrassed? I’m in a frikking wolf costume! Just come out, already."

    voice audio.hunter_v_agree2a
    hu "F-Fine, but you have to promise not to laugh…"

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_agree6a
    yi "Fine, you have my word."

    show keitaro_costume at p5_2
    show keitaro awkward1 at p5_2
    show hiro_costume at p5_3
    show hiro surprised2 at p5_3
    show yoichi_costume at p5_4
    show yoichi awkward1 at p5_4
    show natsumi_costume at p5_5
    show natsumi confused1 at p5_5
    with move

    show hunter_costume at p5_1
    show hunter shy2 at p5_1
    with dissolve

    hu "..."

    show hiro awkward2 at p5_3
    voice audio.hiro_v_laugh3a
    hi "P-Pfft..."

    show yoichi compassion4 at p5_4
    voice audio.yoichi_v_happy6
    yi "GAHAHAHAHAHAHA!"
    yi "W-What the hell is that?! Are you going to work in a strip club or something?! HAHAHA!"

    show natsumi angry2 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi! That’s not nice! You just promised you wouldn’t laugh!"

    show yoichi laugh2 at p5_4
    voice audio.yoichi_v_happy4
    yi "C-Come on, Mr. Perfect… This isn’t fair… I-It’s just too funny!!"
    hi "P-Pfft…"

    show natsumi angry4 at p5_5
    voice audio.natsumi_v_hiro6
    n "You too, Hiro?!"

    show hunter shy3 at p5_1
    voice audio.hunter_v_sad3
    hu "Y-You guys promised not to laugh!"

    show hiro compassion2 at p5_3
    voice audio.hiro_v_laugh2
    hi "Haha, I’m sorry, Hunter… I was just thinking that your costume might be a little too… suggestive…"

    show natsumi compassion1 at p5_5
    voice audio.natsumi_v_aww1
    n "Aww, but it really works well on Hunter! It fits his petite body~"

    show yoichi annoyed4 at p5_4
    voice audio.yoichi_v_annoyed5b1
    yi "Sheesh, Mr. Perfect might be just as pervy as that crazy lady…"

    show natsumi shy1 at p5_5
    voice audio.natsumi_v_denial2
    n "I didn’t mean anything like that, Yoichi! If anything, I just appreciate that Hunter can pull off such an endearing look!"

    show yoichi angry2 at p5_4
    voice audio.yoichi_v_apology3
    yi "Hmph! Whatever! It still looks like a stripper’s costume to me."

    show natsumi tired1 at p5_5
    voice audio.natsumi_v_sigh1
    n "Don’t listen to him, Hunter! You look adorable in your costume! "

    show hunter worry2 at p5_1
    voice audio.hunter_v_keitaro2
    hu "W-What about you, Keitaro…? What do you think?"

    show keitaro compassion3 at p5_2
    voice audio.keitaro_v_well2
    k "U-Uhh, well… I think it does look cute on you! But you might get a little cold wearing just that…"
    k "Why don’t we get you a jacket to warm you up?"

    show hunter talking2 at p5_1
    voice audio.hunter_v_thinking4
    hu "I-I do have this hoodie… I guess I can wear it to cover me up some."

    hide hunter_costume
    hide hunter talking2
    show hunter_costume2 at p5_1
    show hunter normal1 at p5_1
    with dissolve

    show hiro laugh2 at p5_3
    voice audio.hiro_v_laugh1
    hi "There, see! Now it’s not so embarrassing! "

    show hiro playful3 at p5_3
    voice audio.hiro_v_starving4
    hi "Now that we’re all set, let’s go eat! I’m starving!"

    show hunter talking3 at p5_1
    voice audio.hunter_v_agree2a
    hu "R-Right…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show keitaro_costume at center
    show keitaro smile1 at center
    voice audio.keitaro_v_relief5a
    k "Ahh, this reminds me of my first day here!"
    k "There’s good food, everyone is happy and having fun… It’s so nice to see everyone finally together like a happy family!"

    show keitaro_costume at left2
    show keitaro smile1 at left2
    with move

    show taiga3_costume at right2
    show taiga talking6 at right2
    with dissolve

    voice audio.taiga_v_keitaro1b
    t "Oh, Keitaro! There you are!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_taiga2
    k "Hi, Taiga! Wow, that costume looks really good on you!"

    show taiga compassion2 at right2
    voice audio.taiga2_v_gratitude2a1
    t "Aww, you think so? I used one of the costumes Ms. Yuri had, but I painted the tattoos myself!"

    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed2
    k "They look really cool!"

    show taiga talking4 at right2
    voice audio.taiga2_v_laugh1a
    t "Haha! Not just cool! I’m also sexy!"
    t "This costume really shows off my muscles too!"

    show keitaro_costume at left
    show keitaro amazed2 at left
    show taiga3_costume at center
    show taiga talking4 at center
    with move

    show eduard_costume at right
    show eduard talking3 at right
    with dissolve

    voice audio.eduard_v_question3
    e "Hellloooooo, guys! O. M. G. Am I the only one who thinks it’s too hot in here?"
    e "I’m like, sweating bullets over here!"

    show eduard relief4 at right
    voice audio.eduard_v_boastful3
    e "But maybe it’s all worth it! How do I look? This is a very different style from my repertoire, after all~"

    show keitaro confused2 at left
    voice audio.keitaro_v_thinking3
    k "…Who are you?"

    show eduard angry2 at right
    voice audio.eduard_v_omg2
    e "It’s me! Eduard! "
    e "Sheesh! I just styled my hair a little differently, and you couldn’t even recognize me!"

    show taiga laugh3 at center
    voice audio.taiga2_v_laugh2b
    t "Haha, no frikking way! Is that really you, Eduard?!"
    t "Damn, I almost didn’t recognize you with that hairdo! You look amazing!"

    show eduard compassion4 at right
    voice audio.eduard_v_compassion1d
    e "Awww, Taiga~ You’re just the sweetest! "

    show keitaro surprised2 at left
    voice audio.keitaro_v_surprised1
    k "W-Wait, that’s Eduard?! Taiga’s right! You look so good with your hair like that!"

    show eduard laugh6 at right
    voice audio.eduard_v_doubt3
    e "Really? You both like it that much, huh~?"
    e "Interesting… Maybe I should consider keeping this hairdo."

    show keitaro_costume at p4_1
    show keitaro surprised2 at p4_1
    show taiga3_costume at p4_2
    show taiga laugh3 at p4_2
    show eduard_costume at p4_3
    show eduard laugh6 at p4_3
    with move

    show lee_costume at p4_4
    show lee sigh2 at p4_4
    with dissolve

    voice audio.lee_v_breath1
    l "*huff huff* Ed… I told you… to slow down…"

    show eduard angry5 at p4_3
    voice audio.eduard_v_lee7
    e "Lee! I told you to change into something more comfortable and easy to move in, you know!"

    show lee talking1 at p4_4
    voice audio.lee_v_but1a4
    l "B-But this outfit is quite exciting! It makes me feel commanding and powerful!"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_thinking2b
    e "Umm, how is an oversized trashcan supposed to make you feel commanding?"

    show lee angry1 at p4_4
    voice audio.lee_v_unsure2
    l "Excuse you! For your information, I am a level 90 Holy Paladin!"
    l "I bear the Axe of Forseti, which I used to slay the mighty Jörmungandr and save the Old Sage of the Wreck!"

    show lee confident4 at p4_4
    voice audio.lee_v_scheming3a
    l "This armor is a Defense + 99 Chainmail, which was enchanted by the Legendary Oracles themselves!"
    l "Armor and weapons like this could only be entrusted to me, the greatest hero in all the known kingdoms!"

    show eduard annoyed3 at p4_3
    voice audio.eduard_v_sarcastic1
    e "Yeahhhh… Still looks like an oversized trashcan."

    show lee angry2 at p4_4
    voice audio.lee_v_disagree3c
    l "It totally does not! "

    show taiga confused1 at p4_2
    voice audio.taiga_v_lee1
    t "Err, Lee… Aren’t you gonna have trouble holding all of those props?"

    show lee confident1 at p4_4
    voice audio.lee_v_compassion2a
    l "T-The weight of this armor is no match for the profuse amount of stamina that I’ve invested in my stats!"

    show lee panic1 at p4_4
    voice audio.lee_v_pain5
    l "Gaahh!"

    hide lee_costume
    hide lee panic1
    with moveoutbottom

    show eduard angry5 at p4_3
    voice audio.eduard_v_annoyed5a
    e "Ugh! I told you not to wear all of that, Lee! It’s too much!"

    voice audio.lee_v_pain4
    l "T-The Level 90 Holy Paladin… requires your immediate assistance…"

    show eduard sigh2 at p4_3
    voice audio.eduard_v_sigh1
    e "*sigh* Alright, fineeeee…. I’ll help you get rid of some of that dead weight. Come on…"

    hide eduard_costume
    hide eduard sigh2
    with dissolve

    show keitaro_costume at left2
    show keitaro surprised2 at left2
    show taiga3_costume at right2
    show taiga laugh1 at right2
    with move

    voice audio.taiga2_v_laugh2a
    t "Hehe, those two have always made sure things never get boring around here."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Haha, yeah."

    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction2b
    t "Anyways, aren’t you gonna eat, Keitaro? Your friends look like they’re already digging in!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, not yet! The line is still way too long, and I’m not that hungry either."
    k "I usually like to wait until the line gets a little shorter before I get my meal. How about you? Not hungry yet either?"

    show taiga tired1 at right2
    voice audio.taiga_v_conjunction2c
    t "Oh, I am, but I feel the same – I don’t wanna stand around in line!"
    t "And… I’m still pretty shy going into groups…"

    show taiga smile1 at right2
    voice audio.taiga2_v_thinking2a
    t "Wanna at least get some drinks while we wait?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "S-Sure!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show keitaro_costume at left2
    show keitaro normal1 at left2
    show taiga3_costume at right2
    show taiga normal4 at right2
    k "..."
    t "..."
    k "..."

    show keitaro normal2 at left2
    k "{i}(It’s still kind of awkward talking to Taiga so normally… I should say something to break the ice! What would Hiro say in situations like this..?){/i}"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "It’s really nice that we can finally get to enjoy a party as friends, huh?"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah! It’s so nice not having to deal with all my anger from before."
    t "The old me would have been scheming some way to get revenge on you or something…"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh4
    k "Ehehe…."

    show taiga normal4 at right2
    t "..."

    show taiga talking4 at right2
    voice audio.taiga2_v_laugh1b
    t "Haha, I guess neither of us are used to just talking with each other yet, huh?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I umm…."

    show taiga talking6 at right2
    voice audio.taiga2_v_compassion3a
    t "It’s alright! I know it takes some getting used to – And I’m not completely used to it yet either."
    t "This is how I was when I first joined Camp Buddy, though. I wish there would have been more open-minded campers back then too."

    show keitaro angry1 at left2
    voice audio.keitaro_v_thinking4a
    k "That really must have been hard… If only I had enrolled sooner!"

    show taiga talking1 at right2
    voice audio.taiga2_v_conjunction1a
    t "Actually, I’m glad you guys didn’t enroll last year! I wouldn’t want you to have to deal with those bullies like I did."
    t "That reminds me though, what were you and Hiro doing before you joined the camp?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Oh. Well… Hiro and I hadn’t really been spending much time together before we came to camp. I was really busy with school and my family…"

    show taiga confused2 at right2
    voice audio.taiga2_v_agree2a
    t "Oh, I see… Then if you were so busy, how did you end up here?"

    show keitaro talking3 at left2
    voice audio.keitaro_v_well2
    k "Well, Hiro just showed up one day and told me to come to camp! So, I did!"

    show taiga confused1 at right2
    voice audio.taiga2_v_thinking1a
    t "Err, that seems a little abrupt, doesn’t it?"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Haha, I’m used to it by now. Hiro kinda does weird stuff like that sometimes."
    k "And besides, it’s summer vacation! I have free time, anyway!"

    show keitaro confused2 at left2
    voice audio.keitaro_v_thinking5a
    k "I do feel bad, though… I guess Hiro missed spending time with me. I’ve been too busy to hang out with him over the last few months."

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction3b
    t "Well, that can’t really be helped – everyone gets caught up during the semester with school work, anyways."
    t "I guess I don’t, though… I don’t really go to school anymore, after all…"

    show keitaro confused3 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? Why don’t you go to school anymore?"

    show taiga thinking1 at right2
    voice audio.taiga2_v_thinking2a
    t "I-I’d rather not get into it…"

    show keitaro sad1 at left2
    voice audio.keitaro_v_agree5b
    k "I see…"

    show taiga talking6 at right2
    voice audio.taiga2_v_conjunction2b
    t "Anyway! About Hiro – you should ask him what made him invite you here in the first place."
    t "It’s kind of odd that he would just ask you to come here out of the blue like that. "

    show taiga talking4 at right2
    voice audio.taiga2_v_thinking2b
    t "I’m sure he wanted to spend time with you, but don’t you think it’s weird he’d ask after not talking to you for so long?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmmm… I never thought of it like that…"
    k "I kinda just assumed he missed me and wanted to spend time with me…"

    show taiga confused1 at right2
    voice audio.taiga2_v_conjunction3a
    t "Well, maybe I’m wrong. You’re the one who knows him best, not me!"

    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction2b
    t "Anyway, the line looks like it’s gotten shorter – wanna get some grub?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Ah, right! I was getting hungry anyways!"

    scene cg black with fade
    k "{i}I’ve never really put any thought into it but… I think Taiga made a good point…{/i}"
    k "{i}Why did Hiro want to go to Camp Buddy with me so badly?{/i}"
    k "{i}He was even willing to leave his mom, who needed him, just to come with me…{/i}"
    k "{i}Is there something he’s not telling me?{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show keitaro_costume at left2
    show keitaro normal1 at left2
    show hiro_costume at right2
    show hiro relief1 at right2
    voice audio.hiro_v_relief5
    hi "Fwaahhh! I ate too much again!"
    hi "Why does it seem like Bro-Aiden’s cooking just keeps getting better and better?!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, I don’t think anyone is too surprised by that, Hiro."

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "I’ll have to thank bro for this feast… He really knocked it out of the park again!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh yeah, speaking of Sir Aiden, where is he? I haven’t seen him or any of the other scoutmasters yet…"

    show hiro confused1 at right2
    voice audio.hiro_v_agree4c
    hi "Yeah, I wonder what he’s wearing tonight. I bet Ms. Yuri had all kinds of costume plans for them!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe, seeing what she did to Hunter, I’m a little scared for him…"

    show hiro compassion3 at right2
    voice audio.hiro_v_sad2
    hi "Aww, now I really wanna see what Scoutmaster Yoshi and Sir Goro are wearing!"
    hi "They’re normally so serious, so I bet whatever they’re in will be really fun~"

    show keitaro_costume at left
    show keitaro laugh2 at left
    show hiro_costume at center
    show hiro compassion3 at center
    with move

    show seto_costume at right
    show seto talking3 at right
    with dissolve

    voice audio.seto_v_greeting1b
    s "Hey, guys! Enjoying the party?"
    s "Great Super Jirou costume by the way, Hiro!"

    show hiro surprised1 at center
    voice audio.hiro_v_amazed4
    hi "Waaah, Seto! I can’t believe you recognized my costume!"
    hi "I thought only Keitaro and I watched that cartoon!"

    show seto talking2 at right
    voice audio.seto_v_disagree2c
    s "No way! That was one of my favorites when I was a kid too~"

    show hiro excited1 at center
    voice audio.hiro_v_amazed4
    hi "That’s awesome, Seto! Keitaro and I would watch it every Saturday morning when it came on!"

    show seto laugh2 at right
    voice audio.seto_v_laugh2d
    s "You look cute too, Keitaro! That baseball uniform really fits you~"

    show keitaro compassion3 at left
    voice audio.keitaro_v_gratitude3a
    k "Aww thanks, Seto! But my costume is nothing compared to yours! You look amazing!"

    show hiro talking2 at center
    voice audio.hiro_v_agree1
    hi "Yeah, it’s really flashy! What are you supposed to be, by the way?"

    show seto confident2 at right
    voice audio.seto_v_laugh2a
    s "Oh, I’m a cyber-cat! It’s not really a character, but it’s pretty trendy online!"
    s "I even used to cosplay too, so I’m used to dressing up like this."

    show keitaro confused1 at left
    voice audio.keitaro_v_thinking3
    k "What’s a cosplay?"

    show seto annoyed3 at right
    voice audio.seto_v_doubt2d
    s "Seriously?! You don’t know what cosplaying is?! "

    show hiro laugh1 at center
    voice audio.hiro_v_laugh1
    hi "Ahaha, don’t mind Keitaro! He’s been living under a rock."
    hi "It’s this really cool thing where you get to dress up as a character you like! It’s super fun!"

    show keitaro surprised1 at left
    voice audio.keitaro_v_oh8
    k "Ohhh, so you’re cosplaying right now too, Hiro?"

    show hiro talking3 at center
    voice audio.hiro_v_conjunction2c
    hi "Err, well… kinda, but it’s not the same."

    show seto confused2 at right
    voice audio.seto_v_thinking3a
    s "Have you ever cosplayed, Hiro?"

    show hiro confused1 at center
    voice audio.hiro_v_conjunction2b
    hi "Well, not really, but I’ve always wanted to!"
    hi "The costume party was a good opportunity for me to get creative."

    show seto confident2 at right
    voice audio.seto_v_conjunction3a
    s "Oh, well you should totally come with me to an anime convention this winter!"
    s "You can both try cosplaying there with me!"

    show keitaro excited1 at left
    voice audio.keitaro_v_oh3
    k "Oh! That sounds like fun. I’ve never been to a convention before!"

    show seto talking3 at right
    voice audio.seto_v_agree4b
    s "Alright! I’ll give you guys the info after camp!"

    show keitaro_costume at p4_1
    show keitaro excited1 at p4_1
    show hiro_costume at p4_2
    show hiro confused1 at p4_2
    show seto_costume at p4_3
    show seto talking3 at p4_3
    with move

    show felix_costume at p4_4
    show felix talking2 at p4_4
    with dissolve

    voice audio.felix_v_seto7
    f "Seto! Where have you been? I’ve been looking all over for you!"
    f "You asked me to get you a slice of pizza and then just ran off!"

    show seto talking2 at p4_3
    voice audio.seto_v_apology1c
    s "Oh, sorry, Felix! I just saw these two and wanted to ask them about their costumes."

    show felix talking1 at p4_4
    voice audio.felix_v_agree2c
    f "Oh, I see…"

    show keitaro compassion3 at p4_1
    voice audio.keitaro_v_aww1
    k "Aww, Felix! You look so cute in your little sailor uniform!"

    show felix talking3 at p4_4
    voice audio.felix_v_gratitude2c
    f "Thanks… Ms. Yuri kind of made me wear this. She said it matched my hair and eyes."

    show hiro talking2 at p4_2
    voice audio.hiro_v_thinking3a
    hi "So, what have you been up to these last few days, Felix?"
    hi "I didn’t see you around much during the last few days of the fundraiser!"

    show felix talking6 at p4_4
    voice audio.felix_v_conjunction2a
    f "Oh, well I went and spoke to my family on the phone… They were asking how the camp had been these past few days."
    f "I mentioned what you told me about the state of the camp, and I guess my father decided that he would pay me a visit-"

    show hiro surprised3 at p4_2
    voice audio.hiro_v_surprised2a
    hi "Oh, crap!!!"

    show keitaro worry1 at p4_1
    voice audio.keitaro_v_surprised7
    k "Eh? What’s wrong, Hiro?"

    voice audio.hiro_v_thinking3a
    hi "Now that Felix mentioned his dad, I totally forgot that I was supposed to call my mom!"
    hi "It’s been more than a week already… How could I have forgotten?!"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh, right! "

    show felix talking3 at p4_4
    voice audio.felix_v_conjunction2c
    f "Well, you can call her now if you want – the telephone line in the scoutmaster’s office is always open, right?"

    show hiro worry1 at p4_2
    voice audio.hiro_v_ugh2
    hi "Ugh. I think I should right away… I can’t believe I left her waiting like that…"

    show seto confused2 at p4_3
    voice audio.seto_v_thinking3a
    s "Why do you look so worried, Hiro? Is your mom super scary or something?"

    show hiro awkward2 at p4_2
    voice audio.hiro_v_disagree1
    hi "N-No! Nothing like that… She’s been sick, and I promised I’d call her…"
    hi "I hope she hasn’t gotten worse since I last talked to her…"

    show felix worry1 at p4_4
    voice audio.felix_v_worry2a
    f "Oh... I’m so sorry to hear that, Hiro…! I hope she’s okay…"

    show keitaro confused2 at p4_1
    voice audio.keitaro_v_thinking5a
    k "Why don’t we go to the scoutmaster’s office, Hiro?"
    k "You and I can go call her together! I would love to hear from her too!"

    show hiro talking3 at p4_2
    voice audio.hiro_v_agree3a
    hi "Alright… better late than never, I guess."

    show seto talking3 at p4_3
    voice audio.seto_v_goodbye2b
    s "Take care, you two! Felix and I will be here if you need us."

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_goodbye3
    k "Bye, then! See you soon!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound night loop

    show keitaro_costume at left2
    show keitaro normal2 at left2
    show hiro_costume at right2
    show hiro confused1 at right2
    play sound doorknock
    voice audio.hiro_v_greeting2a
    hi "Hello! Is anyone here?"

    voice audio.yuri_v_request2
    yu "Come on. Just put it on please!"

    voice audio.yoshinori_v_agree4a
    yo "It’ll be fun, sir! Aiden and I are already dressed too."

    voice audio.goro_v_sigh3
    g "Ugh, fine…."

    show hiro confused2 at right2
    voice audio.hiro_v_thinking1
    hi "Umm… Hello?"

    show keitaro_costume at left
    show keitaro normal1 at left
    show hiro_costume at center
    show hiro confused2 at center
    with move

    show yuri_costume at right
    show yuri talking1 at right
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Oh! Hello there, you two!"

    show keitaro thinking2 at left
    voice audio.keitaro_v_thinking1
    k "Umm, are we interrupting something, Ms. Yuri?"

    voice audio.yuri_v_disagree5b1
    yu "Not at all~ I was just making sure your scoutmasters were in costume as well."
    yu "Anyways, what brings you two to the office? "

    show hiro talking1 at center
    voice audio.hiro_v_conjunction2a
    hi "Well, I was wondering if I could make a phone call?"

    show yuri worry3 at right
    voice audio.yuri_v_apology1
    yu "Oh, I’m sorry, Hiro, but our office phone isn’t working right now… And the mobile signal in the area is hopeless as well."
    yu "Is it an emergency? If so, I could drive you somewhere to make a call!"

    show hiro confused1 at center
    voice audio.hiro_v_conjunction2c
    hi "W-Well… Not really.. I just wanted to chat with someone, is all…"

    show yuri sad1 at right
    voice audio.yuri_v_apology3
    yu "I’m sorry about that, Hiro! "
    yu "It’s all because a certain someone forgot to pay the phone bill today!!"

    voice audio.aiden_v_hey1
    a "H-Hey! It’s not my fault! I had to prep the feast for today!"

    voice audio.aiden_v_yoshinori1
    a "Yoshi, come help me out! I don’t even know how to put this thing on…"

    show yuri sigh2 at right
    voice audio.yuri_v_sigh1
    yu "*sigh* These guys are hopeless…"

    show yuri talking2 at right
    voice audio.yuri_v_conjunction2
    yu "Anyway, I’m sure the phones will be available as soon as it’s paid for tomorrow morning."
    yu "Sorry again, Hiro! Come back first thing in the morning, alright?"

    show hiro talking2 at center
    voice audio.hiro_v_agree3a
    hi "Okay, Ms. Yuri~ Thanks!"

    hide yuri_costume
    hide yuri talking2
    with dissolve

    show keitaro_costume at left2
    show keitaro sad2 at left2
    show hiro_costume at right2
    show hiro talking2 at right2
    with move

    voice audio.keitaro_v_apology2
    k "I’m sorry, Hiro… You’re not too disappointed, are you?"

    show hiro talking2 at right2
    voice audio.hiro_v_compassion2
    hi "No, it’s really alright, Keitaro! We can call her as soon as we wake up tomorrow!"
    hi "Let’s just go back to the mess hall and enjoy the rest of night."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Okay, Hiro!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_party2_night with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound messhall loop

    show keitaro_costume at left2
    show keitaro surprised2 at left2
    show hiro_costume at right2
    show hiro craving1 at right2
    voice audio.keitaro_v_hiro5
    k "Hiro! Slow down, you’ve already eaten so much!"

    show hiro craving2 at right2
    voice audio.hiro_v_but1d2
    hi "I can’t help it! This food is just so good!"

    show keitaro worry1 at left2
    voice audio.keitaro_v_hmph1
    k "B-But you’re gonna get a tummy ache again!"

    show keitaro_costume at left
    show keitaro worry1 at left
    show hiro_costume at center
    show hiro craving2 at center
    with move

    show aiden_costume at right
    show aiden talking1 at right
    with dissolve

    voice audio.aiden_v_greeting2
    a "Heya, boys! Enjoying the food, I see!"

    show keitaro amazed2 at left
    voice audio.keitaro_v_amazed1
    k "Whoa! What kind of costume is that, sir?"

    show aiden thinking1 at right
    voice audio.aiden_v_unsure1
    a "I guess it’s one of those Egyptian Pharaoh costumes or something?"

    show hiro amazed1 at center
    voice audio.hiro_v_impressed2
    hi "That looks so cool!"

    show aiden talking3 at right
    voice audio.aiden_v_conjunction2a
    a "Yuri was really insistent that I wear this one, since she said it fit my build. Although I can’t help but wonder where she got these costumes from…"

    show keitaro awkward2 at left
    voice audio.keitaro_v_thinking3
    k "U-Uh… Sir? I can’t help but notice… Are you even wearing anything behind that loin cloth?"

    show aiden grin1 at right
    voice audio.aiden_v_disagree2
    a "Nope!"

    show hiro laugh2 at center
    voice audio.hiro_v_laugh2
    hi "I’m not even surprised anymore…"

    show aiden laugh2 at right
    voice audio.aiden_v_rush3e
    a "Don’t judge me! Putting on this costume was a lot more trouble than you think! "

    show keitaro_costume at p4_1
    show keitaro awkward2 at p4_1
    show hiro_costume at p4_2
    show hiro laugh2 at p4_2
    show aiden_costume at p4_3
    show aiden laugh2 at p4_3
    with move

    show yoshinori_costume at p4_4
    show yoshinori talking1 at p4_4
    with dissolve

    voice audio.yoshinori_v_greeting3b
    yo "Howdy, partner! You guys enjoying the party?"

    show hiro laugh2 at p4_2
    voice audio.hiro_v_laugh1
    hi "Haha! Scoutmaster Yoshi! That’s a funny costume!"

    show keitaro excited2 at p4_1
    voice audio.keitaro_v_impressed1
    k "But it suits you! I’ve never seen you look so stylish before~"

    show keitaro_costume at p7_4d
    show keitaro excited2 at p7_4d
    show hiro_costume at p7_5d
    show hiro laugh2 at p7_5d
    show aiden_costume at p7_6d
    show aiden laugh2 at p7_6d
    show yoshinori_costume at p7_7d
    show yoshinori talking1 at p7_7d
    with move

    show natsumi_costume at p7_1d
    show natsumi normal2 at p7_1d
    show yoichi_costume at p7_2d
    show yoichi playful3 at p7_2d
    show hunter_costume2 at p7_3d
    show hunter normal2 at p7_3d
    with dissolve

    voice audio.yoichi_v_yoshinori5a
    yi "Wow, so you’re fully embracing your nickname now, huh Sheriff Brokeback?"

    show yoshinori angry6 at p7_7d
    voice audio.yoshinori_v_yoichi1
    yo "Y-Yoichi! Aiden told me which movie that nickname was from by the way!"

    show yoshinori sigh2 at p7_7d
    voice audio.yoshinori_v_request4a1
    yo "P-Please stop calling me that…"

    show yoichi laugh3 at p7_2d
    voice audio.yoichi_v_happy1
    yi "HAHAHA! How are you gonna stop me, huh?"

    show natsumi laugh1 at p7_1d
    voice audio.natsumi_v_laugh2
    n "I really like your outfit though, Scoutmaster Yoshi! We’re both figures of authority!"

    show yoshinori laugh1 at p7_7d
    voice audio.yoshinori_v_laugh1
    yo "It’s great to see you boys enjoying this party! We originally planned just a normal feast, but Yuri was so insistent on it being a costume party."
    yo "She really went all out, getting these costumes for us! It’s really fun seeing everyone dressed up like this~"

    show aiden laugh1 at p7_6d
    voice audio.aiden_v_laugh1
    a "Haha, it’s been too long since I’ve seen you have fun like this, Yoshi!"

    show yoshinori confused3 at p7_7d
    voice audio.yoshinori_v_confused4a
    yo "Huh? What do you mean, Aiden? I’m always having fun!"

    show aiden pout2 at p7_6d
    voice audio.aiden_v_disagree2
    a "No way! You’re always super stressed out and worried about things!"

    show keitaro talking2 at p7_4d
    voice audio.keitaro_v_agree4b
    k "Sir Aiden is right, Scoutmaster Yoshi. You should take a break every once in a while and have fun with us like this!"

    show yoshinori sad2 at p7_7d
    voice audio.yoshinori_v_compassion4a
    yo "Aww, have I really been so stressed? I guess I’ve just been so worried about the camp…"

    show natsumi_costume at p9_1
    show natsumi laugh1 at p9_1
    show yoichi_costume at p9_2
    show yoichi laugh3 at p9_2
    show hunter_costume2 at p9_3
    show hunter normal2 at p9_3
    show keitaro_costume at p9_4
    show keitaro talking2 at p9_4
    show hiro_costume at p9_5
    show hiro laugh2 at p9_5
    show aiden_costume at p9_6
    show aiden annoyed4 at p9_6
    show yoshinori_costume at p9_7
    show yoshinori sad6 at p9_7
    with move

    show yuri_costume at p9_8
    show yuri angry3 at p9_8
    with dissolve

    voice audio.yuri_v_rush1
    yu "Come on, Dad! Everyone is waiting for you!"

    show goro_costume at p9_9
    show goro2 thinking5 at p9_9
    with dissolve

    hide yuri_costume
    hide yuri angry3
    show yuri_costume at p9_8
    show yuri angry3 at p9_8
    voice audio.goro_v_embarassed2
    g "This is ridiculous, Yuri!"

    show aiden annoyed3 at p9_6
    voice audio.aiden_v_hey1
    a "Hey, at least you get to stay warm! I’m kinda cold walking around half-naked like this, Gramps!"

    show goro2 angry2 at p9_9
    voice audio.goro_v_angry7a
    g "How many times do I have to tell you not to call me Gramps?! I’m not that old!"

    show keitaro surprised1 at p9_4
    voice audio.keitaro_v_surprised1
    k "Is that really Sir Goro inside the costume?!"

    show hiro compassion2 at p9_5
    voice audio.hiro_v_sad1
    hi "Awww, Sir Goro looks so cute! Your suit is so fluffy!"

    show natsumi confused1 at p9_1
    voice audio.natsumi_v_thinking3a
    n "I guess it is a bit odd to see you dressed like that, sir."

    show hunter talking3 at p9_3
    voice audio.hunter_v_laugh1
    hu "I feel like if I hugged Sir Goro, it would feel like a giant teddy bear…"

    show yuri_costume at p9_8
    show yuri laugh1 at p9_8
    voice audio.yuri_v_sad2b
    yu "See, Dad? Everyone likes it! "

    show goro2 sigh2 at p9_9
    voice audio.goro_v_sigh3
    g "*sigh* I guess I shouldn’t have expected any different from this group… If this was last year’s scouts, I’d be a laughing stock!"

    show yuri angry6 at p9_8

    yu "Don’t think like that, Dad! Camp Buddy is different now, after all!"

    show yuri talking1 at p9_8
    voice audio.yuri_v_conjunction2
    yu "Anyway! Now that everyone is here, I wanted to let you all know that this party was only made possible through everyone’s hard work this week!"

    show yoshinori talking1 at p9_7
    voice audio.yoshinori_v_agree4a
    yo "Right! You’ve all done so wonderfully that you’ve more than earned this celebration!"

    show yuri talking2 at p9_8
    voice audio.yuri_v_amazed1
    yu "I’m also pleased to announce that we’ve exceeded our expectations! "

    show yoshinori amazed1 at p9_7
    voice audio.yoshinori_v_conjunction3a
    yo "Thanks to the posters, the door-to-door and online advertising, we have received a large number of inquiries and pre-registrations on the camp's website!"
    yo "In fact, we are expecting to recruit more than a hundred scouts for next year’s summer!"

    show aiden grin1 at p9_6
    voice audio.aiden_v_laugh2
    a "And that’s not all! The revenue from our cookie sales and donations was also a huge help!"
    a "We’ll be able to use that money to pay for the camp’s budget for the next few months!"

    show yoshinori excited1 at p9_7
    voice audio.yoshinori_v_agree4a
    yo "And since the cookies were such a hit, Aiden has decided to keep business running for the time being!"

    show yoshinori smile1 at p9_7
    voice audio.yoshinori_v_conjunction6a
    yo "But now, I’d like to let our camp president, Sir Goro, say a few words."

    show goro2 talking3 at p9_9
    voice audio.goro_v_amazed1c
    g "I have to say, I’m extremely proud of everyone here. You’ve all really managed to turn this place around!"
    g "I must admit that I was ready to close this camp down before I met this year’s scouts and saw the hard work of your scoutmasters."

    show goro2 talking6 at p9_9
    voice audio.goro_v_gratitude4
    g "But I’m incredibly grateful to you all, and I’m very happy to see that Camp Buddy is back in its prime!"
    g "So please, everyone, enjoy the party and have fun!"

    hide aiden_costume
    hide aiden grin1
    hide yoshinori_costume
    hide yoshinori excited1
    hide goro_costume
    hide goro2 talking3
    hide yuri_costume
    hide yuri talking2
    with dissolve

    show natsumi_costume at p5_1
    show natsumi laugh3 at p5_1
    show yoichi_costume at p5_2
    show yoichi talking2 at p5_2
    show hunter_costume2 at p5_3
    show hunter smile1 at p5_3
    show keitaro_costume at p5_4
    show keitaro smile1 at p5_4
    show hiro_costume at p5_5
    show hiro laugh1 at p5_5
    with move

    voice audio.yoichi_v_celebrate2
    yi "YEAH! This party is just getting started!"
    yi "Now, who’s up for some games?! It’s been a while since I beat all of your asses! Woohoo!"

    hide yoichi_costume
    hide yoichi talking2
    with dissolve

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Yoichi! Don’t be so wild, you’ll wreck the whole mess hall!!"

    voice audio.yoichi_v_happy4
    yi "Come try and stop me, Mr. Perfect! HAHAHA!"

    show natsumi angry4 at p5_1
    voice audio.natsumi_v_annoyed3d
    n "Ugh! Come back here!"

    hide natsumi_costume
    hide natsumi angry4
    with dissolve

    show hunter_costume2 at left
    show hunter talking3 at left
    show keitaro_costume at center
    show keitaro smile1 at center
    show hiro_costume at right
    show hiro laugh1 at right
    with move

    voice audio.hunter_v_surprised1
    hu "Oh, I’m gonna go and get a drink – do you two want anything?"

    show keitaro talking1 at center
    voice audio.keitaro_v_compassion9
    k "No thanks, Hunter! I’ve still got some juice left from before."

    show hunter smile2 at left
    voice audio.hunter_v_agree2b
    hu "Okay. See you guys soon."

    hide hunter_costume2
    hide hunter smile2
    with dissolve

    show keitaro_costume at left2
    show keitaro laugh1 at left2
    show hiro_costume at right2
    show hiro laugh1 at right2
    with move

    voice audio.keitaro_v_relief5a
    k "Ahh, this reminds me of our first night at camp~"

    show hiro talking2 at right2
    voice audio.hiro_v_agree1
    hi "You’re right! It’s just like back then – Yoichi is playing games, Natsumi is cleaning, and Hunter is minding his own business."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "And you’re still eating a lot~"

    show hiro laugh3 at right2
    voice audio.hiro_v_laugh1
    hi "Hehe! You know that part of me will never change! "

    show keitaro compassion3 at left2
    voice audio.keitaro_v_well1
    k "I do have to admit, though – you have grown up a lot since we first joined here."

    show hiro panic2 at right2
    voice audio.hiro_v_panic1
    hi "Whaaat?! Don’t tell me I’m getting fat?!"

    show keitaro panic2 at left2
    voice audio.keitaro_v_denial4
    k "N-No, Hiro! It’s not like that."

    show hiro confused1 at right2
    voice audio.hiro_v_question3
    hi "Eh? What do you mean then?"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_thinking5a
    k "I just meant that you’re a lot more mature now is all."
    k "You give others credit, you accept your mistakes, and you’re not as fussy when I spend time with our other friends now."

    show hiro annoyed4 at right2
    voice audio.hiro_v_hey4
    hi "Hey! I’ve always done those things!"

    show hiro awkward2 at right2
    voice audio.hiro_v_conjunction2d
    hi "Well… Maybe not the last part."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe, somehow I knew you were gonna say that…"

    show hiro talking3 at right2
    voice audio.hiro_v_conjunction2c
    hi "Well, to be honest, the only thing that really matters to me is making you happy."
    hi "And once I realized there were some things I did that made you sad… Well, I had to try and make changes…"

    show hiro talking1 at right2
    voice audio.hiro_v_but1a
    hi "But those changes have made me a better person! For both you and everyone else."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww2
    k "Aww, Hiro! I’m so proud of you."

    show hiro laugh2 at right2
    voice audio.hiro_v_laugh2
    hi "I’m just happy you’re happy! But there is one thing that I’ll never change about myself…"

    show hiro laugh2 at right2
    show keitaro confused3 at left2

    k "Oh? What’s that?"

    show hiro_costume at center
    show hiro kiss1 at center
    with move

    show hiro_costume at right2
    show hiro kiss1 at right2
    with move

    hi "*kisses Keitaro’s cheek*"

    show hiro laugh1 at right2
    voice audio.hiro_v_keitarosexy1a1
    hi "The way I feel about you~"

    hide keitaro_costume
    hide keitaro compassion3
    show keitaro_costume_blush1 at left2
    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "T-That was really cheesy, Hiro."

    show hiro playful3 at right2
    voice audio.hiro_v_doubt1
    hi "Oh yeah? Then why are you blushing? Hehe~"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_unsure2
    k "I guess it’s because I’d prefer you never change that either…"

    hide hiro_costume
    hide hiro playful3
    show hiro_costume_blush1 at right2
    show hiro playful1 at right2
    voice audio.hiro_v_idea5
    hi "You know what would be a lot of fun right now…"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised1
    k "What’s that?"

    show hiro playful2 at right2
    voice audio.hiro_v_letsdo2
    hi "Let’s do it! I’ve been staring at your butt in that cute baseball outfit all night long!"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised7
    k "Eh?! Hiro! We can’t, there’s too many people around!"

    show hiro sad2 at right2
    voice audio.hiro_v_sad2
    hi "Aww, come on! I can’t stop thinking about stripping you out of that uniform, you know~"

    show keitaro shy1 at left2
    voice audio.keitaro_v_hiro4
    k "Shh… Keep it down! Someone might hear you!"

    show hiro compassion2 at right2
    voice audio.hiro_v_hey1
    hi "H-Hey! It’s not my fault – you’re the one who’s looking all sexy."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "I-I do have to admit, seeing you in that skintight suit is pretty sexy, though…"

    show hiro confident3 at right2
    voice audio.hiro_v_rush5
    hi "Come on, Keitaro! You got me all excited now!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "A-Alright, fine…"

    show hiro excited2 at right2
    voice audio.hiro_v_celebrate1
    hi "Yesss!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_thinking5a
    k "But let’s be quick, alright? I don’t want anyone realizing we’re gone. "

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
    play music opposites_attract loop
    play bgsound night loop

    show keitaro_costume at left2
    show keitaro relief4 at left2
    show hiro_costume_blush1 at right2
    show hiro playful1 at right2
    voice audio.keitaro_v_relief4
    k "Whew… I don’t think anyone noticed that we left… "

    show hiro playful2 at right2
    voice audio.hiro_v_scheming1
    hi "Teehee~ You’re so cute when you’re nervous like that~"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "We should be able to stay here for a little while…"

    show keitaro_costume at left3
    show keitaro thinking2 at left3
    show hiro_costume_blush1 at right3
    show hiro playful3 at right3
    with move

    voice audio.hiro_v_scheming2
    hi "Ohh~! Someone’s excited~ I can already see your boner!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Ohh~! Someone’s excited~ I can already see your boner!{fast}"
        "I'm wearing a cup.":
            $ working = True
            show keitaro thinking2 at left3
            voice audio.keitaro_v_thinking2
            k "Umm… I’m wearing a cup."

            show hiro confused1 at right3
            voice audio.hiro_v_thinking3a
            hi "You wore your costume down to the cup?"

            show keitaro grin1 at left3
            voice audio.keitaro_v_agree4b
            k "U-Umm… It was in the costume box… So, I thought I should wear it too…"

            show hiro laugh1 at right3
            voice audio.hiro_v_laugh2
            hi "Whoa. And all this time I thought you had a raging boner like me! Haha!"

            show keitaro talking2 at left3
            voice audio.keitaro_v_conjunction1a
            k "Haha! W-Well, just because I'm wearing a cup doesn't mean I'm not excited too~!"
            k "You can take it off and see for yourself~"

            show hiro sad2 at right3
            voice audio.hiro_v_sad2
            hi "Wah, Keitaro! You're so straightforward today!"
            hi "Come here then~ Let's see what's under those clothes!"
        "It's my ultimate weapon!":

            $ working = True
            show keitaro laugh1 at left3
            voice audio.keitaro_v_laugh4
            k "This is the ultimate weapon that will finally defeat you, Super Hiro!"
            k "Mwahahaha!"
            hi "P-Pfft...."

            hide hiro_costume_blush1
            hide hiro playful3
            show hiro_costume at right3
            show hiro laugh3 at right3
            voice audio.hiro_v_laugh1
            hi "HAHAHAHA!" with vpunch

            show keitaro panic2 at left3
            voice audio.keitaro_v_panic3
            k "W-What...?"

            show hiro smile1 at right3
            voice audio.hiro_v_apology1
            hi "I-I just... I'm sorry, Keitaro..."
            hi "B-But that was just so cheesy and cringey..."

            show keitaro sad2 at left3
            voice audio.keitaro_v_sad3
            k "Aww, and I thought I was being kinky..."
            k "Aaaah…. This is so embarrassing…"

            show hiro panic2 at right3
            voice audio.hiro_v_surprised1a
            hi "Haha, don't worry Keitaro, it's cute that you're trying, though~"
            hi "Come on, let me teach you a little bit more about roleplay~"
        "That's my bat and a pair of baseballs.":

            $ working = True
            $ score_hiro += 1
            show keitaro laugh1 at left3
            voice audio.keitaro_v_laugh4
            k "That’s my bat. And a pair of baseballs."

            show hiro laugh1 at right3
            voice audio.hiro_v_laugh1
            hi "Hahaha! It’s so funny when it’s you who says stuff like this!"

            show keitaro playful1 at left3
            voice audio.keitaro_v_scheming1c
            k "I-It’s not my fault..! If you weren’t seducing me with that tight suit…"
            k "…And the outline of your… you know…"

            show hiro playful2 at right3
            voice audio.hiro_v_scheming2
            hi "Oooh~ So you like some costume play, huh? I learn something new every day!"

            show hiro playful3 at right3
            voice audio.hiro_v_rush5
            hi "Come on! Let’s get those pants off! I wanna see that cute dick of yours!"

            show keitaro excited2 at left3
            voice audio.keitaro_v_agree5a
            k "Argh… Alright, I can’t resist it either! But let’s be quick, okay? Someone might see us!"

            show hiro talking2 at right3
            voice audio.hiro_v_compassion2
            hi "Relax, Keitaro! They’re all having fun at the mess hall!"
            hi "Meanwhile, we’re gonna have even more fun here~"


            hi "Hehe, relax, cutie~ This is gonna be fun! Super Hiro is here to save the day~"
        "It's calling for Super Hiro's help.":
            $ working = True
            $ score_hiro += 1
            show keitaro thinking2 at left3
            voice audio.keitaro_v_thinking2
            k "Umm… It’s calling for Super Hiro’s help?"

            show hiro laugh2 at right3
            voice audio.hiro_v_laugh1
            hi "Hahaha! It’s so funny when it’s you who says stuff like this!"

            show keitaro playful2 at left3
            voice audio.keitaro_v_scheming1c
            k "I-It’s not my fault..! If you weren’t seducing me with that tight suit…"
            k "...And the outline of your… you know…"

            show hiro playful2 at right3
            voice audio.hiro_v_scheming2
            hi "Oooh~ So you like some costume play, huh? I learn something new every day!"

            show hiro playful3 at right3
            voice audio.hiro_v_rush5
            hi "Come on! Let’s get those pants off! I wanna see that cute dick of yours!"

            show keitaro excited2 at left3
            voice audio.keitaro_v_agree5a
            k "Argh… Alright, I can’t resist it either! But let’s be quick, okay? Someone might see us!"

            show hiro talking2 at right3
            voice audio.hiro_v_compassion2
            hi "Relax, Keitaro! They’re all having fun at the mess hall!"
            hi "Meanwhile, we’re gonna have even more fun here~"


            hi "Hehe, relax, cutie~ This is gonna be fun! Super Hiro is here to save the day~"


    $ foreplay_bg = "cabin_night"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Hiro"
    $ label_afterforeplay = "afterforeplay_day30_hiro"
    $ foreplay_costume_char1 = "costume"
    $ foreplay_costume_char2 = "costume"
    jump foreplay

    label afterforeplay_day30_hiro:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        if minigame_success == True:
            scene cg black with fade
            k "{i}Hiro and I fondled each other through our costumes... Somehow feeling his body through the latex felt really satisfying...{/i}"
            k "{i}Eventually, Hiro stood up and moved in front of me, flexing his muscles and showing off his crotch in that spandex....{/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound night loop

            jump day30_hiro_10
        else:
            jump day30_aftersx_hiro
    label day30_afterhiro10:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}Hiro and I made a huge mess in our costumes... As soon as we had caught our breath, we rushed to the bathroom to clean them up so nobody would notice what we did...{/i}"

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
        play music autumn_racoon_slow loop
        play bgsound night loop

        show keitaro_costume at left3
        show keitaro relief1 at left3
        show hiro_costume at right3
        show hiro relief4 at right3
        voice audio.hiro_v_relief5
        hi "Fwaahhhh.... I swear that feels better every time we do it."

        show keitaro talking2 at left3
        voice audio.keitaro_v_agree4b
        k "Yeah. It’s the same for me too…"

        show hiro laugh1 at right3
        voice audio.hiro_v_laugh2
        hi "We should do this every day, you know! I think I’m getting addicted to having you inside me~"

        show keitaro surprised1 at left3
        voice audio.keitaro_v_surprised7
        k "I-I don’t think I’d be able to handle doing this every day, Hiro. You’ll dry me out."

        show hiro talking2 at right3
        voice audio.hiro_v_doubt2
        hi "Aww, really? But you looked so eager before~ Maybe I’ll just have to keep coming up with new ways to turn you on~"
        hi "I know I found something new I like! Those baseball clothes are super hot on you!"

        show keitaro laugh1 at left3
        voice audio.keitaro_v_laugh4
        k "I have to admit… Seeing you in a tight super hero suit really turned me on as well…"

        show hiro laugh1 at right3
        voice audio.hiro_v_laugh1
        hi "It’s official! You have a thing for costume play, hahaha!"

        show keitaro awkward2 at left3
        voice audio.keitaro_v_well2
        k "W-Well… Maybe you’re right…"
        k "Although… hearing you act and talk like before was cute and embarrassing at the same time…"

        hi "Didn’t you hear yourself? You were into it too!"

        k "W-Well… I just went with the flow…"

        hi "Psh~ You obviously enjoyed it! You wouldn’t cum that much if you didn’t~!"

        k "H-Haha… I guess I did…"

        voice audio.hiro_v_laugh2
        hi "It’s decided then! I’ll just have to come over and dress up for you again sometime!"

        show keitaro talking2 at left3
        voice audio.keitaro_v_rush2
        k "There you go saying random things again, Hiro. We should probably head back to the mess hall before anyone else notices we’re gone."

        show hiro talking1 at right3
        voice audio.hiro_v_agree3a
        hi "Alright, cutie~!"

        jump day30_aftersx_hiro

    label day30_aftersx_hiro:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_messhall_party2_night with fade
        $ location = location_messhall
        show screen location
        show screen timeline
        show screen quick_menu
        play music autumn_racoon loop
        play bgsound messhall loop

        show natsumi_costume at p5_3
        show natsumi normal1 at p5_3
        show yoichi_costume at p5_4
        show yoichi normal2 at p5_4
        show hunter_costume2 at p5_5
        show hunter normal1 at p5_5
        show hiro_costume at p5_1
        show hiro normal1 at p5_1
        show keitaro_costume at p5_2
        show keitaro normal1 at p5_2

        show natsumi surprised2 at p5_3
        voice audio.natsumi_v_surprised1
        n "Oh, there you two are! Where have you been?"

        show hunter talking3 at p5_5
        voice audio.hunter_v_rush2
        hu "Ms. Yuri is about to announce the winner of the costume contest."

        show yoichi angry2 at p5_4
        voice audio.yoichi_v_annoyed2
        yi "Tch. This is a totally biased competition! I didn’t even get to pick my costume!"

        show hiro laugh1 at p5_1
        voice audio.hiro_v_laugh2
        hi "Heh, I thought you didn’t care, Wolfboy?"

        show yoichi annoyed2 at p5_4
        voice audio.yoichi_v_apology3
        yi "I-I don’t! It’s just still not fair!"

        hide keitaro_costume
        hide keitaro normal1
        hide hiro_costume
        hide hiro laugh1
        hide natsumi_costume
        hide natsumi surprised2
        hide yoichi_costume
        hide yoichi annoyed2
        hide hunter_costume2
        hide hunter talking3
        with dissolve

        show yuri_costume at center
        show yuri talking1 at center
        with dissolve

        voice audio.yuri_v_greeting1
        yu "Alright, everyone! As promised, I’m going to announce the winner of the costume contest!"
        yu "Your scoutmasters have judged everyone’s costumes. And we’ve decided that the winner will receive a ticket to exempt them from chores for the whole week!"

        hide yuri_costume
        hide yuri talking1
        with dissolve

        show hiro_costume at p5_1
        show hiro grin2 at p5_1
        show keitaro_costume at p5_2
        show keitaro grin2 at p5_2
        show natsumi_costume at p5_3
        show natsumi normal2 at p5_3
        show yoichi_costume at p5_4
        show yoichi annoyed4 at p5_4
        show hunter_costume2 at p5_5
        show hunter smile2 at p5_5
        with dissolve

        voice audio.yoichi_v_annoyed1
        yi "Psh! That’s nothing special! I skip my chores anyway. It doesn’t matter if I win or not!"

        show natsumi angry2 at p5_3
        voice audio.natsumi_v_shh1a
        n "Hush, Yoichi! I could really use a chore-free week, you know!"

        hide keitaro_costume
        hide keitaro grin2
        hide hiro_costume
        hide hiro grin2
        hide natsumi_costume
        hide natsumi angry2
        hide yoichi_costume
        hide yoichi annoyed4
        hide hunter_costume2
        hide hunter smile2
        with dissolve

        show yuri_costume at center
        show yuri smile1 at center
        with dissolve

        voice audio.yuri_v_giggle2
        yu "And the winner is…"
        yu "Drum roll, please!"

        play sound drumroll
        $ renpy.pause (2.0, hard=True)
        show yuri talking1 at center
        voice audio.yuri_v_hiro1
        yu "Mr. Hiro Akiba! For his Super Jirou costume!"

        show yuri_costume at right2
        show yuri talking1 at right2
        with move

        show hiro_costume at left2
        show hiro surprised1 at left2
        with dissolve

        voice audio.hiro_v_panic1
        hi "W-What?!"

        show yuri talking4 at right2
        voice audio.yuri_v_celebrate2
        yu "We’ve selected Mr. Akiba as the winner of our costume party for his creativity! He was the only one who made his costume fully from scratch!"
        yu "Congratulations, Hiro! Here is your ticket!"

        show hiro talking2 at left2
        voice audio.hiro_v_gratitude2
        hi "T-Thanks, Ms. Yuri! I really didn’t expect to win~"

        show yuri talking1 at right2
        voice audio.yuri_v_agree1a
        yu "Of course! You’ve earned it! "

        show yuri grin2 at right2
        voice audio.yuri_v_gratitude1
        yu "Thank you to all the rest of you for participating in our contest! I really loved seeing all of you in your cute costumes! "
        yu "But now, let’s continue with the party! The dance floor is officially open!"

        hide yuri_costume
        hide yuri grin2
        with dissolve

        show hiro_costume at right2
        show hiro talking2 at right2
        with move

        show keitaro_costume at left2
        show keitaro talking1 at left2
        with dissolve

        voice audio.keitaro_v_celebrate1
        k "Congratulations, Hiro! I knew your costume was super cool!"

        show hiro laugh2 at right2
        voice audio.hiro_v_gratitude2
        hi "Thanks, Keitaro! Now, come on! Let’s go have some fun!"

        voice audio.keitaro_v_agree5a
        k "Alright!"

        scene cg black with fade
        k "{i}This has been such a fun week!{/i}"
        k "{i}And tonight was the perfect finale to the fundraiser!{/i}"
        k "{i}We all stayed up late, partying till we could barely move.{/i}"
        k "{i}And of course, that would have its toll in the morning…{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day31_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
