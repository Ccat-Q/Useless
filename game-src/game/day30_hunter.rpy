label day30_hunter:
    $ day = timeline_day30
    $ day_num = "Day 30"
    $ time = timeline_timenight
    $ location = location_cabin
    scene bg_cabin_night_lightson with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop
    play bgsound night loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hiro_camp at p5_2
    show hiro normal2 at p5_2
    show keitaro2_camp at p5_3
    show keitaro2 normal1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 tired1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5

    voice audio.hunter_v_pain8
    hu "M-My legs are so worn out now…"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_agree4a
    k "Mine too… We probably managed to walk all over the town with Ms. Yuri."

    hide hunter2_camp_cap
    hide hunter2 tired1
    show hunter_camp_cap at p5_4
    show hunter compassion2 at p5_4
    voice audio.hunter_v_thinking1
    hu "B-But it was worth it! We handed out so many flyers… And I think we advertised the camp really well in the end."

    show hiro surprised3 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh, right! We noticed some of our customers from the bake sale were holding the brochure you guys made."

    show yoichi angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "While Sheriff and I just kept bumping into crowds of idiots looking at Twinkerbell’s work everywhere. "

    show natsumi amazed1 at p5_1
    voice audio.natsumi_v_amazed2
    n "Wow, Hunter! It looks like your work is getting really popular. Isn’t that exciting?"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_3
    show keitaro talking1 at p5_3
    voice audio.keitaro_v_idea1
    k "I just got an idea, Hunter…! I think you should use the poster on your main portfolio for when you apply for the art school you want to go to! "

    show hunter smile1 at p5_4
    voice audio.hunter_v_compliment2b1
    hu "Oh, I think that’d be great Keitaro!"
    hu "But, really! I’m just happy I worked on something that really helped the campaign out."

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh2
    n "It’s been a long time since I’ve seen Sir Goro so happy. The camp has never felt more alive."

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p5_5
    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! You wouldn’t even recognize this place compared to last year."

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
    show hunter_camp_cap at p6_5
    show hunter smile1 at p6_5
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
    show hunter_camp_cap at p5_4
    show hunter laugh1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    with move

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused2 at p5_2
    voice audio.hiro_v_thinking3d
    hi "I wonder what this is all about."

    show hunter confused1 at p5_4
    voice audio.hunter_v_doubt2
    hu "Maybe it’s a welcome party. Someone Keitaro and I met outside might have applied for the camp."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p5_1
    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_disagree3a
    n "I don’t think so, Hunter… It's too late in the camp term for anyone to be recruited right now."
    n "And besides, it’s Scoutmaster Yuri who’s organized the event this time. "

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
    t "Chill, Hiro~ I was just messing with y'all!"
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

    show hunter talking2 at p5_4
    voice audio.hunter_v_surprised2
    hu "And look… All the other campers are already in here too!"

    voice audio.yuri_v_giggle2
    yu "Hihihihi…"

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p5_4
    show hunter2 confused1 at p5_4
    voice audio.hunter_v_wait3
    hu "Wait… I know that laugh…"

    show natsumi_camp at p6_2
    show natsumi surprised1 at p6_2
    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show keitaro_camp at p6_4
    show keitaro surprised1 at p6_4
    show hunter2_camp_cap at p6_5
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
    show hunter2_camp_cap at p5_4
    show hunter2 surprised1 at p5_4
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    with move

    show yoichi panic2 at p5_5
    voice audio.yoichi_v_vomit1a
    yi "That crazy lady scares me every freaking time…!!"

    hide hunter2_camp_cap
    hide hunter2 surprised1
    show hunter_camp_cap at p5_4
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
    voice audio.hiro_v_agree3d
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
    voice audio.yoichi_v_annoyed5b2
    yi "Geez, he’s way more excited than he should be… "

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

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show hunter2_camp_cap at right2
    show hunter2 shy2 at right2
    with move

    voice audio.hunter_v_doubt2
    hu "U-Umm… Keitaro? I’m not if sure if I can do this."

    show keitaro talking2 at left2
    voice audio.keitaro_v_rush3b
    k "Come on, Hunter! It’ll be fun!"

    hide hunter2_camp_cap
    hide hunter2 shy2
    show hunter_camp_cap at right2
    show hunter shy1 at right2
    voice audio.hunter_v_unsure2
    hu "I don’t really know what costume will suit me..."

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well, I think anything cute will match your look!"

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking5a
    k "How about we both go choose from Ms. Yuri’s stash of costumes for now?"
    k "And then, once we get back here at the mess hall, we can have a surprise reveal of both our costumes!"

    show hunter talking1 at right2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, if you really think I should, Keitaro… I'll give it a try!"

    show hunter confused1 at right2
    voice audio.hunter_v_thinking1
    hu "I’m curious about what you wanna wear as a costume too!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_compliment1b
    k "That's great, Hunter! Now, come on; let's go get in gear!"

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

    voice audio.natsumi_v_yoichi3
    n "Come on out, too Yoichi! Show Keitaro your costume!"

    show natsumi_costume at left
    show natsumi laugh1 at left
    show keitaro_costume at center
    show keitaro compassion3 at center
    with move

    show yoichi_costume at right
    show yoichi annoyed3 at right
    with dissolve

    voice audio.yoichi_v_annoyed5b2
    yi "Don’t. Say. A word."

    show natsumi compassion1 at left
    voice audio.natsumi_v_aww1
    n "Aww, why not Yoichi? You look cute in that! It really suits you!"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree2
    k "Yeah! It really matches your personality, Yoichi!"

    show yoichi annoyed1 at right
    voice audio.yoichi_v_rage3
    yi "S-Shut up…"
    yi "At least now that crazy lady won’t come after me with those whips… *shiver*"

    show yoichi worry1 at right
    voice audio.yoichi_v_cringe1b1
    yi "Geehhh... Just the thought of it creeps the hell out of me...!"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5c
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

    show keitaro excited2 at p4_2
    voice audio.keitaro_v_oh3
    k "I know exactly where you got inspired from, Hiro! It’s Super Jirou!"

    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh1
    k "We used to watch that cartoon all the time when we were little!"

    show hiro_costume at p4_3
    show hiro talking2 at p4_3
    voice audio.hiro_v_mykeitaro1
    hi "That’s my Keitaro! I knew you’d recognize it!"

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
    yi "GAHAHAHAHAHAHA!!!"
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
    n "Don’t listen to him, Hunter! There’s nothing wrong with your costume!"

    show hunter worry2 at p5_1
    voice audio.hunter_v_keitaro2
    hu "W-What about you, Keitaro…? What do you think?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "W-What about you, Keitaro…? What do you think?{fast}"
        "Butts Bunny.":
            $ working = True
            $ score_hunter -= 1
            show keitaro playful1 at p5_2
            voice audio.keitaro_v_laugh4
            k "Butts Bunny..."

            show hunter worry1 at p5_1
            voice audio.hunter_v_question3b
            hu "W-What…?"

            show hiro laugh1 at p5_3
            voice audio.hiro_v_laugh1
            hi "P-Pfft… What’s with that nickname?!"

            show yoichi laugh2 at p5_4
            voice audio.yoichi_v_happy1
            yi "GAHAHAHA! Good one, Keitaro!"

            show natsumi angry2 at p5_5
            voice audio.natsumi_v_keitaro6
            n "Keitaro…! I’m surprised at you."

            show hunter sigh2 at p5_1
            voice audio.hunter_v_sigh3
            hu "*sigh*"

            show keitaro panic1 at p5_2
            voice audio.keitaro_v_denial1
            k "W-Wait! I didn’t mean it to make fun of Hunter…!"
            k "I-I was just distracted by his…"

            show keitaro surprised2 at p5_2
            voice audio.keitaro_v_conjunction1c
            k "Gah! A-Anyway!"
        "It's too revealing.":
            $ working = True
            $ score_hunter -= 1
            show keitaro awkward1 at p5_2
            voice audio.keitaro_v_well1
            k "W-Well… That outfit is a little revealing…"

            show keitaro confused1 at p5_2
            voice audio.keitaro_v_unsure2
            k "Maybe we should cover you up some?"
            k "It’s gotta be really cold wearing just that…"
        "I like what I see.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at p5_2
            voice audio.keitaro_v_oh3
            k "Oh~ I like it a lot, Hunter!"

            show hunter talking2 at p5_1
            voice audio.hunter_v_really1
            hu "R-Really, Keitaro…? You don’t think it’s too much…?"

            show keitaro talking1 at p5_2
            voice audio.keitaro_v_disagree3c
            k "Not at all! I love it!"

            show keitaro compassion1 at p5_2
            voice audio.keitaro_v_but2
            k "But you may get kinda chilly wearing just that~"
        "You're a cute bunny.":
            $ working = True
            $ score_hunter += 1
            show keitaro compassion3 at p5_2
            voice audio.keitaro_v_aww1
            k "Aww, you look adorable, Hunter!"

            show keitaro smile2 at p5_2
            voice audio.keitaro_v_laugh4
            k "You’re such a cute bunny!"

            hide hunter_costume
            hide hunter worry2
            show hunter_costume_blush1 at p5_1
            show hunter worry2 at p5_1
            voice audio.hunter_v_keitaro6a
            hu "A-Ahh… Keitaro…"

            hide hunter_costume_blush1
            hide hunter worry2
            show hunter_costume at p5_1
            show hunter worry2 at p5_1
            show keitaro playful1 at p5_2
            voice audio.keitaro_v_scheming1a
            k "Hehe, you might feel a little cold in that, though~"

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking2
    k "Why don’t we get you a jacket to warm you up?"

    show hunter talking2 at p5_1
    voice audio.hunter_v_well1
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

    show hunter shy1 at p5_1
    voice audio.hunter_v_agree2a
    hu "O-Okay...!"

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

    show hunter_costume2 at left2
    show hunter smile1 at left2
    show keitaro_costume at right2
    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "This really brings back memories, doesn’t it, Hunter?"

    show hunter confused2 at left2
    voice audio.hunter_v_confused1
    hu "Oh? What do you mean?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "It’s like my first day here! Everyone is having fun, eating good food, and just enjoying each other’s company."

    show hunter talking2 at left2
    voice audio.hunter_v_agree4c1
    hu "Yeah, I guess it is kind of like that. It’s really nice."

    show hunter_costume2 at left
    show hunter normal1 at left
    show keitaro_costume at center
    show keitaro normal1 at center
    with move

    show taiga3_costume at right
    show taiga talking4 at right
    with dissolve

    voice audio.taiga2_v_guys1a
    t "Oh, Keitaro, Hunter! There you two are!"

    show keitaro talking1 at center
    voice audio.keitaro_v_taiga2
    k "Hi, Taiga! Wow, that costume looks really good on you!"

    show taiga compassion2 at right
    voice audio.taiga2_v_doubt1b
    t "Aww, you think so? I used one of the costumes Ms. Yuri had, but I painted the tattoos myself!"
    t "I just thought they would look cool with the costume, so I really put in the effort!"

    show hunter talking1 at left
    voice audio.hunter_v_agree4e1
    hu "Yeah, you look really cool, Taiga. I didn’t even know you could paint tattoos! "

    show hunter_costume2 at p4_1
    show hunter normal1 at p4_1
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
    voice audio.eduard_v_compassion1d
    e "Awww, Taiga~ You’re just the sweetest! "

    show hunter surprised1 at p4_1
    voice audio.hunter_v_amazed2
    hu "Wow, I couldn’t even tell it was Eduard too… "

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree3
    k "Taiga’s right! That hairstyle really suits you! "

    show eduard laugh6 at p4_4
    voice audio.eduard_v_doubt3
    e "Really? You both like it that much, huh~?"
    e "Interesting… Maybe I should consider keeping this hairdo."

    show hunter_costume2 at p5_1
    show hunter normal1 at p5_1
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
    voice audio.eduard_v_lee7
    e "Lee! I told you to change into something more comfortable and easy to move in, you know!"

    show lee talking1 at p5_5
    voice audio.lee_v_but1a4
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

    show hunter_costume2 at left
    show hunter normal1 at left
    show keitaro_costume at center
    show keitaro surprised2 at center
    show taiga3_costume at right
    show taiga laugh1 at right
    with move

    voice audio.taiga2_v_laugh2a
    t "Hehe, those two really know how to make sure things are never boring around here."

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh2
    k "Haha, yeah. And it doesn't look like the line's too long right now!"

    show keitaro talking2 at center
    voice audio.keitaro_v_hunter1
    k "Hunter! Would you mind saving us a table while I get us some food?"

    show hunter smile1 at left
    voice audio.hunter_v_agree3c
    hu "Oh sure, Keitaro! I’ll be right here waiting!"

    show keitaro talking1 at center
    voice audio.keitaro_v_okay1
    k "Okay! I’ll be right back!"

    hide keitaro_costume
    hide keitaro talking1
    with dissolve

    show hunter_costume2 at left2
    show hunter shy1 at left2
    show taiga3_costume at right2
    show taiga shy2 at right2
    with move

    hu "..."

    show taiga compassion5 at right2
    voice audio.taiga2_v_thinking1a
    t "S-So I like your costume, Hunter. I-It looks really nice on you!"

    show hunter compassion3 at left2
    voice audio.hunter_v_gratitude2
    hu "Oh, uh… Thanks, Taiga…"

    show taiga awkward1 at right2
    t "..."

    show taiga confused1 at right2
    voice audio.taiga2_v_thinking1b
    t "Umm, do you want a drink? I can get you something if you’d like! "

    show hunter talking2 at left2
    voice audio.hunter_v_compassion1b
    hu "A-Ah, no thanks, Taiga. It’s alright…"

    show taiga surprised2 at right2
    voice audio.taiga2_v_surprised2b
    t "Ah...! Okay."

    show hunter thinking2 at left2
    hu "..."

    show taiga shy2 at right2
    t "..."

    show hunter shy2 at left2
    hu "..."

    show hunter worry2 at left2
    hu "{i}(It’s so awkward between me and Taiga… Maybe I should’ve gone with Keitaro.){/i}"
    hu "{i}(I’m not really used to having conversations with him…){/i}"
    hu "{i}(Should I even try to say somethi—){/i}"

    show taiga worry3 at right2
    voice audio.taiga_v_sigh2
    t "*sigh* I’m sorry, Hunter… I’m being awkward, aren’t I…?"

    show hunter worry2 at left2
    voice audio.hunter_v_doubt4
    hu "O-Oh… Umm…"

    show taiga worry1 at right2
    voice audio.taiga2_v_apology1a
    t "I’m sorry. I just feel like there’s so much I need to make up for. To you, especially."

    show hunter confused1 at left2
    voice audio.hunter_v_confused2
    hu "What do you mean…?"

    show taiga worry2 at right2
    voice audio.taiga2_v_conjunction3a
    t "W-Well… when you first came to camp, I know I picked on you pretty badly…"

    show taiga worry1 at right2
    t "And on top of that, when I saw you getting closer with Keitaro, I really tried to mess with your head…"
    t "I even got you and Keitaro in trouble with Sir Goro, and so much more…"

    show taiga sad3 at right2
    voice audio.taiga2_v_apology1a
    t "I really wanted to apologize for making you feel that way…"
    t "I-I just feel like I should-"

    show hunter compassion3 at left2
    voice audio.hunter_v_compassion2a
    hu "Taiga. It’s alright – we all already forgave you, right?"

    show taiga worry3 at right2
    voice audio.taiga2_v_agree3b
    t "Y-Yes, but-"

    show hunter compassion2 at left2
    voice audio.hunter_v_laugh2
    hu "Then you don’t have to worry about anything else. I don’t want you to try and treat me any differently from anyone else."

    show hunter compassion3 at left2
    voice audio.hunter_v_afriend3
    hu "That’s what friends do."

    show taiga compassion1 at right2
    voice audio.taiga2_v_response3a
    t "Friends, huh…?"

    show taiga compassion2 at right2
    voice audio.taiga2_v_laugh1b
    t "Haha… I didn’t think I’d ever deserve another friend after everything I did."
    t "I’m so glad everything worked out between all of us!"

    show taiga grin1 at right2
    voice audio.taiga2_v_swear1a
    t "I swear, I’m not gonna screw up again!"

    show hunter smile1 at left2
    voice audio.hunter_v_compliment1a3
    hu "I’m glad to hear that from you too, Taiga."
    hu "Though, I do have to admit that I’m still a little shy around you… "

    show hunter talking2 at left2
    voice audio.hunter_v_conjunction4b1
    hu "It’s going to take a little bit of time to get used to it… but I know we’ll be good friends too."

    show taiga talking5 at right2
    voice audio.taiga2_v_gratitude1a2
    t "Thanks, Hunter. You really are a nice guy. No wonder Keitaro is so crazy about you!"

    show hunter confused1 at left2
    voice audio.hunter_v_confused2
    hu "C-Crazy…?"

    show taiga surprised3 at right2
    voice audio.taiga2_v_surprised2b
    t "Oh! Sorry, I didn’t mean that literally!"

    show taiga talking6 at right2
    voice audio.taiga2_v_conjunction2b
    t "A-Anyway! Why don’t we go get some drinks while we’re waiting?"

    show hunter smile1 at left2
    voice audio.hunter_v_compliment1b
    hu "Sure, Taiga. That sounds nice."

    hide hunter_costume2
    hide hunter smile1
    hide taiga3_costume
    hide taiga talking6
    with dissolve

    show natsumi_costume at p4_1
    show natsumi normal1 at p4_1
    show yoichi_costume at p4_2
    show yoichi angry4 at p4_2
    show hiro_costume at p4_3
    show hiro craving2 at p4_3
    show keitaro_costume at p4_4
    show keitaro normal1 at p4_4
    with dissolve

    voice audio.yoichi_v_argh1
    yi "AGH! Why is this line taking so long?!"

    show hiro sigh1 at p4_3
    voice audio.hiro_v_ugh2
    hi "I knoooow! Even though, Bro-Aiden is really pushing himself in the kitchen, I really gotta eat before I can help him out any more."

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_guys1a
    n "Come on, you two! Isn’t it nice we get to spend some quality time with each other so close like this? "
    n "I mean, we did barely see each other over the past few days. "

    show keitaro talking1 at p4_4
    voice audio.keitaro_v_agree3
    k "You’re right, Natsumi. We’ve been so busy with the fundraiser that we haven’t had time for much else."

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_annoyed5a1
    yi "I can’t believe I’m saying this, but I can’t wait for things to go back to normal already."
    yi "If I have to go knock on another door, I might just punch somebody!"

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_aww1
    n "Aww, but you did so well this week, Yoichi! Besides, I’m sure you learned a very important value!"
    n "The gift of good manners~!"

    show yoichi annoyed2 at p4_2
    voice audio.yoichi_v_vomit1a
    yi "Blech! Would somebody shut Mr. Perfect up before I shove my ‘good manners’ up his ass?!"

    show hiro angry1 at p4_3
    voice audio.hiro_v_natsumi1
    hi "Just take it back, Natsumi. That’s what you get for trying to compliment Wolfboy."

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_but3
    n "But I really do mean it! All of you were actually able to practice being so courteous in front of so many people! I’m a bit jealous! "

    show keitaro talking1 at p4_4
    voice audio.keitaro_v_agree2
    k "Hehe, yeah, it was actually a lot of fun! Hunter and I were nervous at first, but we both got the hang of it pretty quick."
    k "It was nice to see Hunter so excited to talk about the camp and the poster. Everyone gave him so many compliments!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree1
    hi "Oh, yeah! That reminds me... whatever happened to his art school-thingy? The one Sir Goro helped him with?"

    show keitaro surprised1 at p4_4
    voice audio.keitaro_v_oh3
    k "Oh! We’ve been so busy this week, we actually barely talked about it!"
    k "Hunter must have been thinking about it a lot now that the camp term is almost over."

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking3a
    n "Maybe you should give him a little push, Keitaro. Just to let him know that it might be a good idea to tell his parents now before it's too late."

    show keitaro thinking2 at p4_4
    voice audio.keitaro_v_thinking5a
    k "I probably should, Natsumi. I'll definitely try and do it by tonight for him."

    show yoichi angry1 at p4_2
    voice audio.yoichi_v_hey1
    yi "Hey! Enough with the chit-chat! You’re next in line, Frogboy!"

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_oh3
    k "O-Oh, that’s right! I’m gonna grab Hunter’s meal too!"

    hide keitaro_costume
    hide keitaro talking2
    with dissolve

    show natsumi_costume at left
    show natsumi talking1 at left
    show yoichi_costume at center
    show yoichi normal1 at center
    show hiro_costume at right
    show hiro normal1 at right
    with move

    voice audio.natsumi_v_impressed2
    n "Wow, Keitaro and Hunter have been through so much ever since we last talked about them at the beach."
    n "It's nice to see them care for each other this much."

    show hiro laugh1 at right
    voice audio.hiro_v_laugh2
    hi "Haha, they care a lot more than you think, Natsumi."

    show yoichi annoyed1 at center
    voice audio.yoichi_v_annoyed5a1
    yi "Can we please cut with all the blabber? We all know about the lovey-dovey crap between them already!"

    show natsumi laugh1 at left
    voice audio.natsumi_v_laugh2
    n "Haha, I suppose, Yoichi."

    show natsumi talking2 at left
    voice audio.natsumi_v_conjunction4
    n "But I do wonder… If they really feel that way, I wonder what's stopping them from taking the next step and confessing to each other?"

    show hiro confused2 at right
    voice audio.hiro_v_thinking3a
    hi "Hmm… The last time I talked to Keitaro about it was earlier this week."
    hi "He made it sound like he wanted to wait for the right time, when he and Hunter were ready."

    show yoichi angry2 at center
    voice audio.yoichi_v_apology3
    yi "Hmph. That makes sense, I guess… but he better not take that long!"
    yi "Maybe we just need to push those two together already!"

    show natsumi sigh1 at left
    voice audio.natsumi_v_sigh1
    n "Hmm… I’m actually not sure, Yoichi. Keitaro has a good point, but so do you…"

    show hiro talking3 at right
    voice audio.hiro_v_conjunction2a
    hi "Well, we can worry about it after the party!"
    hi "It’s my turn to get food, anyway!"

    show yoichi talking1 at center
    voice audio.yoichi_v_hey1
    yi "Hey, Torch-head! Let me cut in! I’m freaking starving!"

    show hiro angry1 at right
    voice audio.hiro_v_disagree1
    hi "No way! Can’t you see I’m ahead of you, Wolfboy!"

    hide yoichi_costume
    hide yoichi talking1
    hide hiro_costume
    hide hiro angry1
    with dissolve

    show natsumi sigh2 at left

    n "*sigh* Those two are always so noisy…"

    hide natsumi_costume
    hide natsumi sigh2
    with dissolve

    show keitaro_costume at left2
    show keitaro talking1 at left2
    show hunter_costume2 at right2
    show hunter normal1 at right2
    with dissolve

    voice audio.keitaro_v_greeting1
    k "Hi, Hunter~ I’m back! And I brought you some pizza!"

    show hunter smile1 at right2
    voice audio.hunter_v_gratitude2
    hu "Oh thanks, Keitaro. I was starting to get hungry now."

    show keitaro confused2 at left2
    voice audio.keitaro_v_thinking1
    k "Where did Taiga go? Wasn’t he here with you before?"

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh, he was just here having a drink with me, but he decided to go ahead and line up for some food."
    hu "And I thought I'd sit here and save our table before you got back with the food."

    show keitaro talking2 at left2
    voice audio.keitaro_v_gratitude3a
    k "Ah, thanks, Hunter! I managed to get a lot to share with you as well~"

    show keitaro relief4 at left2
    voice audio.keitaro_v_relief4
    k "The line was crazier than usual. I guess the food’s just extra good tonight."

    show hunter talking2 at right2
    voice audio.hunter_v_agree4b
    hu "Oh, yeah. I kinda noticed you guys were talking a lot in line."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2b
    k "Yup! Actually, we kinda talked a little about you going to art school."

    show hunter confused1 at right2
    voice audio.hunter_v_confused1
    hu "Huh?"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_well1
    k "I know we’ve really been busy with the fundraising activities but now it’s over..."

    show keitaro confused3 at left2
    voice audio.keitaro_v_unsure1
    k "Maybe it’s time to go give your parents a call! Just so you can update them on what's been happening lately!"
    k "I mean… with Sir Goro’s offer hanging like this, I think it’s too good of an opportunity to miss right now!"

    show hunter talking2 at right2
    voice audio.hunter_v_surprised2
    hu "Oh… I guess you’re right… "

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction1a
    k "And they did say the lines are always open for us to talk when we really needed them. Do you want to try and talk to them tonight?"

    show hunter talking2 at right2
    voice audio.hunter_v_confused2
    hu "Right now…?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, I don’t see why not. I’m sure it won’t take long! Just so we’d know if they like the idea or not! "

    show hunter worry2 at right2
    voice audio.hunter_v_keitaro4
    hu "I'm just a little nervous to do that right now, Keitaro..."

    show keitaro talking1 at left2
    voice audio.keitaro_v_compassion11
    k "We’ve been working hard all week, and everyone around town has really loved your art!"
    k "When they see just how amazing your talent has become, I'm sure your parents will listen to you!"

    show hunter thinking2 at right2
    hu "..."

    show hunter talking2 at right2
    voice audio.hunter_v_agree3a2
    hu "Alright… I guess I’ll give them a call…"

    show keitaro smile1 at left2
    voice audio.keitaro_v_okay1
    k "Awesome! I’ll go with you!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_night_lightson with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound night loop

    play sound doorknock
    show keitaro_costume at left2
    show keitaro awkward1 at left2
    show hunter_costume2 at right2
    show hunter normal1 at right2
    voice audio.hunter_v_doubt1
    hu "Excuse me. Is anyone here?"

    voice audio.yuri_v_request1
    yu "Come on. Just put it on please!"

    voice audio.yoshinori_v_sir1b
    yo "It’ll be fun, sir! Aiden and I are already dressed too."

    voice audio.goro_v_sigh4
    g "Ugh, fine…"

    play sound doorknock
    show keitaro confused1 at left2
    voice audio.keitaro_v_greeting4c
    k "H-Hello…?"

    show hunter talking2 at right2
    voice audio.hunter_v_keitaro4
    hu "T-They seem to be busy… Maybe we should just come back later…"

    show keitaro_costume at left
    show keitaro thinking2 at left
    show hunter_costume2 at center
    show hunter normal1 at center
    with move

    show yuri_costume at right
    show yuri talking1 at right
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Oh hello there, boys! Sorry about the delay – I’m just making sure your scoutmasters are in costume as well~"
    yu "What can I do for you two?"

    show keitaro confused3 at left
    voice audio.keitaro_v_yuri3
    k "We were just wondering if Hunter could use the phone in the office to call his parents about the art school!"

    show yuri talking2 at right
    voice audio.yuri_v_conjunction5a
    yu "Well, that's great news! You know my dad and I were starting to wonder if Hunter here was still interested."

    show hunter talking1 at center
    voice audio.hunter_v_surprised1
    hu "O-Oh...! I still am, Ms. Yuri! I-It’s just been really busy this last week with the whole fundraising campaign."

    show yuri talking1 at right
    voice audio.yuri_v_surprised1a
    yu "Ah, of course! We know that took up quite a lot of time."
    yu "Anyway, please go ahead and use the phone in the office, dear!"

    show hunter smile1 at center
    voice audio.hunter_v_gratitude2
    hu "I will, Ms Yuri...! Thank you!"

    hide hunter_costume2
    hide hunter smile1
    with dissolve

    show keitaro_costume at left2
    show keitaro normal1 at left2
    show yuri_costume at right2
    show yuri laugh2 at right2
    with move

    voice audio.yuri_v_giggle2
    yu "Hunter finally gathered enough courage to ask his parents, huh…?"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah, up until now, he’s been hesitating because of what they might say about it."
    k "I never realized how heavy this was on Hunter. But I guess he's the only one who knows his parents enough to do this right now."

    show yuri thinking1 at right2
    voice audio.yuri_v_thinking1
    yu "Hmm, I didn’t expect it either. Hunter’s parents actually sent him here on the first day he enrolled."
    yu "They seemed like really kind people. It never crossed my mind that they would be this strict with Hunter’s future…"

    show yuri laugh1 at right2
    voice audio.yuri_v_giggle2
    yu "But I guess that’s how all parents are. They only want the best for their children after all."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Hmm… Well, from what I heard, I think Hunter just needs to explain things from his heart and show them what he can do."

    show yuri talking1 at right2
    voice audio.yuri_v_agree2a
    yu "You’re right. They are his parents. I guess all we can do now is trust things to go well after everything Hunter's learned."

    show keitaro_costume at left
    show keitaro surprised1 at left
    show yuri_costume at center
    show yuri confused2 at center
    with move

    show hunter_costume2 at right
    show hunter normal1 at right
    with dissolve

    voice audio.yuri_v_hunter5a
    yu "Finished talking with your parents, Hunter?"

    show hunter talking2 at right
    voice audio.hunter_v_disagree2
    hu "O-Oh, no, Ms. Yuri… They don’t seem to be picking up… "
    hu "I’m sure they’re just busy, like always."

    show yuri thinking1 at center
    voice audio.yuri_v_thinking2
    yu "Hmm… Maybe you can try again first thing in the morning tomorrow? I’m sure they’ll be available then."

    show hunter smile1 at right
    voice audio.hunter_v_agree4c
    hu "Ah, yes, Ms. Yuri. It's probably best if I just save this for tomorrow."

    show yuri talking1 at center
    voice audio.yuri_v_rush2a
    yu "Glad you understand, Hunter. Now, come on and celebrate with us! Tonight is a party, after all -- let's make the most of it!"

    voice audio.aiden_v_yuri1
    a "Yuri! Come help me out here! I don’t know how to put this thing on…"

    show yuri sigh1 at center
    voice audio.yuri_v_sigh1
    yu "*sigh* These guys are hopeless…"

    show yuri worry4 at center
    voice audio.yuri_v_apology1
    yu "Sorry, you two, but I have to go help them get into their costumes! I’ll see you boys in the mess hall soon~"

    show keitaro compassion3 at left
    voice audio.keitaro_v_gratitude3a
    k "Thank you, Ms. Yuri!"

    hide yuri_costume
    hide yuri worry4
    with dissolve

    show keitaro_costume at left2
    show keitaro compassion3 at left2
    show hunter_costume2 at right2
    show hunter smile1 at right2
    with move

    show hunter thinking2 at right2
    hu "..."

    show keitaro worry2 at left2
    voice audio.keitaro_v_thinking2
    k "Umm… Are you alright, Hunter…?"

    show hunter worry2 at right2
    voice audio.hunter_v_agree5a
    hu "Ah, yes, Keitaro."
    hu "I was just thinking about talking to my parents.."

    show keitaro confused2 at left2
    voice audio.keitaro_v_oh4
    k "Oh... What do you mean?"

    show hunter sad2 at right2
    voice audio.hunter_v_conjunction4a1
    hu "W-Well... What if they just don't have the time right now?"
    hu "They've always been too busy to hear me out before, so what's different this time...?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "They've always been too busy to hear me out before, so what's different this time...?{fast}"
        "There's no use worrying about it.":
            $ working = True
            $ score_hunter -= 1
            show keitaro sad2 at left2
            voice audio.keitaro_v_hunter3
            k "Hunter, I think it might be best if you didn't worry about this so much."

            show keitaro compassion1 at left2

            k "You just have to trust your parents to listen to you. "

            show hunter sad1 at right2
            voice audio.hunter_v_conjunction4b1
            hu "I suppose so, Keitaro. I guess, I'm just letting my nerves get the best of me again."
        "You won't know until you try.":
            $ working = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter3
            k "You really won't know until you try, Hunter."

            show keitaro compassion1 at left2

            k "I'm sure your parents will have enough time to listen to you first thing tomorrow. They'll have to!"

            show hunter sad1 at right2
            voice audio.hunter_v_conjunction4b1
            hu "I suppose so, Keitaro. I guess, I'm just letting my nerves get the best of me again."
        "You've grown so much since then.":
            $ working = True
            $ score_hunter += 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter3
            k "But Hunter, look just how much you've grown since you last talked to them."

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "You've learned to speak your mind and show your art to so many people. And that's not to mention all the times you went out of your way just to help me."

            show hunter compassion2 at right2
            voice audio.hunter_v_keitaro4
            hu "Keitaro…"
        "I'm here with you this time.":
            $ working = True
            $ score_hunter += 2
            show keitaro talking2 at left2
            voice audio.keitaro_v_hunter1
            k "The difference this time is I've got your back, Hunter!"
            k "I mean, you've gone out of your way so many times just to help me."

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "I've seen you grow so much here in camp. It'd be my pleasure to help your parents see that too."

            show hunter compassion2 at right2
            voice audio.hunter_v_keitaro4
            hu "Ah… Keitaro…"

    show keitaro worry1 at left2
    voice audio.keitaro_v_apology2
    k "I’m really sorry I pushed you to talk about the art school earlier, Hunter."
    k "Ms. Yuri was right. Tonight's a celebration, and we should try to have as much fun as we can."

    show hunter compassion3 at right2
    voice audio.hunter_v_compassion1b
    hu "Ah! It’s okay, Keitaro. I actually wanna thank you for bringing it up today. It really was thoughtful of you."

    show hunter worry2 at right2
    hu "I’m sorry for having second thoughts about it, though. Everyone’s doing their best to help me out with art school, after all."

    show hunter shy1 at right2
    hu "I think I should just appreciate that, and start thinking more positively about it!"

    show keitaro relief4 at left2
    voice audio.keitaro_v_relief4
    k "Phew. I’m so relieved to hear that, Hunter."

    show hunter smile1 at right2
    voice audio.hunter_v_thinking1
    hu "Why don't we go back to the mess hall for now and enjoy the rest of the party, Keitaro?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush2
    k "Sounds great, Hunter. Let’s go!"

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

    show hunter_costume2 at left2
    show hunter normal1 at left2
    show keitaro_costume at right2
    show keitaro confused1 at right2
    voice audio.keitaro_v_thinking5a
    k "Where is everyone? I can’t see them in this crowd!"

    show hunter talking2 at left2
    voice audio.hunter_v_agree1a
    hu "You’re right… It’s so different seeing the mess hall so full like this."

    show hunter_costume2 at center
    show hunter normal1 at center
    show keitaro_costume at right
    show keitaro normal1 at right
    with move

    show felix_costume at left
    show felix talking1 at left
    with dissolve

    voice audio.felix_v_seto3
    f "Seto? Where are you?"

    show hunter smile1 at center
    voice audio.hunter_v_felix3
    hu "Oh, Felix! We haven’t seen you at all tonight!"

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed2
    k "Wow, that sailor uniform looks really good on you!"

    show felix talking3 at left
    voice audio.felix_v_greeting3b
    f "Hi, guys. And thanks… Ms. Yuri kind of made me wear this. She said it matched my hair and eyes."

    show hunter laugh2 at center
    voice audio.hunter_v_laugh2
    hu "I know how you feel… Ms. Yuri made me wear this too…"
    hu "She said it fits my ‘petite’ frame…"

    show felix talking5 at left
    voice audio.felix_v_conjunction2c
    f "Well, it does suit you quite nicely. I guess Ms. Yuri really has an eye for picking just the right outfits for us all."

    show hunter shy1 at center
    voice audio.hunter_v_agree4e
    hu "Y-Yeah, I guess so… "

    show hunter talking1 at center
    voice audio.hunter_v_conjunction1f
    hu "By the way, Felix, we heard you calling for Seto just now? I thought you two would be together for tonight's party. "

    show felix talking2 at left
    voice audio.felix_v_thinking2a
    f "He said he was going to grab a drink a while ago, but I haven’t seen him since. "

    show keitaro worry3 at right
    voice audio.keitaro_v_apology2
    k "Sorry, Felix, but we haven’t seen Seto either – we actually got back just now. "
    k "You can hang out with us for now if you want! I’m sure Seto’s just around here somewhere."

    show felix talking3 at left
    voice audio.felix_v_agree3a
    f "Sure, I haven’t seen you guys in a few days, anyway."

    show hunter surprised3 at center
    voice audio.hunter_v_surprised2
    hu "Oh, right. That reminds me – what have you been up to during the fundraiser?"

    show felix talking6 at left
    voice audio.felix_v_conjunction2a
    f "Oh, well I went and spoke to my family on the phone… They were just checking up on me to see how I was adjusting here after so long. "
    f "We were talking about the state of the camp, and I guess my father decided that he would pay me a visit-"

    show felix_costume at p4_2
    show felix normal1 at p4_2
    show hunter_costume2 at p4_3
    show hunter normal1 at p4_3
    show keitaro_costume at p4_4
    show keitaro normal1 at p4_4
    with move

    show seto_costume at p4_1
    show seto talking3 at p4_1
    with dissolve

    voice audio.seto_v_felix1
    s "Ah, there you are, Felix!"

    show felix talking2 at p4_2
    voice audio.felix_v_seto7
    f "Seto! Where have you been?"

    show seto laugh2 at p4_1
    voice audio.seto_v_laugh1c
    s "Ahaha, sorry, the line for the drinks was really long. But I got you your favorite!"

    show felix talking4 at p4_2
    voice audio.felix_v_gratitude2b
    f "O-Oh! Thanks, Seto!"

    show keitaro amazed1 at p4_4
    voice audio.keitaro_v_amazed2
    k "Wow, Seto! Your costume looks so cool! What are you dressed up as?"

    show seto laugh2 at p4_1
    voice audio.seto_v_laugh2a
    s "Hehe, I’m a cyber cat! It’s not really a character, but people on the internet are really into it!"

    show hunter normal2 at p4_3
    voice audio.hunter_v_isee1
    hu "I thought it looked familiar… It may have been on a messaging board I used before."

    show seto talking3 at p4_1
    voice audio.seto_v_agree1b
    s "Yeah! I even used to cosplay too, so I’m used to dressing up like this~"

    show keitaro confused1 at p4_4
    voice audio.keitaro_v_thinking2
    k "Umm… What’s a cosplay?"

    show seto surprised1 at p4_1
    voice audio.seto_v_doubt2b
    s "Seriously?! You don’t know what cosplaying is?!"

    show hunter smile1 at p4_3
    voice audio.hunter_v_boastful2
    hu "It’s when you dress up as your favorite character, Keitaro. You usually end up going to big gatherings like conventions when you do."

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_oh7
    k "Ohh, so we’re basically in a convention too then!"

    show seto talking1 at p4_1
    voice audio.seto_v_conjunction3a
    s "Well, I guess you could say that…"

    show keitaro excited2 at p4_4
    voice audio.keitaro_v_hunter1
    k "Hunter! You told me you used to go to conventions too. Do people wear costumes there as well?"

    show hunter talking2 at p4_3
    voice audio.hunter_v_doubt2
    hu "U-Umm… I didn’t mean it like that, Keitaro."

    show seto laugh1 at p4_1
    voice audio.seto_v_laugh1c
    s "Haha! I think Keitaro’s getting it all mixed up!"
    s "Tell you what, guys! I’ll invite you all to come with me next time I attend a convention!"

    show keitaro excited1 at p4_4
    voice audio.keitaro_v_oh8
    k "Ooh! That’d be fun, Seto!"

    show seto talking5 at p4_1
    voice audio.seto_v_agree1b
    s "Yup! There's tons of stuff we can do there! They have shows, live bands, merch, and a lot of food stalls too! "

    show felix talking1 at p4_2
    voice audio.felix_v_thinking2a
    f "Nnn… Now, I’m hungry just from hearing that…"

    show seto talking3 at p4_1
    voice audio.seto_v_agree2a
    s "Oh, that's right. Come on, Felix. I wanna get another slice of pizza before the line gets any longer."

    show felix talking2 at p4_2
    voice audio.felix_v_agree5a
    f "Okay! Bye, guys! See you later!"

    show keitaro talking2 at p4_4
    voice audio.keitaro_v_goodbye1
    k "Bye, Felix! Bye, Seto! Have fun!"

    hide felix_costume
    hide felix talking2
    hide seto_costume
    hide seto talking3
    with dissolve

    show hunter_costume2 at left
    show hunter surprised1 at left
    show keitaro_costume at center
    show keitaro surprised1 at center
    with move

    show aiden_costume at right
    show aiden talking1 at right
    with dissolve

    voice audio.aiden_v_greeting1
    a "Hello, boys~ Enjoying the party?"

    show keitaro amazed1 at center
    voice audio.keitaro_v_amazed2
    k "Whoa! You’re in costume too, Sir Aiden?!"

    show aiden talking4 at right
    voice audio.aiden_v_conjunction2b
    a "I guess it’s one of those ancient pharaoh costumes or something?"

    show hunter amazed1 at left
    voice audio.hunter_v_amazed2
    hu "Wow! It looks really cool, sir!"

    show aiden confused2 at right
    voice audio.aiden_v_conjunction5b
    a "Yuri really insisted on me wearing this one since she said it fit my build. Although, I can’t help but wonder where she got these costumes from…"

    show keitaro worry2 at center
    voice audio.keitaro_v_thinking1
    k "U-Uhh… Sir? I couldn’t help but notice that-"

    show hunter worry1 at left
    voice audio.hunter_v_surprised3b
    hu "Wah! S-Sir Aiden, you’re not wearing any undies!" with vpunch

    show aiden laugh2 at right
    voice audio.aiden_v_oops1c
    a "Whoops! Guess I forgot to put any underwear on! My bad, hahaha!"

    show keitaro shy2 at center
    voice audio.keitaro_v_aah2
    k "A-Ahh… And I think that cloth is see-through too…"

    show hunter surprised2 at left
    voice audio.hunter_v_surprised2
    hu "I-I can see a ring on there…!"

    show aiden laugh1 at right
    voice audio.aiden_v_laugh1
    a "Haha! I didn’t know what this ring was for, so I just squeezed it on my thing here! "
    a "It looks like you and I had the same kind of idea for our costumes, Hunter! It’s rare to see you showing so much skin like that!"

    show hunter shy3 at left
    voice audio.hunter_v_doubt2
    hu "U-Umm… This is Ms. Yuri’s idea too…"

    show aiden laugh2 at right
    voice audio.aiden_v_laugh3a
    a "Hahaha! Makes perfect sense then!"

    show hunter_costume2 at p4_1
    show hunter shy3 at p4_1
    show keitaro_costume at p4_2
    show keitaro normal1 at p4_2
    show aiden_costume at p4_3
    show aiden normal1 at p4_3
    with move

    show yoshinori_costume at p4_4
    show yoshinori talking1 at p4_4
    with dissolve

    voice audio.yoshinori_v_greeting3b
    yo "Howdy, partner! Everyone havin' fun?"

    show hunter amazed2 at p4_1
    voice audio.hunter_v_wow1
    hu "Wow! Scoutmaster Yoshi's a cowboy…!"

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Haha! I guess this costume isn’t as bad as I thought. I was worried Yuri would make me wear something more embarrassing."

    show aiden laugh2 at p4_3
    voice audio.aiden_v_laugh2
    a "Heh. You got off lucky. Just look at how little I've got to cover me."

    show keitaro amazed2 at p4_2
    voice audio.keitaro_v_amazed2
    k "It really suits you though, Scoutmaster Yoshi! I’ve never seen you look so stylish before~"

    show keitaro_costume at p7_5d
    show keitaro excited2 at p7_5d
    show hunter_costume2 at p7_4d
    show hunter normal2 at p7_4d
    show aiden_costume at p7_6d
    show aiden laugh2 at p7_6d
    show yoshinori_costume at p7_7d
    show yoshinori talking1 at p7_7d
    with move

    show natsumi_costume at p7_1d
    show natsumi normal2 at p7_1d
    show yoichi_costume at p7_2d
    show yoichi playful3 at p7_2d
    show hiro_costume at p7_3d
    show hiro laugh2 at p7_3d
    with dissolve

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

    show natsumi talking1 at p7_1d
    voice audio.natsumi_v_yoshinori1
    n "I really like your outfit though, Scoutmaster Yoshi!"
    n "It’s like we’re both people of authority!"

    show yoichi annoyed4 at p7_2d
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, might as well call you both the Fun Police. Is there anything Mr. Perfect doesn’t like?"

    show hunter smile1 at p7_4d
    voice audio.hunter_v_conjunction4d3
    hu "Well, Natsumi does dislike being late…"

    show natsumi talking2 at p7_1d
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

    show keitaro talking2 at p7_5d
    voice audio.keitaro_v_agree1
    k "Sir Aiden is right, Scoutmaster Yoshi. You should take a break every once in a while and have fun with us like this!"

    show yoshinori sad2 at p7_7d
    voice audio.yoshinori_v_compassion4a
    yo "Aww, did I really come off that stressed to everyone? I guess I was just so worried about the camp…"

    show hiro laugh2 at p7_3d
    voice audio.hiro_v_laugh2
    hi "Haha! Guess we know where Natsumi gets it from!"

    show natsumi talking3 at p7_1d
    voice audio.natsumi_v_unsure1b
    n "Well, Scoutmaster Yoshi is only doing his job! It’s not a bad thing."

    show yoichi angry1 at p7_2d
    voice audio.yoichi_v_argh1
    yi "GAH! Would you all quit this snoozefest and just party instead?!"

    show natsumi_costume at p9_1
    show natsumi laugh1 at p9_1
    show yoichi_costume at p9_2
    show yoichi angry1 at p9_2
    show hiro_costume at p9_3
    show hiro laugh2 at p9_3
    show hunter_costume2 at p9_4
    show hunter normal2 at p9_4
    show keitaro_costume at p9_5
    show keitaro talking2 at p9_5
    show aiden_costume at p9_6
    show aiden talking3 at p9_6
    show yoshinori_costume at p9_7
    show yoshinori sad6 at p9_7
    with move

    show yuri_costume at p9_8
    show yuri angry3 at p9_8
    with dissolve

    voice audio.yuri_v_rush1
    yu "Come on, Dad! Everyone is waiting for you!"

    voice audio.goro_v_sigh1
    g "Do I really have to go out there wearing… this?"

    voice audio.yuri_v_agree1c
    yu "Yes, Dad! Everyone else is in costume too, so there’s nothing to be embarrassed about!"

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

    show yoichi annoyed6 at p9_2
    voice audio.yoichi_v_annoyed1
    yi "Aren’t you AT LEAST half-naked all the time?"

    show goro2 angry3 at p9_9
    voice audio.goro_v_angry7a
    g "How many times do I have to tell you not to call me Gramps?! I’m not that old!"

    show keitaro confused1 at p9_5
    voice audio.keitaro_v_surprised6
    k "Is that really Sir Goro inside the costume?!"

    show hiro laugh1 at p9_3
    voice audio.hiro_v_laugh1
    hi "Aww, Sir Goro looks so cute! Your suit is so fluffy!"

    show yoichi playful3 at p9_2
    voice audio.yoichi_v_hah2
    yi "Heh. I bet he’s sweating bullets under all that fur."

    show natsumi confused1 at p9_1
    voice audio.natsumi_v_thinking3a
    n "I guess it is a bit odd to see you dressed like that, sir."

    show hunter laugh1 at p9_4
    voice audio.hunter_v_laugh2
    hu "Sir Goro looks like he would feel like a giant teddy bear in my arms if I hugged him…"

    show yuri_costume at p9_8
    show yuri laugh1 at p9_8
    voice audio.yuri_v_giggle1
    yu "See, Dad? Everyone likes it! "

    show goro2 sigh2 at p9_9
    voice audio.goro_v_sigh3
    g "*sigh* I guess I shouldn’t have expected any different from this group… If this was last year’s scouts, I’d be a laughing stock!"

    show yuri angry1 at p9_8
    voice audio.yuri_v_goro1b
    yu "Don’t think like that, Dad! Camp Buddy is different now!"

    hide natsumi_costume
    hide natsumi thinking1
    hide yoichi_costume
    hide yoichi playful3
    hide hiro_costume
    hide hiro laugh1
    hide hunter_costume2
    hide hunter laugh1
    hide keitaro_costume
    hide keitaro confused1
    with dissolve

    show aiden_costume at p4_1
    show aiden normal1 at p4_1
    show yoshinori_costume at p4_2
    show yoshinori normal1 at p4_2
    show yuri_costume at p4_3
    show yuri talking1 at p4_3
    show goro_costume at p4_4
    show goro2 normal2 at p4_4
    with move

    voice audio.yuri_v_conjunction2
    yu "Anyway! Now that everyone is here, I wanted to let you all know that this party was only made possible through everyone’s hard work this week!"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_agree4a
    yo "Right! You’ve all done so great that I know you’ve more than earned this celebration!"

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
    g "My fellow scouts and scoutmasters, I have nothing but gratitude for each and every one of you tonight. Without you all, none of this success would have been possible for Camp Buddy!"
    g "I must admit that I was ready to close this camp down before I met this year’s scouts, and saw the hard work of your scoutmasters."

    show goro2 talking3 at p4_4
    voice audio.goro_v_gratitude4
    g "But I’ve never been so happy to be proven wrong. I’m incredibly grateful to all of you, and am very pleased to see Camp Buddy is back in its prime!"

    show goro2 grin2 at p4_4
    voice audio.goro_v_compassion2b
    g "So, with that said, everyone please enjoy the rest of the night!"

    scene cg black with fade
    k "{i}This has been such a fun week!{/i}"
    k "{i}And tonight was the perfect finale to the fundraiser! Everyone was dancing and eating and having fun!{/i}"
    k "{i}We all stayed up so late into the night partying! {/i}"
    k "{i}Eventually, most of the other scouts got tired of the celebration and went back to their cabins.{/i}"
    k "{i}Although, a few of us stayed to do a little cleanup before calling it a night...{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_night_lightsoff with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show natsumi_costume at p5_1
    show natsumi normal1 at p5_1
    show keitaro_costume at p5_2
    show keitaro normal1 at p5_2
    show hunter_costume2 at p5_3
    show hunter normal1 at p5_3
    show aiden_costume at p5_4
    show aiden normal1 at p5_4
    show yoshinori_costume at p5_5
    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_agree6c
    yo "Alright. I think everything’s cleaned and tidy now!"

    show aiden talking1 at p5_4
    voice audio.aiden_v_gratitude1
    a "Thanks for helpin’ out, buddies! We knew we could count on you three!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_response1
    n "Our pleasure, sir! It’s the least we can do for letting us have a huge party like this!"

    show aiden laugh2 at p5_4
    voice audio.aiden_v_laugh1
    a "Haha! Yoichi sure had some extra fun, didn't he? He was so wasted!"

    show yoshinori sigh3 at p5_5
    voice audio.yoshinori_v_sigh2
    yo "*sigh* I told you not to bring out the booze like that, Aiden."

    show aiden surprised2 at p5_4
    voice audio.aiden_v_angry1
    a "Hey, don’t blame me! He’s the one who found my stash in the kitchen!"

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_conjunction7a
    yo "A-Anyway! It’s really late now, everyone. I think we should all go head to bed now!"

    show aiden playful4 at p5_4
    voice audio.aiden_v_scheming2
    a "I think so too~ Maybe we can finish up our ‘party’ over there. "

    show yoshinori surprised1 at p5_5
    voice audio.yoshinori_v_aiden2
    yo "A-Aiden! Don’t tell me you’re drunk too?!"

    show yoshinori sigh3 at p5_5
    voice audio.yoshinori_v_sigh2
    yo "*sigh* It’s a good thing the scouts don't look down on us for knowing how to drink in the first place."

    show aiden talking3 at p5_4
    voice audio.aiden_v_compassion2b
    a "Bah! It’s no big deal! It’s not like we’re doing anything embarrassing like walking out completely wasted through the campgrounds."

    show aiden talking1 at p5_4
    voice audio.aiden_v_goodbye2
    a "Well, good night, buddies! See y'all tomorrow!"

    hide aiden_costume
    hide aiden talking1
    hide yoshinori_costume
    hide yoshinori sigh3
    with dissolve

    show natsumi_costume at left
    show natsumi laugh2 at left
    show keitaro_costume at center
    show keitaro normal1 at center
    show hunter_costume2 at right
    show hunter normal1 at right
    with move

    voice audio.natsumi_v_laugh1
    n "Haha! I wonder if Scoutmaster Yoshi remembered that time we saw him drunk on our investigation. He would’ve been so embarrassed."

    show hunter compassion2 at right
    show hunter_sweat1 at right
    voice audio.hunter_v_agree4d1
    hu "Y-Yeah…"

    show natsumi compassion2 at left
    voice audio.natsumi_v_iguess
    n "I guess it can’t be helped. Everyone has had so much fun tonight. Everything from the party games to the food was really great!"

    show keitaro relief4 at center
    voice audio.keitaro_v_relief4
    k "Whew! Speaking of food, I think I’m gonna chill out here for a little bit more, just to settle down my tummy."

    hide hunter_sweat1
    show hunter smile2 at right
    voice audio.hunter_v_laugh2
    hu "I’ll stay with you, Keitaro. "

    show natsumi talking4 at left
    voice audio.natsumi_v_surprised1
    n "Oh! Then I think I should go ahead and prepare our beds a little. I’ve got to make sure Yoichi doesn’t get a hangover and throw up on all our sheets, haha! "

    show natsumi talking1 at left
    voice audio.natsumi_v_goodbye1
    n "See you two at the cabin!"

    hide natsumi_costume
    hide natsumi talking1
    hide hunter_sweat1
    with dissolve

    show keitaro_costume at left2
    show keitaro relief1 at left2
    show hunter_costume2 at right2
    show hunter smile2 at right2
    with move

    voice audio.keitaro_v_relief3
    k "Fwah! Tonight was so much fun, wasn’t it, Hunter? "

    show hunter smile1 at right2
    voice audio.hunter_v_agree4c2
    hu "Hehe, yeah. It seemed like everyone had a really good time. "
    hu "It really is unusual to see the mess hall so quiet now, though…"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "I dunno, Hunter. It’s kind of nice! It’s like we have the whole place just to ourselves!"
    k "Ahh, this reminds me of my first night at camp~"

    show hunter surprised2 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, you mean the welcome party?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Haha it’s funny… you’d think everyone would have changed even a little bit since that day, but everyone is basically still doing the same thing."

    show hunter smile1 at right2
    voice audio.hunter_v_agree1b
    hu "You’re right! It’s just like back then – Yoichi was playing games, Natsumi was cleaning, and Hiro was minding his own business and eating all the food."

    show keitaro talking2 at left2
    voice audio.keitaro_v_but1
    k "But you’ve changed a lot too, though~ "
    k "I still remember when you went missing for a while back at the welcome party."

    show hunter compassion4 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, right. I was reading a book before I came back to see you guys that time."

    show hunter compassion2 at right2
    hu "I was still a little afraid to talk with everyone back then, but it was nice that you were friendly with me, Keitaro."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, who wouldn’t want to be friends with such a cute bunny like you, Hunter? "

    show hunter shy3 at right2
    voice audio.hunter_v_mnn1c
    hu "Nnn… Keitaro, that’s embarrassing…"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Hehe, what are you being so shy for? It’s just the two of us in here, after all!"

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "If you put it that way…"
    hu "You do look sporty in that baseball uniform."

    show hunter smile2 at right2
    voice audio.hunter_v_laugh2
    hu "I like it when you look this boyish; it’s… charming! "

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe! Thanks, Hunter! "

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "And oh! It looks like you’re feeling hot in that jacket from all the partying! Why don’t you take it off?"

    show hunter smile1 at right2
    voice audio.hunter_v_agree1a
    hu "Oh, you’re right, Keitaro. I guess I should."

    hide hunter_costume2
    hide hunter smile1
    show hunter_costume at right2
    show hunter relief4 at right2
    with dissolve

    voice audio.hunter_v_relief4b3
    hu "Ahh… That actually feels a lot better."

    show keitaro_costume at left3
    show keitaro playful1 at left3
    show hunter_costume at right3
    show hunter surprised3 at right3
    with move

    voice audio.keitaro_v_hunter4
    k "Say, Hunter… It’s been quite a while again since we last spent a good time together."
    k "And with you looking like a really naughty bunny tonight..."

    $ shuffle_menu()
    $ working = False
    menu:
        k "And with you looking like a really naughty bunny tonight...{fast}"
        "Let's breed like rabbits.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_costume
            hide keitaro playful1
            show keitaro_costume_blush1 at left3
            hide hunter_costume
            hide hunter surprised3
            show hunter_costume_blush1 at right3
            show hunter surprised3 at right3
            show keitaro wink1 at left3
            voice audio.keitaro_v_hunter1
            k "So, Hunter... I was thinking, since you already look like a rabbit. Maybe you wanna breed like one too~"

            show hunter confused2 at right3
            voice audio.hunter_v_confused1
            hu "B-Breed? "

            show keitaro surprised1 at left3
            voice audio.keitaro_v_oh3
            k "O-Oh...! I mean… Umm…"
            k "I was just thinking we could have a little fun while there wasn't anyone around."
        "Want my carrot?":
            $ working = True
            hide keitaro_costume
            hide keitaro playful1
            show keitaro_costume_blush1 at left3
            hide hunter_costume
            hide hunter surprised3
            show hunter_costume_blush1 at right3
            show hunter surprised3 at right3
            show keitaro wink1 at left3
            voice audio.keitaro_v_scheming1a
            k "Hehe, want my carrot, Hunter? "

            show hunter surprised1 at right3
            voice audio.hunter_v_surprised2
            hu "O-Oh… You mean-"

            show keitaro playful1 at left3
            voice audio.keitaro_v_well1
            k "I've honestly been looking at you all day, and I can't help but want you while you're wearing this~"

            show hunter worry1 at right3
            voice audio.hunter_v_panic7a
            hu "A-Ah…"

            show keitaro playful2 at left3
            voice audio.keitaro_v_laugh4
            k "And now that there isn’t anyone around… I was thinking we could have a private party here, just the two of us."
        "Rub it.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_costume
            hide keitaro playful1
            show keitaro_costume_blush1 at left3
            hide hunter_costume
            hide hunter surprised3
            show hunter_costume_blush1 at right3
            show hunter surprised3 at right3
            show keitaro wink1 at left3
            voice audio.keitaro_v_scheming1b
            k "I wanna rub it, Hunter…"

            show hunter surprised1 at right3
            voice audio.hunter_v_surprised2
            hu "O-Oh… You mean-"

            show keitaro playful1 at left3
            voice audio.keitaro_v_well1
            k "I've honestly been looking at you all day, and I can't help but want you while you're wearing this~"

            show hunter worry1 at right3
            voice audio.hunter_v_panic7a
            hu "A-Ah…"

            show keitaro playful2 at left3
            voice audio.keitaro_v_laugh4
            k "And now that there isn’t anyone around… I was thinking we could have a private party here, just the two of us."
        "Let's go on a bunnymoon.":
            $ working = True
            $ score_hunter += 2
            hide keitaro_costume
            hide keitaro playful1
            show keitaro_costume_blush1 at left3
            hide hunter_costume
            hide hunter surprised3
            show hunter_costume_blush1 at right3
            show hunter surprised3 at right3
            show keitaro playful2 at left3
            voice audio.keitaro_v_rush1
            k "Let’s go on a bunnymoon~"

            show hunter laugh2 at right3
            voice audio.hunter_v_laugh1
            hu "H-Haha…! T-That’s really funny, Keitaro...!"

            show keitaro grin1 at left3
            voice audio.keitaro_v_scheming1a
            k "Hehe, but I do mean it though~"

            show keitaro playful1 at left3
            voice audio.keitaro_v_well1
            k "I've honestly been looking at you all day, and I can't help but want you while you're wearing this~"

            show hunter worry1 at right3
            voice audio.hunter_v_panic7a
            hu "A-Ah…"

            show keitaro playful2 at left3
            voice audio.keitaro_v_laugh4
            k "And now that there isn’t anyone around… I was thinking we could have a private party here, just the two of us."

    show hunter confused1 at right3
    voice audio.hunter_v_doubt3
    hu "Right here…? In the mess hall?"

    show keitaro playful1 at left3
    voice audio.keitaro_v_agree2
    k "Yeah... Only if you're up for it, though... We can just take our time if we're quiet. "

    show hunter shy1 at right3
    voice audio.hunter_v_doit2
    hu "S-Sure, Keitaro… I’d like that too…"


    $ foreplay_bg = "messhall_night"
    $ character = "Hunter"
    $ char1 = "Keitaro"
    $ char2 = "Hunter"
    $ label_afterforeplay = "afterforeplay_day30_hunter"
    $ foreplay_costume_char1 = "costume"
    $ foreplay_costume_char2 = "costume"
    jump foreplay

    label afterforeplay_day30_hunter:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        if minigame_success == True:
            scene cg black with fade
            k "{i}Hunter looked so cute in his bunny outfit, I could barely keep my hands off him, and we massaged each other’s bodies until we were totally turned on.{/i}"
            k "{i}It wasn’t long until I couldn’t take it anymore. Gently, I bent Hunter over a table until his bare butt was up in full view right in front of me.{/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)
            $ location = location_messhall
            show screen location
            show screen timeline
            show screen quick_menu
            play music opposites_attract loop
            play bgsound night loop

            jump day30_hunter_10
        else:
            jump day30_aftersx_huntercostume

    label day30_aftersx_huntercostume:

        scene cg black with fade
        k "{i}Hunter was already way too relaxed after what we just did. I got him some towels and cleaned up the mess we made.{/i}"
        k "{i}After dressing him back up, I’ve decided to cuddle him for a while to rest a little before going back to our cabin.{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day31_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
