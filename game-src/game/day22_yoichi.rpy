label day22_yoichi:
    $ day = timeline_day22
    $ day_num = "Day 22"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh4
    k "*sigh*"
    k "{i}(As much as I wanted to take my mind off my journal… I just couldn’t stop thinking about it…){/i}"
    k "{i}(All the pictures I took were in there too…){/i}"
    k "{i}(And just when Scoutmaster Yoshi was expecting to see it, this happened…){/i}"
    k "{i}(He must’ve been waiting for me to show it to him yesterday…){/i}"
    k "{i}(But I couldn't tell him about what happened to my journal.... Taiga would be expelled for sure if I did...){/i}"
    k "{i}(I… shouldn’t really think about this for now… There are still lots of things to be done today anyway.){/i}"

    show natsumi_sleep at left
    show natsumi talking4 at left
    with dissolve

    voice audio.natsumi_v_greeting3a
    n "Rise and shine, guys—"

    show natsumi surprised2 at left
    voice audio.natsumi_v_surprised1a
    n "Oh! Keitaro, you’re already awake!"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree4b
    k "Yeah, I guess I woke up earlier than usual today."

    show yoichi_sleep at right
    show yoichi talking4 at right
    voice audio.yoichi_v_hey1
    yi "Good, you’re up! "

    show natsumi talking4 at left
    voice audio.natsumi_v_yoichi2
    n "O-Oh, Yoichi! You startled me... I didn’t expect you to be awake this early!"

    hide yoichi_sleep
    hide yoichi talking4
    show yoichi2_sleep at right
    show yoichi2 talking2 at right
    voice audio.yoichi_v_yeah2
    yi "Yeah, Keitaro and I have an activity he’s too excited to do today – right, Keitaro?"

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at center
    show keitaro2 awkward1 at center
    voice audio.keitaro_v_aah2
    k "A-Ah… Yeah…"

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at left
    show natsumi2 surprised2 at left
    voice audio.natsumi_v_impressed2
    n "W-Wow, Yoichi… You’re the one initiating the activities now?"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_rage3
    yi "Shut up, Mr. Perfect. I’m not talking to you."

    show yoichi2 talking1 at right
    voice audio.yoichi_v_rush1
    yi "Get up already, Keitaro. Let’s go get changed."

    show keitaro2 talking2 at center
    voice audio.keitaro_v_agree5a
    k "Alright, Yoichi."

    show yoichi2 confident3 at right
    voice audio.yoichi_v_apology5
    yi "You better chin up too! We gotta continue our activity with Sheriff after all! Aren’t you looking forward to that?"

    show keitaro2 talking2 at center
    voice audio.keitaro_v_agree1
    k "Y-Yes, I am… Let’s go get changed."

    hide natsumi2_sleep
    hide natsumi2 surprised2
    show natsumi_sleep at left
    show natsumi talking1 at left
    voice audio.natsumi_v_goodbye1
    n "I’ll go ahead and wake everyone else up while you two change – have fun with your activity!"

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at center
    show keitaro smile1 at center
    voice audio.keitaro_v_goodbye1
    k "You too, Natsumi! Bye!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

    show yoichi2_camp at p4_1
    show yoichi2 normal2 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking2 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.yoshinori_v_goodmorning1c2
    yo "Ah~! Good morning, you two! I was actually about to come get you!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yoshinori2
    k "Good morning, Scoutmaster Yoshi."

    show yoichi2 confused3 at p4_1
    voice audio.yoichi_v_confused1
    yi "Huh? Why is the old man here?"

    show goro sigh2 at p4_4
    voice audio.goro_v_sigh3
    g "*sigh* Do you all really have to keep calling me that? How many times do I have to say that I’m not that old…"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "Sir Goro is here to assess our progress from yesterday! I also just finished showing him our projected itinerary for our activity around town!"

    show goro talking3 at p4_4
    voice audio.goro_v_encourage1
    g "So far, it looks like we’ll get a lot of attention with this route. I’m hopeful that we’ll attract many new recruits this way."

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction8b
    yo "Well, I wouldn’t have been able to make the itinerary if it wasn’t for Yoichi and Keitaro’s hard work yesterday!"

    show goro talking2 at p4_4
    voice audio.goro_v_compliment2
    g "Good work. What about today’s plans?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, since we now have a scheme to follow, I think we’re ready to go out into town today!"

    show goro talking3 at p4_4
    voice audio.goro_v_question1
    g "Is that so? I’d like to hear it then."
    g "Pretend I’m a total stranger and convince me of why I should donate or give my support to Camp Buddy."

    show yoshinori surprised4 at p4_3
    voice audio.yoshinori_v_surprised3a
    yo "R-Right now?! E-Err…"

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_4
    show goro2 talking9 at p4_4
    voice audio.goro_v_agree5
    g "Of course! You have to be ready to make improvisations! You’ll certainly be encountering a variety of different people to persuade. "

    show yoshinori panic1 at p4_3
    voice audio.yoshinori_v_agree6c
    yo "A-Alright…! Here goes… Umm… "

    voice audio.yoshinori_v_panic1
    yo "Ehem…"

    show goro2 confused3 at p4_4
    voice audio.goro_v_surprised1
    g "What’s the matter?"

    show yoshinori sad1 at p4_3
    voice audio.yoshinori_v_apology1
    yo "A-Ah…! I apologize! There’s so much to say that I’m not sure where to start…"

    show goro2 sigh2 at p4_4
    voice audio.goro_v_sigh3
    g "That’s what I meant about doing improv. The second buddy law states that “A buddy must always be prepared for anything,” after all."

    hide yoshinori_camp
    hide yoshinori sad1
    show yoshinori2_camp at p4_3
    show yoshinori2 surprised1 at p4_3
    voice audio.yoshinori_v_agree2b
    yo "Y-You’re right, sir…! I’m sorry again!"

    hide goro2_camp
    hide goro2 sigh2
    show goro_camp at p4_4
    show goro talking2 at p4_4
    voice audio.goro_v_worry1a
    g "It seems like you need to work on your confidence. I’m worried about your actual performance when facing a total stranger. "
    g "You may as well do some test scenarios before you leave. That way you’ll be better prepared for anyone you meet."

    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_right1
    yo "Understood! We’ll work on that right away!"

    show goro talking3 at p4_4
    voice audio.goro_v_happy2b
    g "Excellent. I’ll check back on you after I’ve assessed the other activities. I expect to see progress then. Understand?"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_agree5b2
    yo "Yes, sir!"

    show goro confused2 at p4_4
    voice audio.goro_v_thinking1a
    g "As for you two, I expect you two to practice as well. Don’t make your scoutmaster do all the work!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show goro talking2 at p4_4
    voice audio.goro_v_keitaro6f
    g "And Mr. Nagame… "

    show keitaro confused2 at p4_2
    voice audio.keitaro_v_goro3
    k "Sir?"

    show goro talking3 at p4_4
    voice audio.goro_v_thinking2a
    g "I know this is off topic, but my daughter mentioned that she gave you a welcome gift when you first arrived here. "

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at p4_2
    show keitaro2 awkward2 at p4_2
    voice audio.keitaro_v_aah3
    k "A-Ah… Yes, sir… Ms. Yuri gave me a journal…"

    show goro confused2 at p4_4
    voice audio.goro_v_agree1a
    g "I see. And how has that been coming along?"

    show keitaro2 thinking3 at p4_2
    voice audio.keitaro_v_well2
    k "W-Well…"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_3
    show yoshinori surprised1 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh and that reminds me as well! Have you updated your journal yet, Keitaro?"

    hide goro_camp
    hide goro confused2
    show goro2_camp at p4_4
    show goro2 confused2 at p4_4
    voice audio.goro_v_confused3a
    g "You knew about it, Yoshinori?"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_agree5b1
    yo "Yes, sir! I actually asked Keitaro if I could borrow it yesterday. I thought it might be a good reference in assessing my progress as a scoutmaster."

    show goro2 talking8 at p4_4

    g "Oh, I see. Then I’d love to read it as we—"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p4_1
    show yoichi angry1 at p4_1
    show goro2 surprised1 at p4_4
    show yoshinori surprised1 at p4_3
    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at p4_2
    show keitaro surprised1 at p4_2
    voice audio.yoichi_v_bored1c
    yi "I THOUGHT WE WERE HERE TO PRACTICE NOT CHIT-CHAT!!" with vpunch

    show yoichi angry5 at p4_1
    voice audio.yoichi_v_grr3
    yi "We’re not gonna get anything done if we keep blabbering like this!"

    hide goro2_camp
    hide goro2 surprised1
    show goro_camp at p4_4
    show goro playful2 at p4_4
    voice audio.goro_v_cocky4
    g "Heh… Wild as ever. Seeing you so ready for this activity is a truly remarkable sight, Mr. Yukimura."
    g "I won’t stall you anymore. I have to check on everyone else’s progress, after all."

    hide goro_camp
    hide goro playful2
    with dissolve

    show yoichi_camp at left
    show yoichi angry5 at left
    show keitaro_camp at center
    show keitaro surprised1 at center
    show yoshinori_camp at right
    show yoshinori surprised1 at right
    with move

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at right
    show yoshinori2 angry2 at right
    voice audio.yoshinori_v_yoichi1
    yo "Yoichi! You shouldn’t raise your voice at Sir Goro like that! We don’t want to anger him again!"

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at left
    show yoichi2 talking4 at left
    voice audio.yoichi_v_yeah3
    yi "Yeah, yeah. I’m ‘sorry,’ okay? Let’s just move on to the activity!"

    show yoichi2 playful1 at left
    yi "I’m really excited about it, you know~"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at right
    show yoshinori surprised1 at right
    voice audio.yoshinori_v_surprised3a
    yo "R-Really…?! T-This is the first time I’ve ever heard you excited about an activity! You even apologized too!"

    show yoichi2 talking1 at left
    voice audio.yoichi_v_yeah2
    yi "Yeah, I’m totally stoked about it! Isn’t that right, Keitaro?"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree3
    k "R-Right! "

    show yoichi2 thinking2 at left
    voice audio.yoichi_v_soo1d
    yi "So? What are we gonna do today?"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_conjunction8b
    yo "W-Well, like Sir Goro said, we need to practice our improvisation skills! I was totally caught off guard by his request earlier after all!"
    yo "M-Maybe we can start with some simple interactions – we need to have a good impression on our patrons! What do you guys think?"

    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed2
    yi "Psh, easy. "

    show yoshinori excited1 at right
    voice audio.yoshinori_v_encourage2
    yo "I like your determination! Alright! Show me what you’ve got!"
    yo "Pretend I’m an old lady—"

    show yoichi2 confused3 at left
    voice audio.yoichi_v_confused1
    yi "Why do I have to pretend? Aren’t you one already?"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at center
    show keitaro2 laugh1 at center
    voice audio.keitaro_v_laugh4
    k "*chuckles*"

    show yoichi2 confident1 at left

    yi "Oh, I made you laugh, eh~?"

    show keitaro2 awkward1 at center
    voice audio.keitaro_v_apology2
    k "W-Well… I couldn’t help it… I’m sorry, Scoutmaster Yoshi."

    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh2
    yo "That’s fine~ I’m used to it!"

    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying, pretend I’m an old lady and try to convince me to donate to Camp Buddy."

    show yoichi2 confused3 at left
    voice audio.yoichi_v_thinking1
    yi "Are you sure you’re not just trying to get back at me because I screwed up your act earlier?"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_disagree2
    yo "Of course not! Come on, Yoichi! Let’s take this seriously! I thought you were excited for this activity?"

    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed2
    yi "Fine."

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p4_1
    show yoichi angry2 at p4_1
    voice audio.yoichi_v_soo1a
    yi "So, how do we start this?"

    voice audio.yoshinori_v_conjunction8a
    yo "Well, the best way to practice is to make it as realistic as possible!"

    show yoshinori grin2 at right
    yo "Let’s simulate a scenario!"

    show yoichi_camp at p4_1
    show yoichi annoyed1 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 awkward1 at p4_2
    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    with move

    yo "..."

    show yoichi angry1 at p4_1
    voice audio.yoichi_v_doubt1
    yi "What the hell are you doing?!"

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction8e
    yo "You have to pretend-knock first, for me to come get the door!"

    show yoichi annoyed1 at p4_1
    voice audio.yoichi_v_annoyed5b1
    yi "*facepalm*"

    show yoichi annoyed4 at p4_1
    voice audio.yoichi_v_lame2
    yi "You are so frikkin’ lame! "

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_yoichi1
    yo "Just do it, Yoichi! Come on. I’m already in character!"

    hide yoichi_camp
    hide yoichi annoyed4
    show yoichi2_camp at p4_1
    show yoichi2 sigh1 at p4_1
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh. Is this guy for real?"

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at p4_2
    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh1
    k "Haha, I think you should just do what Scoutmaster Yoshi says, Yoichi."

    show yoichi2 angry1 at p4_1
    voice audio.yoichi_v_agree3c
    yi "FINE! FINE! FINE!"

    show yoichi2_camp at p4_3
    show yoichi2 sigh1 at p4_3
    with move

    voice audio.yoichi_v_sigh2
    yi "*sigh* "
    yi "Knock, knock."

    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_oldwoman1c
    yo "“Yesh…? What can I do for you, lad…?”"

    show keitaro smile2 at p4_2
    voice audio.keitaro_v_laugh4
    k "PFFT!!"

    show yoichi2 annoyed2 at p4_3
    yi "*facepalm*"

    voice audio.yoichi_v_rush4c
    yi "How can I concentrate with you acting stupid like that?!"

    show yoshinori excited1 at p4_4
    voice audio.yoshinori_v_excited1
    yo "You can do it, Yoichi! Just act casually and be yourself."

    show yoichi2 talking3 at p4_3
    voice audio.yoichi_v_agree3b
    yi "FINE."

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    voice audio.yoichi_v_hey1
    yi "Hey! Old lady! Gimme all your money!"

    show yoshinori surprised3 at p4_4
    voice audio.yoshinori_v_surprised3a
    yo "W-What…?"

    voice audio.yoichi_v_hey2
    yi "I said gimme all your money, you old hag!"

    show yoshinori angry4 at p4_4
    voice audio.yoshinori_v_yoichi5
    yo "That won’t do, Yoichi! You need to be more polite if you want people to help you!"

    show yoichi angry5 at p4_3
    voice audio.yoichi_v_surprised2a
    yi "This is stupid! Why do I have to be polite?! Can’t I just take the donations by force?!"

    show yoshinori annoyed2 at p4_4
    voice audio.yoshinori_v_surprised3a
    yo "Then that would be robbing, Yoichi. You can’t steal from people."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_request2
    yo "Be kind and approachable! Remember, you’re trying to give them a good first impression!"
    yo "Let’s try again. Take two."

    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_oldwoman1c
    yo "“Yesh…? What can I do for you, lad…?”"

    show yoichi playful1 at p4_3
    voice audio.yoichi_v_nyeh1a2
    yi "“Good morning, idiots! We’re from a dying camp with a huge financial debt called Camp Shitty!” "

    show yoichi annoyed1 at p4_3

    yi "“Would you like to donate for no reason at all?”"

    hide yoshinori_camp
    hide yoshinori smile2
    show yoshinori2_camp at p4_4
    show yoshinori2 angry2 at p4_4
    voice audio.yoshinori_v_yoichi6
    yo "Yoichi! Mind your language! Profanity won’t do! "
    yo "*sigh* This is harder than I thought."

    show keitaro laugh2 at p4_2
    voice audio.keitaro_v_laugh4
    k "*chuckles*"

    show yoichi smile1 at p4_3
    voice audio.yoichi_v_thinking1
    yi "Keitaro seems to be enjoying himself! Why not give him a try?"

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp at p4_2
    show keitaro2 shy3 at p4_2
    voice audio.keitaro_v_panic1
    k "W-What…?! Yoichi…! "

    show yoichi playful1 at p4_3
    voice audio.yoichi_v_hehe1
    yi "Hehehe~"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4

    yo "I agree! Why don’t you give it a try, Keitaro? Yoichi could probably learn a thing or two from you!"

    hide keitaro2_camp
    hide keitaro2 shy3
    show keitaro_camp at p4_2
    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_agree5a
    k "A-Ah… Alright, sir… "

    show keitaro_camp at p4_3
    show keitaro surprised1 at p4_3
    show yoichi_camp at p4_2
    show yoichi playful1 at p4_2
    with move

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Let’s start at the beginning! Take three!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_oldwoman1c
    yo "“Yesh…? What can I do for you, young lad…?”"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p4_3
    show keitaro2 shy1 at p4_3
    voice audio.keitaro_v_thinking3
    k "U-Umm… Uh…. Greetings! Oh, wait. That’s too formal… "

    show keitaro2 shy3 at p4_3
    voice audio.keitaro_v_apology2
    k "I’m sorry, Scoutmaster Yoshi."

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "Hmm… Sir Goro is right… I think we’re going to need a lot of practice…"
    yo "I guess asking for a donation is too imposing to start with… How about we try simulating a cookie-sale scenario instead?"
    yo "Let me get a sample box from Aiden first. Wait right here for me, alright?"

    hide yoshinori_camp
    hide yoshinori thinking1
    with dissolve

    show yoichi_camp at left2
    show yoichi playful1 at left2
    show keitaro2_camp at right2
    show keitaro2 shy3 at right2
    with move

    hide keitaro2_camp
    hide keitaro2 shy3
    show keitaro_camp at right2
    show keitaro sigh1 at right2
    voice audio.keitaro_v_sigh4
    k "This improv thing is tougher than I thought it would be…"

    show yoichi laugh3 at left2
    voice audio.yoichi_v_happy2
    yi "Haha! It’s actually pretty easy when you get the hang of it!"

    show keitaro confused3 at right2
    voice audio.keitaro_v_surprised7
    k "But you were struggling with it too, weren’t you?"

    show yoichi laugh2 at left2
    voice audio.yoichi_v_unimpressed3
    yi "HAHA! I was only making you laugh, you dummy!"
    yi "You’ve been all mopey since you woke up, so I wanted to make you laugh. And it looks like teasing Sheriff did the trick~"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_aww2
    k "Aww~ Yoichi… You didn’t have to do that…"

    show yoichi talking1 at left2
    voice audio.yoichi_v_hey1
    yi "Hey, you gotta admit, though! I totally cracked you up!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, you did… Thanks, Yoichi. That was really sweet."

    show yoichi talking2 at left2
    voice audio.yoichi_v_agree8g1
    yi "Now, don’t start with the mushy crap again, or I’ll kick your butt!"
    yi "And you better not spoil the fun by being a Debbie Downer today, got that?!"

    show yoichi confused1 at left2
    voice audio.yoichi_v_thinking1
    yi "You guys keep yammering about that third buddy law or whatever anyway!"

    show keitaro compassion3 at right2
    voice audio.keitaro_v_agree5a
    k "I guess you're right, Yoichi... I'll do my best to cheer up!"

    show yoshinori_camp at p8_8
    show yoshinori talking1 at p8_8
    with dissolve

    voice audio.yoshinori_v_agree6c
    yo "Okay, I got us some cookie boxes! We can use these as props for the cookie-selling improv!"

    show yoshinori talking2 at p8_8
    yo "This will be a lot of work, boys, but if we manage to get it right, we’ll be able to go out into the town tomorrow! "

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree4b
    k "Okay, Scoutmaster Yoshi!"

    scene cg black with fade
    k "{i}We practiced all day long trying out different scenarios with different customers.{/i}"
    k "{i}It was so entertaining to see Scoutmaster Yoshi keep in character the entire time!{/i}"
    k "{i}I have to admit, it wasn’t easy, but at least it was a lot of fun!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show yoichi_camp at center
    show yoichi normal2 at center
    show yoshinori_camp at right
    show yoshinori talking1 at right
    voice audio.yoshinori_v_impressed1
    yo "Good work today, boys! I’m positive that we’re ready for tomorrow thanks to all of these simulations!"
    yo "I’ll try to work on some of the points that need improvements!"

    show yoshinori thinking1 at right
    voice audio.yoshinori_v_thinking1
    yo "In the meantime, you guys can relax for the rest of the day again! Go get some dinner. I’m sure you two are starving!"

    show keitaro talking2 at left
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show yoichi_camp at right2
    show yoichi normal2 at right2
    with move

    hide yoichi_camp
    hide yoichi normal2
    show yoichi2_camp at right2
    show yoichi2 tired3 at right2
    voice audio.yoichi_v_relief3
    yi "Man, that was a busy day, huh? I kinda miss slacking off…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_amazed2
    k "That’s why I’m really proud of you, Yoichi! You used to just ignore activities all the time."

    show keitaro talking1 at left2
    voice audio.keitaro_v_laugh4
    k "But now look at you. You’re helping save the camp!"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh. I’m only doing this because you asked me to."

    show keitaro_camp at center
    show keitaro compassion3 at center
    with move

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi2_camp_blush2 at right2
    show yoichi2 annoyed1 at right2
    hide keitaro_camp
    hide keitaro compassion3
    show keitaro2_camp_blush1 at center
    show keitaro2 compassion1 at center
    voice audio.keitaro_v_aww2
    k "D’aww~ Well, aren’t you a good boy?"

    show hiro2_camp at p5_5
    show hiro2 angry3 at p5_5
    with dissolve

    voice audio.hiro_v_ugh2
    hi "EEW! Get a freaking room, you two!"

    show keitaro2_camp_blush1 at p5_3
    show keitaro2 compassion1 at p5_3
    show yoichi2_camp_blush2 at p5_4
    show yoichi2 annoyed1 at p5_4
    show hiro2_camp at p5_5
    show hiro2 angry3 at p5_5
    with move

    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    show hunter_camp at p5_2
    show hunter smile1 at p5_2
    with dissolve

    hide keitaro2_camp_blush1
    hide keitaro2 compassion1
    show keitaro_camp at p5_3
    show keitaro surprised1 at p5_3
    hide yoichi2_camp_blush2
    hide yoichi2 annoyed1
    show yoichi_camp at p5_4
    show yoichi surprised1 at p5_4
    voice audio.natsumi_v_greeting2
    n "Hey there! Are you guys finished with today’s activity?"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_greeting3
    k "Oh hey, everyone! Yes, we are!"
    k "We were about to head to the mess hall and grab something to eat. You guys wanna join us?"

    show hiro2 sad2 at p5_5
    voice audio.hiro_v_sad2
    hi "Aww… I can’t, Keitaro… I still have some cookies to finish today; I’m just taking a break while they bake in the oven."

    show hiro2 smile2 at p5_5
    voice audio.hiro_v_sooo1
    hi "So… yeah! I just came to see how everyone was doing while I had some free time!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_thinking1
    n "Hunter and I are headed to the scoutmaster’s office as well. We need to report our progress to the scoutmasters."

    show hunter talking2 at p5_2
    voice audio.hunter_v_doubt2
    hu "You two should go ahead and eat, though! We all got some snacks earlier, so we’re not too hungry!"

    show hiro2 tired1 at p5_5
    voice audio.hiro_v_ugh2
    hi "Ugh, you can say that again… My stomach is turning from all the cookies I’ve tested today…"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Alright, guys! If you need us, we’ll be at the mess hall!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi talking2 at p5_1
    voice audio.natsumi_v_goodbye1
    n "We’ll go on ahead and get this taken care of, and maybe join you afterwards!"

    show hiro2 talking2 at p5_5
    voice audio.hiro_v_laugh2
    hi "Don’t eat too much either. I’ll bring in some cookies for you guys to try! We had a bunch of rejects by the end of the day~"

    show hunter talking1 at p5_2
    voice audio.hunter_v_goodbye2
    hu "See you later, Keitaro and Yoichi~"

    hide natsumi_camp
    hide natsumi talking2
    hide hunter_camp
    hide hunter talking1
    hide hiro2_camp
    hide hiro2 talking2
    with dissolve

    show keitaro_camp at left2
    show keitaro talking1 at left2
    show yoichi_camp at right2
    show yoichi surprised1 at right2
    with move

    voice audio.keitaro_v_yoichi5
    k "Ready to go, Yoichi?"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at right2
    show yoichi2 thinking1 at right2
    voice audio.yoichi_v_thinking1
    yi "Hmm… Since we were talking about dinner, I just remembered Yuki… I might go and get her some treats first."

    show keitaro excited2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, sure! Where do you usually get her treats anyway?"

    show yoichi2 talking4 at right2
    voice audio.yoichi_v_compassion1a2
    yi "I have a stash of them under my bed. I’ll just grab some before we go."
    yi "Go ahead and have dinner, Keitaro. I might head to see Yuki first."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, no, it’s alright, Yoichi! You’ve stayed with me all day, so I’ll wait for you~"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_doubt4c
    yi "You sure? "

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, don’t worry about it."

    voice audio.yoichi_v_agree8b2
    yi "Got it. Be right back!"

    show keitaro smile1 at left2
    voice audio.keitaro_v_laugh4
    k "Take your time, Yoichi! I’m not going anywhere."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show taiga3_camp at center
    show taiga surprised1 at center
    show yoichi_camp at left
    show yoichi angry1 at left
    t "!!!"

    voice audio.yoichi_v_hey2
    yi "HEY! What the hell are you doing here?!"

    hide taiga3_camp
    hide taiga surprised1
    show taiga2_camp at center
    show taiga2 shy1 at center
    voice audio.taiga2_v_wait1a
    t "W-Wait! I can explain-"

    show yoichi_camp at right3
    show yoichi angry1 at right3
    show taiga2_camp at right
    show taiga2 shy1 at right
    voice audio.yoichi_v_grr3
    yi "You’ve got some nerve coming here after everything that you’ve done!" with vpunch
    yi "If you’re trying to screw us over again, you better be ready, ‘cuz I’m gonna beat your face to a pulp! No one’s here to stop me this time!"

    show taiga2 worry1 at right
    voice audio.taiga2_v_swear1c
    t "I’m not doing anything bad, I swear!!"

    show yoichi angry6 at right3
    voice audio.yoichi_v_what3
    yi "What?! You think I was born yesterday or something?! "

    show yoichi_camp at center
    show yoichi angry6 at center
    with move

    show taiga2 worry2 at right
    t "..."

    show yoichi angry1 at center
    voice audio.yoichi_v_hey1
    yi "Hey! What do you got there?! Are you stealing from us again?!"

    show taiga2 shy6 at right
    voice audio.taiga_v_i1
    t "I-It’s nothing. I-"

    show yoichi angry6 at center
    voice audio.yoichi_v_doubt3a1
    yi "That’s Keitaro’s journal, you piece of shit! What the hell are you trying to do to it now?! "

    show taiga2 sad5 at right
    voice audio.taiga2_v_request1b
    t "P-Please let me explain! I’m not here to cause trouble. I promise!"
    t "I’m here because I want to fix it!"

    show yoichi_camp at right3
    show yoichi annoyed1 at right3
    with move

    voice audio.yoichi_v_hah2
    yi "Like I’d buy that! You expect me to believe anything that comes out of your mouth after what you did yesterday?!"

    show taiga2 worry4 at right
    voice audio.taiga2_v_rush1b
    t "I-I’m not expecting you to believe me… but… I just want you to hear me out…"

    show yoichi angry1 at right3
    voice audio.yoichi_v_grr3
    yi "Still trying to act innocent after all the bullshit you’ve pulled?! You’re hopeless!"

    show taiga2 worry3 at right
    voice audio.taiga2_v_denial2c
    t "I’m not pretending, Yoichi! I talked to Keitaro about what I did last night…"
    t "We went over all my mistakes, and I finally realized how wrong I was…"

    show yoichi angry6 at right3
    voice audio.yoichi_v_insult6c1
    yi "BULLSHIT! This is just another of your pathetic acts! I never bought any of it from the start. Why do you think I would believe you now?!"

    show taiga2 shy3 at right
    voice audio.taiga_v_youdontunderstand2
    t "W-We already settled our differences, and I apologized to him… There wouldn’t be any reason for me to lie now…"

    show yoichi angry1 at right3
    voice audio.yoichi_v_rage2
    yi "Why didn’t you think of this when you were doing all of your bullshit earlier?! Keitaro’s been trying to hide how upset he is today, all thanks to you!"
    yi "And do you seriously think just saying sorry will fix everything?!"

    show taiga2 talking1 at right
    voice audio.taiga2_v_agree3c
    t "I... I know just apologizing to him isn’t enough… That’s why I wanted to reach out and make it up to him…"
    t "You said it yourself. Keitaro is depressed because of me."

    show taiga2 sad3 at right
    voice audio.taiga2_v_conjunction3a
    t "I want to fix my mistake. But… I can’t do it alone… I need your help…"

    show yoichi angry1 at right3
    voice audio.yoichi_v_insult7a2
    yi "Fuck you. You got into this mess, fix it yourself."

    show yoichi_camp at left2
    show yoichi angry1 at left2
    with move

    show taiga2 sad6 at right
    t "..."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at left2
    show yoichi2 angry3 at left2
    yi "..."

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_annoyed2
    yi "Tsk. "

    voice audio.yoichi_v_what1
    yi "Why would you need my help anyway?"

    voice audio.taiga2_v_conjunction3a
    t "W-Well… I’m trying to rewrite his journal… But I can’t know everything that was in it…"

    show taiga2_camp at right2
    show taiga2 shy6 at right2
    with move

    voice audio.taiga2_v_conjunction4b
    t "You’re the one closest to him, right? I was wondering if you could help me with it. "
    t "I know it’s too much to ask… but it’s the only thing I can think of that would make him happy again."

    $ shuffle_menu()
    $ working = False
    menu:
        t "I know it’s too much to ask… but it’s the only thing I can think of that would make him happy again.{fast}"
        "Don't expect me to forgive you just like that.":
            $ working = True
            $ score_yoichi -= 1
            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_agree3c
            yi "Fine. But don’t expect me to forgive you just like that."

            show yoichi2 annoyed3 at left2
            voice audio.yoichi_v_apology5
            yi "But you’re lucky that some of Keitaro’s patience rubbed off on me."

            show taiga2 compassion2 at right2
            voice audio.taiga2_v_doubt1b
            t "R-Really…? You’ll really help me?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed2
            yi "Tch… Yeah."
        "Don't expect Keitaro to forgive you so easily.":
            $ working = True
            $ score_yoichi -= 1
            show yoichi2 talking1 at left2
            voice audio.yoichi_v_agree3b
            yi "Fine. But don’t expect Keitaro to forgive you so easily."

            show yoichi2 annoyed3 at left2
            voice audio.yoichi_v_apology5
            yi "But you’re lucky that some of Keitaro’s patience rubbed off on me."

            show taiga2 compassion2 at right2
            voice audio.taiga2_v_doubt1b
            t "R-Really…? You’ll really help me?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed2
            yi "Tch… Yeah."
        "I'm doing this for Keitaro.":
            $ working = True
            $ score_yoichi += 1
            show yoichi2 talking4 at left2

            yi "Don’t get your hopes up. I’m not doing this for you. I’m doing this for Keitaro. "

            show taiga2 compassion2 at right2
            voice audio.taiga2_v_doubt1a
            t "R-Really…? S-So that means you’ll help me?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed2
            yi "Tch… Yeah…"

            show yoichi2 annoyed3 at left2
            voice audio.yoichi_v_apology5
            yi "You’re lucky that some of Keitaro’s patience rubbed off me."
        "We have to do this together.":
            $ working = True
            $ score_yoichi += 2
            show yoichi2 annoyed2 at left2
            voice audio.yoichi_v_annoyed1
            yi "Tch… We don’t really have any other choice but to work together."

            show taiga2 compassion2 at right2
            voice audio.taiga2_v_doubt1a
            t "R-Really…? S-So that means you’ll help me?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed2
            yi "Tch… Yeah…"

            show yoichi2 annoyed3 at left2
            voice audio.yoichi_v_apology5
            yi "You’re lucky that some of Keitaro’s patience rubbed off me."

    show taiga2 talking2 at right2
    voice audio.taiga2_v_agree3b
    t "R-Right…! I actually have something to show you that will help. I was thinking that maybe we can use my—"

    show yoichi2 thinking2 at left2
    voice audio.yoichi_v_thinking1
    yi "Hold on. Now’s not the right time for this. I’m busy, and Keitaro is waiting for me outside."

    show taiga2 talking1 at right2
    voice audio.taiga2_v_surprised1c
    t "Oh… I-I understand... Do you wanna do this some other time?"

    hide yoichi2_camp
    hide yoichi2 thinking2
    show yoichi_camp at left2
    show yoichi talking1 at left2
    voice audio.yoichi_v_agree8b1
    yi "Later tonight, at the mess hall. I don’t want Keitaro to know about this. He’s still bummed about the whole journal thing."

    show taiga2 talking6 at right2
    voice audio.taiga2_v_agree1c
    t "R-Right…"

    show yoichi angry1 at left2
    voice audio.yoichi_v_unimpressed5
    yi "And let me warn you, you better not be trying anything fishy again. This is the LAST chance you’ll get from me."

    show yoichi annoyed3 at left2
    voice audio.yoichi_v_apology5
    yi "The moment you try and betray us, I’ll definitely destroy you."
    yi "And trust me. Not even Keitaro can stop me then."

    hide yoichi_camp
    hide yoichi annoyed3
    with dissolve

    show taiga2_camp at center
    show taiga2 relief3 at center
    with move

    voice audio.taiga2_v_relief2b
    t "*phew* I was so sure he wouldn’t help me… It seems like Yoichi has changed too…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yoichi_camp at left2
    show yoichi normal1 at left2
    show keitaro_camp at right2
    show keitaro confused2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, there you are Yoichi! Is everything alright? You took a while."

    show yoichi talking2 at left2
    voice audio.yoichi_v_yeah2
    yi "Yeah, everything’s fine. I just had to pee before we left too."

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "I see! Did you get the treats for Yuki?"

    voice audio.yoichi_v_yeah1
    yi "Yep, got ‘em here in my pocket!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, that’s a little gross, Yoichi… "

    show yoichi talking1 at left2
    voice audio.yoichi_v_rush4e
    yi "Come on. Let’s go visit Yuki now before it gets dark."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_forestsunset with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound night loop

    show yuki_normal at left
    show yuki growl at left
    show yoichi_camp at center
    show yoichi annoyed4 at center
    show keitaro_camp at right
    show keitaro worry1 at right
    voice audio.yuki_v_growl1
    y "*growls*"

    voice audio.yoichi_v_compassion2c1
    yi "Still acting up, huh… What’s goin’ on with you, Yuki…?"

    show yoichi_camp at left3
    show yoichi annoyed4 at left3
    with move

    show yuki angry at left
    voice audio.yuki_v_angry1
    y "*barks violently*"

    show yoichi angry1 at left3
    voice audio.yoichi_v_ignored1
    yi "Chill out, Yuki. I have some treats for you! "

    show yuki whimper at left
    y "*sniffs*"

    show yoichi_camp at center
    show yoichi angry1 at center
    with move

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at right
    show keitaro2 confused1 at right
    voice audio.keitaro_v_worry2b
    k "What do you think happened to her, Yoichi? Why is she suddenly acting so mean?"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 thinking2 at center
    voice audio.yoichi_v_thinking1
    yi "I’m not really sure… I thought she was just in a bad mood from all the crap at the beach…"

    show keitaro2 confused3 at right
    voice audio.keitaro_v_unsure1
    k "Maybe she’s sick? Or maybe she ate something bad… She still looks kinda bloated after all…"

    show yoichi2 angry1 at center
    voice audio.yoichi_v_conjunction1e
    yi "Well, stupid Sheriff does always feed her… Maybe he brought her some dog food that went bad."

    show keitaro2 sad5 at right
    voice audio.keitaro_v_sad1
    k "Aww… I really wanted to play with her today… "

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at center
    show yoichi sigh1 at center
    voice audio.yoichi_v_sigh2
    yi "Yeah, she just has her off days sometimes. Let’s just give her some time."

    show yuki whimper at left
    voice audio.yuki_v_whimper2
    y "*whimpers*"

    show yoichi sigh2 at center
    voice audio.yoichi_v_sigh2
    yi "Anyway, it’s getting dark – I’ll just leave her treats here and we can head back."

    show keitaro2 sad4 at right
    voice audio.keitaro_v_agree5a
    k "Alright, Yoichi…"

    scene cg black with fade
    k "{i}After a while, we went to the mess hall and had our dinner. {/i}"
    k "{i}As Yoichi and I talked more about Yuki, I could tell that he was worried about whatever was happening to her.{/i}"
    k "{i}But it was a good thing Yoichi was able to brush off all his worries! In the end, we headed back to our cabin the moment we finished our dinner.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play bgsound night loop

    show yoichi2_sleep at left2
    show yoichi2 normal2 at left2
    show keitaro_sleep at right2
    show keitaro relief1 at right2
    voice audio.keitaro_v_relief2
    k "Ahh, it felt so good to eat after a hard day’s work."

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_yeah2
    yi "Yeah, you deserve a break after all that."

    hide keitaro_sleep
    hide keitaro relief1
    show keitaro2_sleep at right2
    show keitaro2 sad4 at right2
    voice audio.keitaro_v_well1
    k "Well, I do feel kinda sleepy…"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_thinking5a
    k "It’s weird the others aren’t back yet. I thought we would be able to catch up with them while we were eating."

    show yoichi2 angry1 at left2
    voice audio.yoichi_v_hah1
    yi "They’re probably still busy with their lame activities. "

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "Haha. You’re probably right."

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_relief2
    yi "You know what…? I’m glad to see you feeling a little better now."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_well1
    k "Well, you do make me forget all about my problems whenever you make me laugh!"

    show yoichi2 confident2 at left2
    voice audio.yoichi_v_apology5
    yi "Just consider this as me returning the favor for when you helped me in the woods! "

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Just consider this as me returning the favor for when you helped me in the woods! {fast} "
        "Kiss his cheek.":
            $ working = True
            $ score_yoichi += 2
            show keitaro_sleep at center
            show keitaro smile1 at center
            with move


            k "Chu~"

            hide yoichi2_sleep
            hide yoichi2 confident2
            show yoichi2_sleep_blush2 at left2
            show yoichi2 shy1 at left2
            voice audio.yoichi_v_cringe1a2
            yi "Nnh!!"

            show keitaro compassion1 at center
            voice audio.keitaro_v_gratitude3b
            k "Thank you, Yoichi…"

            show yoichi2 confused3 at left2
            voice audio.yoichi_v_confused1
            yi "W-What was that for…?!"

            show keitaro talking1 at center
            voice audio.keitaro_v_rush3b
            k "Come on. You know what I mean."
        "Give him a hug.":
            $ working = True
            $ score_yoichi += 1
            show keitaro_sleep at center
            show keitaro compassion3 at center
            with move

            hide yoichi2_sleep
            hide yoichi2 confident2
            show yoichi2_sleep_blush2 at left2
            show yoichi2 shy1 at left2
            voice audio.keitaro_v_gratitude3b
            k "Thank you, Yoichi…"

            show yoichi2 confused3 at left2
            voice audio.yoichi_v_confused1
            yi "W-What was that for…?!"

            show keitaro talking1 at center
            voice audio.keitaro_v_rush3b
            k "Come on. You know what I mean."
        "Say thanks.":
            $ working = True
            show keitaro talking1 at right2
            voice audio.keitaro_v_gratitude3b
            k "Thanks for making my day, Yoichi."

            show yoichi2 confused2 at left2
            voice audio.yoichi_v_confused1
            yi "Huh? How?"

            show keitaro talking2 at right2
            voice audio.keitaro_v_rush3b
            k "Come on, you know what I mean. "
        "Call it even.":
            $ working = True
            $ score_yoichi -= 1
            show keitaro smile1 at right2

            k "We’re even now then!"

            show yoichi2 angry3 at left2
            voice audio.yoichi_v_agree1
            yi "Yeah, sure, whatever."

    show keitaro_sleep at right2
    show keitaro smile1 at right2
    with move

    voice audio.keitaro_v_laugh4
    k "You were extra nice to everyone - especially me - for the whole day… "
    k "And you even played along with the activity just to take my mind off of my journal."

    show keitaro talking1 at right2
    voice audio.keitaro_v_gratitude2
    k "I’m surprised you went to so much trouble for me~"

    hide yoichi2_sleep_blush2
    hide yoichi2_sleep
    hide yoichi2 angry3
    hide yoichi2 confused3
    hide yoichi2 confused2
    show yoichi_sleep at left2
    show yoichi annoyed1 at left2
    voice audio.yoichi_v_hey1
    yi "D-Don’t make it sound like it’s such a big deal! I did it because I didn’t want to see you moping all day…!"

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "Which is exactly why I wanted to thank you."

    hide yoichi_sleep
    hide yoichi annoyed1
    show yoichi_sleep_blush1 at left2
    show yoichi panic2 at left2
    voice audio.yoichi_v_cringe1b1
    yi "Kkh…!"

    show keitaro wink1 at right2
    voice audio.keitaro_v_scheming1d
    k "You know, you’re really cute when you act like that. I find it really charming. "

    show yoichi panic3 at left2
    voice audio.yoichi_v_rage3
    yi "S-Shut up! W-Why do you keep acting all mushy?!"

    show yoichi annoyed1 at left2
    voice audio.yoichi_v_apology6
    yi "Geez!!! I don’t get you sometimes! I don’t even know how to handle you when you act like that!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha! I’m sorry, Yoichi."

    show yoichi annoyed2 at left2
    voice audio.yoichi_v_annoyed2
    yi "J-Just go sleep already… You said you were tired, didn’t you?!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Ah… I guess you’re right. Wanna sleep beside me? "

    show yoichi angry3 at left2
    voice audio.yoichi_v_disagree2
    yi "I-It’s alright… I still have some stuff I wanted to do."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, what is it? I’ll go with you."

    hide yoichi_sleep_blush1
    hide yoichi angry3
    show yoichi_sleep at left2
    show yoichi talking1 at left2
    voice audio.yoichi_v_disagree4
    yi "Nah, you don’t need to come with me. Don’t argue and just stay here, alright?"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_agree5a
    k "Haha. Okay, Yoichi. "

    show yoichi talking2 at left2
    voice audio.yoichi_v_hah1
    yi "Get some sleep, got it? You’re not sick anymore, so I don’t have to tuck you in like a spoiled brat."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_aww2
    k "Aww… I guess that’s something I miss about being sick - being spoiled by you~"

    hide yoichi_sleep
    hide yoichi talking2
    show yoichi_sleep_blush1 at left2
    show yoichi panic1 at left2
    voice audio.yoichi_v_surprised2a
    yi "GAH! You’re really gonna keep up with that mushy crap, aren’t you?! I’m outta here!!"

    hide yoichi_sleep_blush1
    hide yoichi panic1
    with dissolve

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh1
    k "Hahaha!"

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
    play music warm_touch loop
    play bgsound night loop

    show taiga2_sleep at center
    show taiga2 thinking4 at center
    voice audio.taiga2_v_thinking2c
    t "Hmm… It’s getting late… Guess he’s not gonna show up…"

    show taiga2 sad6 at center
    voice audio.taiga_v_sigh2
    t "Maybe he didn’t believe me after all…?"

    show taiga2_sleep at left2
    show taiga2 sad6 at left2
    with move

    show yoichi2_sleep at right2
    show yoichi2 talking1 at right2
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey."

    show taiga2 talking1 at left2
    voice audio.taiga2_v_surprised1b
    t "Oh, there you are, Yoichi! I was wondering if you were even gonna come…"

    show yoichi2 talking4 at right2
    voice audio.yoichi_v_thinking1
    yi "I had to distract Keitaro for a while."

    show yoichi2 thinking2 at right2
    voice audio.yoichi_v_soo1d
    yi "So? How do you plan to do this? "
    yi "Remember. I’m not taking my eyes off you. Don’t try any funny business!"

    show taiga2 compassion2 at left2
    voice audio.taiga2_v_compassion2b
    t "D-Don’t worry, I’m not planning to—"

    show taiga2_sleep at p5_1
    show taiga2 worry1 at p5_1
    show yoichi2_sleep at p5_2
    show yoichi2 annoyed1 at p5_2
    with move

    show natsumi_sleep at p5_3
    show natsumi surprised1 at p5_3
    show hunter_sleep at p5_4
    show hunter surprised1 at p5_4
    show hiro_sleep at p5_5
    show hiro confused1 at p5_5
    with dissolve

    voice audio.hiro_v_yoichi7
    hi "Yoichi?!"

    voice audio.yoichi_v_annoyed5b1
    yi "Ugh. Really? These guys have to show up now?"

    show hiro surprised1 at p5_5
    voice audio.hiro_v_hmph2
    hi "What the hell are you trying to do, Taiga?!"

    show yoichi2 talking1 at p5_2
    voice audio.yoichi_v_hiro3
    yi "Look, Torch-head. It’s not-"

    show hiro_sleep at p5_2
    show hiro angry1 at p5_2
    show yoichi2_sleep at p5_3
    show yoichi2 talking1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi surprised1 at p5_4
    show hunter_sleep at p5_5
    show hunter surprised1 at p5_5
    with move

    voice audio.hiro_v_worry1
    hi "Is he bugging you, Wolfboy?! 'Cuz if he is, I’ll hold him off!"

    show natsumi_sleep at p5_3
    show natsumi surprised3 at p5_3
    show hunter_sleep at p5_4
    show hunter surprised3 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 talking1 at p5_5
    with move

    voice audio.natsumi_v_taiga1
    n "Taiga! How could you burn Keitaro’s journal like that?!"

    show hunter angry1 at p5_4
    voice audio.hunter_v_agree1a
    hu "Yeah, Taiga… That was really mean of you…"

    show taiga2 shy3 at p5_1
    voice audio.taiga2_v_wait1b
    t "W-Wait—"

    show natsumi angry2 at p5_3
    voice audio.natsumi_v_compassion1
    n "Don’t worry, Yoichi! We’ll protect you from him!"

    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_what3
    yi "What?! I don’t need to be protected-"

    show hunter angry2 at p5_4
    voice audio.hunter_v_angry1
    hu "He must be blackmailing Yoichi then…!"

    show hiro angry4 at p5_2
    voice audio.hiro_v_angry3
    hi "GRR! You’re really asking for it, Taiga! We won’t let you do any-"

    hide yoichi2_sleep
    hide yoichi2 angry5
    show yoichi_sleep at p5_5
    show yoichi angry5 at p5_5
    voice audio.yoichi_v_argh2
    yi "ARGHH!!! Would you all frikkin’ shut up?!!!"

    show hunter worry2 at p5_4
    show natsumi surprised1 at p5_3
    show hiro surprised2 at p5_2
    all "..."

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_grr3
    yi "Just listen to me first before you all start yapping!"

    show yoichi_sleep at p5_2
    show yoichi annoyed1 at p5_2
    show hiro_sleep at p5_3
    show hiro surprised1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi surprised1 at p5_4
    show hunter_sleep at p5_5
    show hunter worry2 at p5_5
    with move

    voice audio.yoichi_v_conjunction1a2
    yi "Believe it or not, Taiga’s here to help us."

    hide hiro_sleep
    hide hiro surprised1
    show hiro2_sleep at p5_3
    show hiro2 angry1 at p5_3
    voice audio.hiro_v_question2
    hi "HELP!? Did I just hear that right?! Did you hit your head or something, Wolfboy?!"

    voice audio.hiro_v_ugh2
    hi "Did you forget that he framed you both and burned Keitaro’s journal?! "

    show taiga2 sad5 at p5_1
    voice audio.taiga_v_yoichi4
    t "We should’ve gone somewhere more private, Yoichi…"

    show natsumi confused2 at p5_4
    voice audio.natsumi_v_yoichi5
    n "Yoichi…? This is all sounding very suspicious…"

    hide hiro2_sleep
    hide hiro2 angry1
    show hiro_sleep at p5_3
    show hiro annoyed3 at p5_3
    voice audio.hiro_v_hmph2
    hi "I can’t believe you were brainwashed by this annoying little—"

    show yoichi angry5 at p5_2
    play sound headbonk
    yi "*hits Hiro on the head*"

    show hiro pain1 at p5_3
    voice audio.hiro_v_pain1
    hi "Ow!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_rage3
    yi "Didn’t I just tell you to SHUT UP?!"

    show hunter talking2 at p5_5
    voice audio.hunter_v_thinking2
    hu "Guys, I’m sure Yoichi has a good explanation for what’s happening… Let’s hear him out first…"

    show natsumi sigh1 at p5_4
    voice audio.natsumi_v_sigh1
    n "I guess you’re right… Besides, Yoichi would be the least likely to be tricked by Taiga… "

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_2
    show yoichi2 sigh1 at p5_2
    voice audio.yoichi_v_sigh1
    yi "*sigh*"
    yi "Like I was saying, I ran into this twerp earlier today sneaking out of our cabin with Keitaro’s journal in his hands again."

    show hiro panic1 at p5_3
    voice audio.hiro_v_panic3
    hi "WHA—"

    show yoichi2 talking4 at p5_2
    voice audio.yoichi_v_thinking1
    yi "NOW, before you idiots freak out, I confronted him like any of you would. I was this close to pummeling him into the dirt…"
    yi "But that’s when he started asking me for help. He says he’s changed, and he wants to make everything up to Keitaro by fixing his journal."

    show yoichi2 talking1 at p5_2
    voice audio.yoichi_v_apology5
    yi "I know you’re all gonna say that I’d be stupid to fall for that bullshit again, but we gotta remember how upset Keitaro has been about his journal. That was all thanks to what this little shit did yesterday."
    yi "I’m sure we can all agree that we’re all pissed at this guy. But we need to set that aside to help Keitaro out here. "

    show natsumi compassion1 at p5_4
    voice audio.natsumi_v_yoichi5
    n "Y-Yoichi… That’s really mature coming from you…"

    show hunter talking2 at p5_5
    voice audio.hunter_v_surprised2
    hu "I think I see what Yoichi is trying to do here… I’ve been worried about Keitaro since last night too…"

    show hunter talking1 at p5_5
    voice audio.hunter_v_thinking2
    hu "I really can’t think of anything besides fixing his journal that would make him feel better."
    hu "I’ve just been trying to avoid the topic around him as much as possible…"

    show hiro angry1 at p5_3
    voice audio.hiro_v_disagree1
    hi "NO WAY! I’m not helping this jerk with anything! I can’t believe you guys are even considering this!"

    hide yoichi2_sleep
    hide yoichi2 talking1
    show yoichi_sleep at p5_2
    show yoichi angry5 at p5_2
    voice audio.yoichi_v_insult5
    yi "We’re not helping Taiga, stupid. Didn’t you listen to what I just said? Or are you too dumb to figure out what’s going on?!"
    yi "It’s Keitaro who we’re trying to help here! If you’d rather let him stay depressed, then be my guest!"

    show hiro pout1 at p5_3
    voice audio.hiro_v_hmph2
    hi "Hmph!"

    show hunter talking2 at p5_5
    voice audio.hunter_v_taiga4b1
    hu "Taiga, how did you plan on fixing Keitaro’s journal? It’s all burnt up and destroyed, after all…"

    show taiga2 thinking5 at p5_1
    voice audio.taiga2_v_conjunction3c
    t "W-Well, you’re right. We can’t do anything to fix it in its current condition…"

    hide hiro_sleep
    hide hiro pout1
    show hiro2_sleep at p5_3
    show hiro2 pout2 at p5_3
    voice audio.hiro_v_hmph2
    hi "Hmph. We wouldn’t have to fix it if you didn’t burn it in the first place!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hiro3
    yi "Torch-head, either shut up or I’m duct-taping your mouth closed!"

    show taiga2 thinking4 at p5_1
    voice audio.taiga2_v_thinking1a
    t "I actually have an idea about how to fix it… "

    show cg_fade at truecenter
    show fx_taigajournal at fx_pos with Dissolve(0.25)
    voice audio.taiga2_v_thinking1c
    t "This is my journal, and… I haven’t really put much into it yet, but…"
    t "I’ve started rewriting some of the moments I remember Keitaro had in the past…"
    t "I wanted to try and rewrite all of the memories he had here, from the moment he joined the camp."

    voice audio.taiga2_v_conjunction4c
    t "Besides, I could still read some of the journal's pages... so I was able get a little bit of info out of them."

    voice audio.taiga_v_sigh1
    t "I know there are lots of pages that are gone, though. That’s where I need your help… You guys were with Keitaro for most of the camp, so I know you remember all the experiences he’s had…"

    hide cg_fade
    hide fx_taigajournal
    with dissolve

    show hunter talking1 at p5_5
    voice audio.hunter_v_agree4c1
    hu "That sounds like a good idea. I remember when Keitaro first approached me…"

    show hunter smile2 at p5_5
    voice audio.hunter_v_laugh2
    hu "I didn’t really want to make friends until then. He was so warm and welcoming!"

    show natsumi laugh2 at p5_4
    voice audio.natsumi_v_laugh2
    n "Haha, I first met Keitaro with Hiro! We went on a tour around the campgrounds."
    n "Though I guess we didn’t get close until after that…"

    hide hiro2_sleep
    hide hiro2 pout2
    show hiro_sleep at p5_3
    show hiro talking1 at p5_3
    voice audio.hiro_v_rush4
    hi "Even if we could rewrite everything, what’s the point? The photos are all burnt up, and that’s what he liked and worked hard on the most!"

    show natsumi sad2 at p5_4
    voice audio.natsumi_v_agree8d
    n "That is true… most of the photos really are too damaged to be used again…"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_2
    show yoichi2 angry1 at p5_2
    voice audio.yoichi_v_hey1
    yi "Hey! Twinkerbell, aren’t you like a good artist or something? Can’t you recreate all of his photos? "

    show hiro angry3 at p5_3
    voice audio.hiro_v_yoichi1
    hi "Don’t be dumb, Wolfboy…! Drawing isn’t that easy! Do you really think you can make a picture similar enough to what was in here?"

    show hunter talking2 at p5_5
    voice audio.hunter_v_compassion1b
    hu "I think I can do it…! They don’t have to be exactly the same, and I can put them all in little frames too! "
    hu "I really like the idea. It’ll feel very handmade and special."

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at p5_5
    show hunter2 talking1 at p5_5
    voice audio.hunter_v_natsumi2
    hu "What do you think, Natsumi?"

    show natsumi thinking2 at p5_4
    n "...?"

    show hunter2 confused3 at p5_5
    voice audio.hunter_v_natsumi4
    hu "Natsumi? "

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_surprised2
    n "Oh, sorry. I was just reading the journal Taiga made so far… There’s already a lot of days written in this journal…"

    show natsumi confused3 at p5_4
    n "There are even parts that I’m sure you weren’t around for!"
    n "How did you know about us telling scary stories?!"

    show yoichi2 confused1 at p5_2
    voice audio.yoichi_v_confused1
    yi "Huh? That’s in there?!"

    show natsumi awkward4 at p5_4
    voice audio.natsumi_v_yeah1
    n "Yeah, it’s all written down – even the part when Sir Goro showed up!"

    show hunter2 surprised1 at p5_5
    voice audio.hunter_v_surprised1
    hu "Oh, you’re right… Even our conversation during the sunset in the fields is here…."

    show hiro panic2 at p5_3
    voice audio.hiro_v_panic3
    hi "What?! How the hell did that happen?!"
    hi "There’s no way you would have known about these! Explain yourself!"

    show taiga2 sigh3 at p5_1
    voice audio.taiga2_v_thinking1f
    t "I… Umm…."

    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at p5_2
    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey2
    yi "You better not be hiding something from us, or I’ll punch the hell out of you! I told you, no dirty tricks!"

    show taiga2 shy6 at p5_1
    voice audio.taiga2_v_conjunction3b
    t "W-Well…"

    show hiro angry1 at p5_3
    voice audio.hiro_v_hey1
    hi "Spit it out already!"

    show taiga2 shy3 at p5_1
    voice audio.taiga_v_i3
    t "I…"
    t "I was secretly reading Keitaro’s journal… whenever you guys left your cabin…"

    show hiro angry5 at p5_3
    voice audio.hiro_v_panic1
    hi "What?! You’re a freaking stalker!!"

    show natsumi angry3 at p5_4
    voice audio.natsumi_v_thinking3a
    n "That wasn’t very nice, Taiga. That journal wasn’t yours!"

    hide taiga2_sleep
    hide taiga2 shy3
    show taiga3_sleep at p5_1
    show taiga shy4 at p5_1
    voice audio.taiga2_v_swear1a
    t "I know! I know! It was wrong, but that was the old me! I swear!"
    t "I’m trying to make up for acting like that…"

    show hunter2 talking3 at p5_5
    voice audio.hunter_v_conjunction4d3
    hu "Well, at least you’re owning up to your mistakes. I don’t think you’d be acting like this if it was all a lie."

    show hunter2 talking1 at p5_5
    voice audio.hunter_v_thinking2
    hu "The longer we talk, the more I’m convinced you’re telling the truth."

    show hiro annoyed3 at p5_3
    voice audio.hiro_v_hmph2
    hi "Even still, that’s creepy as hell! Do you have some sort of sick crush on Keitaro or something?!"

    show taiga panic3 at p5_1
    show taiga_sweat1 at p5_1
    voice audio.taiga_v_denial4a
    t "W-Wha– N-No! Nothing like that!"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_2
    show yoichi2 annoyed1 at p5_2
    voice audio.yoichi_v_conjunction1a2
    yi "Well, at least Taiga’s gross crush on Keitaro gave us a head start on fixing the journal, right?"

    show hiro angry1 at p5_3
    voice audio.hiro_v_ugh2
    hi "It still wouldn’t have to be fixed if it wasn’t for him!"

    hide taiga3_sleep
    hide taiga_sweat1
    hide taiga panic3
    show taiga2_sleep at p5_1
    show taiga2 sad1 at p5_1
    t "..."

    show natsumi angry4 at p5_4
    voice audio.natsumi_v_angry2b
    n "Come on, guys! Cut it out! We aren’t getting anywhere just yelling at each other."
    n "We have to try and move forward if we wanna work together. "

    hide hunter2_sleep
    hide hunter2 talking1
    show hunter_sleep at p5_5
    show hunter talking2 at p5_5
    voice audio.hunter_v_agree1b
    hu "Natsumi’s right… Besides, even though Taiga wrote most of the stuff, there are still a lot of details missing."

    show hunter talking1 at p5_5
    voice audio.hunter_v_agree3c1
    hu "Let’s just focus on fixing it, alright?"

    hide hiro_sleep
    hide hiro angry1
    show hiro2_sleep at p5_3
    show hiro2 annoyed3 at p5_3
    voice audio.hiro_v_hmph2
    hi "PSH. Fine."


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day22yoichi_afterjournal"
    $ journal_day = 10
    jump journal_start

    label day22yoichi_afterjournal:

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day23_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
