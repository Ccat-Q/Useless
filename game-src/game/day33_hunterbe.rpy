label day33_hunterbe:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music fireside loop

    show hunter_sleep at left
    show hunter thinking2 at left
    show keitaro2_sleep at right
    show keitaro2 tired2 at right
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at right
    show keitaro confused1 at right
    voice audio.keitaro_v_thinking5a
    k "Hmm? Hunter’s already awake…"

    show hunter_sleep at left2
    show hunter thinking2 at left2
    show keitaro_sleep at right2
    show keitaro talking1 at right2
    with move

    voice audio.keitaro_v_greeting5a
    k "Good morning, Hunter…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "O-Oh…! You’re…"

    show hunter smile1 at left2
    voice audio.hunter_v_greeting1
    hu "Ah, good morning, Keitaro. I’m… I’m just packing my bags. My parents will be here soon."

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_aah2
    k "Ah… "

    show hunter sad3 at left2
    voice audio.hunter_v_keitaro4
    hu "P-Please, don’t worry, Keitaro… I’ve been thinking a lot since yesterday… "
    hu "I kinda understand why my parents decided to do this… "

    show hunter worry2 at left2
    voice audio.hunter_v_conjunction4b2
    hu "The fact that they would do so much just to secure my future… even I can see how much this means to them."

    show hunter shy3 at left2
    voice audio.hunter_v_soo1b2
    hu "So… please don’t worry about it! I’m sure it’ll turn out fine for me either way!"

    show hunter shy1 at left2
    hu "Let’s just try to be happy with the time we have left and not focus on the bad things…"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at right2
    show keitaro sad2 at right2
    voice audio.keitaro_v_agree5b
    k "R-Right… "

    show hunter_sleep at p5_1
    show hunter normal1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro sad1 at p5_2
    with move

    show natsumi2_sleep at p5_3
    show natsumi2 sad2 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 sad1 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_hunter2a
    n "Hunter… Are you really leaving today…? "

    show hiro2 sad2 at p5_4
    voice audio.hiro_v_agree4a
    hi "Yeah… Isn’t there anything we can do to change your parents' mind?"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_1
    show hunter2 sad6 at p5_1
    voice audio.hunter_v_apology6a3
    hu "Unfortunately, I don’t think so. My parents already decided what they want for me, and I don’t really have any choice but to accept it…"

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_hunter6a
    yi "So what, Twinkerbell? That doesn't mean you just throw in the towel like that."

    show yoichi2 talking4 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Besides, the term's about to end anyway! You're just gonna leave a little earlier than the rest of us."

    show hiro2 confused1 at p5_4
    voice audio.hiro_v_question1
    hi "But with Hunter leaving like this 'cuz of his parents… are they even gonna let him come back to camp next year?"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh! I’m trying to lighten up the mood here, Torch-head! Get a clue, will ya?!"

    show hunter2 smile1 at p5_1
    voice audio.hunter_v_agree1a
    hu "Y-Yeah, Yoichi is right… I really don’t want you guys to be sad just because I’m leaving a little earlier. "

    show hunter2 talking1 at p5_1
    voice audio.hunter_v_conjunction2a
    hu "And it is the end of the term, like he said. I’ve probably already gone through all the great things Camp Buddy had to offer."

    show hunter2 compassion3 at p5_1
    voice audio.hunter_v_soo1a2
    hu "So I was hoping we could spend the time left here having fun instead…!"

    show hunter2_sleep at p6_2
    show hunter2 normal1 at p6_2
    show keitaro_sleep at p6_3
    show keitaro sad1 at p6_3
    show natsumi2_sleep at p6_4
    show natsumi2 normal2 at p6_4
    show hiro2_sleep at p6_5
    show hiro2 sad1 at p6_5
    show yoichi2_sleep at p6_6
    show yoichi2 normal1 at p6_6
    with move

    show yuri_camp at p6_1
    show yuri talking1 at p6_1
    with dissolve

    voice audio.yuri_v_goro11b
    yu "Attention, buddies! "

    hide natsumi2_sleep
    hide natsumi2 normal2
    show natsumi_sleep at p6_4
    show natsumi talking4 at p6_4
    voice audio.natsumi_v_surprised1b
    n "O-Oh! Good morning, Scoutmaster Yuri! Are we going to have an activity today?"

    show yuri talking2 at p6_1
    voice audio.yuri_v_conjunction5b
    yu "W-Well, not exactly an activity. More like a farewell party for our beloved Hunter!"

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at p6_2
    show hunter confused1 at p6_2
    voice audio.hunter_v_confused1
    hu "F-Farewell party…?"

    show yuri talking1 at p6_1
    voice audio.yuri_v_agree2a
    yu "Yes, Hunter. We wanted to do something just for you before you left the camp!"

    show hunter talking1 at p6_2
    voice audio.hunter_v_denial4
    hu "But didn’t my parents say that they'd fetch me first thing in the morning?"

    show yuri talking2 at p6_1
    voice audio.yuri_v_conjunction5a
    yu "Well, after I talked with your parents a little bit more on the phone, they said that they'd be just as fine picking you up by the end of the day after the party."
    yu "Besides, you did so much to help us get the camp back on its feet! It’s only fair we dedicate a little appreciation event to acknowledge that~!"

    show hunter shy2 at p6_2
    voice audio.hunter_v_yuri3
    hu "Y-You really don’t have to do all this for me, Ms. Yuri…"

    show yuri compassion1 at p6_1
    voice audio.yuri_v_sad2b
    yu "Aww, of course we do! You’re part of the Camp Buddy family after all!"

    show hunter sad2 at p6_2
    voice audio.hunter_v_denial4
    hu "B-But—"

    hide yoichi2_sleep
    hide yoichi2 normal1
    show yoichi_sleep at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_rush4c
    yi "Oh, come on, Twinkerbell! Didn’t you just say that we gotta have fun while you’re still here?"

    show yoichi playful1 at p6_6
    voice audio.yoichi_v_hah1
    yi "This party is perfect just for that, right?!"

    hide hiro2_sleep
    hide hiro2 sad1
    show hiro_sleep at p6_5
    show hiro talking2 at p6_5
    voice audio.hiro_v_agree4c
    hi "Yeah! A party for Hunter actually does sound like a lot of fun!"

    show natsumi compassion1 at p6_4
    voice audio.natsumi_v_conjunction2
    n "Come to think of it, we've never had farewell parties during any of the previous terms. So, I’m really excited for this too!"

    show yuri talking1 at p6_1
    voice audio.yuri_v_goodbye2b
    yu "You boys can go change into your uniforms! We’ll be waiting for you at the mess hall!"

    show yoichi playful3 at p6_6
    voice audio.yoichi_v_hah2
    yi "Ha! Last one there won't get any pizza!"

    hide yoichi_sleep
    hide yoichi playful3
    with dissolve

    show hiro panic1 at p6_5
    voice audio.hiro_v_panic1
    hi "W-Wha! There’s pizza?! No way I'm ending up last!"

    hide hiro_sleep
    hide hiro panic1
    with dissolve

    show natsumi compassion5 at p6_4
    voice audio.natsumi_v_laugh1
    n "Haha, those two never change, do they?"

    show natsumi talking1 at p6_4
    voice audio.natsumi_v_rush3
    n "Shall we go too, Hunter? Let’s enjoy this party as much as we can with everyone!"

    show hunter smile1 at p6_2
    voice audio.hunter_v_agree5a
    hu "Y-Yes, Natsumi…!"

    hide hunter_sleep
    hide hunter smile1
    hide natsumi_sleep
    hide natsumi talking1
    with dissolve

    show yuri_camp at left2
    show yuri sad1 at left2
    show keitaro_sleep at right2
    show keitaro sad1 at right2
    with move

    k "..."

    show yuri talking2 at left2
    voice audio.yuri_v_keitaro5
    yu "Aren’t you gonna get changed too, Keitaro?"

    show keitaro panic2 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah, yes, Ms. Yuri…!"

    show yuri compassion1 at left2
    voice audio.yuri_v_compassion3a
    yu "It’s alright, Keitaro… We all know how you must feel about Hunter leaving."

    hide keitaro_sleep
    hide keitaro panic2
    show keitaro2_sleep at right2
    show keitaro2 sad2 at right2
    voice audio.keitaro_v_well2
    k "I… I can understand him leaving early. But his parents didn't even give him a chance to do what he wanted… That's what really makes me feel so sad…"

    show keitaro2 sigh2 at right2

    k "I thought what we did was enough to show them just how much Hunter wanted to follow his dreams… But I guess it wasn’t…"

    show yuri sad2 at left2
    voice audio.yuri_v_keitaro6
    yu "Please don’t blame yourself like this, Keitaro… We did everything we could for Hunter's dreams."
    yu "At this point, we all know for sure this really was just a personal struggle for Hunter."
    yu "We have to understand that his parents know what’s best for him. And that being sad about this won’t help Hunter at all…"

    show keitaro2 shy1 at right2
    k "..."

    show yuri compassion1 at left2
    voice audio.yuri_v_counsel2a
    yu "I’m sure you've noticed by now that everyone is doing their best to be strong for Hunter…"
    yu "So… let’s do our part and make Hunter’s last day here at the camp worth remembering!"

    hide keitaro2_sleep
    hide keitaro2 shy1
    show keitaro_sleep at right2
    show keitaro compassion3 at right2
    voice audio.keitaro_v_confident1
    k "You’re right, Ms. Yuri…! I’ll do my best… for Hunter!"

    show yuri laugh1 at left2
    voice audio.yuri_v_gratitude1
    yu "Thank you, Keitaro. I’m glad you understand."

    show yuri talking1 at left2
    voice audio.yuri_v_goodbye2b
    yu "Now, please get changed as well. I’ll see you boys again at the mess hall."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro compassion1 at p5_3
    show hunter_camp at p5_4
    show hunter laugh1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.hunter_v_laugh2
    hu "I can’t believe the scoutmasters went to all this trouble to throw me a party…! "

    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh1
    hi "Haha, they sure did~! Bro-Aiden cooked stuff extra special for you!"

    show yoichi talking2 at p5_5
    voice audio.yoichi_v_celebrate2
    yi "Hell yeah, this pizza's good! Thanks for the party, Twinkerbell!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "H-Hey, don't hog it all, Wolfboy! Let Hunter have some!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_itsalright3
    n "Haha, it's alright, Hiro. I managed to save a few slices here!"

    show hunter smile1 at p5_4
    voice audio.hunter_v_gratitude1
    hu "Oh, thanks so much, Natsumi!"

    show natsumi compassion2 at p5_1
    voice audio.natsumi_v_keitaro1b
    n "How about you, Keitaro? Wanna get something to eat too?"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_oh3
    k "O-Oh! Sure, Natsumi…!"

    show hunter surprised3 at p5_4
    voice audio.hunter_v_surprised2
    hu "Oh, Keitaro. I just noticed you brought your camera with you. Are you planning to take pictures today?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree2
    k "A-Ah… Yeah!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_idea1
    n "Don't you think now's the best time to snap some photos? Everyone's having tons of fun at the party, after all!"
    n "Maybe you can even give some of the photos to Hunter, so he can have lots of happy memories to remember us by!"

    show keitaro excited2 at p5_3
    voice audio.keitaro_v_compliment1b
    k "That’s a great idea, Natsumi! I’ll definitely do that…!"

    show hunter shy1 at p5_4
    voice audio.hunter_v_really1
    hu "Wahh… You’d really let me have some photos, Keitaro?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_ofcourse2
    k "Of course! You can look at them whenever you miss us!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "Hey! What are you dorks doing over there!"

    show hiro surprised1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh! Oh! I think Keitaro’s gonna take a picture!"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_agree4c
    k "Ah! Yeah, guys! Gather round and let’s take a group photo!"

    show keitaro wink1 at p5_3
    voice audio.keitaro_v_saycheese3
    k "Say cheese!"

    show natsumi grin1 at p5_1
    show hiro grin1 at p5_2
    show hunter smile1 at p5_4
    show keitaro grin1 at p5_3
    show yoichi confident2 at p5_5
    all "Cheese!"

    play sound camerashot
    show keitaro wink1 at p5_3
    voice audio.keitaro_v_goodshot2
    k "There we go! A perfect shot!" with flash
    k "Here, Hunter! You can have this one!"

    show hunter shy1 at p5_4
    voice audio.hunter_v_gratitude2
    hu "Aww! Thank you, Keitaro!"

    show natsumi_camp at p10_3a
    show natsumi normal1 at p10_3a
    show hiro_camp at p10_4a
    show hiro normal1 at p10_4a
    show keitaro_camp_camera at p10_5a
    show keitaro normal1 at p10_5a
    show hunter_camp at p10_6a
    show hunter normal1 at p10_6a
    show yoichi_camp at p10_7a
    show yoichi normal1 at p10_7a
    with move

    show seto_camp at p10_1a
    show seto normal1 at p10_1a
    show felix_camp at p10_2a
    show felix normal1 at p10_2a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show taiga3_camp at p10_9a
    show taiga talking1 at p10_9a
    show eduard_camp at p10_10a
    show eduard normal1 at p10_10a
    with dissolve

    voice audio.taiga2_v_guys1a
    t "G-Guys! I… I just heard the news!"

    show taiga talking2 at p10_9a
    voice audio.taiga_v_hunter2
    t "Is it true, Hunter? Are you really leaving after this party?"

    show yoichi annoyed1 at p10_7a
    voice audio.yoichi_v_insult1
    yi "Idiot. That’s what this whole thing is for!"

    show taiga angry2 at p10_9a
    voice audio.taiga2_v_hey1l
    t "H-Hey…! I didn’t know that…!"

    show hunter shy2 at p10_6a
    voice audio.hunter_v_agree5f
    hu "A-Ah… Yes, Taiga… unfortunately, I am."

    show seto sad3 at p10_1a
    voice audio.seto_v_sad1b
    s "Aww, man! That sucks! And right before the end of the term too?"

    show felix sad5 at p10_2a
    voice audio.felix_v_agree1a
    f "Yeah… it’s gonna be a little strange without you here…"
    f "Even if the camp term is ending soon, I do wish you didn't have to leave early…"

    show eduard worry1 at p10_10a
    voice audio.eduard_v_sad3
    e "Can't say a Hunter-free Camp Buddy is going to be nearly as fun… So sad to see you sashay away…"

    show lee sigh2 at p10_8a
    voice audio.lee_v_sigh3
    l "I bid you farewell, my esteemed friend. I wish you luck as we part ways!"

    show hunter compassion3 at p10_6a
    voice audio.hunter_v_compassion1b
    hu "I-It’s alright, guys! M-Maybe we’ll meet again someday!"
    hu "I really had fun with you guys the past couple weeks! Even if it was a bumpy ride, I enjoyed so much of it! "

    hide taiga3_camp
    hide taiga angry2
    show taiga2_camp at p10_9a
    show taiga2 sigh2 at p10_9a
    voice audio.taiga_v_sigh1
    t "*sigh* Just when I started having real friends…"

    show hunter shy1 at p10_6a
    voice audio.hunter_v_conjunction4b1
    hu "Well, we’ll still be friends even after I leave! "

    show hunter confused2 at p10_6a
    show taiga2 compassion1 at p10_9a
    show lee compassion1 at p10_8a
    show eduard compassion1 at p10_10a
    show seto compassion1 at p10_1a
    show felix compassion1 at p10_2a
    voice audio.hunter_v_thinking1
    hu "Speaking of… what are everybody’s plans after the term, by the way? Camp is about to end, after all."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p10_4a
    show hiro2 confused2 at p10_4a
    voice audio.hiro_v_thinking3a
    hi "Hmm, I’ll probably just stay with my mom~ I live pretty close by so, I might drop by every now and then."
    hi "How about you guys?"

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_unsure1d
    n "I’ll probably just go back to my studies like usual."
    n "I live pretty close to this area too! so I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p10_4a
    show hiro talking2 at p10_4a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    show natsumi sad2 at p10_3a
    voice audio.natsumi_v_thinking2a
    n "I’ll definitely miss all of you though… I’ve never gotten close to anyone like this before."

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least, I’ll have him while you guys aren’t around."

    show yoichi confused3 at p10_7a
    voice audio.yoichi_v_question1c1
    yi "What? You mean, there’s two of you? "

    hide natsumi_camp
    hide natsumi talking3
    show natsumi2_camp at p10_3a
    show natsumi2 confused3 at p10_3a
    voice audio.natsumi_v_confused3a
    n "Have I never told anyone about him? "

    show hunter talking2 at p10_6a
    voice audio.hunter_v_disagree2
    hu "I don’t think so, Natsumi. It’s the first time we’re hearing about it."

    show hunter confused2 at p10_6a
    voice audio.hunter_v_doubt2
    hu "What’s he like?"

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p10_7a
    show yoichi2 playful3 at p10_7a
    voice audio.yoichi_v_hah2
    yi "Probably just a lame cardboard cutout of the same dork!"

    hide natsumi2_camp
    hide natsumi2 confused3
    show natsumi_camp at p10_3a
    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_unsure1d
    n "Ahaha, well, I guess I’ll let you get to know all about him in my route."

    show yoichi2 confused3 at p10_7a
    voice audio.yoichi_v_confused1
    yi "What did you say?"

    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_laugh3
    n "N-Nothing. Nevermind~"

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_yoichi2
    n "Enough about me. What about you, Yoichi? Any plans after Camp Buddy?"

    show yoichi2 confused3 at p10_7a
    voice audio.yoichi_v_confused1
    yi "Huh? Didn’t I tell you guys already?"

    show natsumi talking3 at p10_3a
    voice audio.natsumi_v_disagree3a
    n "I’m afraid you haven’t yet, Yoichi…"

    show yoichi2 talking3 at p10_7a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’ll be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here."
    yi "Plus, Sheriff Brokeback could always use some help with all the stuff for next year's batch."

    show hiro surprised1 at p10_4a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    show yoichi2 talking1 at p10_7a
    voice audio.yoichi_v_whatever1
    yi "Now you know. It’s no big deal."

    show natsumi surprised2 at p10_3a
    voice audio.natsumi_v_surprised1d
    n "Oh, now the reason you’re enrolled here every year makes sense!"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p10_7a
    show yoichi talking1 at p10_7a
    voice audio.yoichi_v_soo1b
    yi "Enough of that! Frogboy, you haven’t told us what your plans after the summer are!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p10_5a
    show keitaro2 awkward1 at p10_5a
    voice audio.keitaro_v_well1
    k "Nothing special – I’ll just be going back to school!"
    k "Though, I was really hoping we could still meet each other after the summer…! You know, maybe to hang out together?"

    show hunter shy2 at p10_6a
    voice audio.hunter_v_thinking1
    hu "Hmm… I’m not so sure about that, Keitaro. I’ll most likely be flying back abroad to my hometown soon."

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro_camp_camera at p10_5a
    show keitaro sad2 at p10_5a
    voice audio.keitaro_v_isee1
    k "O-Oh… I see… "

    show hunter shy1 at p10_6a
    voice audio.hunter_v_conjunction4b1
    hu "T-There’s lots of ways we can keep in touch, though…! We can send letters, and e-mails! We can even call each other if you guys want!"

    show seto talking3 at p10_1a
    show felix compassion1 at p10_2a
    voice audio.seto_v_idea2
    s "Oh! If you guys want, I could make a Dicksword group server for us! That way, we can all just chat online!"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_compliment1c
    k "That sounds like a great idea! Let’s go do that!"

    show natsumi talking1 at p10_3a
    voice audio.natsumi_v_conjunction1
    n "I'm kind of curious - Taiga, Eduard and Lee have been pretty quiet and haven't told us their plans yet."

    hide taiga2_camp
    hide taiga2 sigh2
    show taiga3_camp at p10_9a
    show taiga surprised3 at p10_9a
    voice audio.taiga2_v_surprised2b
    t "A-Ah..! We’re just not used to being in a large group of friends like this."
    t "But we’re really enjoying listening to your stories. We never really got the chance to know about this stuff until now!"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_compassion10
    k "Don’t be shy! Tell us your plans for after camp too! We all want to hear them!"

    show eduard talking1 at p10_10a
    voice audio.eduard_v_conjunction1c
    e "Well, if you insist~ I’ll be the one to go first~!"
    e "Lee and I actually go to the same school~ So, just like everybody else, we’ll be busy with all that again!"

    show eduard playful5 at p10_10a
    voice audio.eduard_v_thinking1b
    e "But if you’re going to ask me personally, I wanna pursue my dream and try to join a modeling agency~!"
    e "I wanna be proud of who I am, and I don’t care what anybody else thinks!"

    show eduard laugh5 at p10_10a
    voice audio.eduard_v_celebrate10c
    e "Soooo… Yeahhh… Wish me luck~"

    show lee talking2 at p10_8a
    voice audio.lee_v_thinking2a
    l "As for me, I’ve recently noticed that I’ve been focusing too much on my mental strength for the past few years. "
    l "I realized that my physical well-being is just as important! So I’m planning to get myself into shape!"

    show lee talking1 at p10_8a
    voice audio.lee_v_taigaisthebest1
    l "I’ll definitely try to build my body to be big and strong just like Taiga!"
    l "With my intellectual prowess, I’m sure I’ll be able to create a fitness program that fits my capacity!"

    show keitaro amazed1 at p10_5a
    voice audio.keitaro_v_amazed2
    k "Wow! That’s really interesting, you guys! I hope it all goes well!"

    show eduard talking1 at p10_10a
    voice audio.eduard_v_gratitude4b
    e "Thanks~"

    show eduard confused1 at p10_10a
    voice audio.eduard_v_conjunction2b
    e "Anyways, since we’re talking about this. I’m curious! What are you doing after camp, Taiga?"

    hide taiga3_camp
    hide taiga surprised3
    show taiga2_camp at p10_9a
    show taiga2 thinking5 at p10_9a
    voice audio.taiga_v_surprised2c
    t "E-Eh? Me?"

    show lee talking2 at p10_8a
    voice audio.lee_v_agree4a2
    l "Yes! You never told us anything about yourself outside of Camp Buddy!"

    show taiga2 talking5 at p10_9a
    voice audio.taiga_v_conjunction3a
    t "Well… I kinda want to apply and do volunteer work here at Camp Buddy."
    t "This place already means a lot to me… So I want to take care of it too."

    show lee surprised1 at p10_8a
    show hunter surprised1 at p10_6a
    show yoichi panic1 at p10_7a
    show taiga2 grin3 at p10_9a
    show keitaro amazed2 at p10_5a
    show hiro surprised2 at p10_4a
    show natsumi surprised1 at p10_3a
    show eduard surprised1 at p10_10a
    show seto surprised6 at p10_1a
    show felix surprised6 at p10_2a
    all "...!"

    voice audio.eduard_v_surprised2e
    e "Say whaaaat?!"

    voice audio.lee_v_surprised4b
    l "I know my vision is impaired, but are my ears defunct as well?!"

    show hiro laugh3 at p10_4a
    voice audio.hiro_v_laugh1
    hi "Hahaha! You got us with that one, Taiga! "

    show taiga2 compassion2 at p10_9a
    voice audio.taiga2_v_swear1c
    t "I-I’m not joking… I’m really serious about it."

    show hunter amazed2 at p10_6a
    voice audio.hunter_v_amazed3
    hu "I never expected to hear that from you, Taiga…"

    show yoichi surprised2 at p10_7a
    voice audio.yoichi_v_question1c2
    yi "WHAT?! Then that means I’m gonna be stuck with this guy for the rest of the year until you guys come back?!"

    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_laugh2
    n "Isn’t that great, Yoichi? You’ll get some company!"

    show taiga2 compassion5 at p10_9a
    voice audio.taiga2_v_swear1a
    t "I promise I won’t cause trouble, Yoichi! I’ll do my best to be useful around here!"

    show yoichi annoyed1 at p10_7a
    voice audio.yoichi_v_doubt2
    yi "What the hell… You’re starting to sound like Mr. Perfect."
    yi "Now I kinda want the old one back. But minus the jerk factor, of course!"

    show keitaro compassion1 at p10_5a
    voice audio.keitaro_v_aww1
    k "Aww~ Don’t say that about Taiga. He’s a really good guy now!"

    show taiga2 thinking5 at p10_9a
    voice audio.taiga2_v_thinking1c
    t "Maybe if we got closer last year, Yoichi, I wouldn’t have ended up doing all those bad things."

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p10_7a
    show yoichi2 playful3 at p10_7a
    voice audio.yoichi_v_hah1
    yi "HA! There’s no way we would’ve gotten close! It was ‘every man for himself’ last year!"

    show natsumi angry2 at p10_3a
    voice audio.natsumi_v_yoichi6
    n "Yoichi, that’s all in the past now! We all get along now, thanks to Keitaro!"

    show yoichi2 angry2 at p10_7a
    voice audio.yoichi_v_apology3
    yi "Hmph! He started it!"

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga3_camp at p10_9a
    show taiga panic1 at p10_9a
    voice audio.taiga2_v_denial1a
    t "W-What..?! I didn’t mean it like that!"

    show yoichi2 pout1 at p10_7a
    voice audio.yoichi_v_vomit1b
    yi "Bleh."

    hide taiga3_camp
    hide taiga panic1
    show taiga2_camp at p10_9a
    show taiga2 shy2 at p10_9a
    voice audio.taiga_v_keitaro1g
    t "Ack! Keitaro, how do you even deal with this guy?"

    hide keitaro_camp_camera
    hide keitaro awkward2
    show keitaro2_camp_camera at p10_5a
    show keitaro2 awkward2 at p10_5a
    voice audio.keitaro_v_well2
    k "Well…"

    show hiro laugh2 at p10_4a
    voice audio.hiro_v_laugh1
    hi "You better get used to his obnoxiousness if you’re gonna stick with him for the whole year, Taiga~"

    show taiga2 sigh2 at p10_9a
    voice audio.taiga_v_sigh1
    t "*sigh*"

    show natsumi compassion1 at p10_3a
    voice audio.natsumi_v_aww1
    n "Aww~ Now, you guys are getting me teary again! I’m going to miss all of these little dogfights!"

    show yoichi2 talking2 at p10_7a
    voice audio.yoichi_v_happy1
    yi "Here’s a tip, you can bully this dork all the time, and he won’t mind! I’ll teach you a bunch of ways you can tease someone without getting into trouble!"

    show taiga2 confident2 at p10_9a
    voice audio.taiga_v_heh4
    t "Heh~ That should be fun!"

    show hunter talking1 at p10_6a
    voice audio.hunter_v_yoichi3
    hu "You better not have Taiga revert back to his old self while we’re gone, Yoichi… "

    show natsumi sigh1 at p10_3a
    voice audio.natsumi_v_sigh3
    n "*sigh* Just when I thought we wouldn’t have any more troublemakers next year… "

    show lee laugh2 at p10_8a
    show hunter laugh3 at p10_6a
    show yoichi2 grin1 at p10_7a
    show taiga2 laugh2 at p10_9a
    show keitaro2 laugh3 at p10_5a
    show hiro laugh3 at p10_4a
    show natsumi laugh2 at p10_3a
    show eduard laugh1 at p10_10a
    show seto laugh1 at p10_1a
    show felix laugh1 at p10_2a
    all "Hahaha!"

    scene cg black with fade
    k "{i}Even if this was a party to say goodbye to Hunter… we all did our best to make sure he had fun and laughed along with us!{/i}"
    k "{i}We didn’t want this to be a sad last day for him… But we couldn't help but all feel a little uneasy for what was going to come after.{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    k "{i}As soon as the party was over, we headed back to the cabin to help Hunter pack all of his stuff...{/i}"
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
    play music fireside loop

    show keitaro2_camp_camera at p4_1
    show keitaro2 sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 normal2 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.natsumi_v_sigh2
    n "There we go… that should be all of Hunter’s stuff."

    show hiro2 sigh3 at p4_3
    voice audio.hiro_v_sigh3a
    hi "*sigh* This is really it, huh?"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Tch. That party ended way too soon."

    show keitaro2 compassion1 at p4_1
    voice audio.keitaro_v_agree4d
    k "Yeah, but I am glad we were able to have a little fun before Hunter left."

    show keitaro2_camp_camera at p5_2
    show keitaro2 normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show hiro2_camp at p5_4
    show hiro2 normal2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show hunter_casual at p5_1
    show hunter smile1 at p5_1
    with dissolve

    voice audio.hunter_v_greeting1
    hu "I’m back, guys!"

    hide keitaro2_camp_camera
    hide keitaro2 normal1
    show keitaro_camp_camera at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_hunter1
    k "Oh, Hunter! Were you able to say goodbye to everyone?"

    show hunter talking1 at p5_1
    voice audio.hunter_v_agree4d1
    hu "Yeah… I went to the office to give all my thanks to Sir Goro and Scoutmaster Yoshi."

    show hunter compassion1 at p5_1
    voice audio.hunter_v_sad3
    hu "I’m… really gonna miss you guys."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww… I’m not really the type who’s good at goodbyes… You’re gonna make me cry, Hunter!"

    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Jeez, get a grip! Twinkerbell’s not dying or anything!"

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_4
    show hiro talking2 at p5_4
    voice audio.hiro_v_agree2b
    hi "Yeah, besides, we can still try and get together outside the camp after the summer!"

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_but3
    n "I know… but I can’t help but get a little emotional at least!"

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "After seeing Hunter grow so much as my friend here in camp, I’m just gonna miss him so much!"

    show hunter compassion3 at p5_1
    voice audio.hunter_v_laugh2
    hu "I’m… I’m really happy I was able to meet and spend time with you guys…"
    hu "You’ve all done so much for me as friends I never thought I’d have. So, please don’t feel too sad."

    show hunter shy1 at p5_1

    hu "You guys are the one who taught me to be stronger, after all. "

    show keitaro sad1 at p5_2
    voice audio.keitaro_v_hunter7
    k "Hunter…"

    play sound whistle
    show hunter surprised1 at p5_1
    voice audio.hunter_v_surprised2
    hu "Ah, the scoutmaster’s whistle…! My parents must be here."
    hu "Oh… I’m gonna miss you guys so much…"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you so much for all the good times, guys. And all the lessons you’ve taught me here in camp. "
    hu "I’ll never forget any of them!"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_hunter6a
    n "Goodbye, Hunter!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_hunter3
    hi "Don’t forget to call us, alright? You’ve got all our numbers!"

    show hunter smile2 at p5_1
    voice audio.hunter_v_agree2a
    hu "Don’t worry, guys! I definitely will!"

    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "And don’t let your parents cut us off, alright? It’s bad enough they’re taking you out of this dump so soon! "

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_hunter1
    k "Hey, Hunter! Let me help you with your bags!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Ah, thank you, Keitaro!"

    hide hunter_casual
    hide hunter smile1
    hide keitaro_camp_camera
    hide keitaro talking1
    with dissolve

    show natsumi_camp at left
    show natsumi normal2 at left
    show hiro_camp at center
    show hiro normal2 at center
    show yoichi2_camp at right
    show yoichi2 normal2 at right
    with move

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at left
    show natsumi2 relief3 at left
    n "..."

    show yoichi2 angry1 at right
    voice audio.yoichi_v_confused1
    yi "What the hell are you crying for now, Mr. Perfect?!"

    show natsumi2 compassion1 at left
    voice audio.natsumi_v_i1
    n "N-No… I’m just… so sad and so happy for Hunter at the same time."

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at center
    show hiro2 sad2 at center
    voice audio.hiro_v_agree4a
    hi "Oh I totally get you, Natsumi."
    hi "It was really weird to see Hunter leaving with a smile on his face like that…"

    show natsumi2 talking2 at left
    voice audio.natsumi_v_unsure1a
    n "Well, I guess Hunter has just grown enough not to focus on his sadness. He probably just wants to make the most out of things right now. "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music summer_beetle_slow loop

    show archer_casual at left
    show archer normal1 at left
    show heather_casual at center
    show heather normal1 at center
    show yuri_camp_cap at right
    show yuri talking2 at right
    voice audio.yuri_v_thinking2
    yu "Hunter should be on his way here. Please wait for a moment."

    show archer talking1 at left
    voice audio.archer_v_response1a
    ar "Of course. "

    show yuri worry2 at right
    voice audio.yuri_v_apology3
    yu "If I may… I just want to apologize for any inconvenience that our faculty or scouts may have caused about this matter."
    yu "It wasn’t our intention to meddle or interfere with what you had planned for your son."

    show heather talking2 at center
    voice audio.heather_v_compassion1a
    he "It’s alright, Ms. Nomoru. I know you were all only just doing your jobs."

    show archer talking2 at left
    voice audio.archer_v_thinking1a
    ar "It’s just, we’re just not sure it’s in our best interests to let Hunter stay somewhere that decides on such unconventional things for his future."
    ar "I’m sure you understand."

    show yuri talking2 at right
    voice audio.yuri_v_agree2a
    yu "I certainly do… "

    show heather sad2 at center
    voice audio.heather_v_worry1a
    he "I just hope Hunter doesn’t hold any hard feelings against us…"

    show archer thinking2 at left
    voice audio.archer_v_forthebest1
    ar "We just had to do what needed to be done. This is all for the best."

    show archer_casual at p6_1
    show archer normal1 at p6_1
    show heather_casual at p6_2
    show heather normal1 at p6_2
    show yuri_camp_cap at p6_3
    show yuri normal1 at p6_3
    with move

    show hunter_casual at p6_5
    show hunter normal1 at p6_5
    show keitaro_camp_camera at p6_6
    show keitaro talking1 at p6_6
    with dissolve

    voice audio.keitaro_v_yuri4
    k "Hunter’s ready, Ms. Yuri...!"

    show yuri_camp_cap at p6_4
    show yuri talking1 at p6_4
    with move

    voice audio.yuri_v_hunter5b
    yu "Are you all set and ready to go, Hunter?"

    show hunter smile1 at p6_5
    voice audio.hunter_v_agree5a
    hu "Yes I am, Ms. Yuri! I’ve already said my goodbyes to everyone! "

    show yuri compassion1 at p6_4
    voice audio.yuri_v_goodbye1
    yu "Except for me. Goodbye, Hunter… I really do hope this isn’t the last time we see each other…"

    show hunter compassion3 at p6_5
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Ms. Yuri! We’ll see each other again someday, I’m sure…! "

    show hunter smile1 at p6_5
    voice audio.hunter_v_keitaro2
    hu "And Keitaro? I think I’ll miss you the most… "

    show hunter talking2 at p6_5
    hu "You’re the reason I became the person I always wanted to be. So… thank you. "

    show keitaro sad2 at p6_6
    voice audio.keitaro_v_hunter5
    k "Don’t say it like that, Hunter… It’s not like this is the last time we’ll see each other… "

    show hunter shy1 at p6_5
    voice audio.hunter_v_conjunction4b1
    hu "I know, Keitaro. I guess I just wanted to tell you before I left…"

    show hunter shy1 at p6_5
    voice audio.hunter_v_goodbye2
    hu "Goodbye, Keitaro."

    show keitaro compassion1 at p6_6
    voice audio.keitaro_v_goodbye1
    k "Goodbye, Hunter! I’ll miss you so much!"

    show hunter_casual at p6_3
    show hunter normal1 at p6_3
    show yuri_camp_cap at p6_5
    show yuri sad1 at p6_5
    with move

    show hunter talking2 at p6_3
    voice audio.hunter_v_mom7
    hu "We can go now, Mom and Dad."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_sunset with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music greatest_memories_sad loop

    show archer_casual at left
    show archer sad2 at left
    show heather_casual at center
    show heather sad1 at center
    show hunter_casual at right
    show hunter normal1 at right
    voice audio.archer_vsu12_line1
    ar "We hope you understand that we’re only doing this for your future, son."

    show hunter thinking2 at right
    voice audio.hunter_vsu12_line1
    hu "Yes… I understand…"

    show heather sad4 at center
    voice audio.heather_vsu12_line1
    he "We’re really sorry that we had to do this… but your father and I just knew that if—"

    hide hunter_casual
    hide hunter normal1
    show hunter2_casual at right
    show hunter2 talking2 at right
    voice audio.hunter_vsu12_line2
    hu "Mom, Dad, please… You don’t have to explain."

    voice audio.hunter_vsu12_line3
    hu "I know that all this time, you two have always just been looking out for me."

    show hunter2 worry2 at right
    voice audio.hunter_vsu12_line4
    hu "You two just want what’s best for my life… and if you guys really think that taking me from Camp Buddy will help me set me straight on the path that you’ve planned out…"

    show hunter2 talking3 at right
    voice audio.hunter_vsu12_line5
    hu "I will respect that."

    show archer sad1 at left
    show heather sad3 at center
    ar "..."
    he "..."

    show hunter2 sad3 at right
    voice audio.hunter_vsu12_line7
    hu "Ever since I was little, you guys were always busy with your work… but now I understand it was all because you were trying to build my future."

    show archer sad2 at left
    voice audio.archer_v_forthebest1
    ar "I’m glad you understand, son…"

    show heather compassion1 at center
    voice audio.heather_v_rush1b
    he "Now, let’s go and put your things into the car… It’ll be a long drive home."

    show hunter2 sad1 at right
    voice audio.hunter_v_agree5a
    hu "Yes, Mom and Dad…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny_slow loop

    show natsumi_camp at p5_3
    show natsumi sad1 at p5_3
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show yuri_camp_cap at p5_4
    show yuri sad1 at p5_4
    show keitaro2_camp_camera at p5_5
    show keitaro2 sad3 at p5_5
    k "..."

    show yuri worry2 at p5_4
    voice audio.yuri_v_counsel2a
    yu "Aww, Keitaro… Cheer up…"

    show keitaro2 sad2 at p5_5
    voice audio.keitaro_v_apology2
    k "I’m sorry, everyone… I’m just going to miss him so much. "

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_keitaro5
    n "We understand, Keitaro… I know I can’t help but feel sad he’s gone too…"

    show hiro2 sigh3 at p5_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* It’s too bad Hunter didn’t even get to finish this camp term with us."

    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_rush4b
    yi "Ugh… Come on! Don’t you dorks start crying again! Or I’m seriously gonna get pissed. "

    show keitaro2 sad1 at p5_5
    k "..."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I’ve come a long way since I joined Camp Buddy with Hunter.{/i}"
    k "{i}Remembering all of the events that happened during my stay here… it all feels just like yesterday.{/i}"
    k "{i}Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…{/i}"
    k "{i}I used to feel afraid when I think that I might forget all of these things in the future…{/i}"
    k "{i}But this place has made me realize that what’s truly important is to enjoy the moment to the fullest with the people around me.{/i}"
    k "{i}Even without all those pictures I’ve taken, I don’t think I’ll ever forget everything that has happened.{/i}"
    k "{i}Especially all the great times I spent with Hunter… We might be going our separate ways after this summer…{/i}"
    k "{i}But I know that all of the memories I’ve shared with him and everyone else in Camp Buddy will always be in my heart.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ after_credits = "day50_hunterbe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
