label day33_hiro:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_dream loop
    play music where_am_i loop

    voice audio.keitaro_v_question6
    k "What?! You're leaving me?!"
    k "I thought you made me promise to come and visit you like we used to. "

    voice audio.hiro_v_denial4
    hi "I-It’s not like that, Keitaro!"

    voice audio.keitaro_v_angry2
    k "I can't believe you just hid something like that from me...! I thought you liked me! And now you're just gonna leave me?!"

    voice audio.keitaro_v_sniff2b
    k "You always asked me to stay with you, but you won't even do the same for me?!"

    voice audio.keitaro_v_sigh4
    k "I guess us being together forever was all a lie!"

    voice audio.hiro_v_keitaro11
    hi "I-I didn't want this to happen! Please Keitaro, you have to listen to me!"

    voice audio.keitaro_v_stopit4
    k "Enough, Hiro. I don't want to hear your excuses."
    k "To think that I let you trick me into coming to this camp, just so I could fall for you then leave me in the end."

    voice audio.keitaro_v_hmph1
    k "I… I never want to see you again!"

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
    play music outdoors loop
    play bgsound birds loop

    show hiro_sleep at center
    show hiro panic2 at center
    voice audio.hiro_v_surprised3a
    hi "N-No!!!" with vpunch

    show hiro tired1 at center
    voice audio.hiro_v_pant
    hi "*pant pant*"
    hi "I-It was just a dream…"

    show hiro_sleep at left2
    show hiro tired1 at left2
    with move

    show natsumi_sleep at right2
    show natsumi talking4 at right2
    voice audio.natsumi_v_hiro3
    n "Hiro? I heard yelling! What’s wrong?"

    show hiro sad2 at left2
    voice audio.hiro_v_surprised1a
    hi "O-Oh… Natsumi… It’s nothing, I just had a bad dream…"

    show natsumi relief3 at right2
    voice audio.natsumi_v_surprised2
    n "Oh, thank goodness! I thought you might have gotten hurt or something!"

    hide hiro_sleep
    hide hiro sad2
    show hiro2_sleep at left2
    show hiro2 sad1 at left2
    hi "..."

    show natsumi talking2 at right2
    voice audio.natsumi_v_thinking1
    n "Y-You can tell me about your dream if that’ll make you feel better."

    show hiro2 sad4 at left2
    voice audio.hiro_v_disagree2
    hi "N-No, it’s really nothing, Natsumi… My head just hurts a little…"

    show hiro2 sad1 at left2
    hi "..."

    show natsumi talking1 at right2
    voice audio.natsumi_v_surprised1
    n "Oh, do you want to take a nice warm bath with us? It should make your headache go away."

    show hiro2 talking3 at left2
    voice audio.hiro_v_agree3b
    hi "Alright, maybe that would help clear my mind a bit."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music outdoors loop
    play bgsound sfxloop_shower loop

    show yoichi_soap at p5_1
    show yoichi talking3 at p5_1
    show hunter_soap at p5_2
    show hunter normal2 at p5_2
    show natsumi_soap at p5_3
    show natsumi normal1 at p5_3
    show hiro2_soap at p5_5
    show hiro2 normal2 at p5_5
    voice audio.yoichi_v_soo1a
    yi "So… What’s Torch-head screaming about?"

    show natsumi talking3 at p5_3
    voice audio.natsumi_v_thinking2c
    n "Nothing serious. Hiro just had a bad dream."

    hide yoichi_soap
    hide yoichi talking3
    show yoichi2_soap at p5_1
    show yoichi2 angry3 at p5_1
    voice audio.yoichi_v_lame1
    yi "Pfft! That’s so lame! How can you get scared over something that isn’t even real in the first place?"

    show hunter talking2 at p5_2
    voice audio.hunter_v_conjunction4d1
    hu "Nightmares can be really scary, Yoichi."
    hu "Also, it looks like Hiro is still upset about something… "

    show hunter sad6 at p5_2
    voice audio.hunter_v_sigh3
    hu "Just look at him… He’s staring so blankly at the shower floor…"

    show yoichi2 talking1 at p5_1
    voice audio.yoichi_v_thinking2
    yi "Does he even hear us talking about him?"

    hide hunter_soap
    hide hunter sad6
    show hunter2_soap at p5_2
    show hunter2 talking2 at p5_2
    voice audio.hunter_v_doubt3
    hu "Maybe we should go check up on him just to be sure."

    show yoichi2_soap at p4_1
    show yoichi2 talking1 at p4_1
    show hunter2_soap at p4_2
    show hunter2 talking2 at p4_2
    show natsumi_soap at p4_3
    show natsumi talking3 at p4_3
    show hiro2_soap at p4_4
    show hiro2 normal2 at p4_4
    with move

    hide natsumi_soap
    hide natsumi talking3
    show natsumi2_soap at p4_3
    show natsumi2 confused4 at p4_3
    voice audio.natsumi_v_hiro3
    n "Feeling any better, Hiro?"

    show hiro2 sad5 at p4_4
    hi "..."

    hide yoichi2_soap
    hide yoichi2 talking1
    show yoichi_soap at p4_1
    show yoichi angry1 at p4_1
    voice audio.yoichi_v_hiro3
    yi "Torch-head! What’s up with you?! It’s not like you to get so wussy after having a bad dream!"

    show hiro2 sigh3 at p4_4
    voice audio.hiro_v_sigh3a
    hi "*sigh*"

    hide hunter2_soap
    hide hunter2 talking2
    show hunter_soap at p4_2
    show hunter talking2 at p4_2
    voice audio.hunter_v_hiro5
    hu "Hiro, if it happens again, try to cuddle a stuffed animal… That usually helps me."

    show hiro2 sad2 at p4_4
    voice audio.hiro_v_gratitude2
    hi "Thanks, Hunter… But this is honestly the first time this has happened. I’ve never had nightmares before…"

    hide hunter_soap
    hide hunter talking2
    show hunter2_soap at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "Hmmm… I’ve read that a person’s dream, good or bad, correlates to their emotional state."
    hu "Have you had something on your mind lately, Hiro?"

    show hiro2 sad4 at p4_4
    voice audio.hiro_v_thinking3a
    hi "To be honest… I do have something that I’ve been hiding for a long time…"
    hi "I guess… it’s about time that I open up about it…"

    show natsumi2 worry3 at p4_3
    voice audio.natsumi_v_surprised2
    n "Oh, if it’s something serious, do you want me to get Keitaro? "

    show hiro2 sad2 at p4_4
    voice audio.hiro_v_thinking3a
    hi "It’s actually something about him… I wanna hear all your thoughts before I tell him…"

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_question1b2
    yi "Again?! Did you two get into another fight?"

    show hiro2 shy2 at p4_4
    voice audio.hiro_v_disagree2
    hi "N-No… I’ve been keeping a secret from him since we joined camp…"

    hide yoichi_soap
    hide yoichi angry1
    show yoichi2_soap at p4_1
    show yoichi2 talking3 at p4_1
    voice audio.yoichi_v_confused1
    yi "A secret, huh? Now, you’ve caught my attention. "

    show hunter2 talking2 at p4_2
    voice audio.hunter_v_doubt4
    hu "Umm… Maybe this isn’t the place to talk about it. Keitaro is just on the other side of the room…"

    hide natsumi2_soap
    hide natsumi2 worry3
    show natsumi_soap at p4_3
    show natsumi talking2 at p4_3
    voice audio.natsumi_v_agree3a
    n "H-Hunter is right… Maybe we should go someplace private?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music seagaze loop
    play bgsound birds loop

    show hiro2_camp at p4_1
    show hiro2 sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    show hunter_camp at p4_3
    show hunter normal1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal2 at p4_4
    voice audio.natsumi_v_thinking1
    n "This should be a good spot!"

    show hunter talking3 at p4_3
    voice audio.hunter_v_conjunction4d1
    hu "I guess we always come here to discuss our little secrets."
    hu "Maybe we should make this our official hideout! "

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "How would you call a spot as open as this a hideout?! "

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 excited1 at p4_2
    voice audio.natsumi_v_thinking1
    n "Hmm… Maybe next term we can build our own little tree house here! That would be so cool!"

    show hunter amazed2 at p4_3

    hu "That’s a great idea, Natsumi!"

    show yoichi talking2 at p4_4
    voice audio.yoichi_v_agree9a2
    yi "Yeah! For once, you guys had an idea that doesn’t sound completely lame!"

    hide natsumi2_camp
    hide natsumi2 excited1
    show natsumi_camp at p4_2
    show natsumi talking4 at p4_2
    voice audio.natsumi_v_conjunction1
    n "Anyway, now that nobody’s around, tell us what’s on your mind, Hiro."

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p4_4
    show yoichi2 talking1 at p4_4

    yi "Yeah, Torch-head! What’s bugging you?"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_conjunction2a
    hi "Well…"
    hi "I’ve been keeping a secret from Keitaro… And I don’t really know how to tell him."

    show yoichi2 annoyed3 at p4_4
    voice audio.yoichi_v_thinking1
    yi "Does it have something to do with ‘our love for each other’ crap?"

    show hiro2 sad4 at p4_1
    voice audio.hiro_v_disagree2
    hi "It’s not that, Yoichi… This is different… "

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p4_2
    show natsumi2 shy2 at p4_2
    voice audio.natsumi_v_worry1
    n "What is it, Hiro? You can tell us."

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_conjunction2a
    hi "Well… Remember how Keitaro and I have been friends since we were little? And that we haven’t been able to spend time together in a while…?"

    show hunter talking2 at p4_3
    voice audio.hunter_v_agree1b
    hu "Yes. You told us about that at the start of camp, I think."

    show hiro2 sad4 at p4_1
    voice audio.hiro_v_conjunction2c
    hi "Well… the truth is, I didn’t just invite Keitaro to camp randomly because I missed him…"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_thinking3a
    hi "And what we talked about at the fields… about a flyer for Camp Buddy flying into my face…"
    hi "I made that up."

    show yoichi2 playful2 at p4_4
    voice audio.yoichi_v_hah1
    yi "Heh… I knew that story was kinda off."

    show hiro2 sad6 at p4_1
    voice audio.hiro_v_sigh3a
    hi "I actually planned everything from the start, and researched a place Keitaro and I could be together all summer…"
    hi "All I wanted was to spend my last summer with Keitaro… before I might have to leave him forever…"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p4_3
    show hunter2 confused3 at p4_3
    voice audio.hunter_v_confused3
    hu "Leave him forever…? What do you mean, Hiro?"

    show hiro2 talking3 at p4_1
    voice audio.hiro_v_unsure3
    hi "After camp is over, I’ll be moving in with my aunt at the capital permanently, since my mom needs to receive treatment there. "
    hi "I’ll be separated from all of you… and from Keitaro…"

    show natsumi2 sad5 at p4_2
    voice audio.natsumi_v_hiro4
    n "H-Hiro…"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_aww1a
    hi "I can never find the right time to tell Keitaro about it because I know it’ll break his heart to know that I’m leaving…"

    show natsumi2 tired1 at p4_2
    voice audio.natsumi_v_thinking1
    n "So, that’s why you couldn’t confess to him properly…"
    n "I didn’t know that there was something like that holding you back…"

    hide yoichi2_camp
    hide yoichi2 playful2
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_question1b2
    yi "What? That’s all there is? Come on, Torch-head!"
    yi "I’ve told you this like a million times already!"

    show yoichi angry1 at p4_4
    voice audio.yoichi_v_omg1
    yi "Man up and tell Keitaro the truth! Quit being such a wuss or you’ll run out of time! Then how do you think he’ll feel?!"
    yi "Hell, if you had just told Keitaro from the start you two could’ve probably figured something out by now!"

    show yoichi annoyed4 at p4_4
    voice audio.yoichi_v_annoyed1
    yi "Instead, you let yourself carry this whole thing by yourself! You’re so worried about the future you didn’t do anything about it today!"
    yi "I may not have known Keitaro for as long as you have, but I know he’ll understand – about you moving AND how you feel."

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_but1a
    hi "B-But what if he doesn’t understand…?"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p4_4
    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "There’s your problem right there! Stop with the excuses already! You’re too stubborn!"

    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_confident5a
    yi "This is why your problems keep stacking up, even though there’s an easy fix for it all in the first place!"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_sigh2
    yi "You keep hiding how you really feel about him! How can you assume he won’t understand?! Don’t you trust him?!"
    yi "And even if he doesn’t understand, that’s his problem, not yours! At least you did everything you could!"

    show hiro2 worry1 at p4_1
    voice audio.hiro_v_but1a
    hi "B-But that’s what I’m afraid of…"

    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_apology1
    yi "Hmph! It’s better to regret something you’ve done than to never have done it at all."

    show hiro2 sad3 at p4_1
    hi "..."

    show natsumi2 thinking2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "U-Umm…. I think I agree with Yoichi on this one, Hiro. "
    n "We all know that Keitaro is a kind person. I’m sure he’ll understand everything if you just explain it to him."

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_thinking1
    n "Why you were so possessive of Keitaro all makes sense now… You just wanted to spend all the time you could with him…"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_2
    show natsumi talking3 at p4_2
    voice audio.natsumi_v_unsure2
    n "I’m really proud of how much you and your feelings have grown over the summer camp. You overcame your jealousy and learned what really matters."
    n "But now, you need to be honest with Keitaro too. He deserves to know."

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_suspicious2
    hu "I think I understand why you were so afraid to tell Keitaro too, Hiro… I know what it feels like to be alone."
    hu "You talked about how lonely you were before camp, without Keitaro… I know you don’t want to go back to feeling like that ever again."

    show hunter2 talking3 at p4_3
    voice audio.hunter_v_conjunction2c
    hu "The best thing you can do is tell Keitaro the truth about your feelings and your situation. If you do, you two will come up with a way to be together. I’m sure of it."
    hu "I’m sure Keitaro feels the same way about you."

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree3a
    n "Yes, Hunter’s right! Everyone else knows how you two feel about each other, after all."

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_sarcastic2
    yi "Duh! The two of you are both just too stupid to realize it!"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_conjunction2a
    hi "That’s the same thing that my mom told me when I opened up about this to her…"
    hi "I guess it’s time to talk to Keitaro… about everything."

    scene cg black with fade
    k "{i}I woke up really late that morning, and I realized that nobody was in the cabin. {/i}"
    k "{i}I headed straight to the mess hall, assuming everyone was having lunch together.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking3
    k "Hmm… That’s weird. They’re not here either."
    k "I guess I’ll just eat lunch by myself for now."

    show keitaro2_camp at p4_1
    show keitaro2 thinking1 at p4_1
    with move

    show eduard_camp at p4_2
    show eduard normal1 at p4_2
    show taiga3_camp at p4_3
    show taiga talking5 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    with dissolve

    voice audio.taiga2_v_greeting1a
    t "Hey, Keitaro! What are you doing all by yourself over here?"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting2
    k "Oh, hey guys! I was just about to eat lunch. "
    k "Did you guys happen to see Hiro or anyone from our cabin? "

    hide taiga3_camp
    hide taiga talking5
    show taiga2_camp at p4_3
    show taiga2 thinking5 at p4_3
    voice audio.taiga2_v_unsure1a
    t "Beats me! These two insisted that we hurry and get some lunch."

    show eduard talking3 at p4_2
    voice audio.eduard_v_annoyed4a
    e "Hey! You know how strict my dieting schedule is if I want to keep my daily body cleansing on track~"
    e "I have to be sure I keep up with my rigorous beauty routine, thank you very much!"

    hide taiga2_camp
    hide taiga2 thinking5
    show taiga3_camp at p4_3
    show taiga talking4 at p4_3
    voice audio.taiga2_v_laugh1c
    t "You say some really crazy things, Eduard."
    t "Anyway, Keitaro. Since you’re alone right now – mind if we join you?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_sure1
    k "Sure! Sit down, guys!"

    show eduard talking3 at p4_2
    voice audio.eduard_v_omg1
    e "This is like, super rare, to see you all by yourself~ You should totally try hanging out with us~"

    show lee talking1 at p4_4
    voice audio.lee_v_agree1a
    l "Indeed! We’ve been having a relatively uninteresting day so far. It appears everyone is still recovering from the activities of the prior week."

    show taiga talking6 at p4_3
    voice audio.taiga2_v_agree3c
    t "Yeah, camp has been dead the last two days – I guess we all needed a break after that fundraising activity."

    voice audio.taiga2_v_conjunction2b
    t "Anyway, where were you yesterday, Keitaro? I heard from Scoutmaster Yuri that you and Hiro had left the camp!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh4
    k "Oh, well, Hiro and I visited his mom in the capital. Scoutmaster Yoshi had some errands to run there too, so he drove us along with him!"

    show taiga confused1 at p4_3
    voice audio.taiga2_v_thinking1d
    t "That sounds cool, but why did you go see his mom? Won’t you guys see her in a few days when summer camp is over?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_1
    show keitaro2 confused2 at p4_1
    voice audio.keitaro_v_well1
    k "Well, she’s actually in the hospital there…"

    hide taiga3_camp
    hide taiga confused1
    show taiga2_camp at p4_3
    show taiga2 sad3 at p4_3
    voice audio.taiga2_v_surprised2b
    t "Oh… I didn’t know that."

    show eduard worry1 at p4_2
    voice audio.eduard_v_surprised2c
    e "Is she alright? She’s not like, dying is she?"

    show lee angry2 at p4_4
    voice audio.lee_v_eduard13
    l "Eduard! That’s not a polite comment to make!"

    show eduard angry2 at p4_2
    voice audio.eduard_v_annoyed6a
    e "Jeez, sorry! I didn’t mean it rudely, you know."

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at p4_1
    show keitaro compassion3 at p4_1
    voice audio.keitaro_v_compassion9
    k "It’s okay. And no, she’s alright…. She just needs lots of care, and she’ll be fine."

    show eduard worry2 at p4_2
    voice audio.eduard_v_sad2
    e "That really does suck, though! I knew this one person in my class whose mother’s friend’s cousin was stuck in the hospital, for like, ever!"

    show lee thinking2 at p4_4
    voice audio.lee_v_thinking2a
    l "Ed… How do you even know that?"

    show eduard talking1 at p4_2
    voice audio.eduard_v_conjunction1c
    e "What can I say? I’m good at making connections!"

    hide taiga2_camp
    hide taiga2 sad3
    show taiga3_camp at p4_3
    show taiga sad2 at p4_3
    voice audio.taiga2_v_conjunction2c
    t "A-Anyway, I’m really sorry to hear that… I hope she feels better. I bet she was happy you guys visited, though."

    show keitaro talking3 at p4_1
    voice audio.keitaro_v_agree4b
    k "Yeah! She was really happy to see me and Hiro. It had been a really long time since I had seen her too…"
    k "It’s too bad she’ll have to stay in the hospital for a while…"

    show taiga thinking1 at p4_3
    voice audio.taiga2_v_thinking1a
    t "How long does she have to be in there? Do you know?"

    hide keitaro_camp
    hide keitaro talking3
    show keitaro2_camp at p4_1
    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_thinking5a
    k "I’m not too sure… but I think I overheard them say she has to be there for at least a year."

    hide taiga3_camp
    hide taiga thinking1
    show taiga2_camp at p4_3
    show taiga2 sad3 at p4_3
    voice audio.taiga2_v_sad1b
    t "That really sucks… Who’s gonna take care of her while Hiro is here?"

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh4
    k "Oh, Hiro’s aunt lives in the capital, so she’ll be there with her!"

    hide taiga2_camp
    hide taiga2 sad3
    show taiga3_camp at p4_3
    show taiga sad6 at p4_3
    voice audio.taiga2_v_agree1c
    t "I see…"

    show taiga confused2 at p4_3
    voice audio.taiga2_v_thinking1b
    t "…But then, who will take care of Hiro…?"

    show keitaro thinking2 at p4_1
    k "..."

    show keitaro surprised2 at p4_1
    voice audio.keitaro_v_thinking5a
    k "W-Wait… N-Now that you mention it… "
    k "Nobody will take care of Hiro…"

    show keitaro surprised2 at p4_1
    voice audio.keitaro_v_aah2
    k "D-Does that mean…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg hiro8_6 with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon_slow loop

    voice audio.hiro_vsh11_line5
    hi "I wonder what will happen to us after this summer vacation… Will we ever be able to have fun days like this together again?"

    show cg hiro8_7 with Dissolve(0.25)
    voice audio.keitaro_vsh11_line6
    k "Of course, Hiro! What makes you think we wouldn’t?"

    show cg hiro8_8 with Dissolve(0.25)
    voice audio.hiro_vsh11_line6
    hi "Well… We weren’t really seeing each other as often before we enrolled at Camp Buddy."

    voice audio.hiro_vsh11_line7
    hi "The same thing might just happen again… With you busy with school and everything, you won’t have time to see me. And I’d be so lonely without you around…"
    scene bg_messhall_night_crowd with fade

    show keitaro_costume at left2
    show keitaro sad1 at left2
    show taiga3_costume at right2
    show taiga talking6 at right2
    voice audio.taiga2_v_conjunction2a
    t "Anyway! About Hiro – you should ask him what made him invite you here in the first place."
    t "It’s kind of odd that he would just ask you to come here out of the blue like that. "

    show taiga talking4 at right2
    voice audio.taiga2_v_thinking2b
    t "I’m sure he wanted to spend time with you, but don’t you think it’s weird that he’d ask after such a long time of not talking to you?"

    scene bg_entrance_day with fade

    show keitaro_casual at left2
    show keitaro smile1 at left2
    show hiro2_casual at right2
    show hiro2 compassion1 at right2
    voice audio.hiro_vs1_line19
    hi "If there’s anyone I would want to spend my summer with, it would be you, Keitaro."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro_camp at p4_1
    show keitaro panic1 at p4_1
    show eduard_camp at p4_2
    show eduard surprised1 at p4_2
    show taiga3_camp at p4_3
    show taiga panic1 at p4_3
    show lee_camp at p4_4
    show lee surprised1 at p4_4
    voice audio.keitaro_v_worry2b
    k "Oh no!!!" with vpunch

    voice audio.taiga2_v_thinking1d
    t "W-What is it? Is something wrong, Keitaro…?"

    show keitaro panic2 at p4_1
    voice audio.keitaro_v_aah2
    k "I-I have to talk to Hiro…."
    k "P-Please excuse me, guys!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    show keitaro_camp at center
    show keitaro panic1 at center
    voice audio.keitaro_v_hiro9
    k "Where’s Hiro..?! I have to find him..!"

    show keitaro_camp at p4_1
    show keitaro panic1 at p4_1
    with move

    show natsumi_camp at p4_2
    show natsumi surprised2 at p4_2
    show hunter_camp at p4_3
    show hunter surprised1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    with dissolve


    n "Oh! Keitaro!"

    show keitaro surprised1 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah, everyone! "

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_worry1
    n "Calm down, Keitaro. What’s going on?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Calm down, Keitaro. What’s going on?{fast}"
        "There's something he's not telling me!":
            $ working = True
            $ score_hiro -= 1
            show keitaro panic1 at p4_1
            voice audio.keitaro_v_panic1
            k "Where’s Hiro?!"

            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hmph1
            k "There’s something he’s not telling me!"

            voice audio.keitaro_v_annoyed3c
            k "I have to talk to him right now!"
        "Tell me where he is.":
            $ working = True
            show keitaro panic1 at p4_1
            voice audio.keitaro_v_aah2
            k "Where’s Hiro?! Please tell me where he is!"

            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hmph1
            k "There’s something he’s not telling me!"

            voice audio.keitaro_v_annoyed3c
            k "I have to talk to him right now!"
        "I need to know the truth!":
            $ working = True
            $ score_hiro += 1
            show keitaro panic1 at p4_1
            voice audio.keitaro_v_aah2
            k "Where’s Hiro?! Please tell me where he is!"

            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hmph1
            k "There’s something he’s not telling me!"

            voice audio.keitaro_v_annoyed3c
            k "I need to know the truth!"
            k "I have to talk to him right now!"
        "I realize everything now!":
            $ working = True
            $ score_hiro += 2
            show keitaro surprised2 at p4_1
            voice audio.keitaro_v_aah2
            k "I’ve just realized everything now…"
            k "How could I not have noticed?!"

            show keitaro angry1 at p4_1
            voice audio.keitaro_v_hmph1
            k "Please tell me where he is!"

            show keitaro panic2 at p4_1
            voice audio.keitaro_v_annoyed3c
            k "I have to talk to him right now!"

    show yoichi2 talking3 at p4_4
    voice audio.yoichi_v_worry1a
    yi "He’s at the pier, Keitaro."

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_gratitude3c
    k "T-Thanks..!"

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show natsumi_camp at left
    show natsumi talking4 at left
    show hunter_camp at center
    show hunter worry1 at center
    show yoichi2_camp at right
    show yoichi2 talking3 at right
    with move

    voice audio.hunter_v_yoichi4
    hu "Yoichi..! Didn’t Hiro say he needs a little more time to think before he talks to Keitaro?"

    show yoichi2 angry3 at right
    voice audio.yoichi_v_annoyed2
    yi "He’s had all the time he needed! It’s now or never!"

    show natsumi talking3 at left
    voice audio.natsumi_v_agree3a
    n "Yoichi’s right… I believe Hiro really is ready this time around."

    show hunter talking2 at center
    voice audio.hunter_v_scared1
    hu "Should we go follow them just to make sure they’re alright..? They won’t fight, will they?"

    show yoichi2 annoyed1 at right
    voice audio.yoichi_v_sarcastic1
    yi "We’ll never know for sure. But no matter what happens, they’re both our friends. "

    show natsumi sad6 at left
    voice audio.natsumi_v_unsure1
    n "All we can do is put our trust in both of them. They’ve both been through so much. I’m sure the only way they’ll get through this is together as well."

    show hunter worry2 at center
    voice audio.hunter_v_thinking1
    hu "I just hope everything goes well…"

    $ persistent.gamebeat = True

    if score_hiro <= 0:
        jump day33_hirowe
    if score_hiro >= 1 and score_hiro <= 49:
        jump day33_hirobe
    if score_hiro >= 50 and score_hiro <= 89:
        jump day33_hiroge
    if score_hiro >= 90:
        jump day33_hirope
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
