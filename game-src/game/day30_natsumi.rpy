label day30_natsumi:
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
    show natsumi relief4 at p5_1
    show hiro_camp at p5_2
    show hiro normal2 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 tired1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5

    voice audio.natsumi_v_relief2
    n "Whew, finally! The last day of our campaign…"

    show hunter2 talking1 at p5_4
    voice audio.hunter_v_agree4c1
    hu "Yeah! I didn’t think we’d be that busy for the entire week!"

    show hiro laugh1 at p5_2
    voice audio.hiro_v_laugh3a
    hi "Oh, I watched your video, you guys! It was so funny!!! But in a good way of course~!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_5
    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Pfft! Props to Tech-geek for making Mr. Dorkface here popular!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh5a
    n "As embarrassed as I am, I can’t help but feel really proud and happy that we’re getting so much positive feedback from it!"

    hide hunter2_camp_cap
    hide hunter2 tired1
    show hunter_camp_cap at p5_4
    show hunter smile1 at p5_4
    voice audio.hunter_v_agree4b1
    hu "Yeah! The camp has gotten so much publicity because of it too!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh, that reminds me! Some of our customers from the bake sale were looking for you two! "
    hi "They’ve been asking stuff like, \"Where’s the handsome, blue-haired boy and the cute brunette from your camp’s promo?\""

    hide hunter_camp_cap
    hide hunter smile1
    show hunter2_camp_cap at p5_4
    show hunter2 smile1 at p5_4
    voice audio.hunter_v_conjunction2b
    hu "That’s actually true, Hiro. Natsumi and Keitaro are so popular that when people see Camp Buddy, they immediately think of them..."

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, tell me about it! Every door we knocked on, there were always idiots just asking for the two of you. It was so annoying!"

    hide hunter2_camp_cap
    hide hunter2 smile1
    show hunter_camp_cap at p5_4
    show hunter laugh2 at p5_4
    voice audio.hunter_v_laugh1
    hu "Haha, you two are basically celebrities already!"

    show hiro pout1 at p5_2
    voice audio.hiro_v_sad2
    hi "Aww, I wanna be popular too! You guys should’ve asked me to be part of the cast! "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_5
    show yoichi laugh2 at p5_5
    voice audio.yoichi_v_happy2
    yi "Haha, dream on, Torch-head! Who’s gonna want to see your skinny ass on a video?"
    yi "You need a bod like mine to have something to show off onscreen!"

    hide hiro_camp
    hide hiro pout1
    show hiro2_camp at p5_2
    show hiro2 angry3 at p5_2
    voice audio.hiro_v_ugh2
    hi "Ugh, no one asked you, Wolfboy! Besides, the only videos you’ll get shown on are animal documentaries!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_question1c1
    yi "What did you say!?"

    hide hunter_camp_cap
    hide hunter laugh2
    show hunter2_camp_cap at p5_4
    show hunter2 sigh2 at p5_4
    voice audio.hunter_v_sigh3
    hu "Gosh, these two… "

    show keitaro laugh1 at p5_3
    voice audio.keitaro_v_laugh2
    k "Haha! I kinda get you, Hunter! Anyone else out there would think these two are really fighting. "

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_unsure1b
    n "Well, we better not let any of the scoutmasters see, then. It’s been a long time since I’ve seen Sir Goro so happy. The camp has never felt so alive."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! You wouldn’t even recognize this place compared to last year."

    hide hiro2_camp
    hide hiro2 angry3
    show hiro_camp at p5_2
    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh2
    hi "Looks like everything really paid off, huh?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree2
    k "Yeah! If it wasn’t for us all working together, none of this would be possible!"

    show natsumi_camp at p6_2
    show natsumi talking1 at p6_2
    show hiro_camp at p6_3
    show hiro laugh2 at p6_3
    show keitaro_camp at p6_4
    show keitaro talking1 at p6_4
    show hunter2_camp_cap at p6_5
    show hunter2 smile1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 playful1 at p6_6
    with move

    show yoshinori_camp at p6_1
    show yoshinori talking1 at p6_1
    with dissolve

    voice audio.yoshinori_v_greeting3a
    yo "Hello, everyone! The day isn’t over quite yet!"

    show hiro talking1 at p6_3
    voice audio.hiro_v_yoshinori1
    hi "Oh, Scoutmaster Yoshi! What’s up?"

    show yoshinori talking3 at p6_1
    voice audio.yoshinori_v_conjunction8a
    yo "Yuri wants you all to gather at the mess hall. She has prepared a special little surprise for everyone here in Camp Buddy!"

    show yoichi2 annoyed1 at p6_6
    voice audio.yoichi_v_insult1
    yi "And you just spoiled it, stupid!"

    show natsumi talking4 at p6_2
    voice audio.natsumi_v_agree7a
    n "Yes, sir! I’ll get everyone over there immediately! "

    show yoshinori grin2 at p6_1
    voice audio.yoshinori_v_impressed5c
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
    show hunter2_camp_cap at p5_4
    show hunter2 smile1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    with move

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused2 at p5_2
    voice audio.hiro_v_thinking3d
    hi "I wonder what this is all about."

    show hiro2 confused2 at p5_2
    hi "Maybe it's a welcome party. You two said you met some guys who wanted to join the camp."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p5_1
    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_disagree3a
    n "I don’t think so, Hiro… It's too late in the camp term for anyone to be recruited right now."
    n "And besides that, it’s Scoutmaster Yuri who’s organized the event this time. "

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
    show hunter_camp_cap at p5_4
    show hunter normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_annoyed5b1
    yi "Ughhh… I can barely walk, so why are they forcing us into some lame activity?"

    show hiro talking3 at p5_2
    voice audio.hiro_v_rush4
    hi "Come on, Wolfboy – what if there’s some good food in there? That ought to make you happy, right?"

    show yoichi sniff1 at p5_5
    voice audio.yoichi_v_sniff1
    yi "*sniff sniff* Now that you mention it, I do smell something nice…"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_agree8b1
    yi "Alright. Guess I’ll drag myself over there…"

    show natsumi_camp at p8_1
    show natsumi normal1 at p8_1
    show hiro_camp at p8_2
    show hiro talking3 at p8_2
    show keitaro_camp at p8_3
    show keitaro normal1 at p8_3
    show hunter_camp_cap at p8_4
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

    hide hunter_camp_cap
    hide hunter normal2
    show hunter2_camp_cap at p8_4
    show hunter2 thinking1 at p8_4
    voice audio.hunter_v_thinking1
    hu "Scoutmaster Yoshi looked like he really wanted us to see it too."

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
    show hunter_camp_cap at p5_4
    show hunter normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal2 at p5_5
    voice audio.keitaro_v_amazed1
    k "Oh, wow! Everything is set up so pretty! Look at all these decorations!"

    show natsumi laugh2 at p5_1
    voice audio.natsumi_v_laugh1
    n "And look… All the other campers are already in here too!"

    voice audio.yuri_v_giggle2
    yu "Hihihihi…"

    hide natsumi_camp
    hide natsumi laugh2
    show natsumi2_camp at p5_1
    show natsumi2 thinking3 at p5_1
    voice audio.natsumi_v_thinking2a
    n "Wait… I know that laugh…"

    show natsumi2_camp at p6_2
    show natsumi2 surprised1 at p6_2
    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show keitaro_camp at p6_4
    show keitaro surprised1 at p6_4
    show hunter_camp_cap at p6_5
    show hunter surprised1 at p6_5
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

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at p6_2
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
    show hunter_camp_cap at p5_4
    show hunter surprised1 at p5_4
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    with move

    show yoichi panic2 at p5_5
    voice audio.yoichi_v_vomit1a
    yi "That crazy lady scares me every freaking time…!!"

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

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at p5_4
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
    voice audio.hiro_v_agree3a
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
    show hunter2_camp_cap at p4_3
    show hunter2 thinking1 at p4_3
    show yoichi_camp at p4_4
    show yoichi panic2 at p4_4
    with move

    hide yoichi_camp
    hide yoichi panic2
    show yoichi2_camp at p4_4
    show yoichi2 annoyed4 at p4_4
    voice audio.yoichi_v_annoyed4
    yi "Geez, he’s way more excited than he should be… "

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at p4_3
    show hunter angry1 at p4_3
    voice audio.hunter_v_yoichi4
    hu "Come on, Yoichi! If you don’t get changed, you might get whipped by Ms. Yuri! "

    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_agree3a
    yi "Fine… Let’s just go already. "

    hide yoichi2_camp
    hide yoichi2 angry3
    hide hunter_camp_cap
    hide hunter angry1
    with dissolve

    show natsumi_camp at left2
    show natsumi normal1 at left2
    show keitaro_camp at right2
    show keitaro laugh1 at right2
    with move

    voice audio.keitaro_v_laugh1
    k "Haha, I’ve actually never tried putting on a costume before! This looks like it’s gonna be fun!"

    show natsumi thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "I'm still thinking which one of them will really suit me…"

    $ shuffle_menu()
    $ working = False
    menu:
        n "I'm still thinking which one of them will really suit me…{fast}"
        "Dress up to show your working side.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_idea1
            k "You should dress up in something that shows you still work hard even in costume!"

            show natsumi sad1 at left2
            voice audio.natsumi_v_surprised2
            n "Oh… But I really don’t want everyone to feel like I’m working too hard at this party."

            show natsumi thinking1 at left2
            voice audio.natsumi_v_but4
            n "But I’ll see what I can find! Kinda like a worker’s uniform, right?"
        "Try a sexy outfit!":
            $ working = True
            show keitaro talking1 at right2
            voice audio.keitaro_v_idea1
            k "You should try out a sexy outfit, Natsumi! It would really suit your figure~"

            show natsumi compassion5 at left2
            voice audio.natsumi_v_conjunction2
            n "Haha, as much as I’d like to, Keitaro, I don’t know how I’d be able to pull it off."

            show natsumi laugh3 at left2
            voice audio.natsumi_v_laugh1
            n "Haha, I don’t want to distract anyone either at this party."

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at right2
            show keitaro2 awkward1 at right2
            voice audio.keitaro_v_oh4
            k "O-Oh, right."

            show natsumi talking1 at left2
            voice audio.natsumi_v_but4
            n "But I’ll see what I can do! Maybe I should go for a tuxedo… or better yet, something like a uniform!"
        "Formal would look great on you!":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_idea1
            k "A formal look would be great on you, Natsumi!"
            k "You’ve already got the face for it, so I bet something like that would really suit you!"

            show natsumi talking1 at left2
            voice audio.natsumi_v_compliment1a
            n "Good idea, Keitaro. Maybe I should go for a tuxedo… or better yet, something like a uniform!"
        "A costume that shows power and authority!":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_idea1
            k "Maybe a costume that shows power and authority, Natsumi!"

            show natsumi amazed1 at left2
            voice audio.natsumi_v_impressed2
            n "Exactly what I was thinking, Keitaro!"

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at right2
    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, yeah! Something mature-looking! "

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree5a
    n "Hmm, alright! Then that's exactly what I'll look for from Ms. Yuri's stash, Keitaro! Prepare to be impressed!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, Natsumi! I can’t wait!"

    show keitaro excited1 at right2
    voice audio.keitaro_v_rush2
    k "Come on! Let's go get in gear!"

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

    show keitaro_costume at left2
    show keitaro normal1 at left2
    with move

    show yoichi_costume at right2
    show yoichi annoyed3 at right2
    with dissolve

    voice audio.yoichi_v_annoyed5b2
    yi "Don’t. Say. A word."

    show keitaro compassion1 at left2
    voice audio.keitaro_v_aww1
    k "Aww, why not Yoichi? You look cute in that! It really suits you!"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_rage3
    yi "S-Shut up…"
    yi "At least now that crazy lady won’t come after me with those whips… *shiver*"

    show yoichi worry1 at right2
    voice audio.yoichi_v_cringe1b1
    yi "Geehhh... Just the thought of it creeps the hell out of me...!"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5c
    k "So, where is everyone else? I haven’t seen Hiro or Hunter yet…"

    show yoichi angry2 at right2
    voice audio.yoichi_v_apology1
    yi "Beats me. "

    show keitaro confused2 at left2
    voice audio.keitaro_v_unsure2
    k "Maybe they need some help with their costumes?"

    voice audio.hiro_v_hey2
    hi "Did somebody say help?!"

    show keitaro_costume at left
    show keitaro confused2 at left
    show yoichi_costume at center
    show yoichi angry2 at center
    with move

    show hiro_costume at right
    show hiro talking2 at right
    with dissolve

    voice audio.hiro_v_superhiro1c
    hi "Super Hiro! To the rescue!"
    hi "Is this monster wolf attacking this cute and innocent baseball player?"

    show hiro angry5 at right
    voice audio.hiro_v_confident2
    hi "Fear not! I will save you from the clutches of that foul beast!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh1
    k "Hahaha, you’re hilarious, Hiro! I wasn’t expecting a super hero costume!"

    show yoichi playful1 at center
    voice audio.yoichi_v_hiro8
    yi "Let me guess… you’re the Amazing Torch-head?"

    show hiro angry3 at right
    voice audio.hiro_v_disagree1
    hi "N-No! Weren’t you listening?!"

    show hiro confident2 at right
    voice audio.hiro_v_keitaro1
    hi "Keitaro, tell Wolfboy here who I’m dressing up as!"

    show keitaro excited2 at left
    voice audio.keitaro_v_oh3
    k "I know exactly where you got inspired from, Hiro! It’s Super Jirou!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh1
    k "We used to watch that cartoon all the time when we were little!"

    show hiro_costume at right
    show hiro talking2 at right
    voice audio.hiro_v_mykeitaro1
    hi "That’s my Keitaro! I knew you’d recognize it!"

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "I’m surprised Ms. Yuri had a Super Jirou costume in her stash!"

    show hiro grin1 at right
    voice audio.hiro_v_disagree3
    hi "Oh, she didn’t! I made the extra details myself from the extra materials!"

    show hiro talking2 at right
    voice audio.hiro_v_conjunction2
    hi "Anyway, come on! Let’s get some food already~ My mouth has been watering since I got in here!"

    play sound whistle
    show keitaro surprised2 at left
    voice audio.keitaro_v_surprised6
    k "H-Huh? What is that?"

    show keitaro_costume at p4_2
    show keitaro surprised2 at p4_2
    show yoichi_costume at p4_3
    show yoichi normal1 at p4_3
    show hiro_costume at p4_4
    show hiro surprised1 at p4_4
    with move

    show natsumi_costume at p4_1
    show natsumi angry1 at p4_1
    with dissolve

    voice audio.natsumi_v_annoyed1
    n "Freeze, citizen! You’re under arrest for being too adorable!"

    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_natsumi3
    k "Aww, Natsumi! That outfit is perfect for you!"
    k "You look so good in a police uniform! It’ll fit you around the camp too!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_laugh2
    n "Haha, thank you Keitaro! I’m trying to get in character too – I want to see if I can win whatever that special prize is that Ms. Yuri mentioned!"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Psh! An officer? That’s creative. "

    show natsumi confident1 at p4_1
    voice audio.natsumi_v_but4
    n "But I can be a canine trainer too! And you’ll be the guard dog, Yoichi!"

    show yoichi talking1 at p4_3
    voice audio.yoichi_v_what3
    yi "W-Wha…"

    show hiro laugh1 at p4_4
    voice audio.hiro_v_laugh2
    hi "Oh, burn! You got him good, Natsumi! Hahaha!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_gratitude2
    n "Why, thank you!"

    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh1
    k "Looks like Natsumi’s finally learned how to make a good comeback for Yoichi, huh? Haha! "

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "Tch, big deal! Let’s get some food already! I’ve been starving since I got here!"

    show hiro playful1 at p4_4
    voice audio.hiro_v_thinking1
    hi "Want me to go and get you a bone?!"

    show yoichi angry1 at p4_3
    voice audio.yoichi_v_rage1
    yi "Shut up, Torch-head!"

    show keitaro confused1 at p4_2
    voice audio.keitaro_v_wait2
    k "Wait just a minute… Aren’t we forgetting someone?"

    show natsumi confused1 at p4_1
    voice audio.natsumi_v_surprised2
    n "Oh, right – Hunter isn’t here yet! I wonder what’s taking him so long."

    show hiro awkward2 at p4_4
    voice audio.hiro_v_conjunction2a
    hi "Well… I thought I might have overheard Ms. Yuri in our bathroom…"
    hi "There were a lot of weird noises coming out from there…"

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "Umm… Should we go and check on him, then…?"

    show keitaro normal1 at p4_2
    voice audio.keitaro_v_sure2
    k "Sure thing!"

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
    yi "GAHAHAHAHAHAHA!!!"
    yi "W-What the hell is that?! Are you going to work in a strip club or something?! GAHAHAHAH!"

    show natsumi angry2 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi! That’s not nice! You just promised you wouldn’t laugh!"

    show yoichi laugh2 at p5_4
    voice audio.yoichi_v_happy4
    yi "C-Come on, Mr. Perfect… This isn’t fair… I-It’s just too funny!!"

    show hiro laugh2 at p5_3
    voice audio.hiro_v_laugh1
    hi "Hahahaha!!!"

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
    voice audio.hiro_v_impressed1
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

    show hunter_costume2 at p5_1
    show hunter smile1 at p5_1
    show hiro_costume at p5_2
    show hiro grin1 at p5_2
    show yoichi_costume at p5_3
    show yoichi talking2 at p5_3
    show natsumi_costume at p5_4
    show natsumi normal1 at p5_4
    show keitaro_costume at p5_5
    show keitaro normal1 at p5_5
    voice audio.yoichi_v_celebrate1
    yi "Hell, yeah! That food smells so good, I can’t wait to chow down!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_agree1
    hi "Oh, yeah! Look at how many guys are already lined up at the counter! Bro-Aiden must’ve cooked something extra special today!"

    show yoichi talking1 at p5_3
    voice audio.yoichi_v_goodbye1
    yi "Catch y'all later! I’m gonna eat a ton and then totally own in the party games later! "

    hide yoichi_costume
    hide yoichi talking1
    with dissolve

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "H-Hey! You better leave something for all of us, Wolfboy!"

    hide hiro_costume
    hide hiro angry1
    with dissolve

    show hunter sigh1 at p5_1
    voice audio.hunter_v_sigh5a1
    hu "*sigh* I’d better go and keep an eye out for those two before they make a mess…"

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_sure1
    k "Sure thing, Hunter! We’ll be just here!"

    hide hunter_costume2
    hide hunter sigh1
    with dissolve

    show natsumi_costume at left2
    show natsumi normal1 at left2
    show keitaro_costume at right2
    show keitaro smile2 at right2
    with move

    voice audio.keitaro_v_laugh4
    k "This really brings back memories, doesn’t it, Natsumi?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_surprised4d
    n "Ah, you mean the welcome party, Keitaro?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah! It’s like my first day here! Everyone is having fun, eating good food, and just enjoying each other’s company."

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha, I guess it is kind of like that. It’s really nice."

    show natsumi_costume at center
    show natsumi normal1 at center
    show keitaro_costume at right
    show keitaro normal1 at right
    with move

    show seto_costume at left
    show seto talking3 at left
    with dissolve

    voice audio.seto_v_greeting1b
    s "Hey, guys! Enjoying the party?"

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed2
    k "Oh wow! Is that you, Seto?!"

    show seto smile1 at left
    voice audio.seto_v_agree1d
    s "Yup! Like my costume?"

    show natsumi talking1 at center
    voice audio.natsumi_v_impressed1
    n "Yeah, it looks really cool! What are you supposed to be?"

    show seto confident2 at left
    voice audio.seto_v_laugh2a
    s "Oh, I’m a cyber-cat! It’s not really a character, but it’s pretty trendy online!"
    s "I even used to cosplay too, so I’m used to dressing up like this."

    show keitaro confused1 at right
    voice audio.keitaro_v_thinking3
    k "What’s a cosplay?"

    show seto annoyed3 at left
    voice audio.seto_v_doubt2d
    s "Seriously?! You don’t know what cosplaying is?! "

    show natsumi thinking1 at center
    voice audio.natsumi_v_thinking2a
    n "I think I’ve heard about that before. Isn’t that where you dress up as different fictional characters?"

    show seto talking3 at left
    voice audio.seto_v_agree2c
    s "That’s right! It’s super fun!"

    show seto confused2 at left
    voice audio.seto_v_natsumi3
    s "Have you ever cosplayed, Natsumi?"

    show natsumi talking2 at center
    voice audio.natsumi_v_unsure1
    n "Well, not really, but I’ve always wanted to!"
    n "I’d say this costume party is kind of a good start to it, though."

    show seto laugh1 at left
    voice audio.seto_v_idea1
    s "Oh, well you should totally come with me to an anime convention this winter!"
    s "You can both try cosplaying there with me!"

    show seto talking1 at left
    s "I mean, you two already have the looks! All you guys need are the costumes!"

    show seto laugh2 at left
    voice audio.seto_v_laugh2a
    s "Luckily, I know just the kinds that’ll suit you guys really well! I could make them for you if you’d like! "

    show keitaro excited1 at right
    voice audio.keitaro_v_oh3
    k "Oh! That sounds like fun. I’ve never been to a convention before!"

    show seto talking3 at left
    voice audio.seto_v_agree4d
    s "Alright! I’ll give you guys the info after camp!"

    show seto_costume at p4_2
    show seto normal1 at p4_2
    show natsumi_costume at p4_3
    show natsumi normal1 at p4_3
    show keitaro_costume at p4_4
    show keitaro normal1 at p4_4
    with move

    show felix_costume at p4_1
    show felix talking2 at p4_1
    with dissolve

    voice audio.felix_v_seto7
    f "Seto! Where have you been? I’ve been looking all over for you!"
    f "You asked me to get dressed and then just ran off!"

    show seto talking2 at p4_2
    voice audio.seto_v_apology1c
    s "Oh, sorry Felix! I just thought I’d go ahead and just take a peek at the party first!"

    show keitaro compassion3 at p4_4
    voice audio.keitaro_v_aww1
    k "Aww, Felix! You look so cute in your little sailor uniform!"

    show felix talking3 at p4_1
    voice audio.felix_v_gratitude2c
    f "Thanks… Ms. Yuri kind of made me wear this. She said it matched my hair and eyes."

    show natsumi smile1 at p4_3
    voice audio.natsumi_v_ithinkso2
    n "It does look adorable on you! Ms. Yuri really does have an eye for clothes that suit all of us!"

    show keitaro confused2 at p4_4
    voice audio.keitaro_v_conjunction1c
    k "I have been a little curious, though, Felix… What have you been up to these last few days?"
    k "I didn’t see you around much during the last few days of the fundraiser."

    show felix talking6 at p4_1
    voice audio.felix_v_conjunction2a
    f "Oh, well I went and spoke to my family on the phone. They were asking how the camp had been these past few days."
    f "I mentioned what you told me about the state of the camp, and I guess my father decided that he would-"

    show seto surprised2 at p4_2
    voice audio.seto_v_felix4
    s "Oh, Felix. I almost forgot! We haven’t gotten anything to eat yet tonight!"

    show felix surprised1 at p4_1
    voice audio.felix_v_agree1a
    f "Ah, that’s right, Seto! We should get some food before it runs out!"

    show seto talking3 at p4_2
    voice audio.seto_v_goodbye2b
    s "Take care, you two! Felix and I will just be getting some dinner if you need us. "

    show keitaro talking1 at p4_4
    voice audio.keitaro_v_goodbye3
    k "Bye, then! See you soon!"

    hide seto_costume
    hide seto talking3
    hide felix_costume
    hide felix surprised1
    with dissolve

    show natsumi_costume at left
    show natsumi normal1 at left
    show keitaro_costume at center
    show keitaro normal1 at center
    with move

    show taiga3_costume at right
    show taiga talking4 at right
    with dissolve

    voice audio.taiga2_v_greeting2a
    t "Hey there, Natsumi and Keitaro!"

    show keitaro talking1 at center
    voice audio.keitaro_v_taiga2
    k "Hi, Taiga! Wow, that costume looks really good on you!"

    show taiga compassion2 at right
    voice audio.taiga2_v_doubt1b
    t "Hehe, you think so? I used one of the costumes Ms. Yuri had, but I painted the tattoos myself!"
    t "I just thought they would look cool with the costume, so I really put in the effort!"

    show natsumi talking1 at left
    voice audio.natsumi_v_yeah1
    n "Yeah, you look really cool, Taiga! Those tattoos look so detailed!"

    show natsumi_costume at p4_1
    show natsumi normal1 at p4_1
    show keitaro_costume at p4_2
    show keitaro normal1 at p4_2
    show taiga3_costume at p4_3
    show taiga compassion2 at p4_3
    with move

    show eduard_costume at p4_4
    show eduard talking1 at p4_4
    with dissolve

    voice audio.eduard_v_question3
    e "Hellloooooo, guys! O. M. G. Am I the only one who thinks it’s too hot in here?"
    e "I’m like, sweating bullets over here!"

    show eduard relief4 at p4_4
    voice audio.eduard_v_boastful3
    e "But maybe it’s all worth it! How do I look? This is a very different style from my repertoire, after all~"

    show keitaro confused2 at p4_2
    voice audio.keitaro_v_thinking3
    k "…Who are you?"

    show eduard angry2 at p4_4
    voice audio.eduard_v_omg2
    e "It’s me! Eduard! "
    e "Sheesh! I just styled my hair a little differently, and you couldn’t even recognize me!"

    show taiga laugh3 at p4_3
    voice audio.taiga2_v_laugh2b
    t "Haha, no frikking way! Is that really you, Eduard?!"
    t "Damn, I almost didn’t recognize you with that hairdo! You look amazing!"

    show eduard compassion4 at p4_4
    voice audio.eduard_v_compassion1b
    e "Awww, Taiga~ You’re just the sweetest! "

    show natsumi amazed1 at p4_1
    voice audio.natsumi_v_impressed2
    n "Wow, I couldn’t even tell it was Eduard either… "

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree3
    k "Taiga’s right! That hairstyle really suits you! "

    show eduard laugh6 at p4_4
    voice audio.eduard_v_doubt3
    e "Really? You both like it that much, huh~?"
    e "Interesting… Maybe I should consider keeping this hairdo."

    show natsumi_costume at p5_1
    show natsumi normal1 at p5_1
    show keitaro_costume at p5_2
    show keitaro surprised2 at p5_2
    show taiga3_costume at p5_3
    show taiga laugh3 at p5_3
    show eduard_costume at p5_4
    show eduard laugh6 at p5_4
    with move

    show lee_costume at p5_5
    show lee sigh2 at p5_5
    with dissolve

    voice audio.lee_v_breath1
    l "*huff huff* Ed… I told you… to slow down…"

    show eduard angry5 at p5_4
    voice audio.eduard_v_lee2
    e "Lee! I told you to change into something more comfortable and easy to move in, you know!"

    show lee talking1 at p5_5
    voice audio.lee_v_excited1b2
    l "B-But this outfit is quite exciting! It makes me feel commanding and powerful!"

    show eduard annoyed1 at p5_4
    voice audio.eduard_v_thinking2b
    e "Umm, how is an oversized trashcan supposed to make you feel commanding?"

    show lee angry1 at p5_5
    voice audio.lee_v_unsure2
    l "Excuse you! For your information, I am a level 90 Holy Paladin!"
    l "I bear the Axe of Forseti, which I used to slay the mighty Jörmungandr and save the Old Sage of the Wreck!"

    show lee confident4 at p5_5
    voice audio.lee_v_scheming3a
    l "This armor is a Defense + 99 Chainmail, which was enchanted by the Legendary Oracles themselves!"
    l "Armor and weapons like this could only be entrusted to me, the greatest hero in all the known kingdoms!"

    show eduard annoyed3 at p5_4
    voice audio.eduard_v_sarcastic1
    e "Yeahhhh… Still looks like an oversized trashcan."

    show lee angry2 at p5_5
    voice audio.lee_v_disagree3c
    l "It totally does not! "

    show taiga confused1 at p5_3
    voice audio.taiga_v_lee1
    t "Err, Lee… Aren’t you gonna have trouble holding all of those props?"

    show lee confident1 at p5_5
    voice audio.lee_v_compassion2a
    l "T-The weight of this armor is no match for the profuse amount of stamina that I’ve invested in my stats!"

    show lee panic1 at p5_5
    voice audio.lee_v_pain5
    l "Gaahh!"

    hide lee_costume
    hide lee panic1
    with moveoutbottom

    show eduard angry5 at p5_4
    voice audio.eduard_v_lee2
    e "Ugh! I told you not to wear all of that, Lee! It’s too much!"

    voice audio.lee_v_pain4
    l "T-The Level 90 Holy Paladin… requires your immediate assistance…"

    show eduard sigh2 at p5_4
    voice audio.eduard_v_sigh1
    e "*sigh* Alright, fineeeee…. I’ll help you get rid of some of that dead weight. Come on…"

    hide eduard_costume
    hide eduard sigh2
    with dissolve

    show natsumi_costume at left
    show natsumi normal1 at left
    show keitaro_costume at center
    show keitaro surprised2 at center
    show taiga3_costume at right
    show taiga laugh1 at right
    with move

    voice audio.taiga2_v_laugh2a
    t "Hehe, those two really know how to make sure things are never boring around here."

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh2
    k "Haha, yeah. It’s really fun to see you guys have made up now."

    show taiga talking4 at right
    voice audio.taiga2_v_conjunction1a
    t "Actually… I’m just surprised we’re having a normal conversation like this."
    t "I still can’t get over the fact that you guys forgave me after everything…"

    show natsumi compassion1 at left
    voice audio.natsumi_v_agree8d
    n "I never imagined things would turn out like this either. I guess it’s all thanks to Keitaro bringing us together."

    show taiga laugh1 at right
    voice audio.taiga2_v_laugh1a
    t "Haha well, you helped out a ton too, Natsumi! If it weren’t for you, I’d never have been able to fix Keitaro’s journal or be friends with anyone right now."
    t "I’d probably still be sulking alone in my cabin, haha! Or worse, kicked out!"

    show keitaro talking2 at center
    voice audio.keitaro_v_well1
    k "You know I wouldn’t let that happen, Taiga."

    show taiga laugh1 at right
    voice audio.taiga2_v_conjunction2b
    t "Anyway, why don't you two go and grab something to eat already before we all get mushy here? Haha!"

    voice audio.keitaro_v_surprised10
    k "Oh yeah. I guess the line has gotten pretty long…"

    show keitaro talking1 at center
    voice audio.keitaro_v_natsumi2
    k "Natsumi, I’ll go get us some food and you can save a table again for all of us!"

    show natsumi talking1 at left
    voice audio.natsumi_v_agree5a
    n "Sure thing, Keitaro!"

    hide keitaro_costume
    hide keitaro talking1
    with dissolve

    show natsumi_costume at left2
    show natsumi awkward1 at left2
    show taiga3_costume at right2
    show taiga awkward1 at right2
    with move

    n "..."
    t "..."

    n "{i}(It’s still kind of awkward being around Taiga even though we’ve already settled everything with him…){/i}"
    n "{i}(Maybe I should say something to break the ice…){/i}"

    show natsumi laugh2 at left2
    voice audio.natsumi_v_laugh2
    n "It’s really nice that we finally get to enjoy a party as friends, huh?"

    show taiga compassion2 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah! It’s so nice not having to deal with my old, angry self anymore. "

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh4d
    n "Hehe…"

    show taiga thinking3 at right2
    voice audio.taiga2_v_thinking1a
    t "So…"

    show taiga compassion2 at right2
    voice audio.taiga2_v_conjunction3a
    t "Haha, I guess neither of us are used to just talking with each other alone, huh?"

    show natsumi awkward1 at left2
    voice audio.natsumi_v_thinking2b
    n "W-Well, I umm…."

    show taiga talking6 at right2
    voice audio.taiga2_v_compassion3a
    t "It’s alright! I know it takes some getting used to – And I’m not completely used to it yet either."
    t "This is how I was when I first joined Camp Buddy, though. I wish there would have been more open-minded campers back then too."

    show natsumi sad2 at left2
    voice audio.natsumi_v_i2
    n "I apologize I wasn’t there when you needed me last year, Taiga. I just realized how different I really was back then."

    show taiga confused2 at right2
    voice audio.taiga_v_thinking2b
    t "What do you mean, Natsumi?"

    show natsumi thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "I’m not really sure myself, but a lot has changed about me ever since I met Keitaro. Things have come a long way because of him."

    show taiga compassion1 at right2
    voice audio.taiga2_v_response3a
    t "I can understand that. Before Keitaro spoke to me that night I burned his journal – I didn’t even know how things were gonna turn out for me."
    t "I was so lost… until he gave me every chance he could just so I would see things clearly. He helped me understand myself and really changed me for the better."

    show taiga confused1 at right2
    voice audio.taiga_v_natsumi7
    t "Isn’t it the same way with you, Natsumi?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree3a
    n "I think you’re right, Taiga."

    show taiga laugh3 at right2
    voice audio.taiga2_v_laugh1a
    t "Haha…. I didn’t think I’d ever deserve another friend after everything I did."
    t "I’m so glad everything worked out between all of us!"

    show taiga grin3 at right2
    voice audio.taiga2_v_swear1a
    t "I swear, I’m not gonna screw up again!"

    show natsumi grin1 at left2
    voice audio.natsumi_v_dontworry1
    n "You don’t have to worry too much about that, Taiga. Just enjoy your time here with all of us from now on!"

    show taiga talking4 at right2
    voice audio.taiga_v_agree2b
    t "R-Right! Now, let me help get you guys a table!"

    hide natsumi_costume
    hide natsumi talking1
    hide taiga3_costume
    hide taiga talking4
    with dissolve

    show yoichi_costume at p6_1
    show yoichi normal1 at p6_1
    show hiro_costume at p6_2
    show hiro normal1 at p6_2
    show hunter_costume2 at p6_3
    show hunter normal1 at p6_3
    show keitaro_costume at p6_6
    show keitaro talking1 at p6_6
    with dissolve

    voice audio.keitaro_v_guys1d
    k "Hey, guys! The line’s looking pretty long, huh?"

    show hiro talking2 at p6_2
    voice audio.hiro_v_keitaro1
    hi "Oh hey, Keitaro~! Come here and cut in!"

    show keitaro confused2 at p6_6
    voice audio.keitaro_v_surprised7
    k "E-Eh? Are you sure that’s-"

    show yoichi confused1 at p6_1
    voice audio.yoichi_v_confused1
    yi "You wanna eat or not?! "

    show yoichi_costume at p4_1
    show yoichi normal1 at p4_1
    show hiro_costume at p4_2
    show hiro normal1 at p4_2
    show hunter_costume2 at p4_4
    show hunter normal1 at p4_4
    show keitaro_costume at p4_3
    show keitaro talking2 at p4_3
    with move

    voice audio.keitaro_v_gratitude3a
    k "T-Thanks, guys…"

    show yoichi annoyed4 at p4_1
    voice audio.yoichi_v_annoyed5b2
    yi "Ughhh… Why is this freaking line taking so long?! I’m starving already!"
    yi "I told you we should’ve just cut right at the front!"

    show hunter talking1 at p4_4
    voice audio.hunter_v_yoichi4
    hu "We don’t want to cause any trouble, Yoichi…"

    show yoichi angry3 at p4_1
    voice audio.yoichi_v_what1
    yi "But Frogboy here cut in with no problem! Why can’t we?!"

    show hiro angry1 at p4_2
    voice audio.hiro_v_annoyed2
    hi "Sheesh, calm down, Wolfboy! You’re acting like a wild dog again!"

    show hunter confused1 at p4_4
    voice audio.hunter_v_conjunction1c4
    hu "*sigh* Anyway, where’s Natsumi, Keitaro? It’s a little weird seeing you without him right now."

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh, I’m here to get us some food while he’s getting us all a table! "

    show hiro compassion3 at p4_2
    voice audio.hiro_v_aww1a
    hi "Aww~ Isn’t that sweet? You and Natsumi are on a real different level now, huh?"

    show yoichi grin1 at p4_1
    voice audio.yoichi_v_agree9a1
    yi "Yeah! You two are always so freaking obvious! "

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_confused1
    k "W-What are you guys talking about…?"

    show yoichi talking4 at p4_1
    voice audio.yoichi_v_confident5c2
    yi "I already told you before! I know you guys like to get it on when we’re not looking!"

    show keitaro panic1 at p4_3
    voice audio.keitaro_v_surprised1b
    k "Wahh…!!"

    show hunter worry1 at p4_4
    voice audio.hunter_v_keitaro1
    hu "I-I swear, Keitaro! I didn’t tell them anything!!"

    show hiro talking1 at p4_2
    voice audio.hiro_v_conjunction2a
    hi "You didn’t have to, Hunter."
    hi "I’ve known Keitaro since we were kids, and he’s only started acting like this ever since he got close to Natsumi."

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. You guys can hide it all you want, but my nose can always tell whenever you guys did it. You two reek of each other!"

    show hiro laugh2 at p4_2
    voice audio.hiro_v_laugh1
    hi "Haha! You don’t have to be shy about it though, Keitaro! It’s pretty normal to do that kind of stuff~"

    show hunter sigh1 at p4_4
    voice audio.hunter_v_sigh3
    hu "*sigh* I can’t believe we’re talking about this out here, and in front of the food too…"

    show hiro confused1 at p4_2
    voice audio.hiro_v_conjunction2b
    hi "I’ve been wanting to know, though! Just what are you and Natsumi right now? You guys just doin’ it for fun or what? "

    $ shuffle_menu()
    $ working = False
    menu:
        hi "I’ve been wanting to know, though! Just what are you and Natsumi right now? You guys just doin’ it for fun or what?{fast} "
        "Friends with benefits.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro sigh2 at p4_3
            voice audio.keitaro_v_sigh5
            k "*sigh* I guess there’s no use hiding this from you guys at this point…"

            show keitaro thinking2 at p4_3
            voice audio.keitaro_v_well2
            k "I don’t know how to say it, but… I think we’re ‘friends with benefits’?"

            show hiro confused3 at p4_2
            voice audio.hiro_v_question3
            hi "Hmm? Are you sure, Keitaro?"

            show yoichi annoyed1 at p4_1
            voice audio.yoichi_v_rush4c
            yi "Just say it! You two are fuck buddies!"

            hide keitaro_costume
            hide keitaro sigh2
            show keitaro_costume at p4_3
            show keitaro panic1 at p4_3
            voice audio.keitaro_v_denial4
            k "Gah! It’s not like that, though...! I really don’t know what I’m talking about either!"

            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "So! Tell me, Keitaro! Who gives it and who takes it?"
        "You could say that.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro sigh2 at p4_3
            voice audio.keitaro_v_sigh1
            k "*sigh* I guess there’s no use hiding this from you guys at this point…"

            show keitaro thinking2 at p4_3
            voice audio.keitaro_v_well2
            k "You could say Natsumi and I are doing it together… But it’s not like we do it all the time!"

            show yoichi playful3 at p4_1
            voice audio.yoichi_v_hah1
            yi "Aha! I knew it! You’re Mr. Perfect’s boy toy!"

            hide keitaro_costume
            hide keitaro sigh2
            show keitaro_costume at p4_3
            show keitaro panic1 at p4_3
            voice audio.keitaro_v_surprised1d
            k "WAH!"

            show hiro laugh2 at p4_2
            voice audio.hiro_v_laugh1
            hi "Hahahaha!! Stupid Wolfboy! Don’t say that out loud!"

            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "But tell me, Keitaro! Who gives it and who takes it?"
        "It's more than just that...":
            $ working = True
            $ score_natsumi += 2
            show keitaro sigh2 at p4_3
            voice audio.keitaro_v_sigh1
            k "*sigh* I guess there’s no use hiding this from you guys at this point…"

            show keitaro thinking2 at p4_3
            voice audio.keitaro_v_but1
            k "But it’s a lot more than just that, Hiro…"

            show hiro grin1 at p4_2
            voice audio.hiro_v_confident3a
            hi "Gah! I knew it~! My best friend’s all grown up now~!"

            show yoichi annoyed1 at p4_1
            voice audio.yoichi_v_annoyed2
            yi "Psh! I bet you’re jealous 'cuz you’re not getting any, Torch-head!"

            show hiro angry1 at p4_2
            voice audio.hiro_v_shush1
            hi "Shut up, Wolfboy! I’m not talking to you!"

            hide keitaro_costume
            hide keitaro sigh2
            show keitaro_costume at p4_3
            show keitaro awkward1 at p4_3
            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "So, tell me, Keitaro! Who gives it and who takes it?"
        "We're dating, I guess...":
            $ working = True
            $ score_natsumi += 2
            show keitaro sigh2 at p4_3
            voice audio.keitaro_v_sigh1
            k "*sigh* I guess there’s no use on hiding things from you guys at this point…"

            show keitaro confused1 at p4_3
            voice audio.keitaro_v_well1
            k "I’m not sure if I’m right about this… But I guess I could say that we’re… dating?"

            show hiro talking1 at p4_2

            hi "Gah! I knew it~! My best friend’s all grown up now~!"

            show yoichi playful3 at p4_1
            voice audio.yoichi_v_nyeh1c1
            yi "Pfft! You mean mating! You two just keep doing it whenever you get the chance! For all we know, you guys always get it on once the lights are off every night!"

            hide keitaro_costume
            hide keitaro sigh2
            show keitaro_costume at p4_3
            show keitaro panic1 at p4_3
            voice audio.keitaro_v_surprised1d
            k "WAH!"

            show hiro laugh2 at p4_2
            voice audio.hiro_v_laugh1
            hi "Hahahaha!! Stupid, Wolfboy! Don’t say that out loud!"

            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "But tell me, Keitaro! Who gives it and who takes it?"

    show yoichi playful1 at p4_1
    voice audio.yoichi_v_sarcastic1
    yi "Duh! Frogboy here is a total bottom! As lame as Mr. Perfect is, he’s got a freaking meter stick for a dick that’d be crazy not to use!"

    show keitaro angry1 at p4_3
    voice audio.keitaro_v_yoichi7
    k "Y-YOICHI..!!!" with vpunch

    show hunter worry1 at p4_4
    voice audio.hunter_v_angry5b
    hu "Come on, guys… Let’s not pressure Keitaro about this. It’s too embarrassing for anyone to answer stuff like this."

    show hiro sigh1 at p4_2
    voice audio.hiro_v_sigh1
    hi "*sigh* Guess you’re right. I just couldn’t help it; I’ve been curious about them this whole time!"

    show hiro talking1 at p4_2

    hi "I have to know this stuff about my best friend, you know!"

    show keitaro awkward1 at p4_3
    voice audio.keitaro_v_conjunction1a
    k "A-Anyway! The line’s moving now! Aren’t you guys hungry?!"

    show yoichi playful1 at p4_1
    voice audio.yoichi_v_hah1
    yi "Hehe, you’re lucky I’m starving today, Frogboy. ’Cuz you just gave me a ton of stuff to tease you and Mr. Perfect about. "

    show hiro angry1 at p4_2
    voice audio.hiro_v_yoichi1
    hi "Just move it, Wolfboy! People are gonna cut in if you don’t!"

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_agree8d2
    yi "Alright! Alright! Geez!"

    hide yoichi_costume
    hide yoichi angry1
    hide hiro_costume
    hide hiro angry1
    with dissolve

    show keitaro_costume at left2
    show keitaro sigh1 at left2
    show hunter_costume2 at right2
    show hunter sigh1 at right2
    with move

    voice audio.hunter_v_sigh5a2
    hu "*sigh* I’m really sorry about those two, Keitaro…"

    show keitaro shy1 at left2
    voice audio.keitaro_v_aww1
    k "Now, I’m embarrassed you guys know this much…"

    show hunter talking1 at right2
    voice audio.hunter_v_compassion1d
    hu "I-It’s okay…! You know we’ll always support you and Natsumi no matter what!"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_gratitude3b
    k "T-Thanks…"

    hide keitaro_costume
    hide keitaro compassion1
    show keitaro_costume at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway! I got some food now! I’ll just bring this over to Natsumi!"

    show hunter smile2 at right2
    voice audio.hunter_v_agree3a
    hu "Of course! Try to enjoy the party tonight, okay?"

    show keitaro smile1 at left2
    voice audio.keitaro_v_agree1
    k "Yeah…! You too!"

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
    play music greatest_memories_casual loop
    play bgsound messhall loop

    show natsumi_costume at left2
    show natsumi normal1 at left2
    show keitaro_costume at right2
    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Fwah! I ate so much again!"

    show natsumi laugh3 at left2
    voice audio.natsumi_v_laugh2
    n "Haha, it almost seems like Sir Aiden’s cooking is getting better and better!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, I don’t think anyone is too surprised by that, Natsumi."

    show natsumi confused1 at left2
    voice audio.natsumi_v_thinking3a
    n "Oh yeah, speaking of Sir Aiden, where is he? I haven’t seen him or any of the other scoutmasters yet…"

    show keitaro confused1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, I wonder what they’re wearing tonight too. I bet Ms. Yuri has all kinds of costumes in store for them!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, after seeing what she made Hunter wear, I’m a little scared for the other scoutmasters…"

    show natsumi compassion1 at left2
    voice audio.natsumi_v_aww1
    n "Aww, now I really wanna see what Scoutmaster Yoshi and Sir Goro are wearing!"
    n "They’re normally so serious. I bet whatever they’re in will be really fun~"

    show natsumi_costume at center
    show natsumi surprised1 at center
    show keitaro_costume at right
    show keitaro normal1 at right
    with move

    show naoto_costume at left
    show naoto talking1 at left
    with dissolve

    voice audio.naoto_v_greeting5a
    na "Attention, privates! "

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed1
    k "W-Whoa, Naoto!"

    show naoto laugh2 at left
    voice audio.naoto_v_laugh1a
    na "Haha, what do you guys think? Do I look good in my uniform~? "

    show natsumi talking1 at center
    voice audio.natsumi_v_yeah1
    n "Yeah, Naoto! That soldier outfit looks good on you."

    show naoto talking1 at left
    voice audio.naoto_v_lilbro1
    na "Haha well, being a police officer really suits you too, li’l bro. "
    na "But… a soldier from the military has bigger guns, if you know what I mean~"

    show naoto grin1 at left

    na "I have a loaded one right here in my pants! Wanna see?"

    hide keitaro_costume
    hide keitaro amazed1
    show keitaro_costume at right
    show keitaro panic1 at right
    voice audio.keitaro_v_surprised1b
    k "WAH!"

    show natsumi talking4 at center
    voice audio.natsumi_v_surprised2
    n "Oh, you mean that prop in your pocket? I’m surprised Ms. Yuri has so many costumes in the first place…!"

    show naoto talking1 at left
    voice audio.naoto_v_agree3a
    na "I know, right? I was actually only joking when I asked if she had this kind of gun for my uniform. I never thought she’d actually have a replica of it!"
    na "She’s got some really interesting hobbies, I gotta say!"

    show naoto talking4 at left
    voice audio.naoto_v_conjunction3b
    na "Oh, and speaking of props, Natsumi, I just noticed. Where are your handcuffs and gun?"

    show natsumi thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Hmm… I must’ve missed out on them when I got this costume from Ms. Yuri’s box."

    show naoto talking1 at left
    voice audio.naoto_v_rush1b
    na "Come on. You can’t be a police officer without those! Aren’t you even gonna try for “Best Costume” tonight?"

    show natsumi relief1 at center
    voice audio.natsumi_v_unsure1d
    n "Well… I really don’t plan to compete for it. I just want to have fun tonight!"

    show naoto talking2 at left
    voice audio.naoto_v_doubt1b
    na "Haha, really? You’ve been surprising me lately, Natsumi!"

    show naoto talking1 at left
    voice audio.naoto_v_conjunction3a
    na "Anyway! I’ve been watching over the party, and I’ve noticed the food has officially run out."
    na "Plus, there aren’t any programs being held yet, so everyone’s pretty much just wandering around."

    show naoto thinking2 at left
    voice audio.naoto_v_thinking2a
    na "I can’t just leave this party without supervision, so can I ask you two to call in the scoutmasters for me?"
    na "I believe they’re still changing in the scoutmaster’s office. Although, they sure are taking their time in there…"

    show natsumi talking1 at center
    voice audio.natsumi_v_agree2a
    n "Ah! Sure thing, Naoto!"

    show naoto talking1 at left
    voice audio.naoto_v_gratitude1c
    na "Thanks! I’ll try to cover here for now!"

    show keitaro talking1 at right
    voice audio.keitaro_v_rush2
    k "Alright! Let’s go, Natsumi!"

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
    play music greatest_memories_casual loop
    play bgsound night loop

    show goro_camp at p4_1
    show goro normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show aiden_camp at p4_3
    show aiden normal1 at p4_3
    show yuri_costume at p4_4
    show yuri talking1 at p4_4
    voice audio.yuri_v_rush1
    yu "Come on, guys! Hurry up already!"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_yuri2
    yo "Are you sure about this, Yuri…?"

    show aiden talking2 at p4_3
    voice audio.aiden_v_happy2
    a "Yeah… I don’t even know how to wear this one you got for me!"

    show goro talking1 at p4_1
    voice audio.goro_v_yuri4
    g "Yuri dear, is all this really necessary? Can’t we just attend the party in our uniforms?"

    show yuri talking3 at p4_4
    voice audio.yuri_v_conjunction5d1
    yu "It’s a costume party! Just put them on and be happy you even have something like this to wear!"

    play sound doorknock
    show goro_camp at p6_1
    show goro normal1 at p6_1
    show yoshinori_camp at p6_2
    show yoshinori normal1 at p6_2
    show aiden_camp at p6_3
    show aiden normal1 at p6_3
    show yuri_costume at p6_4
    show yuri normal1 at p6_4
    with move

    show keitaro_costume at p6_5
    show keitaro confused1 at p6_5
    show natsumi_costume at p6_6
    show natsumi normal1 at p6_6
    with dissolve

    voice audio.keitaro_v_thinking2
    k "Excuse me. Is anyone here?"

    show keitaro talking2 at p6_5
    voice audio.keitaro_v_greeting7a
    k "Good evening, scoutmasters!"

    show yuri talking1 at p6_4
    voice audio.yuri_v_greeting1
    yu "Ah hello there, boys! Looking good in those costumes!"
    yu "We’re so sorry about the delay – I was just making sure your scoutmasters were in costume as well~"

    show yuri thinking1 at p6_4
    voice audio.yuri_v_thinking2
    yu "What can I do for you two?"

    show natsumi awkward1 at p6_6
    voice audio.natsumi_v_thinking2a
    n "Umm… I don’t mean to bother you, Ms. Yuri, but… We need some help at the mess hall. "
    n "We just ran out of food at the party and the scouts are a little… disorganized."

    show yoshinori confused3 at p6_2
    voice audio.yoshinori_v_confused1
    yo "What? How did that happen? "

    show yuri angry3 at p6_4
    voice audio.yuri_v_angry2
    yu "Well, what did you expect?! You guys are taking forever to get dressed!"

    show goro talking1 at p6_1
    voice audio.goro_v_apology2a
    g "I’m heading there now. I’m sorry, Yuri. But these ridiculous costumes can wait."

    show yuri talking5 at p6_4
    voice audio.yuri_v_insult2
    yu "Oh, no you don’t, Dad! Bring these costumes to the mess hall and change there instead."

    show yoshinori talking2 at p6_2
    voice audio.yoshinori_v_yuri2
    yo "B-But, Yuri!"

    play sound whipcrack
    show yuri angry1 at p6_4
    voice audio.yuri_v_rush1
    yu "Come on! Move it! Don’t make me crack this whip on you!"

    show yoshinori surprised1 at p6_2
    show goro surprised1 at p6_1
    show aiden surprised1 at p6_3
    voice audio.aiden_v_surprised2a
    a "Crap, she’s angry! R-Run! "

    hide aiden_camp
    hide aiden surprised1
    hide yoshinori_camp
    hide yoshinori surprised1
    hide goro_camp
    hide goro surprised1
    with moveoutright

    hide yuri_costume
    hide yuri talking1
    with moveoutright

    play sound slamdoor2

    show keitaro_costume at left2
    show keitaro normal1 at left2
    show natsumi_costume at right2
    show natsumi awkward1 at right2
    with move

    voice audio.natsumi_v_thinking2b
    n "O-Okay…?"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Looks like Ms. Yuri was serious about everyone being in costume. "

    show natsumi compassion5 at right2
    voice audio.natsumi_v_iguess
    n "Haha! Well, I can’t say I expect anything less by now."

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway, since we’re here in the office…"

    show natsumi_costume at right
    show natsumi normal1 at right
    with move

    play sound clinking
    show keitaro confused1 at left2
    k "...?"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree5a
    n "Ah! Found it!"

    show natsumi_costume at right2
    show natsumi normal1 at right2
    with move

    show keitaro confused2 at left2
    voice audio.keitaro_v_surprised6
    k "What is it?"

    show natsumi talking4 at right2
    voice audio.natsumi_v_surprised2
    n "Oh, the gun and handcuffs… for my costume."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh7
    k "Haha! You really took Naoto seriously, huh?"

    show natsumi grin3 at right2
    voice audio.natsumi_v_unsure1d
    n "Well, I thought it’d be nice to complete the outfit! This way, Ms. Yuri will see how much effort we put into this event!"

    show keitaro normal1 at left2
    voice audio.keitaro_v_agree5a
    k "Haha, alright, alright."

    show natsumi talking2 at right2
    voice audio.natsumi_v_rush3
    n "Now, let’s head back to the mess hall. They might start some announcements soon."

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, we don’t want to miss out on that!"

    show natsumi_costume at p5_4
    show natsumi confused1 at p5_4
    show keitaro_costume at p5_5
    show keitaro confused1 at p5_5
    with move

    play sound lockeddoor1
    k "..."

    show keitaro worry1 at p5_5
    voice audio.keitaro_v_worry2b
    k "Uh-oh…"

    show natsumi confused2 at p5_4
    voice audio.natsumi_v_keitaro4
    n "What’s wrong, Keitaro?"

    show keitaro sad1 at p5_5
    voice audio.keitaro_v_question4
    k "I… think we’re locked in."

    show natsumi surprised2 at p5_4
    voice audio.natsumi_v_question3a
    n "W-What?!"

    show natsumi_costume at p5_5
    show natsumi sad2 at p5_5
    show keitaro_costume at p5_4
    show keitaro thinking2 at p5_4
    with move

    play sound lockeddoor1
    voice audio.natsumi_v_worry4a
    n "Oh… no…"

    show keitaro sigh2 at p5_4
    voice audio.keitaro_v_sigh4
    k "How is this even possible…? How are we locked from the inside?"

    show natsumi worry2 at p5_5
    voice audio.natsumi_v_worry4c
    n "Ms. Yuri must’ve locked the deadbolt with her keys…"
    n "She was rushing on the way out… I guess she forgot we were still in here…"

    show keitaro confused3 at p5_4
    voice audio.keitaro_v_thinking2
    k "What are we gonna do? Everyone is at the mess hall…"

    show natsumi sad2 at p5_5
    voice audio.natsumi_v_agree8c
    n "Yeah… And I doubt they’ll be able to hear us over the loud music at the mess hall."

    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh4
    n "*sigh* So much for having fun tonight."

    show keitaro thinking2 at p5_4
    voice audio.keitaro_v_thinking5a
    k "H-How about the window over there? Didn’t you guys go through there when you took the photo from the office? "

    show natsumi sad2 at p5_5
    voice audio.natsumi_v_but2
    n "Yeah… but Scoutmaster Yoshi already had it fixed last week… "

    show natsumi thinking2 at p5_5
    voice audio.natsumi_v_thinking2a
    n "It looks like he had grilles installed to secure it as well. There’s no way we’ll fit through there now."

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_oh4
    k "Oh… Does that mean we just have to wait until someone comes looking for us?"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Keitaro. I’m sure someone will have noticed that we’re gone in a minute or so…"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_agree5a
    k "Alright! Let’s just wait for now then!"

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

    show natsumi_costume at left2
    show natsumi thinking1 at left2
    show keitaro_costume at right2
    show keitaro awkward1 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmm…"

    show keitaro sad2 at right2
    voice audio.keitaro_v_natsumi4
    k "Natsumi, it’s been half an hour… I don’t think anyone’s coming… "

    show natsumi shy3 at left2
    voice audio.natsumi_v_agree8a
    n "Yeah, at this rate, we might miss the whole party."
    n "I can’t believe nobody’s noticed we’ve been gone for this long."

    show keitaro sigh1 at right2
    voice audio.keitaro_v_sigh5
    k "*sigh* They might start thinking we’re just out somewhere fooling around again."

    show natsumi confused1 at left2
    voice audio.natsumi_v_question3b
    n "Eh? Who said that?"

    show keitaro worry1 at right2
    voice audio.keitaro_v_well1
    k "Well… I kinda talked with our friends earlier… It sounded like they knew what we’ve been doing all this time."

    show natsumi awkward1 at left2
    voice audio.natsumi_v_surprised2
    n "O-Oh… Does that mean our secret’s out…?"

    show keitaro compassion2 at right2
    voice audio.keitaro_v_unsure5b
    k "Y-Yeah, kinda."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_compassion11
    k "But that’s alright, I guess. I’m sure they won’t tell anybody! "

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha! I was thinking the same thing!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "We should really try to get back to them, though. I don’t want them to think we snuck out just to do ‘stuff’ together again… "
    k "And I’m kinda worried everyone’s partying too hard and forgot about us. "

    show natsumi thinking2 at left2
    voice audio.natsumi_v_thinking3a
    n "Hmm… What else can we do, Keitaro?"

    show keitaro confused1 at right2
    voice audio.keitaro_v_unsure1
    k "Maybe I can… umm… force the door down? Or break the locks at least…"

    show keitaro_costume at p5_5
    show keitaro angry1 at p5_5
    with move

    k "Okay… Here goes…"

    show keitaro_costume at p9_9
    show keitaro angry1 at p9_9
    with move

    show keitaro_costume at p5_5
    show keitaro angry4 at p5_5
    with move

    play sound doortackle
    voice audio.keitaro_v_annoyed3c
    k "GRH!" with vpunch

    show natsumi sad2 at left2
    voice audio.natsumi_v_keitaro9a
    n "Be careful, Keitaro."

    show keitaro_costume at p9_9
    show keitaro angry1 at p9_9
    with move

    show keitaro_costume at p5_5
    show keitaro pain1 at p5_5
    with move

    play sound doortackle
    voice audio.keitaro_v_pain2
    k "ARGH!!!" with vpunch

    show natsumi angry2 at left2
    voice audio.natsumi_v_keitaro7
    n "Ah! You’re hurting yourself, Keitaro!"

    show keitaro_costume at left2
    show keitaro sigh1 at left2
    show natsumi_costume at right2
    show natsumi worry1 at right2
    with move

    voice audio.keitaro_v_relief4
    k "Man, this door is really sturdy… I don’t think we can force it down, even with the two of us."
    k "…Not to mention that we'd probably get in trouble for breaking the door of the scoutmaster's office."

    show natsumi sad2 at right2
    voice audio.natsumi_v_sad1
    n "What I'm more worried about is you getting hurt if you keep throwing yourself at the door like that…"

    show natsumi thinking3 at right2
    voice audio.natsumi_v_conjunction8a
    n "So… maybe we can just enjoy our time here…?"

    show natsumi compassion2 at right2
    voice audio.natsumi_v_denial3b
    n "I mean… we’re stuck, but at least we’ve got each other’s company!"

    show keitaro compassion2 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah, I guess Ms. Yuri and the others will come back after they’re done over there, anyway."
    k "I'd rather spend the night with you than in any party!"

    show natsumi confident1 at right2
    voice audio.natsumi_v_unsure1d
    n "Well, I can be just as fun as a party, Keitaro."

    show keitaro confused2 at left2
    voice audio.keitaro_v_surprised6
    k "H-Huh…? What do you mean, Natsumi?"

    show natsumi angry3 at right2
    voice audio.natsumi_v_thinking3b
    n "Hmm... You were kinda rough on that door a while ago, and it looked like you were breaking into someone else's property."

    show natsumi playful1 at right2
    voice audio.natsumi_v_rage1
    n "And for that, I guess I’m gonna have to arrest you, Mr. Baseball Boy!"

    show keitaro grin1 at left2
    voice audio.keitaro_v_laugh6
    k "*giggles* Oh, no, Mr. Police Officer! Please don’t cuff me."

    show natsumi surprised3 at right2
    voice audio.natsumi_v_keitaro1a
    n "Ah, Keitaro, I’m just playing!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "I-I know Natsumi, I’m just playing along. Haha!"
    k "Are we really bored enough to be doing roleplay like this?"

    show natsumi talking4 at right2
    voice audio.natsumi_v_surprised1
    n "Oh, so that’s what it’s called! Sorry, Keitaro! I’m really new to this kind of thing!"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_conjunction2b
    k "But you started it… And it actually really suits you! Especially with the costume and everything…"

    show keitaro wink2 at left2
    voice audio.keitaro_v_laugh2
    k "I like a man in uniform."

    show natsumi laugh2 at right2
    voice audio.natsumi_v_doubt2
    n "O-Oh, really, Keitaro? Let me try that again then…!"

    show natsumi angry3 at right2
    n "Ahem…"

    show natsumi_costume at center
    show natsumi angry4 at center
    with move

    voice audio.natsumi_v_angry1a
    n "Put your hands behind your back! You’re under arrest for attempted damage to private property!"

    show natsumi confident1 at center
    n "Also, if being sexy was a crime, you'd be guilty as charged!"

    show natsumi confident1 at center
    voice audio.natsumi_v_annoyed3a
    n "I'm going to have to detain you for the night and make sure you learn your lesson!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "I'm going to have to detain you for the night and make sure you learn your lesson!{fast}"
        "Is that your baton I'm feeling down there?":
            $ working = True
            $ score_natsumi += 2
            show keitaro playful1 at left2
            voice audio.keitaro_v_oh3
            k "Is that your baton I'm feeling down there, Mr. Police Officer... or are you just happy to see me?"

            show natsumi playful1 at center
            voice audio.natsumi_v_unsure1b
            n "Hehe, well, if you cooperate I might just show you~"

            show keitaro wink1 at left2
            voice audio.keitaro_v_yessir1a
            k "Of course, sir. I'll do whatever you want!"
        "Are you gonna do a full-body inspection?":
            $ working = True
            $ score_natsumi +=1
            show keitaro playful1 at left2
            voice audio.keitaro_v_goro3
            k "A-Are you gonna do a full-body inspection on me, officer?"

            show natsumi playful1 at center
            voice audio.natsumi_v_iguaranteeit1
            n "That’s standard protocol. Violators like you should be thoroughly frisked for any objects of suspicion!"

            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed1
            k "W-Whoa, Natsumi… You got the hang of this way too fast…"

            show natsumi angry4 at center
            voice audio.natsumi_v_annoyed4c
            n "I will be asking you to cooperate if you don’t want any further charges pressed against you!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_yessir1a
            k "Y-Yes, sir...!"
        "Is there any way out of this, officer?":
            $ working = True
            show keitaro playful1 at left2
            voice audio.keitaro_v_thinking2
            k "Is there any way out of this, officer…?"

            show keitaro worry1 at left2
            k "I-I’ll do anything…! Just please don’t put me in jail!"

            show natsumi playful1 at center
            voice audio.natsumi_v_doubt4b
            n "Anything, huh? Hmm… You’re lucky I’m in a good mood today."
            n "I guess I can let you off with a warning… and a little extra service on top wouldn’t hurt anybody, would it?"

            show keitaro playful1 at left2
            voice audio.keitaro_v_yessir1a
            k "O-Of course, officer…! Since you’ve been working hard to protect, please let me serve you this time!"
        "You're a really bad cop, aren't you?":
            $ working = True
            $ score_natsumi -= 1
            show keitaro laugh1 at left2
            voice audio.keitaro_v_scheming1c
            k "Haha, you're a really 'bad cop,' aren't you?"

            show natsumi surprised1 at center
            voice audio.natsumi_v_surprised1
            n "O-Oh…! Am I making things awkward, Keitaro?"

            show keitaro panic2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, n-no…! It was just an expression, Natsumi. I’m sorry. Please continue…"

            show natsumi talking2 at center
            voice audio.natsumi_v_isee2
            n "Oh, I see! Alright then…!"

            show natsumi playful1 at center
            voice audio.natsumi_v_unsure1d
            n "Well... if you cooperate, I can show you I can be a really 'good' cop too."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)


    $ foreplay_bg = "office"
    $ character = "Natsumi"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day30_natsumi"
    $ foreplay_costume_char1 = "costume"
    $ foreplay_costume_char2 = "costume"
    jump foreplay

    label afterforeplay_day30_natsumi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        if minigame_success == True:
            k "{i}Natsumi and I couldn’t resist any longer. He quickly turned me around, pinning my body against the office desk… {/i}"
            k "{i}I heard a clicking sound behind me, as he took my hands together to cuff me. I heard his pants unzip and suddenly I knew what he was going to do.{/i}"

            scene cg black with fade
            $ location = location_office
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound night loop

            jump day30_natsumi_10
        else:
            jump day30_natsumiaftersx

    label day30_natsumiaftersx:
        scene cg black with fade
        k "{i}Once Natsumi uncuffed me, we scrambled to get everything clean as fast as we could…{/i}"
        k "{i}Luckily, we managed to wipe the evidence and get dressed before anyone came into the office…{/i}"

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
        play music greatest_memories_casual loop
        play bgsound night loop

        show keitaro_costume at left2
        show keitaro relief4 at left2
        show natsumi_costume at right2
        show natsumi relief4 at right2

        if minigame_success == True:
            voice audio.natsumi_v_relief2
            n "Whew… That felt so good, Keitaro… "

            show keitaro compassion3 at left2
            voice audio.keitaro_v_agree2
            k "Y-Yeah… You were really wild this time…"

            show natsumi compassion2 at right2
            voice audio.natsumi_v_laugh2
            n "I couldn’t help it. I had a really great time."

            show keitaro talking2 at left2
            voice audio.keitaro_v_well1
            k "W-Well, me too… I actually didn’t mind it. "

            show natsumi talking2 at right2
            voice audio.natsumi_v_conjunction2
            n "It’s been almost a week since we last did something like this, huh?"

            show keitaro compassion1 at left2
            voice audio.keitaro_v_agree4d
            k "Yeah, we’ve been so busy with the fundraising we barely had time to do this like we used to."

            show natsumi talking1 at right2
            voice audio.natsumi_v_unsure1b
            n "Well, it was worth the wait~ "

            show natsumi laugh1 at right2
            voice audio.natsumi_v_laugh1
            n "It’s a good thing no one came in here while we were doing that, huh?"
        else:
            voice audio.natsumi_v_relief2
            n "Whew… That was fun, Keitaro."

            show natsumi talking1 at right2
            voice audio.natsumi_v_unsure1
            n "It’s been almost a week since we last did something like this, huh?"

        play sound doorkey
        show natsumi surprised1 at right2
        show keitaro surprised1 at left2
        kna "...!"

        show natsumi_costume at p6_2
        show natsumi surprised1 at p6_2
        show keitaro_costume at p6_1
        show keitaro surprised1 at p6_1
        with move

        show yuri_costume at p6_3
        show yuri surprised1 at p6_3
        show hiro_costume at p6_4
        show hiro normal1 at p6_4
        show yoichi_costume at p6_5
        show yoichi normal1 at p6_5
        show hunter_costume2 at p6_6
        show hunter normal1 at p6_6
        with dissolve

        voice audio.yuri_v_surprised1b
        yu "Oh my goodness! There you are, you two!"

        show yuri sad2 at p6_3
        voice audio.yuri_v_apology2
        yu "I’m so terribly sorry! I completely forgot that you guys were still inside on my way out!"
        yu "Your scoutmasters were getting on my nerves so much, it completely slipped my mind!"

        show hiro sigh1 at p6_4
        voice audio.hiro_v_sigh3a
        hi "We got really worried when we noticed how long you guys have been gone…"

        show yoichi talking1 at p6_5
        voice audio.yoichi_v_agree9a1
        yi "Yeah, we thought you guys went to have a quickie again. But I guess not even you two are crazy enough to do it for this long!"

        show hunter compassion1 at p6_6
        voice audio.hunter_v_relief2
        hu "It’s a good thing we caught Ms. Yuri to ask where you guys were. And then she realized you two were left behind here!"

        show yuri worry1 at p6_3
        voice audio.yuri_v_apology3
        yu "I’m really sorry again you two…"

        show natsumi relief1 at p6_2
        voice audio.natsumi_v_itsalright1
        n "It’s okay, Ms. Yuri. We actually expected you guys to come and get us sooner or later."

        show yoichi confused1 at p6_5
        voice audio.yoichi_v_yuri1
        yi "Seriously, crazy lady. Just tell us. Did you lock these two inside on purpose, hoping something would happen?"

        show yuri talking4 at p6_3
        voice audio.yuri_v_disagree3d2
        yu "What, good heavens no! I’d never go that far!"
        yu "This was an honest-to-goodness mistake~"

        show natsumi talking1 at p6_2
        voice audio.natsumi_v_dontworry1
        n "It’s really alright, Ms. Yuri. Keitaro and I kept ourselves busy while we were in here."

        show yuri confused2 at p6_3
        voice audio.yuri_v_doubt1a3
        yu "B-Busy…?"

        show natsumi grin2 at p6_2
        voice audio.natsumi_v_agree3a
        n "Yes! We did a little roleplay with our costumes to kill some time! It was fun!"

        show yuri confused3 at p6_3
        voice audio.yuri_v_confused2
        yu "R-Role… play?! "

        show yoichi talking2 at p6_5
        voice audio.yoichi_v_question1c3
        yi "What? Did you two turn into some kind of wannabe actors or something? Just because y’all did one commercial doesn’t mean you gotta take it that far."

        show hunter confused2 at p6_6
        voice audio.hunter_v_thinking2
        hu "I-I think Natsumi’s talking about a different kind of roleplay, Yoichi…"

        show yuri fangirl2 at p6_3
        voice audio.yuri_v_telldetails1
        yu "C-Could… you show me… how exactly you guys “played” your roles…?"

        show hiro sigh3 at p6_4
        voice audio.hiro_v_sigh1
        hi "Oh, great. Not this again… "

        show yoichi annoyed1 at p6_5
        voice audio.yoichi_v_confident5c3
        yi "See what you did, Mr. Perfect?!"

        show keitaro talking2 at p6_1
        voice audio.keitaro_v_conjunction1a
        k "A-Anyway! We really wanna go back to the party now! R-Right, Natsumi?"

        show natsumi talking1 at p6_2
        voice audio.natsumi_v_agree3a
        n "Oh, yeah! We already missed out on a whole couple hours of the evening!"

        show yuri panic2 at p6_3
        voice audio.yuri_v_otp1
        yu "But what about the juicy scoop on my new potential OTP?! "

        show yoichi angry3 at p6_5
        voice audio.yoichi_v_annoyed5b2
        yi "UGH! No way! We’re going back there before the dominatrix here loses her shit!"

        show yoichi_costume at p9_1
        show yoichi angry1 at p9_1
        with move

        hide yoichi_costume
        hide yoichi angry1
        hide natsumi_costume
        hide natsumi talking1
        hide keitaro_costume
        hide keitaro talking2
        hide hunter_costume2
        hide hunter confused2
        hide hiro_costume
        hide hiro sigh3
        with moveoutright

        show yuri panic3 at p6_3
        voice audio.yuri_v_takenaway5
        yu "Nooooo! Don’t leave!!!"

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

        show hunter_costume2 at p5_1
        show hunter normal1 at p5_1
        show yoichi_costume at p5_2
        show yoichi relief2 at p5_2
        show hiro_costume at p5_3
        show hiro normal1 at p5_3
        show keitaro_costume at p5_4
        show keitaro normal1 at p5_4
        show natsumi_costume at p5_5
        show natsumi normal1 at p5_5
        voice audio.yoichi_v_relief4
        yi "Whew, we made it outta there alive."

        show hiro playful2 at p5_3
        voice audio.hiro_v_boastful3a
        hi "For once, you did the right thing, Wolfboy!"

        show keitaro talking1 at p5_4
        voice audio.keitaro_v_agree2
        k "Yeah… We all know how Ms. Yuri can be."

        show natsumi talking1 at p5_5
        voice audio.natsumi_v_gratitude2
        n "Thanks for looking for us, guys. I was starting to think Keitaro and I would be stuck there all night. "

        show hunter laugh1 at p5_1
        voice audio.hunter_v_laugh2
        hu "I’m just glad to see you two are alright. "

        show natsumi thinking1 at p5_5
        voice audio.natsumi_v_thinking3a
        n "So, what did we miss, you guys?"

        show yoichi annoyed1 at p5_2
        voice audio.yoichi_v_annoyed2
        yi "Psh. Just those lame costumes the scoutmasters had on."

        show natsumi surprised1 at p5_5
        voice audio.natsumi_v_surprised1
        n "Oh? I’m actually pretty curious to see what they put on! Ms. Yuri looked really excited at the office before we were locked in."

        show yoichi confident3 at p5_2
        voice audio.yoichi_v_hah1
        yi "Just see for yourself. Here comes Buttcheeks right now."

        show hunter_costume2 at p6_1
        show hunter normal1 at p6_1
        show yoichi_costume at p6_2
        show yoichi normal1 at p6_2
        show hiro_costume at p6_3
        show hiro normal1 at p6_3
        show keitaro_costume at p6_4
        show keitaro normal1 at p6_4
        show natsumi_costume at p6_5
        show natsumi normal1 at p6_5
        with move

        show aiden_costume at p6_6
        show aiden talking1 at p6_6
        with dissolve

        voice audio.aiden_v_greeting1
        a "Hello, boys~ Enjoying the party?"
        a "I heard what happened to you two a while ago! Sorry about that! "

        show aiden laugh1 at p6_6
        voice audio.aiden_v_laugh2
        a "You pretty much saw Yuri pushing us, and there was nothing we could do to stop her!"

        show natsumi talking1 at p6_5
        voice audio.natsumi_v_dontworry1
        n "It’s okay, sir! We understand! She did have a whip, after all. Haha!"

        show keitaro talking1 at p6_4
        voice audio.keitaro_v_aiden3
        k "By the way, Sir Aiden, that’s a really cool costume you have on!"

        show aiden playful4 at p6_6
        voice audio.aiden_v_impressed3a
        a "Oho~ You think so?"

        show aiden confused1 at p6_6
        voice audio.aiden_v_conjunction5b
        a "Yuri really insisted on me wearing this one since she said it fit my build. I think I’m supposed to be an ancient pharaoh or something."

        show aiden thinking1 at p6_6
        voice audio.aiden_v_thinking1
        a "Makes me really wonder where she got these costumes from…"

        show natsumi talking2 at p6_5
        voice audio.natsumi_v_thinking2a
        n "U-Uh… Sir? Now that I get a closer look at your costume…"

        show natsumi awkward1 at p6_5
        n "You’re not wearing any..."

        show keitaro panic1 at p6_4
        voice audio.keitaro_v_aiden5
        k "S-Sir Aiden, you’re not wearing any undies!"

        show aiden laugh2 at p6_6
        voice audio.aiden_v_oops1c
        a "Whoops! Guess I forgot to put any underwear on! My bad, hahaha!"

        show keitaro panic2 at p6_4
        voice audio.keitaro_v_aah2
        k "A-Ahh… And I think that cloth is see-through too…"

        show natsumi awkward3 at p6_5
        voice audio.natsumi_v_conjunction7
        n "Oh yeah! In fact, I can see a ring on there…!"

        show aiden laugh2 at p6_6
        voice audio.aiden_v_laugh1
        a "Haha! I didn’t know what this ring was for, so I just squeezed it on my thing here! "
        a "But you guys have some pretty rad costumes yourselves! "

        show aiden laugh1 at p6_6
        voice audio.aiden_v_natsumi9
        a "Especially Mr. Police Officer over here~! That look really suits you, Natsumi! You look all dashing and proper with that uniform on!"

        show natsumi relief1 at p6_5
        voice audio.natsumi_v_gratitude2
        n "A-Ah… thank you, Sir Aiden!"

        show hunter_costume2 at p7_1d
        show hunter normal1 at p7_1d
        show yoichi_costume at p7_2d
        show yoichi normal1 at p7_2d
        show hiro_costume at p7_3d
        show hiro normal1 at p7_3d
        show keitaro_costume at p7_4d
        show keitaro normal1 at p7_4d
        show natsumi_costume at p7_5d
        show natsumi normal1 at p7_5d
        show aiden_costume at p7_6d
        show aiden normal1 at p7_6d
        with move

        show yoshinori_costume at p7_7d
        show yoshinori talking1 at p7_7d
        with dissolve

        voice audio.yoshinori_v_greeting3b
        yo "Howdy, partner! Everyone havin' fun?"

        show yoichi annoyed1 at p7_2d
        voice audio.yoichi_v_annoyed5b2
        yi "Oh, god…"

        show natsumi amazed1 at p7_5d
        voice audio.natsumi_v_impressed2
        n "Wow! Scoutmaster Yoshi's a cowboy…!"

        show yoshinori laugh1 at p7_7d
        voice audio.yoshinori_v_laugh1
        yo "Haha! I guess this costume isn’t as bad as I thought. I was worried Yuri would make me wear something more embarrassing."

        show aiden laugh2 at p7_6d
        voice audio.aiden_v_laugh2
        a "Heh. You got off lucky. Just look at how little I've got to cover me."

        show keitaro amazed2 at p7_4d
        voice audio.keitaro_v_amazed2
        k "It really suits you though, Scoutmaster Yoshi! I’ve never seen you look so stylish before~"

        show yoichi angry2 at p7_2d
        voice audio.yoichi_v_yoshinori5a
        yi "You’re actually taking your nickname on for real now, huh Sheriff Brokeback?"

        show yoshinori angry6 at p7_7d
        voice audio.yoshinori_v_yoichi1
        yo "Y-Yoichi! Aiden told me which movie that nickname was from by the way!"

        show yoshinori sigh2 at p7_7d
        voice audio.yoshinori_v_request4a1
        yo "P-Please stop calling me that…"

        show yoichi laugh3 at p7_2d
        voice audio.yoichi_v_happy2
        yi "HAHAHA! And what are you gonna do to stop me, huh?"

        show natsumi talking1 at p7_5d
        voice audio.natsumi_v_yoshinori1
        n "I really like your outfit though, Scoutmaster Yoshi!"
        n "It’s like we’re both people of authority!"

        show yoichi annoyed4 at p7_2d
        voice audio.yoichi_v_annoyed5b2
        yi "Ugh, might as well call you both the Fun Police. Is there anything Mr. Perfect doesn’t like?"

        show hunter smile1 at p7_1d
        voice audio.hunter_v_conjunction4d3
        hu "Well, Natsumi does dislike being late…"

        show natsumi talking2 at p7_5d
        voice audio.natsumi_v_agree3a
        n "Yeah! Or things being unwashed for too long, or failing in activities, or getting sick…!"

        show yoichi sigh1 at p7_2d
        voice audio.yoichi_v_sigh1
        yi "Ugh, that wasn’t a real question, you lame-os!"

        show yoshinori laugh2 at p7_7d
        voice audio.yoshinori_v_laugh1
        yo "It’s great to see you boys enjoying this party so much! We originally planned just a normal feast, but Yuri was insistent on turning it into a costume party."
        yo "She really went all out, getting these costumes for us! It’s so fun seeing everyone dressed up like this~"

        show aiden laugh2 at p7_6d
        voice audio.aiden_v_laugh1
        a "Haha, it’s been so long since I’ve seen you have fun like this, Yoshi!"

        show yoshinori confused3 at p7_7d
        voice audio.yoshinori_v_confused4a
        yo "Huh? What do you mean, Aiden? I’m always having fun!"

        show aiden pout2 at p7_6d
        voice audio.aiden_v_disagree2
        a "No way! You’re always super stressed out and worried about everything!"

        show keitaro talking2 at p7_4d
        voice audio.keitaro_v_agree1
        k "Sir Aiden is right, Scoutmaster Yoshi. You should take a break every once in a while and have fun with us like this!"

        show yoshinori sad2 at p7_7d
        voice audio.yoshinori_v_compassion4a
        yo "Aww, did I really come off that stressed to everyone? I guess I was just so worried about the camp…"

        show hiro laugh2 at p7_3d
        voice audio.hiro_v_laugh2
        hi "Haha! Guess we know where Natsumi gets it from!"

        show natsumi talking3 at p7_5d
        voice audio.natsumi_v_unsure1b
        n "Well, Scoutmaster Yoshi is only doing his job! It’s not a bad thing."

        show yoichi angry1 at p7_2d
        voice audio.yoichi_v_argh1
        yi "GAH! Would you all quit this snoozefest and just party instead?!"

        show yoshinori confused1 at p7_7d
        voice audio.yoshinori_v_thinking1
        yo "Wait a minute. Aren’t we missing someone…?"

        show aiden surprised1 at p7_6d
        voice audio.aiden_v_surprised1a
        a "Oh, hey you’re right. Where’s Gramps?"

        show yoshinori confused2 at p7_7d
        voice audio.yoshinori_v_confused2
        yo "I thought he was right behind me… "

        show aiden thinking1 at p7_6d
        voice audio.aiden_v_thinking2
        a "Wait. Is that him hiding over there?"

        show aiden talking1 at p7_6d
        voice audio.aiden_v_goro18
        a "Hey, Gramps! What are you doing over there!? Come on and join us here!"

        voice audio.goro_v_sigh1
        g "Do I really have to be here wearing… this?"

        show aiden laugh1 at p7_6d
        voice audio.aiden_v_laugh2
        a "Aww, don’t be shy, Gramps. We’re all wearing a wild get-up tonight, one way or the other."

        show natsumi_costume at p8_5a
        show natsumi surprised1 at p8_5a
        show yoichi_costume at p8_2a
        show yoichi normal1 at p8_2a
        show hiro_costume at p8_3a
        show hiro surprised1 at p8_3a
        show hunter_costume2 at p8_1a
        show hunter surprised1 at p8_1a
        show keitaro_costume at p8_4a
        show keitaro surprised1 at p8_4a
        show aiden_costume at p8_6a
        show aiden normal1 at p8_6a
        show yoshinori_costume at p8_7a
        show yoshinori normal1 at p8_7a
        with move

        show goro_costume at p8_8a
        show goro2 thinking5 at p8_8a
        with dissolve

        voice audio.goro_v_embarassed2
        g "This is ridiculous…"

        show aiden annoyed3 at p8_6a
        voice audio.aiden_v_hey1
        a "Hey, at least you get to stay warm! I’m kinda cold walking around half-naked like this, Gramps!"

        show yoichi annoyed6 at p8_2a
        voice audio.yoichi_v_annoyed1
        yi "Aren’t you AT LEAST half-naked all the time?"

        show goro2 angry3 at p8_8a
        voice audio.goro_v_angry7a
        g "How many times do I have to tell you not to call me Gramps?! I’m not that old!"

        show keitaro confused1 at p8_4a
        voice audio.keitaro_v_surprised6
        k "Is that really Sir Goro inside the costume?!"

        show hiro laugh1 at p8_3a
        voice audio.hiro_v_laugh1
        hi "Aww, Sir Goro looks so cute! Your suit is so fluffy!"

        show yoichi playful3 at p8_2a
        voice audio.yoichi_v_hah2
        yi "Heh. I bet he’s sweating bullets under all that fur."

        show natsumi confused1 at p8_5a
        voice audio.natsumi_v_thinking3a
        n "I guess it is a bit odd to see you dressed like that, sir."

        show hunter laugh1 at p8_1a
        voice audio.hunter_v_laugh2
        hu "Sir Goro looks like he would feel like a giant teddy bear in my arms if I hugged him…"

        show yoshinori laugh1 at p8_7a
        voice audio.yoshinori_v_laugh2
        yo "See, sir? Everyone likes it! "

        show goro2 sigh2 at p8_8a
        voice audio.goro_v_sigh3
        g "*sigh* I guess I shouldn’t have expected any different from this group… If this was last year’s scouts, I’d be a laughing stock!"

        show yoshinori talking2 at p8_7a
        voice audio.yoshinori_v_conjunction8e
        yo "Well, Camp Buddy is different now!"

        show goro2 talking3 at p8_8a
        voice audio.goro_v_agree3a
        g "Yes, I suppose you’re right."
        g "Since everyone is here, I have something I’d like to announce! "

        show aiden talking1 at p8_6a
        voice audio.aiden_v_surprised2a
        a "Oh, right! This is what the party’s for! "

        show yoshinori talking1 at p8_7a
        voice audio.yoshinori_v_agree6c
        yo "Alright! I’ll assemble everybody!"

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

        show aiden_costume at p4_1
        show aiden normal1 at p4_1
        show yoshinori_costume at p4_2
        show yoshinori talking1 at p4_2
        show yuri_costume at p4_3
        show yuri normal1 at p4_3
        show goro_costume at p4_4
        show goro2 normal2 at p4_4

        voice audio.yoshinori_v_campers1b
        yo "Everyone! I wanted to let you all know that this party was only made possible through everyone’s hard work this week!"

        show aiden talking1 at p4_1
        voice audio.aiden_v_celebrate3b
        a "Right! You’ve all done so great that I know you’ve more than earned this celebration!"

        show yuri grin1 at p4_3
        voice audio.yuri_v_celebrate2
        yu "I’m also pleased to announce to everyone… that we’ve exceeded our fundraising campaign’s expectations!"

        show yoshinori talking1 at p4_2
        voice audio.yoshinori_v_conjunction3a
        yo "Thanks to the posters, the door-to-door and online advertising, we have received a large number of inquiries and pre-registrations on the camp's website!"

        show yoshinori talking3 at p4_2
        voice audio.yoshinori_v_conjunction4a
        yo "In fact, we are expecting to recruit more than a hundred scouts for next year’s summer!"

        show aiden talking1 at p4_1
        voice audio.aiden_v_conjunction5a
        a "That’s not all! The revenue from the cookie sales and donations we received were also a huge help!"
        a "We’ll be able to use that money to pay for the camp’s budget for the next few months!"

        show yoshinori smile1 at p4_2
        voice audio.yoshinori_v_conjunction6a
        yo "But now, I’d like to let our president, Sir Goro, say a few words to end our announcement for the night."

        show goro2 talking6 at p4_4
        voice audio.goro_v_amazed1c
        g "My fellow scouts and scoutmasters, I have nothing but gratitude for each and every one of you tonight. "
        g "Without you all, none of this success would have been possible for Camp Buddy!"
        g "I am very pleased to see Camp Buddy back in its prime right before its summer term ends in the few days."

        show goro2 grin2 at p4_4
        voice audio.goro_v_compassion2b
        g "So, with that said, everyone please enjoy the rest of the night!"

        scene cg black with fade
        k "{i}This has been such a fun week!{/i}"
        k "{i}And tonight was the perfect finale to the fundraiser! Everyone just had fun celebrating late into the night!{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day31_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
