label day15_taiga:
    $ day = timeline_day15
    $ location = location_cabin
    $ time = timeline_timeday
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}A full week has passed since the sportsfest.{/i}"
    k "{i}Throughout the week, Taiga continued to order me around and give me a hard time…{/i}"
    k "{i}Eventually, I started getting used to it and went along with him willingly.{/i}"
    k "{i}I mean, he’s only making me do his chores… It’s gotten really predictable. {/i}"
    k "{i}I wonder if this will keep going for the rest of the camp? At this rate, he might just make things worse than they are. {/i}"

    scene bg_cabin_taiga_night lightsoff with fade
    play bgsound night loop
    play sound doublewhistle

    show keitaro2_sleep at center
    show keitaro2 tired3 at center
    voice audio.keitaro_v_mnn1a
    k "Hngh… W-What is that sound…?"

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    with move

    show taiga_sleep at right2
    show taiga tired1 at right2
    with dissolve

    voice audio.taiga_v_eduard20
    t "Eduard! Turn off your fucking alarm!"

    show keitaro2_sleep at p4_1
    show keitaro2 tired3 at p4_1
    show taiga_sleep at p4_2
    show taiga tired1 at p4_2
    with move

    show eduard_sleep at p4_3
    show eduard worry1 at p4_3
    show lee_sleep at p4_4
    show lee tired1 at p4_4
    with dissolve

    voice audio.eduard_v_denial3
    e "I-It’s not mine, Taiga! I would never use that god-awful racket as my alarm!"

    hide taiga_sleep
    hide taiga tired1
    show taiga3_sleep at p4_2
    show taiga tired1 at p4_2
    voice audio.taiga_v_response1a
    t "Well, whatever it is, turn that damn thing off!"

    show lee talking2 at p4_4
    voice audio.lee_v_confident3b2
    l "That is assuredly the scoutmaster whistle we are hearing from outside the cabin."
    l "This is quite the conundrum… Aren’t activities supposed to start much later?"

    show keitaro2_sleep at p5_2
    show keitaro2 tired3 at p5_2
    show taiga3_sleep at p5_3
    show taiga surprised1 at p5_3
    show eduard_sleep at p5_4
    show eduard surprised1 at p5_4
    show lee_sleep at p5_5
    show lee surprised1 at p5_5
    with move

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at p5_2
    show keitaro surprised1 at p5_2
    show yoshinori_camp at p5_1
    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_greeting1
    yo "Attention!" with vpunch

    scene bg_cabin_taiga_night lightson
    show keitaro_sleep at p5_2
    show keitaro surprised1 at p5_2
    show yoshinori_camp at p5_1
    show yoshinori talking1 at p5_1
    show taiga3_sleep at p5_3
    show taiga surprised1 at p5_3
    show eduard_sleep at p5_4
    show eduard surprised1 at p5_4
    show lee_sleep at p5_5
    show lee surprised1 at p5_5
    play music camping_time loop
    play sound doublewhistle
    with flash

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p5_1
    show yoshinori2 talking1 at p5_1
    yo "Wake up, everyone! Wake up!" with vpunch

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p5_1
    show yoshinori surprised1 at p5_1
    voice audio.yoshinori_v_surprised1b
    yo "Oh! I didn’t expect to see you all up already! We have a special trip planned for today, and I need everyone to get packed and ready!"

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at p5_2
    show keitaro2 confused3 at p5_2
    voice audio.keitaro_v_surprised6
    k "Pack? Where are we going, sir? "

    show yoshinori laugh1 at p5_1
    voice audio.yoshinori_v_laugh1
    yo "You’ll find out soon, but for now it’s a surprise! We’ll tell you at the campgrounds!"
    yo "Oh, and don’t forget to pack your swimsuits as well!"

    hide taiga3_sleep
    hide taiga surprised1
    show taiga2_sleep at p5_3
    show taiga2 confused1 at p5_3
    voice audio.taiga2_v_confused1b
    t "Swimsuits…?"

    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, I have to wake up the other scouts! I’ll expect you guys to be there in ten minutes!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show keitaro2_sleep at p4_1
    show keitaro2 normal1 at p4_1
    show taiga2_sleep at p4_2
    show taiga2 confused1 at p4_2
    show eduard_sleep at p4_3
    show eduard annoyed2 at p4_3
    show lee_sleep at p4_4
    show lee tired1 at p4_4
    with move

    voice audio.eduard_v_doubt2
    e "Uh, is he serious? Ten minutes is NOT enough time to get my morning beauty routine done! This is like, the worst!"

    show lee talking1 at p4_4
    voice audio.lee_v_agree1c
    l "Indeed… I have a precise body clock which is set to exactly eight hours of slumber a night… Any less and my brain will not be at peak condition."

    show eduard talking3 at p4_3
    voice audio.eduard_v_agree1b
    e "Trueee! They could have like, given us a warning or something! "

    hide keitaro2_sleep
    hide keitaro2 normal1
    show keitaro_sleep at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_well2
    k "W-Well, it is a surprise activity after all- "

    show eduard confused2 at p4_3
    voice audio.eduard_v_question3
    e "UHM, squeeze me? Who asked for your opinion?!"

    hide taiga2_sleep
    hide taiga2 confused1
    show taiga_sleep at p4_2
    show taiga angry2 at p4_2
    voice audio.taiga_v_disagree1
    t "Can you all shut up?! Shit, you're giving me a headache and we haven't even left for this stupid trip yet!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_idea1
    k "Oh! Why don't I start packing your stuff while you take a shower, Taiga? That might help you feel better."

    show taiga panic4 at p4_2
    voice audio.taiga2_v_panic1b
    t "W-Wha– You think you’re in charge here now or something?! Who told you to pack my bags?"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_well2
    k "W-Well, I just thought that’s what you’d want me to do…"

    hide taiga_sleep
    hide taiga panic4
    show taiga3_sleep at p4_2
    show taiga awkward2 at p4_2
    t "..."

    hide taiga3_sleep
    hide taiga awkward2
    show taiga2_sleep at p4_2
    show taiga2 angry5 at p4_2
    voice audio.taiga_v_agree3b
    t "…Fine. But only because I was going to tell you to do it anyways."
    t "You better have all of my stuff ready in time! I’m not gonna be late and get left behind by everyone!"

    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_but2
    k "But I thought you said you didn’t want to go on this trip-"

    hide taiga2_sleep
    hide taiga2 angry5
    show taiga_sleep at p4_2
    show taiga angry6 at p4_2
    voice audio.taiga_v_angry3a
    t "UGHHHHHHHHHH! Just fucking do it!"

    show keitaro2 awkward2 at p4_1
    show keitaro_sweat2 at p4_1
    voice audio.keitaro_v_agree5e
    k "R-Right, I’ll do it now!"

    hide keitaro2_sleep
    hide keitaro2 awkward2
    hide keitaro_sweat2
    with dissolve

    show taiga_sleep at left
    show taiga angry6 at left
    show eduard_sleep at center
    show eduard annoyed1 at center
    show lee_sleep at right
    show lee tired1 at right
    with move

    hide taiga_sleep
    hide taiga angry6
    show taiga2_sleep at left
    show taiga2 angry4 at left
    t "..."

    show lee thinking2 at right
    voice audio.lee_v_thinking2a
    l "Hmm… It appears that Keitaro is strangely compliant to your commands, Taiga."

    show eduard talking2 at center
    voice audio.eduard_v_agree2a
    e "And he’s totally trying to step ahead of what you say… Maybe we should take it up a notch?"
    e "Let's make him shave his head! He'll HATE that!"

    show lee talking1 at right
    voice audio.lee_v_conjunction2c
    l "It would be ideal to make his ordeal more difficult. He is managing too well at the moment."

    hide taiga2_sleep
    hide taiga2 angry4
    show taiga3_sleep at left
    show taiga angry5 at left
    voice audio.taiga_v_disagree4
    t "Would you two just shut up and get ready?!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound bagdrop
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_morning with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop

    show eduard_camp at p4_1
    show eduard normal2 at p4_1
    show lee_camp at p4_2
    show lee normal2 at p4_2
    show taiga3_camp at p4_3
    show taiga normal2 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro normal1 at p4_4

    $ renpy.pause (1.0, hard=True)

    show eduard_camp at p8_1a
    show eduard normal2 at p8_1a
    show lee_camp at p8_2a
    show lee normal2 at p8_2a
    show taiga3_camp at p8_3a
    show taiga normal2 at p8_3a
    show keitaro_camp_camera at p8_4a
    show keitaro normal1 at p8_4a
    with move

    show hiro_camp at p8_5a
    show hiro talking2 at p8_5a
    show hunter_camp_cap at p8_6a
    show hunter normal1 at p8_6a
    show yoichi_camp at p8_7a
    show yoichi normal1 at p8_7a
    show natsumi_camp at p8_8a
    show natsumi normal1 at p8_8a
    with dissolve

    voice audio.hiro_v_greeting2c
    hi "Hey, Keitaro! "

    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_greeting5b
    k "Oh, good morning everyone! "

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p8_5a
    show hiro2 confused1 at p8_5a
    voice audio.hiro_v_confused1
    hi "What’s up with the sudden trip? Scoutmaster Yoshi barged into our cabin and woke us up so early…."

    show keitaro talking2 at p8_4a
    voice audio.keitaro_v_agree4a
    k "Yeah, he just woke us up too. He didn’t tell us what the activity was, though. He just asked us to pack some things…"

    voice audio.keitaro_v_natsumi10
    k "Do you know about it, Natsumi?"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p8_8a
    show natsumi2 confused2 at p8_8a
    voice audio.natsumi_v_conjunction2
    n "I have no idea, actually. Scoutmaster Yoshi never mentioned any trip the last few days, so I was just as surprised as you guys this morning."

    show keitaro excited1 at p8_4a
    voice audio.keitaro_v_excited2
    k "I guess it’s really a surprise for us then! I’m excited!"

    show hunter talking4 at p8_6a
    voice audio.hunter_v_surprised2
    hu "Oh, and I see you brought your camera too. This reminds me of your first outdoor activity together with us, Keitaro. "

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p8_7a
    show yoichi2 annoyed2 at p8_7a
    voice audio.yoichi_v_annoyed2
    yi "Tch, don’t get too excited. I’m sure it’s something lame like usual."

    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_well1
    k "Well, whatever it is, it’s always fun when we’re together!"

    show taiga thinking2 at p8_3a
    t "..."

    hide taiga3_camp
    hide taiga thinking2
    show taiga_camp at p8_3a
    show taiga angry2 at p8_3a
    voice audio.taiga2_v_hey1h
    t "Hey! Who told you that you could talk to them?!"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p8_4a
    show keitaro2 worry1 at p8_4a
    voice audio.keitaro_v_aah2
    k "A-Ah…"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p8_5a
    show hiro angry1 at p8_5a
    voice audio.hiro_v_wait3c1
    hi "You can’t tell Keitaro who he can and can’t talk to! Who do you think you are?!"

    show taiga confident4 at p8_3a
    voice audio.taiga_v_boastful2
    t "The person that won fair and square in the bet your 'leader' was stupid enough to make! "

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p8_8a
    show natsumi shy2 at p8_8a
    voice audio.natsumi_v_disagree3a
    n "Just because you won the bet doesn’t mean you own Keitaro, Taiga… "

    show hunter worry2 at p8_6a
    voice audio.hunter_v_request1
    hu "Besides, we were just trying to have a normal conversation with him…"

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at p8_4a
    show keitaro talking2 at p8_4a
    voice audio.keitaro_v_guys1d
    k "I-It’s alright guys, l-let’s not argue… The scoutmasters are here to announce something. "

    show natsumi talking4 at p8_8a
    voice audio.natsumi_v_agree3a
    n "Ah! You’re right… It looks like Scoutmaster Yoshi is calling for attention!"

    hide eduard_camp
    hide eduard normal2
    hide lee_camp
    hide lee normal2
    hide taiga_camp
    hide taiga confident4
    hide keitaro_camp_camera
    hide keitaro talking2
    hide hiro_camp
    hide hiro angry1
    hide hunter_camp_cap
    hide hunter worry2
    hide yoichi2_camp
    hide yoichi2 annoyed2
    hide natsumi_camp
    hide natsumi talking4
    with dissolve

    show aiden_camp at left
    show aiden normal1 at left
    show yoshinori_camp at center
    show yoshinori normal1 at center
    show yuri_camp_cap at right
    show yuri normal1 at right
    with dissolve

    voice audio.yoshinori_v_assemble1
    yo "Alright! Is everybody here?"

    show yuri compassion2 at right
    voice audio.yuri_v_apology1
    yu "We’re sorry we had to wake up all of you this early!"

    show aiden laugh2 at left
    voice audio.aiden_v_compassion3c
    a "Don’t worry, guys! I think you’ll see it’s going be worth it… because we’re all going to the beach!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_excited1
    yo "The beach is exclusively reserved for us for a couple days! Isn’t that exciting?!"

    show yuri playful1 at right
    voice audio.yuri_v_agree1c
    yu "I know I’m excited! I will get to see all of you half na-"

    show yoshinori awkward1 at center
    voice audio.yoshinori_v_yuri5a
    yo "Yuri…!"

    show yoshinori awkward2 at center
    voice audio.Yoshinori_v_conjunction1b
    yo "Anyway..! This is all thanks to our camp president, Sir Goro, for arranging this trip with his business partner!"

    show aiden surprised2 at left
    voice audio.aiden_v_surprised2b
    a "Oh! Speaking of which, is Gramps going to come along?"

    show aiden_camp at p4_1
    show aiden surprised2 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori awkward2 at p4_2
    show yuri_camp_cap at p4_4
    show yuri playful1 at p4_4
    with move

    show goro2_camp at p4_3
    show goro2 talking7 at p4_3
    with dissolve

    voice audio.goro_v_agree4a
    g "Yes. ‘Gramps’ is indeed going to come along."

    show goro2 thinking2 at p4_3
    g "I was just having a hard time gearing up in this uniform… It’s been quite a while."

    show yuri compassion1 at p4_4
    voice audio.yuri_v_surprised2b
    yu "Wow! It’s been a while since I last saw you wear that uniform, Dad."

    show yoshinori confident1 at p4_2
    voice audio.yoshinori_v_sir1a1
    yo "You look good in it, sir!"

    show goro2 thinking4 at p4_3
    voice audio.goro_v_ignored1
    g "*clears throat*"

    hide aiden_camp
    hide aiden surprised2
    show aiden2_camp at p4_1
    show aiden2 grin1 at p4_1
    voice audio.aiden_v_happy1
    a "Yeah! You look a lot less scary this way, Gramps!"

    show goro2 talking2 at p4_3
    voice audio.goro_v_conjunction1c
    g "ANYWAY!"

    voice audio.goro_v_assemble1b
    g "I want you all to listen!"
    g "When we arrive at our destination, the beach will be clean, and we will leave with it clean."

    show goro2 talking8 at p4_3
    voice audio.goro_v_conjunction3a
    g "No gadgets are allowed, no loitering, no staying up any later than 8:00 PM, no wandering off too far, no-"

    show goro2 surprised3 at p4_3
    show yuri angry1 at p4_4
    voice audio.yuri_v_goro1b
    yu "Dad, you’re being way too strict… We already talked about this."

    show goro2 sigh2 at p4_3
    voice audio.goro_v_sigh3
    g "*sigh* Fine…"

    show goro2 thinking2 at p4_3
    voice audio.goro_v_yoshinori1
    g "Yoshinori, carry on."

    show aiden2 normal1 at p4_1
    show yoshinori surprised1 at p4_2
    hide goro2_camp
    hide goro2 thinking2
    show goro_camp at p4_3
    show goro normal1 at p4_3
    show yuri normal1 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "R-Right..!"

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at p4_2
    show yoshinori2 talking2 at p4_2
    yo "So, all of us are going to head towards the beach by foot! I must warn you that it won’t be a walk in the park!"
    yo "We’ll be passing through the forest then through the fields!"
    yo "No one should separate from the group for any reason! I will be keeping an eye on each and every one of you!"
    yo "Is that clear?!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_confident1
    yo "We’ll be embarking now! Follow my lead!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound trekking
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show taiga3_camp at p6_2
    show taiga normal1 at p6_2
    show lee_camp at p6_3
    show lee normal1 at p6_3
    show eduard_camp at p6_4
    show eduard laugh1 at p6_4
    show keitaro_camp_camera at p6_6
    show keitaro normal1 at p6_6
    voice audio.eduard_v_celebrate7c
    e "Can you all believe it?! We’re going on an island escapade! Finally, someplace fabulous for once! "
    e "And if this is my debut at the beach, I’m going to need to look my best~"

    show eduard laugh2 at p6_4
    voice audio.eduard_v_boastful1
    e "I’ve already got my new sparkling swimsuit ready! Imagine how fabulous I’ll look once I get a nice deep tan~"

    show lee thinking2 at p6_3
    voice audio.lee_v_thinking2a
    l "I do not understand why you would go through the trouble to expose yourself to dangerous ultraviolet rays from the sun for cosmetic purposes."

    show lee talking2 at p6_3
    voice audio.lee_v_thinking1
    l "Even with the aid of products such as a tanning lotion, the risk of getting sunburned is high. And knowing you, Eduard, you will indeed be careless when it comes to aesthetics. "

    show eduard annoyed2 at p6_4
    voice audio.eduard_v_lee4
    e "Ugh! Lee! Do you really have to ruin everything by making it so freaking technical?!"
    e "The tanning lotion I so cleverly brought on this trip has sunscreen too, so you don’t have to worry about that ultraviolet mumbo-jumbo you’re talking about. "

    show lee talking3 at p6_3
    voice audio.lee_v_agree3b1
    l "If you insist, but don’t say I didn’t warn you if you catch any skin disease due to overexposure from the sun’s radiation. "
    l "In addition, there’s the possibility that it could make you appear aged."

    show eduard surprised1 at p6_4
    voice audio.eduard_v_surprised1b
    e "*gasp* A-Aging…?! Tell me that’s not true! You’re just making that up!"

    show lee talking2 at p6_3
    voice audio.lee_v_surprised4a
    l "Seriously, you’re more concerned about the aging than the skin disease…? "

    show eduard_camp at p6_3
    show eduard talking1 at p6_3
    show lee_camp at p6_4
    show lee normal1 at p6_4
    with move

    voice audio.eduard_v_taiga11
    e "Say, Taiga~ What do you think? "

    hide taiga3_camp
    hide taiga normal1
    show taiga_camp at p6_2
    show taiga annoyed3 at p6_2
    voice audio.taiga_v_wtf3
    t "What the hell are you asking me for?! Do I look like I know the answer to bullshit like that?"

    show eduard surprised2 at p6_3
    voice audio.eduard_v_scared1
    e "Alright, alright, sorry…!"

    show taiga angry2 at p6_2
    voice audio.taiga_v_rush1c
    t "Just keep fucking marching already. I wanna get this hike over with."

    show taiga_camp at p6_1
    show taiga angry2 at p6_1
    with move

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at p6_1
    show taiga angry1 at p6_1
    show eduard sigh2 at p6_3
    voice audio.eduard_v_sigh2
    e "*sigh* I just wanted to make sure I looked my best for my leg shots on Instaglam..."

    show lee talking2 at p6_4
    voice audio.lee_v_confused3
    l "L-Leg shots…?"

    show eduard talking1 at p6_3
    voice audio.eduard_v_conjunction1b
    e "You know! Like those celebs chilling on the beach who post the view of the water with only their legs in the picture! "

    show eduard laugh1 at p6_3
    voice audio.eduard_v_laugh2
    e "Ooh~! I can already imagine, I could be chilling on the beachside enjoying a pinkity drinkity~!"

    show lee sigh2 at p6_4
    voice audio.lee_v_sigh3
    l "*sigh* I’m not even going to inquire what beverage that is…"

    show keitaro_camp_camera at p6_5
    show keitaro talking1 at p6_5
    with move

    voice audio.keitaro_v_eduard1
    k "I-If you need help taking some pictures, Eduard, I brought my camera with me…!"
    k "I don't know what Instaglam is, but I do love taking pictures of people! And the beach is a perfect place for great shots!"

    show eduard annoyed1 at p6_3
    voice audio.eduard_v_annoyed3
    e "Ew! Were you eavesdropping on our chat?!"

    show keitaro panic1 at p6_5
    voice audio.keitaro_v_aah2
    k "A-Ah, I didn’t mean to... I just thought you might want me to take pictures of you."

    show eduard confused2 at p6_3
    voice audio.eduard_v_doubt2
    e "And why would I want that? We’ve already been over the fact that you have no sense of fashion or creativity. "

    show lee tired2 at p6_4
    voice audio.lee_v_insult2a
    l "What irritates me more is that you’re breaking the rules by bringing a gadget with you when the camp president specifically instructed us not to!"

    hide keitaro_camp_camera
    hide keitaro panic1
    show keitaro2_camp_camera at p6_5
    show keitaro2 confused2 at p6_5
    voice audio.keitaro_v_well2
    k "W-Well… Scoutmaster Yoshi did give me permission to keep it, as long as I used it productively…"

    show lee talking3 at p6_4
    voice audio.lee_v_ugh1a1
    l "Ugh… It is incomprehensible that they continuously make exceptions to the rules for you!"

    show eduard angry5 at p6_3
    voice audio.eduard_v_insult1b
    e "More importantly, you not knowing what Instaglam is is a total fashion crime! I can’t believe you’re THAT uncivilized."

    show lee talking2 at p6_4
    voice audio.lee_v_conjunction2c
    l "To be perfectly fair, Ed, I don’t quite grasp the benefit of that social media application either."
    l "If anything, it only puts your self-esteem at risk by being fed with unrealistic expectations in an environment of that nature."

    show eduard talking1 at p6_3
    voice audio.eduard_v_celebrate6b
    e "What-EVER, Lee! Nothing’s gonna stop me on my road to becoming a beach supermodel goddess~"

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at p6_5
    show keitaro talking1 at p6_5
    voice audio.keitaro_v_encourage2
    k "W-Well if you do change your mind, I’d be happy to help you out, Eduard."

    show eduard angry5 at p6_3
    voice audio.eduard_v_annoyed5b
    e "UGH FINE, if you insist! I know you can’t resist my beauty anyways. Just make sure only to take my most photogenic angles! I’m going for that sunkissed-mermaid-eleganza look! "

    show taiga annoyed1 at p6_1
    show lee sigh2 at p6_4
    voice audio.lee_v_sigh3
    l "*sigh* You are extremely persistent with this hazardous endeavor, Ed."

    show lee talking3 at p6_4
    voice audio.lee_v_conjunction2a
    l "Although it’s true that it’s incredibly unlikely your skin will be damaged with one session of tanning, I would still suggest putting on aloe lotion right after to prevent it from burning."
    l "When it comes to the pale and fairer skin types such as Eduard here, a good fifteen minutes will be an appropriate duration."

    show lee confident2 at p6_4
    voice audio.lee_v_conjunction3b5
    l "Your skin reaches a tanning cut-off point when it physically can't produce any more melanin, the tanning pigment, so it's pointless to lounge in the sun all day."

    show keitaro amazed1 at p6_5
    voice audio.keitaro_v_amazed2
    k "Oh wow, Lee! It seems like you know a lot about stuff like this! "

    show lee confident4 at p6_4
    voice audio.lee_v_scheming3b
    l "Haha! Impressed? Well I do dabble in biology and cosmetic books since Eduard always obsesses over these kinds of things."

    show taiga angry1 at p6_1
    show eduard talking1 at p6_3
    voice audio.eduard_v_agree2b
    e "Well, I have to admit, whenever I buy and try out new cosmetics, I always ask Lee to read the ingredients to see if it’s safe to use on someone with flawless skin like me."
    e "I wouldn’t be caught dead with a rash."

    show keitaro talking1 at p6_5
    voice audio.keitaro_v_idea1
    k "Oh I just had an idea, Eduard!"
    k "You know what would suit a nice beach getup? A nice tropical flower necklace!"

    show eduard confident2 at p6_3
    voice audio.eduard_v_scheming2
    e "SQUEEEEEEEEEE!!!! That’s FABULOUS!"
    e "Wow-luau couture here I come~! "

    show lee thinking1 at p6_4
    voice audio.lee_v_thinking1
    l "Interesting, this time of the year is indeed the most prominent time for hibiscus flower growth, which is ideal for such a concept."

    show eduard laugh1 at p6_3
    voice audio.eduard_v_celebrate10c
    e "Yasss! Lee, help me spot some flowers then! I need plenty for my necklace~"

    show lee thinking2 at p6_4
    voice audio.lee_v_thinking3a2
    l "Alright! The most likely locations on our current hike are…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Eduard, Lee, and I continued to chat as we hiked through the forest… For once I felt really welcome around the two of them… {/i}"
    k "{i}It was a nice surprise that they were willing to open up around me. I guess they’re not really as bad as I thought they were…{/i}"
    k "{i}Although…{/i}"
    k "{i}Taiga stayed a good way ahead of us, keeping out of the conversation… I guess he’s not as ready as these two are…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}After passing through the forest, we reached the open fields where the scoutmasters decided to give everyone a break from hiking.{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fields_day with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop
    play bgsound2 windy loop

    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_greeting2
    yo "Alright, everyone! We’re going to take a short break! We’re halfway to our destination!"
    yo "Please enjoy the snacks Sir Aiden has prepped for all of you!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_conjunction6a
    yo "Make sure to replenish your energy! We’ll be continuing our trek after several minutes!"

    hide yoshinori_camp
    hide yoshinori smile1
    with dissolve

    show taiga3_camp at p4_1
    show taiga annoyed1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro normal1 at p4_2
    show eduard_camp at p4_3
    show eduard angry4 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    with dissolve

    voice audio.eduard_v_sad3
    e "Ugh, thank god we get a break! If we kept going, I would have sweat off my foundation!"
    e "But hey, look at all these flowers! I hope these scoutmasters have some string for me, or this would be like, a disaster!"

    show eduard talking2 at p4_3
    voice audio.eduard_v_lee4
    e "Lee, you’re coming with me."

    show lee talking2 at p4_4
    voice audio.lee_v_confused4
    l "What? Why?"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_question3
    e "Hello?! I’m gonna apply some touch-ups and I need someone to tell me if I look fabulous or not!"

    show lee tired2 at p4_4
    voice audio.lee_v_ugh1a3
    l "Ugh… Fine…"

    hide eduard_camp
    hide eduard annoyed1
    hide lee_camp
    hide lee tired2
    with dissolve

    show taiga3_camp at left
    show taiga annoyed1 at left
    show keitaro_camp_camera at right
    show keitaro normal1 at right
    with move

    $ renpy.pause (1.0, hard=True)

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at right
    show keitaro2 awkward1 at right
    k "..."

    $ renpy.pause (1.0, hard=True)

    show keitaro2_camp_camera at right2
    show keitaro2 relief3 at right2
    with move

    voice audio.keitaro_v_relief3
    k "W-Wheww… The breeze is nice, huh Taiga? We must be close to the beach."

    show taiga thinking3 at left
    t "..."

    $ renpy.pause (1.0, hard=True)
    show keitaro2 thinking1 at right2
    k "..."

    $ renpy.pause (1.0, hard=True)
    show keitaro2 talking1 at right2
    voice audio.keitaro_v_compassion4
    k "Umm… You were really quiet the whole hike, Taiga… Is everything alright?"

    show taiga annoyed3 at left
    voice audio.taiga_v_annoyed4a
    t "I’m fine."

    show keitaro2 confused3 at right2
    voice audio.keitaro_v_unsure4b
    k "Are you sure? You look like you might not be feeling well…"

    show taiga annoyed2 at left
    voice audio.taiga_v_worry1b
    t "Can’t you take a hint? I said I’m fine! "

    $ shuffle_menu()
    $ working = False
    menu:
        t "Can’t you take a hint? I said I’m fine! {fast}"
        "You can tell me what's wrong.":
            $ score_taiga -= 1
            $ working = True
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_taiga7
            k "Y-You can tell me what’s wrong…"

            show taiga annoyed2 at left
            voice audio.taiga_v_disagree3
            t "How many times do I have to fucking say I'm fine?! "

            show taiga angry2 at left
            voice audio.taiga_v_thefuck3
            t "God damn, you're too fucking persistent!"

            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at right2
            show keitaro panic1 at right2
            voice audio.keitaro_v_aah2
            k "A-Ah I'm sorry, Taiga... I didn't mean to-"

            voice audio.taiga_v_rush1b
            t "Why don't you just make yourself useful and go get some water?!"
            t "At least you'll be out of my sight then!"

            hide keitaro_camp_camera
            hide keitaro panic1
            show keitaro2_camp_camera at right2
            show keitaro2 sad2 at right2
            k "..."

            show taiga annoyed2 at left
            voice audio.taiga_v_nowwhat2a
            t "Well?! What are you waiting for? Get out of here! "

            hide keitaro2_camp_camera
            hide keitaro2 sad2
            show keitaro_camp_camera at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5a
            k "R-Right! I’ll be right back!"

            hide keitaro_camp_camera
            hide keitaro talking2
            with dissolve

            show taiga annoyed4 at left
            voice audio.taiga2_v_annoyed1a
            t "Ugh…"
        "I'll leave you alone then.":
            $ working = True
            hide keitaro2_camp_camera
            hide keitaro2 confused3
            show keitaro_camp_camera at right2
            show keitaro sad2 at right2
            voice audio.keitaro_v_agree5c
            k "I-I’ll leave you alone then."

            show taiga annoyed1 at left
            voice audio.taiga_v_annoyed3b
            t "Good."

            show taiga angry2 at left
            voice audio.taiga_v_rush1b
            t "Go fetch me some water while you’re at it."

            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5a
            k "R-Right! I’ll be right back!"

            hide keitaro_camp_camera
            hide keitaro talking2
            with dissolve

            show taiga annoyed4 at left
            voice audio.taiga2_v_annoyed1a
            t "Ugh…"
        "Let's just chill then.":
            $ working = True
            $ score_taiga += 1
            hide keitaro2_camp_camera
            hide keitaro2 confused3
            show keitaro_camp_camera at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5e
            k "O-Okay…! Let’s just chill here then."

            show taiga annoyed4 at left
            voice audio.taiga_v_idiot14
            t "*mumbles* You’re such an idiot…"

            hide keitaro_camp_camera
            hide keitaro talking2
            show keitaro2_camp_camera at right2
            show keitaro2 thinking1 at right2
            k "..."

            show taiga annoyed4 at left
            voice audio.taiga_v_annoyed4a
            t "It’s hard to relax with you breathing down my neck, you dork."

            show taiga talking2 at left
            voice audio.taiga_v_rush1c
            t "Know what? Just go fetch me some water."

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5a
            k "O-Oh, sure Taiga…!"
            k "I’ll be right back!"

            hide keitaro_camp_camera
            hide keitaro talking2
            with dissolve

            hide taiga3_camp
            hide taiga talking2
            show taiga2_camp at left
            show taiga2 sigh2 at left
            voice audio.taiga_v_sigh2
            t "*sigh*"
        "How about some water?":
            $ working = True
            $ score_taiga += 2
            hide keitaro2_camp_camera
            hide keitaro2 confused3
            show keitaro_camp_camera at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_taiga3
            k "Ah, how about some water, Taiga? You must be dehydrated from the hike!"

            show taiga annoyed4 at left
            voice audio.taiga_v_idiot14
            t "*mumbles* You’re such an idiot…"

            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at right2
            show keitaro2 thinking1 at right2
            k "..."

            show taiga talking2 at left
            voice audio.taiga_v_rush1c
            t "Well? Where’s my water?"

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5a
            k "R-Right! I’ll be right back!"

            hide keitaro_camp_camera
            hide keitaro talking2
            with dissolve

            hide taiga3_camp
            hide taiga talking2
            show taiga2_camp at left
            show taiga2 sigh2 at left
            voice audio.taiga_v_sigh2
            t "*sigh*"




    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_fields_day with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound birds loop
    play bgsound2 windy loop

    show keitaro_camp_camera at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_relief3
    k "Whew… Taiga’s still his usual stingy self. I’m starting to feel like I haven’t made any progress even after a week of staying with him."

    show keitaro talking1 at center
    voice audio.keitaro_v_confident1
    k "I won’t get to know him better unless I step up my game."
    k "What can I do to get him interested to talk or at least… "

    show keitaro_camp_camera at p5_1
    show keitaro normal1 at p5_1
    with move

    show natsumi_camp at p5_4
    show natsumi talking1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    with dissolve

    voice audio.natsumi_v_keitaro3
    n "Keitaro! "

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_natsumi1
    k "Oh, Natsumi! What are you guys up to?"

    show keitaro_camp_camera at left
    show keitaro normal1 at left
    show natsumi_camp at center
    show natsumi talking1 at center
    show yoichi2_camp at right
    show yoichi2 annoyed1 at right
    with move

    voice audio.natsumi_v_unsure2
    n "Ah, as you can see, Yoichi and I volunteered to hand out snacks and drinks to the campers!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at right
    show yoichi annoyed1 at right
    voice audio.yoichi_v_question1b1
    yi "Volunteered? You tricked me into doing your chores!"

    show natsumi talking4 at center
    voice audio.natsumi_v_compassion7b
    n "Now, now, Yoichi, that’s not true! You were sitting bored and told me you wanted something to do, remember?"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at right
    show yoichi2 annoyed2 at right
    voice audio.yoichi_v_annoyed4
    yi "Tch! If you weren’t looking so pathetic carrying all those bottles by yourself, I wouldn’t have even bothered!"
    yi "Your stick arms can’t hold them all anyway!"

    show natsumi laugh1 at center
    voice audio.natsumi_v_itsalright3
    n "Hahaha, it’s alright to admit that you wanted to help too, Yoichi~"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_rage3
    yi "Shut up, Mr. Perfect."

    show natsumi talking2 at center
    voice audio.natsumi_v_conjunction1
    n "Anyways, Keitaro, did you want a water bottle?"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree4b
    k "Oh, yes! I was hoping to get one for Taiga. He’s resting over there."

    show yoichi2 confused3 at right
    voice audio.yoichi_v_confused1
    yi "So you’re still an errand boy for that little runt, huh? How much of his shit are you gonna take before that bet is over?"

    show keitaro talking2 at left
    voice audio.keitaro_v_disagree3c
    k "I-It’s not like that anymore, Yoichi! Taiga hasn’t really been ordering me around as much the last few days."

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at right
    show yoichi playful3 at right
    voice audio.yoichi_v_agree9c
    yi "Yeah, because you’re already kissing his ass on your own! I haven’t seen that jerk lift a finger for a chore in a week—you’ve been doing them all!"

    show keitaro worry1 at left
    voice audio.keitaro_v_well2
    k "W-Well... They haven't been forcing me to... I've been volunteering..."

    show yoichi talking1 at right
    voice audio.yoichi_v_unimpressed3
    yi "Look, I don’t know how your little plan is going so far to make that twerp play nice, but you better not let your guard down."
    yi "That little brat caused hell to break loose last year, and I know none of us wanna deal with that bullshit again."

    show keitaro confused3 at left
    voice audio.keitaro_v_confused2
    k "Last year…?"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh3
    k "Oh, that reminds me! I actually wanted to ask you and Natsumi something about that!"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at center
    show natsumi2 confused1 at center
    voice audio.natsumi_v_question1
    n "Hmm? What’s that, Keitaro?"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at left
    show keitaro2 thinking2 at left
    voice audio.keitaro_v_well2
    k "W-Well, I was just curious if either of you know a camper named… Kieran? "

    show natsumi2 talking2 at center
    voice audio.natsumi_v_agree3a
    n "Kieran? Yes, if I remember right, he came to camp with Taiga last year. They were bunkmates, too."

    show natsumi2 thinking2 at center
    voice audio.natsumi_v_thinking3a
    n "I don’t think I ever really interacted with him, though…"

    show yoichi talking5 at right
    voice audio.yoichi_v_agree9c
    yi "Yeah, me either. The guy didn’t stand out much… He just kinda followed the twerp around, at least for the first few weeks."

    hide keitaro2_camp_camera
    hide keitaro2 thinking2
    show keitaro_camp_camera at left
    show keitaro talking2 at left
    voice audio.keitaro_v_isee1
    k "Oh, I see…"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at center
    show natsumi confused1 at center
    voice audio.natsumi_v_wait3
    n "Wait, how did you know about him? Did Taiga mention him to you?"

    show keitaro shy4 at left
    voice audio.keitaro_v_well2
    k "W-Well…"

    play sound whistle
    voice audio.yoshinori_v_campers1b
    yo "Campers! Get ready, we’ll be marching out again in five minutes!"

    show natsumi talking4 at center
    voice audio.natsumi_v_rush3
    n "Oh! Sorry, Keitaro, but we’ve got to hurry and get these water bottles distributed before we march again!"
    n "Here are water bottles and some snacks for you and Taiga."

    show keitaro talking1 at left
    voice audio.keitaro_v_gratitude3a
    k "Thanks, Natsumi! Good luck, you two!"

    show yoichi talking1 at right
    voice audio.yoichi_v_goodbye1
    yi "Catch ya later, Frogboy."

    hide yoichi_camp
    hide natsumi_camp
    hide yoichi talking1
    hide natsumi talking4
    with dissolve

    show keitaro_camp_camera at center
    show keitaro talking1 at center
    with move

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "So, Kieran was at camp last year… I wonder what else happened with him…? He seemed to have been close to Taiga… "
    k "There has to be more to this story… But I can’t worry about that now!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at center
    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "I should get the water back before Taiga gets impatient…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    play sound trekking
    k "{i}After another hour of hiking, the group finally arrived at the destination.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp2 at p4_2
    show yoshinori normal1 at p4_2
    show yuri_camp_cap at p4_3
    show yuri normal1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.yoshinori_v_greeting1
    yo "Attention, scouts! We have officially arrived at our destination!"

    show aiden grin2 at p4_1
    voice audio.aiden_v_amazed2
    a "Awesome! It’s just how I imagined it would be!"

    show yuri laugh2 at p4_3
    voice audio.yuri_v_laugh2c1
    yu "Isn’t this place truly marvelous?!"

    hide aiden_camp
    hide aiden grin2
    hide yoshinori_camp2
    hide yoshinori normal1
    hide yuri_camp_cap
    hide yuri laugh2
    hide goro_camp
    hide goro normal1
    with dissolve

    show eduard_camp at p4_1
    show eduard laugh1 at p4_1
    show lee_camp at p4_2
    show lee normal1 at p4_2
    show keitaro_camp_camera at p4_3
    show keitaro excited1 at p4_3
    show taiga3_camp at p4_4
    show taiga normal1 at p4_4
    with dissolve

    voice audio.eduard_v_celebrate10a
    e "Yassss, beach! This is like… the perfect spot to show off my new suit! And my matching flower necklace!"

    show eduard talking2 at p4_1
    voice audio.eduard_v_hashtag2b
    e "My mermaid dreams are becoming a reality! Bless!"

    voice audio.eduard_v_keitaro3
    e "Keita-ho~ Make sure that camera of yours has enough film and batteries. You’re my only chance of getting that perfect glam shot!"

    show lee talking1 at p4_2
    voice audio.lee_v_agree1c
    l "Indeed, this place is truly marvelous! Imagine the plethora of marine life awaiting discovery in these waters!"
    l "Imagine the research that could be accomplished here by a genius such as myself!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_taiga3
    k "I’m glad you guys are ready to have fun! Are you excited too, Taiga? "

    show keitaro worry2 at p4_3
    show taiga annoyed1 at p4_4
    voice audio.taiga_v_annoyed2b
    t "Tch…"

    play sound whistle
    voice audio.goro_v_assemble1a
    g "Listen! All of you!"

    hide eduard_camp
    hide eduard talking2
    hide lee_camp
    hide lee talking1
    hide keitaro_camp_camera
    hide keitaro worry2
    hide taiga3_camp
    hide taiga annoyed1
    with dissolve

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp2 at p4_2
    show yoshinori normal1 at p4_2
    show goro2_camp at p4_3
    show goro2 talking5 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    with dissolve

    g "I want all of you to be reminded that this place is privately owned! So that means we’re going to take care of it! I don’t want to see any litter scattered around!"

    show goro2 talking8 at p4_3
    voice audio.goro_v_request1
    g "Remember that no one should wander off away from our campsite! "
    g "The waters may look shallow and calm, but extra precautions must be observed! No swimming beyond thirty meters away from the shorelines!"

    voice audio.goro_v_conjunction3c
    g "Night swimming is most definitely not allowed! And-"

    show goro2 surprised3 at p4_3
    show yuri compassion2 at p4_4
    voice audio.yuri_v_goro1c
    yu "Dad…! Let the campers have fun!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_btw1
    yu "We're glad to announce to all of you that there will be no activity for this trip!"

    hide yoshinori_camp2
    hide yoshinori normal1
    show yoshinori2_camp2 at p4_2
    show yoshinori2 talking1 at p4_2
    voice audio.yoshinori_v_happy4b1
    yo "This is a full, fun-only vacation that we, your scoutmasters, have prepared for all of you!"
    yo "Since you’ve all shown true sportsmanship and unity through our last major activity, we’ve decided to give all of you this vacation as a reward!"

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p4_1
    show aiden2 pain2 at p4_1
    voice audio.aiden_v_surprised3a
    a "GAH! I can’t wait any longer! "

    voice audio.aiden_v_goodbye1
    a "Imma go ahead and strip off now! I wanna be the first one to take a dip!"

    show yuri fangirl6 at p4_4
    voice audio.yuri_v_yesplease1b
    yu "YES! GO AHEAD, AIDEN! PLEASE!"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    show yoshinori_camp2 at p4_2
    show yoshinori awkward2 at p4_2
    show yoshinori_sweat1 at p4_2
    voice audio.yoshinori_v_thinking1
    yo "Aren’t you two far more excited than the campers are?"

    hide yuri_camp_cap
    hide yuri fangirl6
    show yuri2_camp_cap at p4_4
    show yuri2 fangirl2 at p4_4
    voice audio.yuri_v_kyaa2
    yu "How can I not be?! I can already imagine all the boys in their skimpy swimsuits!"

    show aiden2 excited1 at p4_1
    voice audio.aiden_v_rush3c
    a "C’mon, Yuri! Let’s get changed!"

    show goro2 surprised4 at p4_3
    voice audio.goro_v_hey1b
    g "Wait! You can’t change clothes with my daughter! What are you thinking?!"

    show aiden2 annoyed4 at p4_1
    voice audio.aiden_v_sigh3c
    a "Fine, fine… You don’t have to yell… Sheeesh."

    hide aiden2_camp
    hide aiden2 annoyed4
    with dissolve

    show yuri2 fangirl9 at p4_4
    voice audio.yuri_v_wait1c
    yu "NO, AIDEN! WAIT FOR ME! I WANT TO SEE!!!"

    show yoshinori surprised1 at p4_2
    voice audio.yoshinori_v_surprised1b
    yo "W-Wait! Who will help me with setting up the ten-"

    hide yuri2_camp_cap
    hide yuri2 fangirl9
    with dissolve

    hide goro2_camp
    hide goro2 surprised4
    show goro_camp at p4_3
    show goro sigh3 at p4_3
    voice audio.goro_v_sigh3
    g "*sigh* Those two still act like children…"

    show goro talking1 at p4_3
    voice audio.goro_v_yoshinori7
    g "Yoshinori, I’ll help you with setting up the tents."

    hide yoshinori_sweat1
    show yoshinori surprised1 at p4_2
    voice audio.yoshinori_v_sir1a2
    yo "A-Alright, sir! I appreciate the help!"

    show yoshinori talking4 at p4_2
    voice audio.yoshinori_v_panic1
    yo "*clears throat*"

    hide yoshinori_camp2
    hide yoshinori talking4
    show yoshinori2_camp2 at p4_2
    show yoshinori2 talking1 at p4_2
    voice audio.Yoshinori_v_conjunction1b
    yo "As I was saying! All of you campers may change into your swimwear now and enjoy the place!"
    yo "I will set up a spot where you can leave all your belongings!"

    show yoshinori2 grin1 at p4_2
    voice audio.yoshinori_v_goodbye3a
    yo "That will be all for now! Dismissed!"

    hide yoshinori2_camp2
    hide yoshinori2 talking1
    hide goro_camp
    hide goro talking1
    with dissolve

    show eduard_camp at p4_1
    show eduard laugh1 at p4_1
    show lee_camp at p4_2
    show lee normal1 at p4_2
    show keitaro_camp_camera at p4_3
    show keitaro excited1 at p4_3
    show taiga3_camp at p4_4
    show taiga normal1 at p4_4
    with dissolve

    voice audio.keitaro_v_amazed4
    k "Wow! I can’t believe it… The whole trip is a vacation! And I thought there was gonna be an activity today!"

    show eduard laugh2 at p4_1
    voice audio.eduard_v_celebrate10b
    e "Finallyyyyy~! I can fully focus on my Instaglam career without these lame activities getting in the way!"

    show lee talking1 at p4_2
    voice audio.lee_v_agree1c
    l "This is indeed a favorable turn of events! The odds of this happening were nearly zero!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_agree3
    k "Yeah, we get to spend time together just having fun here!"
    k "I’m really excited to spend some time at the beach with you too, Taiga— "

    show taiga talking2 at p4_4
    voice audio.taiga_v_goodbye2b
    t "I’m gonna go get changed."

    hide taiga3_camp
    hide taiga talking2
    with dissolve

    show eduard talking1 at p4_1
    voice audio.eduard_v_conjunction1d
    e "Well, I’m going to get myself primped up! Be prepared to get your wig snatched!"

    show lee talking2 at p4_2
    voice audio.lee_v_goodbye1
    l "I suppose I should prepare my own swimwear as well! There is no point idling while there is research to be conducted!"

    hide eduard_camp
    hide eduard talking1
    hide lee_camp
    hide lee talking2
    with dissolve

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p4_3
    show keitaro2 sigh3 at p4_3
    voice audio.keitaro_v_sigh5
    k "*sigh* I guess I should get changed too..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (3.0, hard=True)

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at center
    show keitaro relief1 at center
    voice audio.keitaro_v_relief4
    k "Whew, there we go!"
    k "It’s been a while since I’ve worn these shorts! I never had the chance to go to the beach in the past couple of years."

    show keitaro relief4 at center
    voice audio.keitaro_v_relief5a
    k "It’s nice to smell the sea breeze again!"

    show keitaro smile1 at center
    voice audio.keitaro_v_laugh4
    k "I just hope I can enjoy this day with-"

    show keitaro_swim at left2
    show keitaro surprised1 at left2
    with move

    show taiga2_swim at right2
    show taiga2 shy7 at right2
    with dissolve

    t "..."

    show keitaro surprised2 at left2
    voice audio.keitaro_v_taiga1
    k "T-Taiga! "

    show keitaro awkward1 at left2
    k "*gulp*"
    k "{i}(I never expected Taiga’s swimsuit to be so… flashy.){/i}"
    k "{i}(I can’t believe he really chose to wear something so revealing…){/i}"

    hide taiga2_swim
    hide taiga2 shy7
    show taiga3_swim at right2
    show taiga thinking2 at right2
    voice audio.taiga2_v_thinking2a
    t "So, where are Eduard and Lee? Thought you dorks had some stupid photoshoot or whatever."
    k "{i}(This really reminds me of that time when he was taking a shower with me… I can’t help but stare at him…){/i}"
    k "{i}(I thought I would forget about that, but seeing him almost naked like this just reminded me again…){/i}"

    hide taiga3_swim
    hide taiga thinking2
    show taiga_swim at right2
    show taiga angry2 at right2
    voice audio.taiga2_v_hey1h
    t "Hey! I’m talking to you, idiot!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! I-I was just uhh…"

    hide taiga_swim
    hide taiga angry2
    show taiga3_swim at right2
    show taiga annoyed3 at right2
    voice audio.taiga_v_thefuck6
    t "Wait… I know that look… That’s the same look you had when you were creeping on me in the bathroom!"

    k "{i}(Gah! It’s this awkward situation with him again! I can’t screw up like last time!){/i}"
    k "{i}(But then… if I pretend I’m up to something else, he’s gonna find out I’m lying…){/i}"
    k "{i}(If I really want to break the ice with Taiga, I should be more upfront with what I think!){/i}"
    k "{i}(Maybe if I give a more subtle compliment unlike before, he’d be more flattered than creeped out…){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Maybe if I give a more subtle compliment unlike before, he’d be more flattered than creeped out…){/i}{fast}"
        "Cool necklace!":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_taiga3
            k "I can’t help but notice your necklace, Taiga…! It looks so cool on your chest."

            show taiga playful1 at right2
            voice audio.taiga_v_heh4
            t "They’re made out of actual tiger fangs just so you know."

            show keitaro amazed2 at left2
            voice audio.keitaro_v_impressed1
            k "Wow… That makes it even better! Where did you get something so neat?"

            show taiga annoyed1 at right2
            voice audio.taiga_v_annoyed3b
            t "Who cares where I got it? "

            show taiga annoyed2 at right2
            voice audio.taiga_v_suspicious1
            t "I know you’re just trying to get mushy with me, and I’m not falling for that."

            hide taiga3_swim
            hide taiga annoyed2
            show taiga2_swim_blush1 at right2
            show taiga2 annoyed3 at right2
            voice audio.taiga_v_annoyed4b
            t "Would you just mind your own business?"
        "That bandana really suits you!":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro amazed2 at left2
            voice audio.keitaro_v_amazed2
            k "T-That bandana really suits you, Taiga…! It makes your arms look bigger!"

            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "And I noticed it matches your trunks too, haha!"

            show taiga angry6 at right2
            voice audio.taiga_v_annoyed2a
            t "Psh! It’s nothing special! And quit staring at me!"

            show taiga annoyed2 at right2
            voice audio.taiga_v_suspicious1
            t "I know you’re just trying to get mushy with me, and I’m not falling for that."

            hide taiga3_swim
            hide taiga annoyed2
            show taiga2_swim_blush1 at right2
            show taiga2 annoyed3 at right2
            voice audio.taiga_v_annoyed4b
            t "Would you just mind your own business?"
        "Where's your tail?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 2
            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "Those patterns really suit you, Taiga!"

            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "Haha, maybe just add a tail and you’ll look like a really cute kitty!"

            show taiga confused1 at right2
            voice audio.taiga_v_confused3a
            t "A WHAT?!"

            show keitaro panic1 at left2
            voice audio.keitaro_v_oh3
            k "A tiger…! I meant a tiger!"

            hide taiga3_swim
            hide taiga confused1
            show taiga_swim at right2
            show taiga annoyed2 at right2
            voice audio.taiga_v_thefuck4
            t "Why the hell do you think I’d look cute with a tail between my legs?!"

            hide taiga_swim
            hide taiga annoyed2
            show taiga3_swim at right2
            show taiga panic6 at right2
            voice audio.taiga2_v_panic1b
            t "GAH! I knew you’d be staring at me like that again! What is wrong with you?!"

            hide taiga3_swim
            hide taiga panic6
            show taiga2_swim_blush1 at right2
            show taiga2 annoyed3 at right2
            voice audio.taiga_v_insult4a
            t "Why do you have to make everything so weird?!"
        "Your swimsuit looks so tight!":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot += 2
            hide keitaro_swim
            hide keitaro panic1
            show keitaro2_swim at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, to be honest, I can’t help but notice that your swimwear looks so tight on you…"

            hide keitaro2_swim
            hide keitaro2 shy1
            show keitaro_swim at left2
            show keitaro worry2 at left2
            voice audio.keitaro_v_denial5
            k "I mean… in a good way of course! The way it fits your body, it really shows off your um… assets."

            hide taiga3_swim
            hide taiga annoyed3
            show taiga_swim at right2
            show taiga annoyed2 at right2
            voice audio.taiga2_v_hey1h
            t "Hey! Get your eyes off my crotch!"

            hide taiga_swim
            hide taiga annoyed2
            show taiga3_swim at right2
            show taiga panic6 at right2
            voice audio.taiga2_v_panic1b
            t "GAH! I knew you’d be staring at me like that again! What is wrong with you?!"

            hide taiga3_swim
            hide taiga panic6
            show taiga2_swim_blush1 at right2
            show taiga2 annoyed3 at right2
            voice audio.taiga_v_insult4a
            t "Why do you have to make everything so weird?!"

    hide keitaro_swim
    hide keitaro worry2
    hide keitaro panic1
    hide keitaro laugh2
    hide keitaro amazed2
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_apology2
    k "I-I was just trying to compliment you… because you really do look good in it."

    hide taiga2_swim_blush1
    hide taiga2 annoyed3
    show taiga3_swim at right2
    show taiga surprised4 at right2
    voice audio.taiga_v_surprised4b
    t "Khh!"

    show keitaro2_swim at p4_3
    show keitaro2 normal2 at p4_3
    show taiga3_swim at p4_4
    show taiga surprised4 at p4_4
    with move

    show lee_swim at p4_1
    show lee normal1 at p4_1
    show eduard_swim4 at p4_2
    show eduard talking1 at p4_2
    with dissolve

    voice audio.eduard_v_question3
    e "Helloooooo~ Star of the show, coming through~!"

    show taiga annoyed2 at p4_4
    voice audio.taiga_v_ugh1
    t "Ugh… Gimme a break…"

    show eduard relief3 at p4_2
    voice audio.eduard_v_amazedface1
    e "Isn’t this the most fashionable suit you’ve ever laid eyes on?!"
    e "And to top it off, this beautiful, handmade flower necklace made by yours truly! A very artistic being, I know! "

    show keitaro2 awkward1 at p4_3
    show eduard angry4 at p4_2
    voice audio.eduard_v_keitaro4
    e "Brunette, where is your camera?! You were supposed to capture the moment of my grand entrance! "

    hide keitaro2_swim
    hide keitaro2 awkward1
    show keitaro_swim at p4_3
    show keitaro awkward2 at p4_3
    voice audio.keitaro_v_oh4
    k "O-Oh… I put it back in my bag… I thought we were gonna go for a swim…"

    show eduard annoyed1 at p4_2
    voice audio.eduard_v_angry2
    e "WHAT?! You’re already letting me down! And as for you, Lee! You forgot your cue for my applause!"

    show lee talking3 at p4_1
    voice audio.lee_v_disagree3b
    l "There’s no way I would commend the impracticality of your attire! It is bedazzled with sequins and stones— it’s not for these conditions at all!"

    show lee thinking2 at p4_1
    voice audio.lee_v_sad3a3
    l "In addition to that, the glitter on your suit is categorized as a microplastic! You’re going to contaminate the ocean!"
    l "Do you know how much work it is for the Corals and Ocean Cleanliness Conservation Society to eradicate plastic pollution?!"

    show eduard thinking1 at p4_2
    voice audio.eduard_v_doubt1
    e "Then explain to me why the C.O.C.C.S. or whatever isn’t batting an eye at wonderful, glittery, fabulous mermaids then?"

    show lee talking3 at p4_1
    voice audio.lee_v_sarcastic2
    l "Um, maybe because those are mythical creatures! Meaning they don’t exist!"

    show eduard angry5 at p4_2
    voice audio.eduard_v_insult1c
    e "Just let me live my fantasy! And besides, the stones on these tights are glued the house down, so your argument is invalid~!"
    e "Also, it’s organic."

    show lee thinking2 at p4_1
    voice audio.lee_v_confused3
    l "You mean biodegradable… right?"

    show eduard talking3 at p4_2
    voice audio.eduard_v_unimpressed3
    e "Yeah, yeah, by-all-the-greedy-balls or whatever! "

    show lee confident4 at p4_1
    voice audio.lee_v_boastful1
    l "You should wear a risk-free apparel like mine!"

    voice audio.lee_v_scheming2
    l "Made with 100 percent polyester fabric, its flexibility is guaranteed! In case you don’t know, that means this is the most ideal material for professional athletes to make aerodynamic swimming strokes! "

    show lee talking1 at p4_1
    voice audio.lee_v_conjunction2c
    l "In addition, I have no fear of succumbing to hypothermia in the waters here, as the suit is sufficiently insulated!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_well2
    k "Ehehe, w-well, your suits do fit you both really well…"

    hide taiga3_swim
    hide taiga annoyed2
    show taiga2_swim at p4_4
    show taiga2 angry6 at p4_4
    voice audio.taiga_v_felseto5
    t "God! Couldn’t you two have just worn other swimsuits?! You always have to be so fucking embarrassing…"

    show eduard talking2 at p4_2
    voice audio.eduard_v_conjunction1c
    e "Well there’s no way we could wear something as wonderfully flashy as you, my dear Taiga! "
    e "Your natural muscles are delicious exposed like that!"

    show lee talking1 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed, Taiga’s suit is perfect for him! His physique is too impeccable to be hidden behind a baggy and cumbersome suit like Keitaro’s!"

    show keitaro laugh1 at p4_3
    voice audio.keitaro_v_laugh6
    k "H-Haha… I guess I’m not the only one who thinks you look really good today, Taiga."

    hide taiga2_swim
    hide taiga2 angry6
    show taiga_swim_blush2 at p4_4
    show taiga annoyed2 at p4_4
    voice audio.taiga_v_pain3
    t "Gah! Since when did you three idiots start agreeing with each other anyway?! "
    t "I’m going to fucking swim! Get away from me, you creeps!"

    hide taiga_swim_blush2
    hide taiga annoyed2
    with dissolve

    show eduard talking2 at p4_2
    voice audio.eduard_v_wait3
    e "Taiga! Wait up, we’re coming too!"

    show lee talking2 at p4_1
    voice audio.lee_v_taiga1
    l "Indeed! We wish to partake in the activities with you!"

    hide eduard_swim4
    hide eduard talking2
    hide lee_swim
    hide lee talking2
    with dissolve

    show keitaro confused1 at p4_3
    voice audio.keitaro_v_thinking5a
    k "Was it just me, or did Taiga get really flustered from everyone’s compliments…?"

    show keitaro smile1 at p4_3
    voice audio.keitaro_v_laugh4
    k "I guess I should keep up whatever I’m doing and I might actually get the chance to have fun with him today!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show taiga3_swim_blush1 at center
    show taiga tired1 at center
    voice audio.taiga_v_idiot12
    t "*huff* *huff* That idiot… "
    t "…Fucking staring at me and saying stupid stuff like that again."

    show taiga annoyed3 at center
    voice audio.taiga2_v_annoyed1e
    t "Ugh, and those two had to make it worse…"
    t "..."

    show taiga3_swim_blush1 at p4_4
    show taiga surprised1 at p4_4
    with move

    show eduard_swim4 at p4_1
    show eduard normal1 at p4_1
    show lee_swim at p4_2
    show lee normal1 at p4_2
    show keitaro_swim at p4_3
    show keitaro talking1 at p4_3
    with dissolve

    hide taiga3_swim_blush1
    hide taiga surprised1
    show taiga3_swim at p4_4
    show taiga surprised1 at p4_4
    voice audio.keitaro_v_taiga2
    k "There you are, Taiga! We weren’t sure where you went."

    show taiga annoyed2 at p4_4
    voice audio.taiga_v_worry1c
    t "I told you I was going to swim, didn’t I? And I didn’t ask you to come with me!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_well2
    k "W-Well, we wanted to come along too…"

    show eduard talking1 at p4_1
    voice audio.eduard_v_agree2a
    e "Yeah! We’re at the beach together after all~ I wouldn’t want to have fun without you around, Taiga~"

    show lee talking1 at p4_2
    voice audio.lee_v_agree1c
    l "Indeed! We wish to enjoy this excursion with you!"

    show taiga angry2 at p4_4
    voice audio.taiga_v_disagree3
    t "Can’t you idiots just give me a fucking second to breathe?!"

    show eduard_swim4 at p8_1a
    show eduard annoyed1 at p8_1a
    show lee_swim at p8_2a
    show lee normal2 at p8_2a
    show keitaro_swim at p8_3a
    show keitaro normal1 at p8_3a
    show taiga3_swim at p8_4a
    show taiga annoyed1 at p8_4a
    with move

    show hiro_swim at p8_5a
    show hiro talking2 at p8_5a
    show yoichi_swim at p8_6a
    show yoichi normal1 at p8_6a
    show natsumi_swim at p8_7a
    show natsumi normal1 at p8_7a
    show hunter_swim at p8_8a
    show hunter normal1 at p8_8a
    with dissolve

    voice audio.hiro_v_keitaro1
    hi "Keitaro! There you are!"

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_greeting4a
    k "Oh, hey guys!"

    show hiro amazed1 at p8_5a
    voice audio.hiro_v_amazed4
    hi "Isn’t this amazing?! I can’t believe they brought us all the way here for a vacation!"

    show hunter laugh2 at p8_8a
    voice audio.hunter_v_laugh2
    hu "I guess we really did earn it after the success of the sportsfest, haha."

    show keitaro laugh1 at p8_3a
    voice audio.keitaro_v_agree2
    k "Yeah! It’s nice to take a break like this every once in a while. "
    k "Anyway, are you guys about to swim too?"

    show natsumi amazed1 at p8_7a
    voice audio.natsumi_v_conjunction2
    n "Actually, we were planning on doing something else first—it turns out Yoichi brought a volleyball with him!"

    show yoichi excited1 at p8_6a
    voice audio.yoichi_v_celebrate2
    yi "Hell yeah! I don’t wanna get all wet and salty in the water anyways, so I brought this for us to play! "

    voice audio.yoichi_v_boastful4a1
    yi "In your face, Torch-head! I know how to prepare too!"

    show hiro talking2 at p8_5a
    voice audio.hiro_v_rush3
    hi "We’re gonna play volleyball, but we wanted you to join in too, Keitaro!"

    show yoichi angry2 at p8_6a
    voice audio.yoichi_v_hey2
    yi "HEY! Did you just ignore me?! "

    show hiro angry3 at p8_5a
    voice audio.hiro_v_shush1
    hi "Shut up, Wolfboy."

    k "{i}(This would be a good opportunity to invite Taiga to hang out with us… Maybe we can clear the air around him and my friends too…){/i}"
    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(This would be a good opportunity to invite Taiga to hang out with us… Maybe we can clear the air around him and my friends too…){/i}{fast}"
        "I'd love to play with you guys!":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot += 1
            show keitaro thinking2 at p8_3a
            k "{i}(But then again… speaking for Taiga may not be the best move…){/i}"

            show keitaro talking1 at p8_3a
            voice audio.keitaro_v_agree1
            k "I-I’d love to play with you guys!"

            hide taiga3_swim
            hide taiga annoyed1
            show taiga_swim at p8_4a
            show taiga angry2 at p8_4a
            voice audio.taiga2_v_hey1f
            t "Hey! Who said you could ditch us?!"

            show keitaro talking2 at p8_3a
            voice audio.keitaro_v_rush3a
            k "Y-You can come too, Taiga. We can all play!"

            show eduard annoyed1 at p8_1a
            voice audio.eduard_v_annoyed1
            e "Ewww, why would we want to play with these losers? They’re just looking for an excuse to ruin my OOTD!"

            show lee talking2 at p8_2a
            voice audio.lee_v_agree1c
            l "Indeed. It is likely that they are looking to regain their honor after their failure at the sportsfest as well."
        "We'll all play with you!":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 1
            show keitaro talking1 at p8_3a
            voice audio.keitaro_v_agree5a
            k "Sure! We’d all love to play with you guys!"

            show taiga angry2 at p8_4a
            voice audio.taiga_v_wtf3
            t "D-Did you just rope us into your stupid game?!"
            t "Who the hell gave you permission to do that?!"

            show hiro angry1 at p8_5a
            voice audio.hiro_v_hey2
            hi "HEY! Don’t yell at Keitaro! "

            hide yoichi_swim
            hide yoichi angry2
            show yoichi2_swim at p8_6a
            show yoichi2 angry3 at p8_6a
            voice audio.yoichi_v_disagree3
            yi "There’s no way I’m playing with these dorks!"

            show eduard annoyed1 at p8_1a
            voice audio.eduard_v_question2
            e "Um, excuse me, who are the dorks here? RUDE!"

            show lee confident4 at p8_2a
            voice audio.lee_v_confident2
            l "It is likely that they are just scared to lose again considering our impeccable victory during the sportsfest."
        "Volleyball sounds fun, right Taiga?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro excited1 at p8_3a
            voice audio.keitaro_v_excited4a
            k "Volleyball sounds like a lot of fun, doesn’t it Taiga?"

            show taiga surprised4 at p8_4a
            t "...!"

            show hiro panic2 at p8_5a
            voice audio.hiro_v_wait2c1
            hi "W-Wait a second! Why are you inviting them, Keitaro?!"

            show yoichi angry1 at p8_6a
            voice audio.yoichi_v_agree9a1
            yi "Yeah! I don’t wanna play with those dorks!"

            show eduard annoyed1 at p8_1a
            voice audio.eduard_v_question2
            e "Um, excuse me, who are the dorks here? RUDE!"

            show lee confident4 at p8_2a
            voice audio.lee_v_confident2
            l "It is likely that they are just scared to lose again considering our impeccable victory during the sportsfest."
        "Want to play too, Taiga?":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro excited1 at p8_3a
            voice audio.keitaro_v_rush3a
            k "Oh! Let’s all play! Want to join us, Taiga?"

            show taiga surprised4 at p8_4a
            t "...!"

            show hiro panic2 at p8_5a
            voice audio.hiro_v_wait2c1
            hi "W-Wait a second! Why are you inviting them, Keitaro?!"

            show yoichi angry1 at p8_6a
            voice audio.yoichi_v_agree9a1
            yi "Yeah! I don’t wanna play with those dorks!"

            show eduard annoyed1 at p8_1a
            voice audio.eduard_v_question2
            e "Um, excuse me, who are the dorks here? RUDE!"

            show lee confident4 at p8_2a
            voice audio.lee_v_confident2
            l "It is likely that they are just scared to lose again considering our impeccable victory during the sportsfest."

    hide yoichi2_swim
    hide yoichi2 angry3
    show yoichi_swim at p8_6a
    show yoichi angry4 at p8_6a
    voice audio.yoichi_v_grr2
    yi "Why you little—"

    show natsumi compassion1 at p8_7a
    voice audio.natsumi_v_compassion7c
    n "Now, now, Yoichi, Hiro, settle down! There’s not really a problem with letting them play with us!"

    show hunter talking1 at p8_8a
    voice audio.hunter_v_conjunction2c
    hu "Besides, if all of us play, we can have an even four-versus-four match…!"

    show hiro confused3 at p8_5a
    voice audio.hiro_v_question5
    hi "Does that mean you’re volunteering to be on their team, Hunter? 'Cause no way am I playing on their side!"

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_compassion10
    k "It’s alright, guys! I was planning on being on Taiga’s team anywa—"

    hide taiga_swim
    hide taiga3_swim
    hide taiga surprised4
    hide taiga angry2
    show taiga2_swim at p8_4a
    show taiga2 annoyed2 at p8_4a
    voice audio.taiga_v_donteventhink1
    t "Save your breath, as if we’re gonna play with you idiots. Count me out. "

    voice audio.taiga_v_gratitude1d
    t "Go do whatever you want with your loser friends."

    show hiro playful1 at p8_5a
    voice audio.hiro_v_amazed4
    hi "WOOOOW, calling us losers when you’re the one who’s backing out."

    hide yoichi_swim
    hide yoichi angry4
    show yoichi2_swim at p8_6a
    show yoichi2 playful3 at p8_6a
    voice audio.yoichi_v_hah1
    yi "Hah, chicken~"

    hide taiga2_swim
    hide taiga2 annoyed2
    show taiga3_swim at p8_4a
    show taiga angry3 at p8_4a
    voice audio.taiga_v_angry3a
    t "GRR!!!"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at p8_3a
    show keitaro2 worry1 at p8_3a
    voice audio.keitaro_v_guys1e2
    k "G-Guys… don’t provoke Taig-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide taiga3_swim
    hide taiga angry3
    show taiga_swim at p8_4a
    show taiga angry5 at p8_4a
    voice audio.taiga_v_agree3b
    t "FINE! You want a fight, I’ll give you a fight! I’ll kick you losers’ asses again!"

    show keitaro2 talking2 at p8_3a
    voice audio.keitaro_v_taiga6
    k "T-Taiga…"

    show hunter talking4 at p8_8a
    voice audio.hunter_v_agree3b2
    hu "I-I guess that settles it then…?"

    show natsumi talking1 at p8_7a
    voice audio.natsumi_v_yeah1
    n "Yeah! Let’s go get set up~"

    show cg_blur
    show fx taiga2_1 at fx_pos with dissolve
    play music exploration

    voice audio.keitaro_v_oh3
    k "Looks like we’re up to serve first!"

    voice audio.taiga_v_insult5a
    t "Hope you're ready to get crushed again, losers! You're going down just like you did before!"

    voice audio.hiro_v_hey2
    hi "HEY! We’re gonna be the ones to kick your ass this time!"

    voice audio.yoichi_v_agree9a1
    yi "Yeah! Don’t think we’re gonna take it easy just ‘cause Frogboy’s there!"

    voice audio.hiro_v_scheming1
    hi "Let’s show this twerp who’s boss!"

    voice audio.lee_v_confident2
    l "*gulp* I-I’ll have you both know that we’ll be the v-victors here!"
    l "I-I just hope my protective headgear is enough to minimize the impact from ballistic projectiles..."

    voice audio.Hunter_v_sad2
    hu "I-I’m nervous…"

    voice audio.natsumi_v_impatient3
    n "Let’s all try to have fun shall we? Good luck to everyone!"

    voice audio.eduard_v_wait4
    e "Let me just adjust my hair and I’ll be ready~"

    voice audio.taiga_v_idiot5
    t "You better not fuck up this serve, you idiot!"

    voice audio.keitaro_v_agree5e
    k "A-Alright! Here it comes!"

    hide fx taiga2_1
    show fx taiga2_2 at fx_pos
    voice audio.natsumi_v_hunter3a
    n "It’s coming to you, Hunter! Get ready to pass it to me!"

    voice audio.hunter_v_surprised3b1
    hu "I-I got it! I got it!"

    hide fx taiga2_2
    show fx taiga2_3 at fx_pos
    voice audio.keitaro_v_amazed1
    k "Wow! I got an ace!"

    voice audio.taiga_v_scheming2
    t "Fuck yeah! This is gonna be a piece of cake!"

    voice audio.eduard_v_confused4a
    e "Wah? What happened? Did I miss something?"

    voice audio.lee_v_thinking1
    l "It appears Keitaro has served the ball in the court without our opponents touching it. According to the mechanics of this sport, we have scored a point."

    voice audio.yoichi_v_hunter6a
    yi "What the hell, Twinkerbell?!"

    voice audio.hunter_v_apology1
    hu "I-I’m sorry! I didn’t mean to…!"

    voice audio.natsumi_v_compassion6b
    n "It’s alright, Hunter. Put your hands together and straighten your arms out into a ‘V’ shape!"

    voice audio.hunter_v_agree2b
    hu "O-Oh… Okay, Natsumi."

    voice audio.yoichi_v_annoyed5a2
    yi "So much for getting the first point."

    voice audio.hiro_v_shush1
    hi "Shush, Wolfboy! We’ll get this next point for sure!"

    hide fx taiga2_3
    show fx taiga2_4 at fx_pos

    voice audio.keitaro_v_agree5e
    k "Here it comes again!"

    hide fx taiga2_4
    show fx taiga2_5 at fx_pos

    voice audio.hiro_v_happy1
    hi "It’s heading towards you again, Hunter!"

    voice audio.yoichi_v_agree9a1
    yi "Yeah, don’t screw it up again!"

    voice audio.natsumi_v_yoichi2
    n "Yoichi…!"

    voice audio.hunter_v_surprised1
    hu "I-I got it…?!"

    hide fx taiga2_5
    show fx taiga2_6 at fx_pos

    voice audio.natsumi_v_happy2b
    n "Great up, Hunter!"

    hide fx taiga2_6
    show fx taiga2_7 at fx_pos

    voice audio.hiro_v_confident2
    hi "Here comes the set!"

    voice audio.hiro_v_yoichi2
    hi "Fetch, Wolfboy!"

    hide fx taiga2_7
    show fx taiga2_8 at fx_pos

    voice audio.yoichi_v_takethis2
    yi "TAKE THIS!!!"

    hide fx taiga2_8
    show fx taiga2_9 at fx_pos

    voice audio.eduard_v_pain4
    e "AAAAHHH!!!"

    hide fx taiga2_9
    show fx taiga2_10 at fx_pos

    voice audio.eduard_v_rage4
    e "OMG! My beautiful face!"
    e "I’ll never make it as a fashion model playing barbaric sports like this!"

    voice audio.taiga_v_worry1c
    t "Come on, Ed! Stop whining! You're fine! And try not to catch the ball with your face next time!!"
    t "It’s gonna be their turn to serve next, so just pass it to me and I’ll finish it off."

    voice audio.keitaro_v_okay1
    k "Okay…!"

    hide fx taiga2_10
    show fx taiga2_11 at fx_pos

    voice audio.yoichi_v_confident3
    yi "HAHAHA! Did you see that, Torch-head?! That’s the kind of facial that dork deserves!"

    voice audio.hiro_v_insult2
    hi "It’s ‘cause I set you so well, stupid! You wouldn’t have hit it half as hard if it weren’t for me!"

    voice audio.yoichi_v_hah2
    yi "Hah, want to see me hit you with something really hard?!"

    voice audio.natsumi_v_stopfighting1
    n "Yoichi! Hiro! This isn’t the time to bicker!"

    voice audio.hunter_v_agree1a
    hu "Yeah… If you two start arguing now, we’ll probably lose..."

    voice audio.yoichi_v_rage1
    yi "Shut up, Mr. Perfect! I’m the one scoring the points here, so let me do what I want!"

    voice audio.hiro_v_annoyed2
    hi "Yeah, yeah! Just keep spiking it like that, and once we win, maybe I can give you a dog treat as a reward. "

    voice audio.natsumi_v_conjunction1
    n "A-Anyway, it’s our turn to serve! Get ready, everyone!"

    hide fx taiga2_11
    show fx taiga2_12 at fx_pos

    voice audio.natsumi_v_relief1
    n "I call this serve ‘The Flying Stag Beetle’!"

    hide fx taiga2_12
    show fx taiga2_13 at fx_pos

    voice audio.taiga_v_eduard25
    t "It’s coming straight to you, Ed! Pass it to me!"

    voice audio.eduard_v_worry1a
    e "OH MY GOD! WHY ME AGAIN?!"

    hide fx taiga2_13
    show fx taiga2_14 at fx_pos

    voice audio.eduard_v_pain2
    e "Get it off! Get it off!"

    voice audio.lee_v_pain4
    l "Hnghhh!!"

    voice audio.taiga_v_idiot2
    t "Idiot! I said, pass it to me…!"

    voice audio.keitaro_v_dontworry2
    k "I got it!"

    hide fx taiga2_14
    show fx taiga2_15 at fx_pos

    voice audio.keitaro_v_taiga10
    k "Here, Taiga!"

    voice audio.hunter_v_panic5
    hu "U-Umm…! Where should I go?"

    voice audio.hiro_v_hey2
    hi "Wolfboy, back out here a little! Taiga’s gonna spike it all the way over here!"

    voice audio.yoichi_v_rage2
    yi "Shut up, Torch-head!"

    voice audio.natsumi_v_guys1a
    n "Eyes on the ball, guys! "

    hide fx taiga2_15
    show fx taiga2_16 at fx_pos

    voice audio.taiga_v_insult5a
    t "Eat this, losers!"

    hide fx taiga2_16
    show fx taiga2_17 at fx_pos

    voice audio.yoichi_v_argh1
    yi "ARGH!"

    voice audio.hiro_v_surprised4b
    hi "GAH!"

    voice audio.taiga_v_celebrate1a
    t "HAHA!! Now that’s how you score a point!"

    hide fx taiga2_17
    show fx taiga2_18 at fx_pos

    voice audio.keitaro_v_amazed1
    k "WOW! Awesome hit, Taiga!"

    voice audio.taiga_v_agree1b
    t "Hehe! I know right?!"

    voice audio.lee_v_taigaisthebest1
    l "See that?! Taiga’s the best!"

    voice audio.yoichi_v_lee1c
    yi "Tell that to yourself, Four-eyes! You were ducking with your eyes shut the entire time!"

    voice audio.eduard_v_question3
    e "Doesn’t matter! Taiga still scored a point, while you losers failed~"

    voice audio.hiro_v_hey2
    hi "Hey! Keitaro is the one who set him! Give him some credit!"

    voice audio.natsumi_v_laugh3
    n "Haha! Don’t get too carried away, everyone! Remember, we’re just playing a friendly game~"

    voice audio.keitaro_v_agree3
    k "Natsumi’s right! It’s our turn to serve again!"

    voice audio.taiga_v_lee1
    t "You’re up, Lee. Try not to screw this up!"

    voice audio.lee_v_agree3a3
    l "Affirmative, Taiga! Updating my position on the court!"

    hide fx taiga2_18
    show fx taiga2_19 at fx_pos

    voice audio.lee_v_scheming2
    l "Perfect, let me just calculate my trajectory!"
    l "Accounting for the wind, the curvature of my hand—"

    voice audio.yoichi_v_lee1f
    yi "We don’t have all day, Four-eyes! Serve the fucking ball already!"

    voice audio.lee_v_scheming3a
    l "Carry the one, divide by Planck’s Constant…"

    hide fx taiga2_19
    show fx taiga2_20 at fx_pos

    voice audio.lee_v_excited1
    l "Alright, all probable outcomes are determined! I am prepared to make my serve!"
    l "En garde! "

    hide fx taiga2_20
    show fx taiga2_21 at fx_pos

    voice audio.eduard_v_pain1
    e "OUCH! "

    voice audio.lee_v_panic1
    l "*gasp* I failed to include my own physical capabilities in the equation!!"

    voice audio.taiga_v_rage2
    t "Shit! Way to give up another point, you morons!"

    voice audio.keitaro_v_surprised12
    k "We can still catch the ball…!"

    hide fx taiga2_21
    show fx taiga2_22 at fx_pos

    voice audio.taiga_v_rush1a
    t "Move, Keitaro! This one’s mine!"

    voice audio.keitaro_v_panic2
    k "W-Whoa!!!"

    $ renpy.music.stop(channel='music', fadeout = 1.0)
    hide fx taiga2_22
    hide cg_blur
    show cg_fade at truecenter
    show fx taiga3 at fx_pos with flash
    with vpunch
    play music foolish_trio loop

    voice audio.keitaro_v_wah1
    k "Wahhh!!"

    voice audio.taiga2_v_panic1b
    t "G-Gah…!!"

    voice audio.taiga_v_wtf1
    t "Why do you keep blocking the fucking way?!"

    voice audio.keitaro_v_surprised1b
    k "I-I’m sorry! It was an accident!"

    voice audio.taiga_v_rush1b
    t "G-Get your face off me!!"

    voice audio.keitaro_v_taiga9
    k "I-I can’t, you’re the one on top of me…!"

    hide fx taiga3
    hide cg_fade
    with dissolve

    show lee_swim at p8_1a
    show lee normal2 at p8_1a
    show eduard_swim4 at p8_2a
    show eduard angry1 at p8_2a
    show keitaro2 worry1 at p8_3a
    hide taiga_swim
    hide taiga angry5
    show taiga2_swim at p8_4a
    show taiga2 angry1 at p8_4a
    hide yoichi2_swim
    hide yoichi2 playful3
    show yoichi_swim at p8_5a
    show yoichi normal1 at p8_5a
    show hiro_swim at p8_6a
    show hiro normal2 at p8_6a
    show hunter_swim at p8_7a
    show hunter worry2 at p8_7a
    show natsumi_swim at p8_8a
    show natsumi surprised1 at p8_8a
    voice audio.keitaro_v_compassion6
    k "A-Are you alright, Taiga? "

    hide taiga2_swim
    hide taiga2 angry1
    show taiga_swim at p8_4a
    show taiga angry3 at p8_4a
    voice audio.taiga_v_angry3a
    t "Grr! Why do you always have to do something stupid to me around everyone?!"

    show keitaro2 worry3 at p8_3a
    voice audio.keitaro_v_apology2
    k "I-I’m sorry I was in the way… I didn’t know you were gonna jump right in front of me…"

    show taiga angry2 at p8_4a
    voice audio.taiga_v_dumbass6
    t "That’s where the ball was heading, you dumbass! "

    show taiga annoyed2 at p8_4a
    voice audio.taiga2_v_annoyed1d
    t "Thanks to you, we lost another point! Ugh!"

    hide taiga_swim
    hide taiga annoyed2
    show taiga_swim_blush1 at p8_4a
    show taiga panic2 at p8_4a
    show yoichi laugh1 at p8_5a
    voice audio.yoichi_v_happy5
    yi "HAHAHA! Well at least some balls got into the goal, Mr. Teabagger!"

    show natsumi angry4 at p8_8a
    voice audio.natsumi_v_yoichi7
    n "Yoichi, now’s not the time to be joking! "

    show hunter worry1 at p8_7a
    voice audio.hunter_v_worry3
    hu "Keitaro, are you okay? You didn’t get hurt, did you?"

    hide keitaro2_swim
    hide keitaro2 worry3
    show keitaro_swim at p8_3a
    show keitaro worry1 at p8_3a
    voice audio.keitaro_v_agree4a
    k "I-I’m fine, the sand broke my fall."

    show hiro pout1 at p8_6a
    voice audio.hiro_v_hmph2
    hi "Hmph! Taiga probably did that on purpose! Keep your crotch away from Keitaro’s face!"

    show taiga angry2 at p8_4a
    voice audio.taiga_v_wtf3
    t "What… Why the fuck would I do that?! "

    show eduard angry2 at p8_2a
    voice audio.eduard_v_lee2
    e "This is all Lee’s fault! Your stupid calculations ruined it!"

    show lee angry2 at p8_1a
    voice audio.lee_v_disagree3a
    l "I object! Your oversized weave was in my field of vision. That’s partly the reason why my serve was a failure!"

    hide taiga_swim_blush1
    hide taiga angry2
    show taiga_swim at p8_4a
    show taiga annoyed2 at p8_4a
    voice audio.taiga_v_disagree3
    t "GAH!!! WOULD YOU ALL JUST SHUT UP?!" with vpunch

    show taiga angry2 at p8_4a
    voice audio.taiga_v_insult3c
    t "Fuck this shit. I knew hanging around with you idiots was a waste of time!"

    hide taiga_swim
    hide taiga angry2
    with dissolve

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_wait2
    k "T-Taiga, wait…!"

    hide keitaro_swim
    hide keitaro talking2
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show lee_swim at p6_1
    show lee normal2 at p6_1
    show eduard_swim4 at p6_2
    show eduard angry1 at p6_2
    show yoichi_swim at p6_3
    show yoichi normal1 at p6_3
    show hiro_swim at p6_4
    show hiro angry1 at p6_4
    show hunter_swim at p6_5
    show hunter worry1 at p6_5
    show natsumi_swim at p6_6
    show natsumi surprised1 at p6_6
    with move

    hide natsumi_swim
    hide natsumi surprised1
    show natsumi2_swim at p6_6
    show natsumi2 sigh2 at p6_6
    voice audio.natsumi_v_sigh2
    n "*sigh* There goes our chance of having a good time with everyone for once…"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p6_3
    show yoichi2 angry3 at p6_3
    voice audio.yoichi_v_confident5b
    yi "See? I told you that redhead’s a quitter!"

    hide hiro_swim
    hide hiro angry1
    show hiro2_swim at p6_4
    show hiro2 worry1 at p6_4
    voice audio.hiro_v_but1c
    hi "But Keitaro went after him too…! What if Taiga uses him as a punching bag?!"

    show hunter worry2 at p6_5
    voice audio.hunter_v_scared4
    hu "S-Should we go after them and make sure they’re okay?"

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_insult2b
    e "Umm, how about no?! You dimwits would just make the situation worse!"
    e "When Taiga’s in one of his moods, it’s best to just let him steam it out!"

    show lee sad2 at p6_1
    voice audio.lee_v_sad3a1
    l "Ever since Keitaro's arrival, even we, his closest friends, are subjected to Taiga's violent temperaments."

    hide natsumi2_swim
    hide natsumi2 sigh2
    show natsumi_swim at p6_6
    show natsumi confused2 at p6_6
    voice audio.natsumi_v_doubt1
    n "R-Really? I thought Keitaro staying with him would help improve his attitude…"

    show lee talking3 at p6_1
    voice audio.lee_v_conjunction2c
    l "On the contrary, Taiga's attitude has only been negatively affected thanks to your friend's unflinching resilience over the last week!"

    show hiro2 sigh2 at p6_4
    voice audio.hiro_v_sigh3b
    hi "*sigh* That does sound like Keitaro… "

    show hunter confused3 at p6_5
    voice audio.hunter_v_confused3
    hu "But that doesn’t make sense… If Keitaro’s following Taiga’s every whim, why would Taiga be more frustrated?"

    show yoichi2 angry3 at p6_3
    voice audio.yoichi_v_annoyed4
    yi "Psh, that twerp probably can’t accept Frogboy’s winning his game."

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_question3
    e "*gasp* Excuse me?! In case you forgot, Taiga has done nothing but win so far, and he’ll continue to do so~! "

    show lee thinking2 at p6_1
    voice audio.lee_v_eduard4
    l "Don’t waste your breath, Ed. Clearly they’re no different from their instigator friend—always trying to provoke us into a conflict!"

    show eduard angry5 at p6_2
    voice audio.eduard_v_agree2a
    e "Yeah, Lee~! Let’s get away from here before Taiga sees us with them! I am NOT spending this sunshiny vacation day with wrinkly, stressed skin!"

    show lee talking3 at p6_1
    voice audio.lee_v_agree3d2
    l "I agree! After all, Taiga taking some alone time is a convenient opportunity to indulge ourselves with our preferred activities!"

    hide eduard_swim4
    hide eduard angry5
    hide lee_swim
    hide lee talking3
    with dissolve

    show hiro2_swim at p4_2
    show hiro2 normal2 at p4_2
    show yoichi2_swim at p4_1
    show yoichi2 normal1 at p4_1
    show hunter_swim at p4_3
    show hunter worry1 at p4_3
    show natsumi_swim at p4_4
    show natsumi normal2 at p4_4
    with move

    voice audio.hunter_v_thinking1
    hu "I guess they're right... Keitaro can handle himself well around Taiga now, so there's no use in following him."

    hide hiro2_swim
    hide hiro2 normal2
    show hiro_swim at p4_2
    show hiro annoyed1 at p4_2
    voice audio.hiro_v_ugh2
    hi "Ugh… and knowing Keitaro, he’ll just tell us to trust him again…."

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_compassion5
    n "Come on everyone, cheer up~! Let’s just get back to our game, we can still play with just the four of us!"

    hide yoichi2_swim
    hide yoichi2 normal1
    show yoichi_swim at p4_1
    show yoichi talking2 at p4_1
    voice audio.yoichi_v_agree8c2
    yi "Now we’re talking, Mr. Perfect! Less drama, more ballin’!"

    show yoichi talking1 at p4_1
    voice audio.yoichi_v_hiro1
    yi "Torch-head! Play on Twinkerbell’s team, I wanna kick your ass!"

    show hiro talking1 at p4_2
    voice audio.hiro_v_hey1
    hi "Hey, I thought I was on your team?!"

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_rush3
    yi "I changed my mind! Now get over there!"

    hide hunter_swim
    hide hunter worry1
    show hunter2_swim at p4_3
    show hunter2 sigh1 at p4_3
    voice audio.hunter_v_sigh5a1
    hu "*sigh*"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_beach4_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop

    show taiga2_swim at center
    show taiga2 sad1 at center
    t "..."

    $ renpy.pause (2.0, hard=True)
    hide taiga2_swim
    hide taiga2 sad1
    show taiga3_swim at center
    show taiga angry6 at center
    voice audio.taiga_v_angry3b
    t "GRRR!!! What the hell’s going on with me?!"

    show taiga angry5 at center
    t "*throws rock*"

    play sound rocksplash

    show taiga3_swim at p5_5
    show taiga angry5 at p5_5
    with move

    show keitaro_swim at p5_1
    show keitaro sigh1 at p5_1
    with dissolve

    voice audio.keitaro_v_pant1a
    k "*huff* *huff*"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_taiga1
    k "T-Taiga! There you are…!"

    show taiga surprised4 at p5_5
    t "...!"

    show keitaro_swim at left2
    show keitaro talking2 at left2
    show taiga3_swim at right2
    show taiga surprised4 at right2
    with move

    voice audio.keitaro_v_compassion6
    k "I've been looking everywhere for you... The sun's already going down!"

    hide taiga3_swim
    hide taiga surprised4
    show taiga2_swim at right2
    show taiga2 angry5 at right2
    voice audio.taiga_v_angry7b
    t "Leave me alone."

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_but1
    k "B-But—"

    hide taiga2_swim
    hide taiga2 angry5
    show taiga3_swim at right2
    show taiga angry2 at right2
    voice audio.taiga_v_angry6c
    t "Look, if you're gonna start apologizing or whining like a wimp... I’m gonna throw this rock straight at your face."

    $ shuffle_menu()
    $ working = False
    menu:
        t "Look, if you're gonna start apologizing or whining like a wimp... I’m gonna throw this rock straight at your face.{fast}"
        "Let's go get some dinner.":
            $ working = True
            $ score_taiga += 2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_conjunction2a
            k "A-Actually I’m not…"
            k "I know how annoying it is for you to hear me apologize so much, so I’m not gonna do that."

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "I was actually gonna invite you to dinner! Sir Aiden already started cooking, and I know you can smell it from here too~!"

            hide taiga3_swim
            hide taiga angry2
            show taiga2_swim at right2
            show taiga2 confused1 at right2
            voice audio.taiga_v_dummy1
            t "Get lost, dummy."

            show keitaro compassion3 at left2
            voice audio.keitaro_v_rush3c
            k "Come on, it's cheeseburgers! Eduard and Lee said they were your favorite!"

            show taiga2 sad1 at right2
            t "..."

            hide keitaro_swim
            hide keitaro compassion3
            show keitaro2_swim at left2
            show keitaro2 awkward1 at left2
            k "..."

            play sound stomachgrowl
            show taiga2 awkward4 at right2
            t "*stomach growls*"

            hide keitaro2_swim
            hide keitaro2 awkward1
            show keitaro_swim at left2
            show keitaro compassion1 at left2
            voice audio.keitaro_v_laugh4
            k "Haha, I guess we're both hungry, huh?"
        "The scoutmasters might look for you.":
            $ working = True
            show keitaro2 talking2 at left2
            voice audio.keitaro_v_conjunction2c
            k "A-Actually I’m not…"

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_well2
            k "I was worried that you could get in trouble with the scoutmasters if you stay here any longer…"

            hide taiga3_swim
            hide taiga angry2
            show taiga2_swim at right2
            show taiga2 annoyed3 at right2
            voice audio.taiga_v_annoyed2b
            t "Tch. You didn't have to find me just to say what I already know."

            show keitaro2 confused3 at left2
            voice audio.keitaro_v_unsure3
            k "Well, maybe we should go then? It's getting kinda cold here too..."

            show taiga2 angry2 at right2
            voice audio.taiga_v_worry1b
            t "I’m leaving here whenever I want. I don’t need you babysitting me."

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_well2
            k "W-Well… Aren’t you hungry at least?"

            show taiga2 sad1 at right2
            t "..."

            show keitaro2 awkward1 at left2
            k "..."

            play sound stomachgrowl
            show taiga2 awkward4 at right2
            t "*stomach growls*"

            hide keitaro2_swim
            hide keitaro2 awkward1
            show keitaro_swim at left2
            show keitaro compassion1 at left2
            voice audio.keitaro_v_laugh4
            k "Haha, I guess we're both hungry, huh?"
        "Everyone was waiting for you to play again.":
            $ working = True
            $ score_taiga -= 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_but1
            k "But everyone was waiting for you back there, you know…"
            k "We were just starting to have fun playing with you!"

            hide taiga3_swim
            hide taiga angry2
            show taiga_swim at right2
            show taiga angry2 at right2
            voice audio.taiga_v_suspicious3
            t "Bullshit. You think I’m falling for that? "
            t "None of those idiots wanted me there."

            show taiga angry5 at right2
            voice audio.taiga_v_dumbass7
            t "If you’re gonna make up something, at least think it through first, you dumbass."

            show keitaro2 sad1 at left2
            k "..."

            hide taiga_swim
            hide taiga angry5
            show taiga2_swim at right2
            show taiga2 sad1 at right2
            t "..."

            show keitaro2 awkward1 at left2
            k "..."

            play sound stomachgrowl
            show taiga2 awkward4 at right2
            t "*stomach growls*"

            hide keitaro2_swim
            hide keitaro2 awkward1
            show keitaro_swim at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_oh4
            k "Oh…! That’s right, it’s already dinnertime too! You must be hungry!"
            k "I heard Sir Aiden’s making cheeseburgers! Eduard and Lee told me you like them!"
        "I'm sorry for earlier.":
            $ working = True
            $ score_taiga -= 2
            show keitaro2 worry3 at left2
            voice audio.keitaro_v_apology1
            k "But I’m really sorry, though… I know you just-"

            hide taiga3_swim
            hide taiga angry2
            show taiga_swim at right2
            show taiga angry2 at right2
            voice audio.taiga_v_disagree3
            t "ARGH! Didn’t I just tell you to stop fucking apologizing to me?!"
            t "I'm minding my own business here, and you keep trying to insist that something is wrong?"

            show taiga angry2 at right2
            voice audio.taiga_v_angry7b
            t "Fuck off!"

            show keitaro2 sad1 at left2
            k "..."

            hide taiga_swim
            hide taiga angry2
            show taiga2_swim at right2
            show taiga2 sad1 at right2
            t "..."

            show keitaro2 awkward1 at left2
            k "..."

            play sound stomachgrowl
            show taiga2 awkward4 at right2
            t "*stomach growls*"

            hide keitaro2_swim
            hide keitaro2 awkward1
            show keitaro_swim at left2
            show keitaro compassion3 at left2
            voice audio.keitaro_v_oh4
            k "Oh…! That’s right, it’s already dinnertime too! You must be hungry!"
            k "I heard Sir Aiden’s making cheeseburgers! Eduard and Lee told me you like them!"


    show keitaro_swim at center
    show keitaro talking2 at center
    with move

    hide taiga2_swim
    hide taiga2 awkward4
    show taiga3_swim_blush1 at right2
    show taiga surprised4 at right2
    voice audio.keitaro_v_rush3a
    k "Come on!"

    show taiga annoyed2 at right2
    voice audio.taiga_v_pain3
    t "Gah! L-Let go of my hand…!"

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show taiga3_swim_blush1 at center
    show taiga annoyed2 at center
    with move

    t "I can walk by myself! "

    show taiga3_swim_blush1 at right
    show taiga annoyed1 at right
    with move

    voice audio.taiga_v_annoyed3b
    t "Hmph!"

    hide taiga3_swim_blush1
    hide taiga pout2
    with dissolve

    show keitaro compassion2 at left2
    k "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_sunset_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesday loop

    show aiden_apron at left
    show aiden talking1 at left
    show keitaro_swim at center
    show keitaro normal1 at center
    show taiga3_swim at right
    show taiga normal2 at right
    voice audio.aiden_v_greeting2
    a "Oh hey there! Looks like you guys got dragged in by the smell of dinner, huh?"

    show keitaro talking1 at center
    voice audio.keitaro_v_yessir1b
    k "Haha, yes sir! Are the burgers ready yet?"

    show aiden talking3 at left
    voice audio.aiden_v_conjunction2b
    a "Well, I still have a few batches left to make. You know how many campers I need to feed, haha!"
    a "But I got you guys covered! I just finished grilling most of the patties so I can whip up a few burgers!"

    show keitaro amazed2 at center
    voice audio.keitaro_v_amazed2
    k "Wah! That’d be amazing, sir! "

    show aiden talking2 at left
    voice audio.aiden_v_amazed2
    a "Awesome! Hold on a second and…"

    show aiden_apron at p8_1
    show aiden talking5 at p8_1
    with move

    $ renpy.pause (1.0, hard=True)

    show aiden_apron at left
    show aiden talking5 at left
    with move

    voice audio.aiden_v_offer1a
    a "Here! Six burgers should be enough, yeah?"

    show keitaro amazed1 at center
    show taiga amazed at right
    voice audio.keitaro_v_amazed1
    k "Wow… These look delicious…!"

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude1
    k "Thank you very much, sir!"

    show aiden talking1 at left
    voice audio.aiden_v_response1
    a "No problem, buddy!"

    voice audio.yoshinori_v_aiden4
    yo "Aiden, I need some help over here!"

    show aiden talking2 at left
    voice audio.aiden_v_oops1c
    a "Whoops, that’s my cue! Yoshi really can't give me a break, haha!"

    show aiden talking1 at left
    voice audio.aiden_v_goodbye2
    a "I’ll see you both later~!"

    show keitaro talking1 at center
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide aiden_apron
    hide aiden talking1
    with dissolve

    show keitaro_swim at left2
    show keitaro excited1 at left2
    show taiga3_swim at right2
    show taiga normal1 at right2
    with move

    voice audio.keitaro_v_agree5d
    k "Alright! Time for burgers!"

    show keitaro_swim at center
    show keitaro excited1 at center
    with move

    k "Here! Four for you and two for me!"

    show taiga angry4 at right2
    voice audio.taiga_v_annoyed3a
    t "Hmph. You think I eat that much?"

    show keitaro talking2 at center
    voice audio.keitaro_v_well1
    k "Well… These are your favorite, right? Besides, I’m sure I can’t finish more than two anyway~"

    show taiga talking3 at right2
    voice audio.taiga_v_apology1a
    t "Whatever."

    show keitaro_swim at left2
    show keitaro normal1 at left2
    with move

    show taiga munch1 at right2
    t "*munch* *munch*"
    k "{i}(Looks like Taiga’s calmed down now.){/i}"
    k "{i}(It’s pretty rare for us to spend time chilling like this.){/i}"

    show taiga munch2 at right2
    t "*munch* *munch* *munch*"

    show taiga confused1 at right2
    voice audio.taiga2_v_confused1a
    t "Huh? Are you seriously staring again?"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "O-Oh, I was thinking maybe you should slow down a little. You might choke on your food."

    show taiga talking2 at right2
    voice audio.taiga2_v_disagree1a
    t "Nah. I’m fine."

    show taiga munch1 at right2
    t "*munch* *munch*"
    k "{i}(Watching him eat his favorite food like this, he looks kinda… cute.){/i}"

    hide taiga3_swim
    hide taiga talking2
    show taiga2_swim at right2
    show taiga2 worry1 at right2
    voice audio.taiga2_v_hey1a
    t "Hey."

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_taiga3
    k "Y-Yes, Taiga?"

    hide taiga2_swim
    hide taiga2 worry1
    show taiga_swim at right2
    show taiga confused1 at right2
    voice audio.taiga2_v_thinking1a
    t "Are you gonna finish that?"

    hide keitaro2_swim
    hide keitaro2 confused3
    show keitaro_swim at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! You already ate all four of yours?!"

    hide taiga_swim
    hide taiga confused1
    show taiga3_swim at right2
    show taiga talking2 at right2
    voice audio.taiga2_v_agree3a
    t "Yeah. Why are you eating so slow? You don’t like burgers?"

    show keitaro confused2 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I do…! I’m just taking my time."
    k "You can have my last one if you want?"

    show taiga thinking1 at right2
    voice audio.taiga2_v_disagree1a
    t "Nah."

    show keitaro confused3 at left2
    voice audio.keitaro_v_unsure4b
    k "You sure? I’m kinda full already."

    show taiga talking2 at right2
    voice audio.taiga_v_agree3b
    t "Fine. Let me finish it then."

    show taiga3_swim at left2
    show taiga talking2 at left2
    with move

    show taiga3_swim at right2
    show taiga talking2 at right2
    with move

    show taiga munch1 at right2
    t "*munch*"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_gratitude3d
    k "Thanks, Taiga!"
    k "{i}(This is kind of relaxing...){/i}"
    k "{i}(This was what I was looking forward to… I was worried Taiga and I wouldn't get along at all on this trip...){/i}"

    show taiga talking3 at right2
    voice audio.taiga2_v_hey1d
    t "Hey… What’s up with you today?"

    show keitaro confused3 at left2
    voice audio.keitaro_v_confused2
    k "Hmm? What do you mean, Taiga?"

    show taiga talking2 at right2
    voice audio.taiga_v_conjunction2a
    t "First you ditched your game, now you’re getting dinner before everyone else."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2c
    k "Well… I wouldn’t worry about my friends! They know how to have fun!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "And I’m pretty sure Eduard and Lee had their own activities they wanted to do too. It’s a vacation after all!"
    k "Besides, I’d rather spend time here alone with you!"

    show taiga annoyed3 at right2
    voice audio.taiga_v_annoyed4a
    t "You know it's annoying to have you follow me around all day, right?"

    show keitaro confused3 at left2
    voice audio.keitaro_v_doubt2
    k "Do you really hate it though?"

    show taiga angry1 at right2
    voice audio.taiga_v_annoyed3a
    t "I don't really care. You're too stubborn, anyways. "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha! Then I guess I'll keep doing it then~"

    hide taiga3_swim
    hide taiga angry1
    show taiga2_swim at right2
    show taiga2 pout1 at right2
    voice audio.taiga_v_annoyed4b
    t "Tch…"

    play sound whistle
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! I guess we’re being called back to the campsite!"

    show taiga2 shy8 at right2
    voice audio.taiga2_v_agree3d
    t "Yeah, let’s go. We’re done here anyways."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_sunset_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound sfxloop_wavesday loop

    show aiden_swim at left
    show aiden normal1 at left
    show yoshinori_swim at center
    show yoshinori normal1 at center
    show yuri_swim at right
    show yuri normal1 at right

    voice audio.yoshinori_v_greeting1
    yo "Attention, campers!"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_request1
    yo "We, your scoutmasters, have finished setting up all the tents for everyone’s lodging tonight!"
    yo "Each tent can fit up to five people! It’s up to all of you which tent to join into, alright?"

    show yuri smile1 at right
    voice audio.yuri_v_giggle1
    yu "Hihi! I know you boys are extra stimulated from being half-naked all day! So try to keep it down if you’re gonna do a fiveso-"

    voice audio.yoshinori_v_conjunction3a
    yo "AND I would like all of you to bring your belongings to your respective tents!"

    show aiden talking3 at left
    voice audio.aiden_v_rush1
    a "Dinner will be ready soon, as well! So, you guys better pick the tents quickly or else you’ll run out of food!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree1a
    yo "That’s right! And don’t forget to change your clothes too! It’s going to be a little cold tonight!"

    voice audio.yoshinori_v_goodbye3d
    yo "That will be all for now! I’ll see you all at dinnertime!"

    hide aiden_swim
    hide aiden talking3
    hide yoshinori_swim
    hide yoshinori talking1
    hide yuri_swim
    hide yuri smile1
    with dissolve

    show lee_swim at p8_1a
    show lee normal1 at p8_1a
    show eduard_swim4 at p8_2a
    show eduard normal1 at p8_2a
    show taiga3_swim at p8_3a
    show taiga normal2 at p8_3a
    show keitaro_swim at p8_4a
    show keitaro normal1 at p8_4a
    show hiro_swim at p8_5a
    show hiro excited1 at p8_5a
    show yoichi_swim at p8_6a
    show yoichi normal2 at p8_6a
    show hunter_swim at p8_7a
    show hunter normal1 at p8_7a
    show natsumi_swim at p8_8a
    show natsumi normal1 at p8_8a
    with dissolve

    voice audio.hiro_v_celebrate1
    hi "Alright! We can have whichever tent we want! I call dibs on the one next to the fire!"

    show hunter amazed2 at p8_7a
    voice audio.hunter_v_compliment2a2
    hu "That’s a great idea! Scoutmaster Yoshi said tonight will be a little chilly."

    show natsumi talking1 at p8_8a
    voice audio.natsumi_v_keitaro3
    n "Keitaro, why don’t you come stay with us for the trip then? We miss you so much already!"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at p8_4a
    show keitaro2 thinking3 at p8_4a
    voice audio.keitaro_v_thinking2
    k "A-Ahh, umm…"

    show yoichi talking1 at p8_6a
    voice audio.yoichi_v_agree9a1
    yi "Yeah, nobody’s gonna tell you what to do or push you around if you go with us!"

    show hunter talking4 at p8_7a
    voice audio.hunter_v_conjunction2c
    hu "It has been a while since we all got to spend the night together, Keitaro."

    show hiro talking2 at p8_5a
    voice audio.hiro_v_idea2
    hi "Oh, oh! You can sleep beside me, Keitaro! We can share a blanket too!"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Oh, oh! You can sleep beside me, Keitaro! We can share a blanket too!{fast}"
        "Taiga won't let me.":
            $ working = True
            $ score_taiga -= 2
            show keitaro2 sigh1 at p8_4a
            voice audio.keitaro_v_guys1a
            k "You guys know I can’t do that… Taiga won’t let me…"

            show taiga annoyed2 at p8_3a
            voice audio.taiga_v_dumbass7
            t "Why do you think I wouldn't let you, dumbass?!"

            show keitaro2 worry1 at p8_4a
            voice audio.keitaro_v_well2
            k "W-Well I thought you would want me in your tent..."

            hide taiga3_swim
            hide taiga annoyed2
            show taiga2_swim at p8_3a
            show taiga2 annoyed3 at p8_3a
            voice audio.taiga_v_annoyed2b
            t "Tch. Do whatever you want."
        "The bet was for me to stay with Taiga.":
            $ working = True
            $ score_taiga -= 1
            show keitaro2 worry1 at p8_4a
            voice audio.keitaro_v_well2
            k "W-Well, the bet we made was for me to stay with Taiga... I think that applies to the beach too... "

            hide taiga3_swim
            hide taiga normal2
            show taiga2_swim at p8_3a
            show taiga2 annoyed3 at p8_3a
            voice audio.taiga_v_annoyed4b
            t "Tch."

            show hiro angry1 at p8_5a
            voice audio.hiro_v_panic3
            hi "What?! But we’re on vacation, Keitaro! There’s really no reason for you to stay with them while we’re here!"
        "The tent would be too cramped.":
            $ working = True
            show keitaro2 talking2 at p8_4a
            voice audio.keitaro_v_well2
            k "W-Well... It would be too cramped if I stayed in you guys' tent."
            k "Just like how it was on our first camping trip? "

            show hiro talking1 at p8_5a
            voice audio.hiro_v_yoichi1
            hi "B-But we can fix that! Wolfboy, you go sleep outside!"

            hide yoichi_swim
            hide yoichi talking1
            show yoichi2_swim at p8_6a
            show yoichi2 angry1 at p8_6a
            voice audio.yoichi_v_unsure3
            yi "What?! No freaking way!"
            yi "You go stay outside, Torch-head! We need you to light up the camp overnight!"

            show natsumi confused3 at p8_8a
            voice audio.natsumi_v_unsure3
            n "Are you sure this isn’t about the bet, Keitaro? Taiga only said you have to stay with them in their cabin, so it shouldn’t apply this time…"
        "I'll stay with Taiga!":
            $ working = True
            $ score_taiga += 2
            show keitaro2 talking1 at p8_4a
            voice audio.keitaro_v_conjunction2a
            k "Ah, guys… I was actually planning to stay in Taiga’s tent."

            show taiga surprised4 at p8_3a
            t "...!"

            show hiro angry1 at p8_5a
            voice audio.hiro_v_panic3
            hi "What?! But we’re on vacation, Keitaro! There’s really no reason for you to stay with them while we’re here!"

            show natsumi talking2 at p8_8a
            voice audio.natsumi_v_unsure2
            n "If this is still about the bet, Taiga only said you have to stay with them in their cabin, so it shouldn’t apply this time…"

    show hunter talking1 at p8_7a
    voice audio.hunter_v_agree1a
    hu "Yeah, Keitaro. You don’t have to if you don’t want to…"

    hide yoichi2_swim
    hide yoichi2 angry1
    show yoichi_swim at p8_6a
    show yoichi talking1 at p8_6a
    voice audio.yoichi_v_conjunction1e
    yi "Well, guess Frogboy’s already got cock-hold syndrome for this twerp."

    show hunter laugh1 at p8_7a
    voice audio.hunter_v_conjunction2c
    hu "I-It’s Stockholm syndrome, Yoichi…"

    hide taiga2_swim
    hide taiga2 annoyed3
    show taiga3_swim at p8_3a
    show taiga annoyed1 at p8_3a
    hide keitaro2_swim
    hide keitaro2 talking1
    hide keitaro2 talking2
    hide keitaro2 worry1
    show keitaro_swim at p8_4a
    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_compassion10
    k "Guys, it’s really okay! I’ve already decided!"

    show keitaro_swim at p8_3a
    show keitaro talking1 at p8_3a
    show taiga3_swim at p8_4a
    show taiga annoyed1 at p8_4a
    with move

    voice audio.keitaro_v_guys1d
    k "Eduard, Lee, you two can go ahead and get some dinner! I'll take care of moving all our stuff into the tent!"

    show eduard talking2 at p8_2a
    voice audio.eduard_v_agree3b
    e "Umm… Okay? Ready to go eat now, Taiga?"

    show taiga angry4 at p8_4a
    voice audio.taiga_v_denial3a
    t "I’m good. I just ate. I'll help carry our bags. For sure this dummy can't handle them by himself."

    show lee talking1 at p8_1a
    voice audio.lee_v_agree3b1
    l "A-Affirmative…! We’ll be back after supper!"

    hide lee_swim
    hide lee talking1
    hide eduard_swim4
    hide eduard talking2
    with dissolve

    show keitaro talking2 at p8_3a
    voice audio.keitaro_v_goodbye2
    k "I-I’ll see you guys tomorrow!"

    hide hiro_swim
    hide hiro angry1
    hide hiro talking2
    hide hiro talking1
    show hiro2_swim at p8_5a
    show hiro2 sigh3 at p8_5a
    voice audio.hiro_v_agree3e
    hi "O-Okay, Keitaro…"

    show keitaro talking1 at p8_3a
    voice audio.keitaro_v_rush2
    k "Let’s go, Taiga?"

    show taiga talking2 at p8_4a
    voice audio.taiga_v_apology1b
    t "Yeah, whatever."

    hide taiga3_swim
    hide taiga talking2
    hide keitaro_swim
    hide keitaro talking1
    with dissolve

    show hiro2_swim at p4_1
    show hiro2 sad2 at p4_1
    show yoichi_swim at p4_2
    show yoichi normal1 at p4_2
    show hunter_swim at p4_3
    show hunter normal1 at p4_3
    show natsumi_swim at p4_4
    show natsumi thinking1 at p4_4
    with move

    voice audio.hiro_v_sad2
    hi "Aww… Has Taiga really brainwashed Keitaro this much?"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p4_2
    show yoichi2 talking4 at p4_2
    voice audio.yoichi_v_insult1
    yi "Stop sulking, you stupid Torch-head. How did you not see that coming?"

    show hunter compassion1 at p4_3
    voice audio.hunter_v_sympathy2
    hu "It’s okay, guys… I’m sure we’ll get to hang out with Keitaro more during the trip!"

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_agree3a
    n "Yeah, Hunter’s right! Why don’t we move into our tent for now? It’s starting to get cold."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}As soon as we finished moving all our stuff into our tent, Eduard and Lee came back from dinner and we started preparing for bed.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_tent_night_camping with fade
    $ location = location_beach
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesindoor loop
    play music beachside_night loop

    show lee_sleep at p4_1
    show lee normal1 at p4_1
    show eduard_sleep at p4_2
    show eduard laugh1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    show taiga3_sleep at p4_4
    show taiga normal1 at p4_4
    voice audio.eduard_v_boastful1
    e "Fabulous~! I just need to moisturize and my nightly beauty routine will be complete~!"

    show lee talking1 at p4_1
    voice audio.lee_v_amazed2
    l "My preparations are finished as well! I’ve just updated my exploration logs!"

    show keitaro smile2 at p4_3
    voice audio.keitaro_v_laugh4
    k "Today was really fun, wasn’t it guys?"

    show eduard talking1 at p4_2
    voice audio.eduard_v_agree2b
    e "You still owe me my photoshoot, brunette! But it’s fine~! I was able to enjoy my sunbathing sesh~!"

    show lee talking2 at p4_1
    voice audio.lee_v_agree2a
    l "As for me, I have thoroughly enjoyed my afternoon surveying the beachside! You will not believe how much valuable information I have gathered for my empirical research! "

    show eduard talking2 at p4_2
    voice audio.eduard_v_conjunction2a
    e "Anyway, I’d better get my cucumber face mask on and go to sleep before I get wrinkles!"

    show lee talking1 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed, it is just in time for my scheduled slumber!"

    show eduard laugh2 at p4_2
    voice audio.eduard_v_goodbye1b
    e "Niiight~"

    hide eduard_sleep
    hide eduard laugh2
    hide lee_sleep
    hide lee talking1
    with dissolve

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    show taiga3_sleep at right
    show taiga normal1 at right
    with move

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, you’re going to sleep too, Taiga?"

    show taiga talking2 at right
    voice audio.taiga2_v_sarcastic1c
    t "Duh."

    hide taiga3_sleep
    hide taiga talking2
    show taiga3_sleep2 at right
    show taiga normal2 at right
    with dissolve

    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised1b
    k "W-Wah…! Why are you taking your shirt off?"

    show taiga talking1 at right
    voice audio.taiga_v_conjunction2b
    t "It’s hot in here. Why else?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, r-right…!"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking1
    k "Umm…"

    hide keitaro_sleep
    hide keitaro thinking2
    show keitaro2_sleep at left2
    show keitaro2 shy1 at left2
    voice audio.keitaro_v_perv1a
    k "D-Do you mind if I sleep next to you?"
    k "Eduard and Lee already kinda took over the spot here on my right…"

    show taiga tired1 at right
    voice audio.taiga_v_gratitude1c
    t "Yeah, do whatever you want. I don’t care."

    hide keitaro2_sleep
    hide keitaro2 shy1
    show keitaro_sleep at left2
    show keitaro awkward1 at left2
    voice audio.keitaro_v_okay1
    k "O-Okay!"

    show keitaro_sleep at center
    show keitaro normal1 at center
    with move

    show taiga talking2 at right
    voice audio.taiga2_v_hey1a
    t "Hey…"

    show keitaro confused3 at center
    voice audio.keitaro_v_taiga3
    k "Y-Yes, Taiga?"

    hide taiga3_sleep2
    hide taiga talking2
    show taiga2_sleep2 at right
    show taiga2 shy1 at right
    voice audio.taiga_v_awkward2a
    t "Today was kinda okay."

    show keitaro talking1 at center
    voice audio.keitaro_v_oh3
    k "Oh! You mean you had fun too?"

    hide taiga2_sleep2
    hide taiga2 shy1
    show taiga3_sleep2 at right
    show taiga talking2 at right
    voice audio.taiga_v_conjunction2b
    t "Maybe if you weren’t so annoying sticking around me so much the whole day, I would have."
    t "…But it wasn’t all that bad, at least."

    show keitaro smile2 at center
    voice audio.keitaro_v_laugh4
    k "I’ll take that as a compliment then~"

    show taiga annoyed3 at right
    voice audio.taiga2_v_annoyed1a
    t "Ugh… You always say something stupid…"

    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh6
    k "Hehehe…"

    show taiga talking3 at right

    t "Oh, and…"

    voice audio.taiga_v_conjunction3c
    t "…guess I was a little wrong about you."
    t "You’re not a total idiot."

    show keitaro confused3 at center
    voice audio.keitaro_v_confused2
    k "W-What do you mean?"

    show taiga tired1 at right
    voice audio.taiga2_v_annoyed1d
    t "Ugh… Forget it, dummy."
    t "Just go to sleep already."

    show keitaro talking1 at center
    voice audio.keitaro_v_agree5a
    k "Hehe, sure."

    show keitaro compassion1 at center
    voice audio.keitaro_v_greeting6c3
    k "Good night, Taiga…"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.pause (3.0, hard=True)
    k "{i}This is unusual…{/i}"
    k "{i}No matter how hard I try, I can’t seem to fall asleep…{/i}"

    scene cg taiga4_1 with fade
    play bgsound night loop
    k "{i}(I can’t keep my mind off what Taiga said to me a while ago…){/i}"
    k "{i}(He said he was wrong about me… And he even seemed like he had fun...){/i}"
    k "{i}(Not only that, but Taiga wasn’t that mean to me today… Well, not as much as usual at least…){/i}"
    k "{i}(He didn’t order me around or accuse me of anything, and he even let me hang out with him all day…){/i}"
    k "{i}(And just now, he seemed like he was thanking me for having fun too… Maybe he really is starting to warm up to me?){/i}"
    k "{i}(I have to admit, it was nice spending time with him like that today… And even though there have been some hard times the last few days, it’s been mostly fun…){/i}"

    show cg taiga4_2 with Dissolve(0.25)
    k "{i}(Hngh… I can’t sleep! My heart is racing out of nowhere…){/i}"
    k "{i}(I know I want Taiga to be nicer, but… why does it feel so weird when he finally does it…?){/i}"

    show cg taiga4_3 with Dissolve(0.25)
    voice audio.keitaro_vst3_line1
    k "*sigh*"
    k "{i}(Calm down Keitaro… Maybe you’re just not used to it.){/i}"

    show cg taiga4_4 with Dissolve(0.25)
    k "{i}(But… him lying down next to me like this is so strange…){/i}"
    k "{i}(And to top it all off, he spent the whole day in that tiny swimsuit… I couldn’t help but stare at him…){/i}"
    k "{i}(I wonder if he’s awake… It wouldn’t hurt to peek, right…?){/i}"
    k "{i}(I mean, I’ve already seen him before in the shower. It’s not like this is any worse…){/i}"

    show cg taiga4_5 with Dissolve(0.25)
    k "{i}(Wow… Taiga’s back is just as well defined as the rest of his body…){/i}"
    k "{i}(And I can see the top of his butt poking out from his boxers… It looks like he even kept his swimsuit on, too…){/i}"
    k "{i}(Ahhhh, what am I thinking?! If Taiga caught me looking at him like this, he’d kill me!){/i}"
    k "{i}(But then again… He seemed to get flustered today too, especially when I complimented him…){/i}"
    k "{i}(M-Maybe he’s starting to feel the same way…?){/i}"

    show cg taiga4_2 with Dissolve(0.25)
    k "{i}(That’s it! I can’t resist it…! Here goes nothing!){/i}"

    show cg taiga4_6 with Dissolve(0.25)
    voice audio.taiga_vst3_line1
    t "Mnnn…"
    k "{i}(Please don’t wake up… Please don’t wake up… Please don’t wake up…){/i}"

    show cg taiga4_7 with Dissolve(0.25)
    t "..."

    voice audio.keitaro_vst3_line2
    k "Whew…"

    show cg taiga4_8 with Dissolve(0.25)
    k "{i}(Wah… he’s so warm… And his breathing feels so peaceful, even against his firm muscles…){/i}"
    k "{i}(Taiga always feels like a ticking time bomb, but right now he's like a peaceful campfire...){/i}"

    show cg taiga4_9 with Dissolve(0.25)
    k "{i}(A warm… cozy fire…){/i}"

    show cg taiga4_10 with Dissolve(0.25)
    k "{i}(Is this… the real you, Taiga…?){/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day16_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
