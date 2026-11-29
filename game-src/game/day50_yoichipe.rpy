label day50_yoichipe:
    $ day = timeline_day42
    $ day_num = "Day 42"
    $ time = timeline_timeday
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    emp "A week later… "
    scene bg_office_day with fade
    play music outdoors loop
    play bgsound birds loop

    show yoshinori_casual at left2
    show yoshinori talking1 at left2
    show yoichi_casual at right2
    show yoichi annoyed2 at right2
    voice audio.yoshinori_v_gratitude2
    yo "Thanks for helping me file these papers, Yoichi. "

    voice audio.yoichi_v_confused1
    yi "What are you thanking me for? You’re the one who bribed me to do this!"

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_surprised3a
    yo "I-I didn’t bribe you…! I offered you a treat because you’ve been so helpful these last few days!"

    show yoichi angry3 at right2
    voice audio.yoichi_v_agree1
    yi "Yeah, yeah, whatever. Just give me my ice cream already. And don’t forget. It has to be s'mores flavored!"

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh1
    yo "Haha, alright. Let’s head to the mess hall and-"

    play sound phone
    show yoshinori surprised1 at left2
    yo "Oh, one second, Yoichi. Let me just get this."

    play sound phonebutton
    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking2
    yo "Hello?"
    k "Hello, Scoutmaster Yoshi! It’s me, Keitaro!"

    voice audio.yoshinori_v_keitaro1
    yo "Oh, Keitaro! What can I do for you—"

    show yoichi_casual at left2
    show yoichi angry3 at left2
    with move

    show yoichi_casual at right2
    show yoichi angry3 at right2
    with move

    show yoshinori angry2 at left2
    voice audio.yoshinori_v_yoichi5
    yo "Y-Yoichi…!"

    show yoichi talking1 at right2
    voice audio.yoichi_v_hey1
    yi "Hey, Keitaro! What took you so long to call?! I missed you so much! "
    k "Haha, I’ve only been gone for a week, Yoichi! And I’ve been calling you every day, you know."
    k "I’m sorry I haven’t been able to visit, though… School’s just started, and I’ve been so busy already."

    show yoichi annoyed4 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh, school sounds awful… Thank god I don’t have to go to one."
    k "Well, the reason I’m calling is that I just finished my classes for the week so... I'm coming to visit for the weekend."

    show yoichi excited1 at right2
    voice audio.yoichi_v_what3
    yi "WHAT?! REALLY??!"

    k "O-Ow, Y-Yoichi… Don’t scream on the phone…"
    k "A-Anyway, I just wanted to call and make sure that Scoutmaster Yoshi was alright with the camp having visitors during the off season."

    show yoichi playful1 at right2
    voice audio.yoichi_v_hah2
    yi "Hah! Of course he is, and even if he wasn’t, I’d just sneak you in!"

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_annoyed4c1
    yo "Err… I’m right here, Yoichi."
    k "Haha, alright, Yoichi. I’ll be over in about an hour or so~ "

    show yoichi talking2 at right2
    voice audio.yoichi_v_rush1
    yi "Okay, Keitaro! Hurry up! "
    k "Don’t worry. I will! See you soon!"

    play sound phonebutton
    show yoshinori confused3 at left2
    voice audio.yoshinori_v_confused4a
    yo "What did he say?"

    show yoichi excited1 at right2
    voice audio.yoichi_v_hah1
    yi "Keitaro’s coming to visit later today! It’s about time!"

    show yoshinori amazed1 at left2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, that’s great! We can save that ice-cream treat for when he gets here then!"
    yo "Maybe you should go and get the puppies? I’m sure Keitaro would love to see them!"

    show yoichi talking2 at right2

    yi "Oh, yeah! They’ve already grown so much in just a week!"

    voice audio.yoichi_v_agree8b2
    yi "Alright! I’m outta here – I gotta get ‘em ready!"

    hide yoichi_casual
    hide yoichi talking2
    with dissolve

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_compassion4b
    yo "Aww, Yoichi… Look how much you’ve changed."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_entrance_day with fade
    play music outdoors loop
    play bgsound birds loop

    show yoichi2_casual at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… Hurry up already, Keitaro!!"

    play sound busdoor
    show yoichi2_casual at left2
    show yoichi2 annoyed1 at left2
    with move

    show keitaro_school at right2
    show keitaro talking1 at right2
    with dissolve

    voice audio.keitaro_v_yoichi7
    k "Yoichi!"

    show yoichi2 angry1 at left2
    voice audio.yoichi_v_apology5
    yi "What took you so long?! I’ve been waiting here for hours!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh1
    k "Hehe, it’s only been about twenty minutes since we talked on the phone, Yoichi…"

    show yoichi2 pout1 at left2
    voice audio.yoichi_v_apology5
    yi "Hmph! It still seemed like forever!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Did you miss me?"

    hide yoichi2_casual
    hide yoichi2 pout1
    show yoichi_casual at left2
    show yoichi playful1 at left2
    voice audio.yoichi_v_sarcastic2
    yi "DUH! Of course I did, you dummy!"

    show yoichi talking2 at left2
    voice audio.yoichi_v_hey1
    yi "But hey, you look good in that school uniform!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "To be honest, it feels weird to not be wearing my scout uniform when I’m here. I’ve gotten so used to it!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_conjunction1b
    k "Anyway! How have you been? Have you been helping Scoutmaster Yoshi around the camp? And how are the puppies?"

    show yoichi laugh1 at left2
    voice audio.yoichi_v_hehe6
    yi "Hehe, slow down, Keitaro! I’ll answer all of your questions when we get to the mess hall! The puppies and scoutmasters are waiting for you there."

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Oh, alright! Let’s go then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_messhall_day with fade
    play music warm_touch loop

    show yoshinori_casual at p4_1
    show yoshinori normal1 at p4_1
    show aiden_casual at p4_2
    show aiden talking1 at p4_2
    show keitaro_school at p4_3
    show keitaro excited1 at p4_3
    show yoichi_casual at p4_4
    show yoichi smile1 at p4_4
    voice audio.aiden_v_greeting2
    a "Oh hey, Keitaro! You’re the first one to visit since the camp season ended!"

    show keitaro smile1 at p4_3
    voice audio.keitaro_v_laugh4
    k "It’s nice to be back here, Scoutmaster Yoshi and Scoutmaster Aiden! "

    show aiden playful2 at p4_2
    voice audio.aiden_v_scheming2
    a "I know you love Camp Buddy, but I didn’t know you love it that much!"

    show yoshinori laugh2 at p4_1
    voice audio.yoshinori_v_laugh1
    yo "Hahaha, I’m sure Keitaro wanted to visit someone special, not just the camp~"

    show aiden compassion2 at p4_2
    voice audio.aiden_v_sad1
    a "Aww, aren’t they cute?"

    show keitaro awkward1 at p4_3
    voice audio.keitaro_v_thinking1
    k "U-Umm…"

    show yoichi angry1 at p4_4
    voice audio.yoichi_v_keitaro6
    yi "Keitaro! Come look at the puppies!"

    show keitaro_school at right2
    show keitaro amazed1 at right2
    with move

    voice audio.keitaro_v_amazed1
    k "Oh, wow! It’s only been a week, and they’re so much bigger!"

    show yoichi confident2 at p4_4
    voice audio.yoichi_v_agree7b
    yi "I know, right? All of us here are taking care of them 24/7!"

    show yoshinori talking2 at p4_1
    voice audio.yoshinori_v_conjunction4a
    yo "Sometimes, Yoichi even brings the puppy box into his cabin just so he can sleep beside them."

    show aiden talking1 at p4_2
    voice audio.aiden_v_agree1a
    a "And Yoichi’s been doing a great job nursing them too! I barely have to do anything to take care of them!"

    show keitaro amazed1 at right2
    voice audio.keitaro_v_amazed1
    k "Wow, Yoichi… I can’t believe you’ve become so responsible…"

    show yoichi confident3 at p4_4
    voice audio.yoichi_v_boastful1
    yi "Of course! Didn’t I promise I’d be a good dad to our pups?"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh1
    k "Haha, yes! I’m so proud of you! And I’m so happy to see our puppies this healthy! "

    show keitaro_school at p4_3
    show keitaro laugh2 at p4_3
    with move

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_keitaro5
    yo "So, Keitaro, how have things been outside the camp? Have you been doing well with school?"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! I’ve been pretty busy. The first few weeks are always about getting used to being back in school, but I’ve been managing it well!"

    show yoshinori thinking1 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "Hmm… That reminds me. I’ve been suggesting to Sir Goro that we enroll Yoichi in a school nearby…"

    show yoichi surprised1 at p4_4
    voice audio.yoichi_v_what3
    yi "WHAT?! Are you kidding me?! No freaking way!"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_conjunction4a
    yo "School isn’t that bad, Yoichi! It’s for your future!"

    show yoichi angry3 at p4_4
    voice audio.yoichi_v_apology5
    yi "I already have a future with Keitaro! I don’t need any stupid school!"
    yi "Besides, what about the puppies? I need to be around to watch them!"

    show keitaro laugh1 at p4_3
    voice audio.keitaro_v_laugh2
    k "Hehe… You might have some trouble convincing him, sir."

    hide aiden_casual
    hide aiden talking1
    show aiden2_casual at p4_2
    show aiden2 talking2 at p4_2
    voice audio.aiden_v_hey1
    a "Hey, I just got an idea, Yoshi~! Why don’t we homeschool Yoichi?"
    a "We wouldn’t have to worry about finding him a school, and Yoichi wouldn’t have to leave camp!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_impressed5d
    yo "That sounds like a great idea! All of us here are qualified to educate him! I’m sure Yuri and Sir Goro will be able to help teach him too!"

    hide yoichi_casual
    hide yoichi angry3
    show yoichi2_casual at p4_4
    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh… You guys are getting ahead of yourselves…"

    show yoshinori grin1 at p4_1
    voice audio.yoshinori_v_laugh2
    yo "Don’t worry, Yoichi! It’s definitely possible! I can manage the paperwork to get your education here fully credited! "

    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh3
    yi "That’s not what I meant… "

    hide aiden2_casual
    hide aiden2 talking2
    show aiden_casual at p4_2
    show aiden talking5 at p4_2
    voice audio.aiden_v_rush3e
    a "Come on, Yoichi! Think of it as building a stable future for you and Keitaro!"

    show yoichi2 angry1 at p4_4
    voice audio.yoichi_v_agree3a
    yi "Fine, whatever…"
    yi "Just don’t make it boring or else I’ll have to cut classes!"

    show yoshinori excited1 at p4_1
    voice audio.yoshinori_v_compassion1a
    yo "I will make sure to make it an exciting and educational experience. I promise!"

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "That’s exactly what I’m talking about. Knowing you… "

    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh3
    yi "*sigh* But I guess it’s better than an actual school… This place isn’t so bad after all."

    show keitaro excited1 at p4_3
    voice audio.keitaro_v_excited4a
    k "That’s the spirit, Yoichi! Camp Buddy is better than ever now, and it’ll be filled to the brim with new campers next season!"

    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_confused1
    yi "Since when did you start sounding like Yoshi…"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_agree4a
    yo "That’s right! There are so many enrollees that we may have to build some new cabins and facilities! Luckily, Mr. Clermont’s sponsorship will help with that!"

    show keitaro amazed2 at p4_3
    voice audio.keitaro_v_amazed2
    k "Wow, Scoutmaster Yoshi! That’s great news! "

    voice audio.yoshinori_v_agree3a
    yo "It is! Sir Goro couldn’t believe how well everything worked out – he’s actually with Yuri to negotiate with some construction companies now!"
    yo "Anyway~ I won’t steal too much of your time together! Keitaro, you must be tired from school and the ride over here. "

    show yoshinori talking2 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "Why don’t you both go and rest in your old cabin for a while? We’ll take care of the puppies so you two can spend some time together!"

    show keitaro smile2 at p4_3
    voice audio.keitaro_v_agree5a
    k "Alright, Scoutmaster Yoshi! You don’t mind, right Yoichi?"

    hide yoichi2_casual
    hide yoichi2 angry3
    show yoichi_casual at p4_4
    show yoichi confused3 at p4_4
    voice audio.yoichi_v_agree9c
    yi "Yeah! But what about the ice cream you promised me?! Keitaro needs some too so he can cool off!"

    show aiden talking2 at p4_2
    voice audio.aiden_v_surprised2b
    a "Oh, yeah! Yoshi told me to get some ready a while ago! Feel free to grab it from the fridge on your way out~"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_gratitude1
    k "Thank you, Scoutmaster Yoshi and Scoutmaster Aiden! We’ll see you guys later!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_agree6c
    yo "Have fun today, you two! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_day with fade
    play music warm_touch loop

    show yoichi_casual at left2
    show yoichi smile1 at left2
    show keitaro_school at right2
    show keitaro relief1 at right2
    voice audio.keitaro_v_relief4
    k "Fwah! I’m beat! My feet are so tired from all the walking I did today! "

    show yoichi talking1 at left2
    voice audio.yoichi_v_confident5c3
    yi "See why I don’t wanna go to school? I’d be too exhausted every day to do anything fun!"

    show yoichi_casual at left
    show yoichi normal1 at left
    show keitaro_school at center
    show keitaro surprised1 at center
    with move

    show taiga3_casual at right
    show taiga surprised1 at right
    with dissolve

    voice audio.taiga2_v_surprised2b
    t "W-Whoa! Keitaro?! "

    voice audio.keitaro_v_taiga2
    k "T-Taiga…!"

    hide taiga3_casual
    hide taiga surprised1
    show taiga2_casual at right
    show taiga2 talking5 at right
    voice audio.taiga2_v_laugh1a
    t "I didn’t know you were coming to visit!"

    show keitaro talking3 at center
    voice audio.keitaro_v_well1
    k "Ah, well I came to visit Yoichi and the puppies today… I’m surprised to see you still here, though!"

    show taiga2 thinking5 at right
    voice audio.taiga_v_confused3a
    t "Don’t you remember what I said on the last day? I’m staying here in between the terms!"
    t "You guys all seemed so surprised that I was volunteering here, haha!"

    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "Oh yeah…. I remember now! Glad to see you here, Taiga!"

    show taiga2 talking6 at right
    voice audio.taiga2_v_agree3b
    t "Yeah! Yoichi and I have been getting along pretty well, too."
    t "But look at you~ You look so smart in that uniform!"

    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh1
    k "Haha! Thanks, Taiga!"

    show taiga2 thinking5 at right
    voice audio.taiga2_v_confused1a
    t "Isn’t it hot with that on though? You should change into something more comfortable if you wanna chill out."

    show keitaro talking2 at center
    voice audio.keitaro_v_agree2
    k "Oh, yeah. I forgot how hot it can be in the cabins… I’m already sweating…"

    show taiga2 talking2 at right
    voice audio.taiga2_v_agree1a
    t "Feel free to take a bath if you want~ You know where everything is after all."
    t "I just finished cleaning it a little while ago, and there’s some fresh towels in there too."

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude3d
    k "Ahhh, a bath sounds really nice… Thanks, Taiga!"

    show yoichi angry1 at left
    voice audio.yoichi_v_hey2
    yi "Oi! Are you trying to flirt with my boyfriend, Dynamite?!"

    show taiga2 worry1 at right
    voice audio.taiga2_v_surprised2b
    t "W-What?! No way, Yoichi! Where did you even get that idea? Hahaha!"

    show keitaro talking2 at center
    voice audio.keitaro_v_agree1
    k "Y-Yeah, Yoichi… We’re just catching up a little…"

    show taiga2 talking3 at right
    voice audio.taiga2_v_conjunction3b
    t "Well, it can’t be helped, Keitaro. I’ve been roommates with Yoichi ever since you left, and he always asks me when you’re going to visit him. "

    show yoichi angry1 at left
    voice audio.yoichi_v_hey1
    yi "Hey! I totally was not!"

    show taiga2 playful1 at right
    voice audio.taiga2_v_laugh1a
    t "Hehe, of course not, Yoichi~"

    show taiga2 talking2 at right
    voice audio.taiga2_v_conjunction2b
    t "Anyway, Keitaro, when you go take a bath, take your gross boyfriend in with you. "
    t "He hasn’t taken a bath since you guys left! "

    show yoichi angry1 at left
    voice audio.yoichi_v_what3
    yi "What are you saying, Dynamite?! I took a bath!"

    show taiga2 talking1 at right
    voice audio.taiga2_v_agree3b
    t "Yeah, and that was a week ago! I’m saying you haven’t taken one this week!"

    show keitaro angry1 at center
    voice audio.keitaro_v_yoichi6
    k "Yoichi, that’s disgusting! Why haven’t you taken a bath?!"

    show yoichi angry2 at left
    voice audio.yoichi_v_apology5
    yi "Because I don’t stink! So, what’s the point?"
    yi "Plus, Dynamite over here keeps trying to get me to shower with him! I’m convinced he just wants to grab my dick anyway."

    hide taiga2_casual
    hide taiga2 talking1
    show taiga3_casual at right
    show taiga panic1 at right
    voice audio.taiga2_v_denial3a
    t "W-What?! You got it all wrong! I just don’t want you dirtying up the bed sheets! Doing laundry is hard, you know!"

    hide yoichi_casual
    hide yoichi angry2
    show yoichi2_casual at left
    show yoichi2 annoyed1 at left
    voice audio.yoichi_v_annoyed2
    yi "Tch, you’re starting to sound like Michael Helps."

    show keitaro confused3 at center
    voice audio.keitaro_v_surprised6
    k "W-Who…? "

    show yoichi2 thinking1 at left
    voice audio.yoichi_v_thinking2
    yi "It’s Natsumi. Since, you know… he’s a help freak and stuff…?"

    show yoichi2 confused1 at left
    yi "Whatever. Look. I’m still trying to come up with new nicknames for you guys."

    hide taiga3_casual
    hide taiga panic1
    show taiga2_casual at right
    show taiga2 sigh2 at right
    voice audio.taiga_v_sigh1
    t "*sigh* You’re still strange as always…"

    show taiga2 talking4 at right
    voice audio.taiga2_v_conjunction2b
    t "Anyway, I’m gonna go help Scoutmaster Aiden scrub the other cabins' bathrooms – don’t make too much of a mess in there, alright?"

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Sure thing, Taiga! We’ll clean up after ourselves!"

    show taiga2 talking1 at right
    voice audio.taiga2_v_goodbye2a
    t "See ya!"

    hide taiga2_casual
    hide taiga2 talking1
    with dissolve

    show keitaro_school at right2
    show keitaro angry2 at right2
    show yoichi2_casual at left2
    show yoichi2 thinking1 at left2
    with move

    voice audio.keitaro_v_sigh5
    k "I can’t believe you still don’t take baths, Yoichi... "

    show yoichi2 confused3 at left2
    voice audio.yoichi_v_confused1
    yi "What? It’s not like I wanted to take one with you or anything! I just didn’t feel like it!"

    show keitaro surprised2 at right2
    k "..."

    show keitaro sigh2 at right2
    voice audio.keitaro_v_sigh5
    k "*sigh* You may have been responsible with our puppies, but I guess you still need me for some things… Now, take those clothes off and let’s get you clean."

    show yoichi2 talking4 at left2
    voice audio.yoichi_v_conjunction1a1
    yi "W-Well, i-if you want to take a bath so much, then I guess I don’t have a choice!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Hahaha! That’s another thing that hasn’t changed about you, Yoichi~"

    show yoichi2 pout1 at left2
    voice audio.yoichi_v_apology5
    yi "Hmph! Watch what you say, or it’ll be another week before I take one!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_rush2
    k "Alright, alright, Yoichi. Come on. Let’s go take a bath together~"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_bathroom_day with fade
    play music autumn_racoon_slow loop
    play bgsound sfxloop_shower loop

    show keitaro_soap at left2
    show keitaro angry1 at left2
    show yoichi2_soap at right2
    show yoichi2 angry3 at right2
    voice audio.keitaro_v_hmph1
    k "I still can’t believe that you haven’t taken a bath in a week, Yoichi… You know it’s no good for your body to be this dirty!"
    k "If you get sick, who's gonna take care of the puppies?"

    voice audio.yoichi_v_whatever2
    yi "Yeah, yeah. Quit nagging me! I’m taking one now, aren’t I? You should just be grateful that I waited on you to take a bath!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, I know~ But I worry about you too, you know! You can’t be a responsible dad if you’re not taking care of yourself well!"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_agree3c
    yi "Ugh… Fine… I’ll try and take baths at least twice a week."

    show keitaro pout1 at left2
    voice audio.keitaro_v_yoichi6
    k "That’s not enough, Yoichi!"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_annoyed2
    yi "THREE TIMES A WEEK. Take it or leave it."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Haha, I guess I can’t push you any more than that~"

    voice audio.keitaro_v_conjunction1a
    k "Anyway, your hair is all done! Want me to scrub your back?"

    show yoichi2 talking2 at right2
    voice audio.yoichi_v_yeah1
    yi "Yeah, that’d be nice~"

    show yoichi2_soap at right3
    show yoichi2 talking2 at right3
    show keitaro_soap at left3
    show keitaro laugh2 at left3
    with move

    hide yoichi2_soap
    hide yoichi2 talking2
    show yoichi_soap at right3
    show yoichi relief4 at right3
    voice audio.yoichi_v_relief2
    yi "Ahh… This is great… We finally get to be alone together!"

    show keitaro smile2 at left3
    voice audio.keitaro_v_laugh4
    k "Hehe, but we’ve had lots of alone time before this, haven’t we?"

    hide yoichi_soap
    hide yoichi relief4
    show yoichi2_soap at right3
    show yoichi2 talking2 at right3

    yi "Yeah, but we always get cockblocked by someone else!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_agree3
    k "You’re right about that – but at least now we know that nobody can interrupt us~"

    show yoichi2 playful3 at right3
    voice audio.yoichi_v_wanttodoit1
    yi "Oh~ I know where this is going~"

    hide keitaro_soap
    hide keitaro laugh2
    show keitaro_soap_blush1 at left3
    show keitaro awkward1 at left3
    voice audio.keitaro_v_well2
    k "W-Well, you know I’ve missed you every day since I’ve left camp… A-And I missed doing that kind of stuff with you too…"

    voice audio.keitaro_v_thinking5a
    k "And… since nobody is around, I thought-"

    show yoichi2 angry3 at right3

    yi "Pervert."

    show keitaro angry1 at left3
    voice audio.keitaro_v_hey2
    k "H-Hey! I thought you’d be happy hearing that! You meanie…"
    k "Besides, I bet you’re thinking the same thing!"

    hide yoichi2_soap
    hide yoichi2 angry3
    show yoichi_soap at right3
    show yoichi excited1 at right3
    voice audio.yoichi_v_agree9a2
    yi "Hell yeah! You know me well~"

    show yoichi playful1 at right3

    yi "See?"

    show yoichi playful3 at right3
    show keitaro playful1 at left3
    voice audio.yoichi_v_hehe1
    yi "Hehe~ Come here and I’ll make you feel good."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Yoichi's soap-covered body slid all over mine... {/i}"
    k "{i}I missed the feeling of our bare skins touching against each other, even after just a week... {/i}"


    $ foreplay_bg = "bathroom"
    $ character = "Yoichi"
    $ char1 = "Keitaro"
    $ char2 = "Yoichi"
    $ label_afterforeplay = "afterforeplay_day50_yoichi"
    $ foreplay_costume_char1 = "naked"
    $ foreplay_costume_char2 = "naked"
    jump foreplay

    label afterforeplay_day50_yoichi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        k "{i}I lifted my hips up positioning myself right over Yoichi, tangling our bodies into each other… {/i}"
        k "{i}I couldn’t help but get really excited going all the way with Yoichi like this again…{/i}"

        play music seagaze loop
        play bgsound sfxloop_shower loop
        scene cg black with fade
        jump day50_yoichi_12

    label aftersx_yoichi_day50:
        scene cg black with fade
        k "{i}And so, Yoichi and I kept making love with each other until we were both completely spent.{/i}"
        k "{i}Being with someone as energetic as Yoichi could get really exhausting, but I couldn’t deny it was an awesome time for us both.{/i}"
        k "{i}As soon as we had enough for the day, Yoichi hugged me tight and we cuddled with each other.{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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

        show yoichi_naked at left3
        show yoichi relief4 at left3
        show keitaro_naked at right3
        show keitaro laugh1 at right3
        voice audio.keitaro_v_laugh4
        k "Haha, it’s a good thing we got the cabin to ourselves all day, huh?"

        show yoichi playful1 at left3
        voice audio.yoichi_v_conjunction1e
        yi "Well, I don’t care even if Dynamite was here to watch us get it on~"

        show keitaro laugh2 at right3
        voice audio.keitaro_v_laugh6
        k "Hahaha! Don’t be silly, Yoichi! That’d be so awkward!"

        show yoichi relief4 at left3
        voice audio.yoichi_v_whatever2
        yi "Whatever~ All I know is I really missed doing that… It was worth the wait!"

        hide keitaro_naked
        hide keitaro laugh2
        show keitaro2_naked at right3
        show keitaro2 compassion3 at right3
        voice audio.keitaro_v_aww1
        k "Aww, you waited all week to do this with me~?"

        hide yoichi_naked
        hide yoichi relief4
        show yoichi2_naked at left3
        show yoichi2 annoyed1 at left3
        voice audio.yoichi_v_sarcastic2
        yi "Duh! This feels way better than anything I do by myself!"
        yi "So, you’ll have to visit me all the time to make sure I don’t wait too long~ "

        hide keitaro2_naked
        hide keitaro2 compassion3
        show keitaro_naked at right3
        show keitaro laugh2 at right3
        voice audio.keitaro_v_laugh2
        k "Haha, you know I’ll make sure and visit you as much as I can, but I do still have responsibilities, Yoichi."

        show yoichi2 talking2 at left3
        voice audio.yoichi_v_hah1
        yi "Then I guess I’ll have to break into your school and drag you here!"

        show keitaro laugh1 at right3
        voice audio.keitaro_v_laugh1
        k "Haha, I think the school security might just try and stop you, Yoichi."

        show yoichi2 playful3 at left3
        voice audio.yoichi_v_unimpressed6
        yi "Hah! Like they’d be able to do that – they’ll all end up with bloody noses when I’m done!"

        show keitaro wink1 at right3
        voice audio.keitaro_v_thinking5a
        k "Though… it’s so sweet of you to want to spend so much time with me~ "
        k "I’ll promise to make sure and come by whenever I get the chance! Even if it’s not on the weekends!"

        show keitaro talking1 at right3

        k "You won’t even notice that we’re in the off season, it’ll be just like back at camp!"

        show yoichi2 annoyed1 at left3

        yi "Yeah, but this time I don’t have to share you with anyone! Especially that stupid Hiro – he’s always trying to grab you away!"

        hide keitaro_naked
        hide keitaro talking1
        show keitaro2_naked at right3
        show keitaro2 talking1 at right3
        voice audio.keitaro_v_conjunction2a
        k "You and him can be pretty similar sometimes, you know~ You both tend to get jealous pretty easily."

        show yoichi2 annoyed3 at left3
        voice audio.yoichi_v_annoyed5b1
        yi "HMPH! No way! He’s much worse! Have you even seen him on his route? "
        yi "Why are we even talking ‘bout him? This is our time together."

        show yoichi2_naked at center
        show yoichi2 smile1 at center
        with move

        yi "*cuddles Keitaro tighter*"

        show keitaro2 compassion1 at right3
        voice audio.keitaro_v_aww1
        k "Aww, Yoichi…"

        show yoichi2 angry3 at center
        voice audio.yoichi_v_thinking3
        yi "Damn, the day’s already over… Guess you’ll have to leave soon…"

        hide keitaro2_naked
        hide keitaro2 compassion1
        show keitaro_naked at right3
        show keitaro confused3 at right3
        voice audio.keitaro_v_surprised6
        k "H-Huh? What are you saying, Yoichi?"

        show yoichi2 talking4 at center
        voice audio.yoichi_v_conjunction1a1
        yi "Well, aren’t you gonna go home today?"

        voice audio.keitaro_v_question3
        k "What? No, I was gonna stay the whole weekend!"
        k "I even brought extra clothes!"

        hide yoichi2_naked
        hide yoichi2 talking4
        show yoichi_naked at center
        show yoichi talking2 at center
        voice audio.yoichi_v_what3
        yi "Really?! You didn’t tell me that!"

        show keitaro smile2 at right3
        voice audio.keitaro_v_laugh4
        k "Yes, I did! I told you on the phone this morning, but I guess you were too excited to listen, haha."

        show yoichi excited2 at center
        voice audio.yoichi_v_celebrate1
        yi "This is so freaking awesome, Keitaro!!"

        show keitaro compassion3 at right3
        voice audio.keitaro_v_aww1
        k "Aww, you’re so cute when you get excited~ "

        show yoichi talking2 at center
        voice audio.yoichi_v_rush4d
        yi "What are we waiting for?! Let’s go out there and play with our pups!"

        show keitaro talking2 at right3
        voice audio.keitaro_v_agree5a
        k "Umm… You can’t be going out naked like this, right? "

        show yoichi laugh1 at center
        voice audio.yoichi_v_hah1
        yi "Hah! Who cares?!"

        hide yoichi_naked
        hide yoichi laugh1
        with moveoutleft

        show keitaro panic1 at right3
        voice audio.keitaro_v_wait1
        k "W-Wait, Yoichi! Come back..!!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}Yoichi and I spent the whole weekend together having fun.{/i}"
        k "{i}He was so happy during my visit... His face had such a bright glow with that smile of his.{/i}"
        k "{i}I’m so glad that he has been able to move on from his past… He’s finally appreciating what he has now and what’s to come!{/i}"
        $ renpy.pause (2.0, hard=True)
        k "{i}Before we knew it, the weekend was over, and it was time for me to leave…{/i}"
        k "{i}We were both sad that I had to leave, but we knew that it wouldn’t be long before I got to see him and spend time with him again!{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_entrance_day with fade
        $ location = location_entrance
        show screen location
        show screen timeline
        show screen quick_menu
        play music fireside loop

        show keitaro_school at left2
        show keitaro sad2 at left2
        show yoichi2_casual at right2
        show yoichi2 annoyed1 at right2
        voice audio.keitaro_v_sad2
        k "Aww… I can’t believe I have to leave already… The weekend went by so fast!"

        voice audio.yoichi_v_agree9b
        yi "Yeah, it did. But it had to end at some point, I guess."
        yi "Besides, didn’t you say that you’ll be coming back every weekend?"

        hide yoichi2_casual
        hide yoichi2 annoyed1
        show yoichi_casual at right2
        show yoichi angry3 at right2
        voice audio.yoichi_v_apology5
        yi "You’d better! I’ll be expecting you every week!"

        show keitaro grin1 at left2
        voice audio.keitaro_v_dontworry1
        k "I-I will, don’t worry! I’m still bummed that I have to go back to school again, though…"

        show yoichi talking2 at right2
        voice audio.yoichi_v_conjunction1a1
        yi "Well, just think of it like this – at the end of every week, I’ll give you a special reward~!"

        show keitaro laugh2 at left2
        voice audio.keitaro_v_laugh3
        k "Hehe, I think I know what that is~ I’ll work hard all week to earn it then!"

        show keitaro_school at center
        show keitaro laugh2 at center
        show yoichi_casual at right
        show yoichi talking2 at right
        with move

        show yoshinori_casual at left
        show yoshinori talking1 at left
        with dissolve

        voice audio.yoshinori_v_keitaro5
        yo "Is everything ready, Keitaro?"

        show keitaro surprised1 at center
        voice audio.keitaro_v_aah2
        k "A-Ah! Yeah, Scoutmaster Yoshi! Thank you again for giving me a ride home!"

        show yoshinori talking2 at left
        voice audio.yoshinori_v_response2
        yo "No problem, Keitaro! It’s my pleasure!"

        show keitaro talking1 at center
        voice audio.keitaro_v_agree5a
        k "Okay, Yoichi! I’ll be going home now!"
        k "Don’t miss me too much, alright?"

        hide yoichi_casual
        hide yoichi talking2
        show yoichi2_casual at right
        show yoichi2 talking2 at right
        voice audio.yoichi_v_agree2
        yi "Yeah, yeah. I’ll see you next week like you promised!"

        show keitaro_school at right
        show keitaro playful1 at right
        with move

        show keitaro_school at center
        show keitaro playful1 at center
        with move

        k "*kisses Yoichi on the cheek*"

        show keitaro compassion3 at center
        voice audio.keitaro_v_iloveyou1b
        k "I love you, Yoichi~"

        show yoichi2 smile1 at right
        voice audio.yoichi_v_iloveyou2a2
        yi "I love you too..."

        hide yoichi2_casual
        hide yoichi2 smile1
        show yoichi_casual at right
        show yoichi rage2 at right
        voice audio.yoichi_v_argh2
        yi "J-Just go already! You’re embarrassing both of us!" with vpunch

        show keitaro laugh2 at center
        voice audio.keitaro_v_laugh1
        k "Haha, alright! Bye, Yoichi!"

        show yoichi talking2 at right
        voice audio.yoichi_v_goodbye1
        yi "Seeya…"

        scene cg black with fade
        k "{i}Even though summer vacation was over, I felt like it never really ended – I spent so much time at Camp Buddy with Yoichi! {/i}"
        k "{i}At the end of every week, Yoichi would be waiting for me at the entrance like an excited puppy.{/i}"
        k "{i}And some weekends, we managed to have some of our friends to come over too! We were having the time of our lives! {/i}"
        k "{i}Of course, time flies when you’re having fun. Before we knew it, it was summer vacation again! {/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg white with Dissolve(5.0)

        scene bg_entrance_day with fade
        $ day = timeline_day01
        $ day_num = "Day 01"
        $ location = location_entrance
        show screen location
        show screen timeline
        show screen quick_menu
        play music camping_time loop
        play bgsound birds loop

        show yoichi2_camp at center
        show yoichi2 normal1 at center
        yi "..."

        show yoichi2_camp at left2
        show yoichi2 normal1 at left2
        with move

        show yuki_keichi at right2
        with dissolve

        voice audio.yuki_v_bark2
        ke "*bark* *bark*"

        hide yoichi2_camp
        hide yoichi2 normal1
        show yoichi_camp at left2
        show yoichi talking1 at left2
        voice audio.yoichi_v_thinking4b
        yi "Hey there, Keichi~! Where are your brothers?"

        show yoichi_camp at p5_1
        show yoichi normal1 at p5_1
        show yuki_keichi at p5_2
        with move

        show yuki_torchhead at p5_3
        show yuki_twinkerbell at p5_4
        show yuki_mrperfect at p5_5
        with dissolve

        voice audio.yuki_v_bark2
        th "*bark* *bark* *bark*"

        show yoichi angry1 at p5_1
        voice audio.yoichi_v_hey1
        yi "Shush, Torch-head! You’re starting to sound like your uncle."

        voice audio.yuki_v_whimper1
        tw "*whimper*"

        show yoichi angry3 at p5_1
        voice audio.yoichi_v_agree2
        yi "Yeah, yeah, Twinkerbell… I know you can’t wait to see Keitaro too~"
        yi "You three better behave like Mr. Perfect here, got that? We have to impress Keitaro~!"

        voice audio.yuki_v_bark1
        mp "*bark*"

        show yoichi excited1 at p5_1
        voice audio.yoichi_v_hehe6
        yi "Any minute now…"

        voice audio.keitaro_v_yoichi7
        k "YOICHI!!!"

        show yoichi talking1 at p5_1
        voice audio.yoichi_v_hey1
        yi "Hey! We’re over here, Keitaro!"

        show yuki_keichi at p7_4c
        show yuki_torchhead at p7_5c
        show yuki_twinkerbell at p7_6c
        show yuki_mrperfect at p7_7c
        show yoichi_camp at p7_3c
        show yoichi talking1 at p7_3c
        with move

        show keitaro_camp at p7_1c
        show keitaro relief1 at p7_1c
        show keitaro_collar1 at p7_1c
        with dissolve

        voice audio.keitaro_v_relief2
        k "Whew…! Sorry I’m late!"

        show yuki_keichi at p7_2c
        show yuki_torchhead at p7_3c
        show yuki_twinkerbell at p7_4c
        show yuki_mrperfect at p7_5c
        show yoichi_camp at p7_6c
        show yoichi talking1 at p7_6c
        with move

        voice audio.yuki_v_bark2
        dog "*bark* *bark*"

        show keitaro panic2 at p7_1c
        voice audio.keitaro_v_panic3
        k "Wah! Easy there, boys~! You’re not little pups anymore~!"

        hide yoichi_camp
        hide yoichi talking1
        show yoichi2_camp at p7_6c
        show yoichi2 playful1 at p7_6c
        voice audio.yoichi_v_hehe6
        yi "Hehe! It’s only been two weeks, but it looks like they really missed you!"

        show keitaro compassion3 at p7_1c
        voice audio.keitaro_v_aww1
        k "Aww~ I missed you all too~! You’ve all grown so big and healthy! Your dad is really taking care of you guys, huh?"

        show yoichi2 annoyed1 at p7_6c
        voice audio.yoichi_v_nyeh1a2
        yi "Meh~ They barely even need me now. They’ve grown so independent. Just like me~"

        show yoichi2 thinking1 at p7_6c
        voice audio.yoichi_v_thinking2
        yi "I can’t help but notice, is that Yuki’s collar you’re wearing?"

        show keitaro talking1 at p7_1c
        voice audio.keitaro_v_agree2
        k "Yeah! It’s fits just right! Do you like it?"

        hide yoichi2_camp
        hide yoichi2 thinking1
        show yoichi_camp at p7_6c
        show yoichi laugh3 at p7_6c
        voice audio.yoichi_v_happy1
        yi "Hahaha! You look ridiculous!"

        hide keitaro_camp
        hide keitaro talking1
        hide keitaro_collar1
        show keitaro2_camp at p7_1c
        show keitaro2 sad2 at p7_1c
        show keitaro_collar2 at p7_1c
        voice audio.keitaro_v_sad3
        k "Aww… I was so sure you’d think it would look cool on me…"

        show yoichi playful3 at p7_6c
        voice audio.yoichi_v_hehe1
        yi "Just kidding, Keitaro~ It looks good on you, really."
        yi "Anyway, why don’t you boys go inside now? Keitaro will feed the one who behaves the best first!"

        voice audio.yuki_v_bark1
        dog "*bark*"

        hide yuki_keichi
        hide yuki_torchhead
        hide yuki_twinkerbell
        hide yuki_mrperfect
        with dissolve

        show keitaro2_camp at left2
        show keitaro2 normal1 at left2
        show keitaro_collar2 at left2
        show yoichi_camp at right2
        show yoichi normal1 at right2
        with move

        hide keitaro2_camp
        hide keitaro2 normal1
        hide keitaro_collar2
        show keitaro_camp at left2
        show keitaro smile2 at left2
        show keitaro_collar1 at left2
        voice audio.keitaro_v_laugh4
        k "Ahh… It’s good to be back here again, and for the whole summer this time!"

        show yoichi talking2 at right2
        voice audio.yoichi_v_agree9a1
        yi "Yeah! It’ll be great having you around for more than just a few days now!"

        show keitaro laugh2 at left2
        voice audio.keitaro_v_laugh1
        k "Haha, yeah! "

        show keitaro_camp at p6_5
        show keitaro laugh1 at p6_5
        show keitaro_collar1 at p6_5
        show yoichi_camp at p6_6
        show yoichi talking2 at p6_6
        with move

        show connor_casual at p6_1
        show jirou_casual at p6_2
        with dissolve

        ji "Whoa…. This place looks a lot bigger than I thought…!"
        co "I know, right?! I can’t wait to go inside!"
        ji "Hey! Looks like some of the campers are over there! Let’s go inside with them!"

        show connor_casual at p4_1
        show jirou_casual at p4_2
        show keitaro_camp at p4_3
        show keitaro surprised1 at p4_3
        show keitaro_collar1 at p4_3
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4
        with move

        ji "Hey there! You two are scouts at Camp Buddy, right?"

        show keitaro talking1 at p4_3
        voice audio.keitaro_v_greeting2
        k "Oh, hello there! Yes, we are! You two must be new recruits?"

        co "Yup! My name is Connor, and this is my buddy, Jirou!"

        hide yoichi_camp
        hide yoichi normal1
        show yoichi2_camp at p4_4
        show yoichi2 thinking1 at p4_4
        voice audio.yoichi_v_thinking2
        yi "Hmm… You two smell familiar…."

        co "Hold on, Jirou! I think we’ve met these guys before! "
        co "Aren’t you two the ones who sold us cookies and gave us brochures last year?!"

        show keitaro talking2 at p4_3
        voice audio.keitaro_v_oh3
        k "Oh yeah…! I think I remember you guys too!"
        k "You guys really enrolled at Camp Buddy! We’re so glad to meet you again!"

        co "Yeah! I hope we get to know more about each other this summer~!"
        ji "Are you sure, Connor? That purple-haired guy looks like trouble…"

        hide yoichi2_camp
        hide yoichi2 thinking1
        show yoichi_camp at p4_4
        show yoichi angry1 at p4_4
        voice audio.yoichi_v_hey2
        yi "Hey! I can hear you over here, you ragdoll!"

        co "A-Ah…! I’m sorry about my friend! He can be a little careless with his words sometimes!"

        show yoichi playful1 at p4_4

        yi "Now that I think about it, I do remember you two, especially this Hiro rip-off! He was the one who tried to grab a cookie box for free!"

        co "Yup, that’s us!"

        ji "Hey, Connor! We really need to hurry! I’ve heard there are already hundreds of new campers inside! We can’t miss a thing!"

        show jirou_casual at p6_6
        with move

        hide jirou_casual with moveoutright

        show connor_casual at p6_6
        with move

        co "H-Hey, Jirou…! Wait for me..! "

        hide connor_casual with moveoutright

        show keitaro_camp at left2
        show keitaro amazed2 at left2
        show keitaro_collar1 at left2
        show yoichi_camp at right2
        show yoichi grin1 at right2
        with move

        voice audio.keitaro_v_amazed1
        k "Whoa… Are there really that many people inside?"

        show yoichi talking4 at right2

        yi "Yeah, it kinda freaked me out – it’s crazy seeing them all after spending a year with the place so empty."
        yi "And there are some new scoutmasters too!"

        hide yoichi_camp
        hide yoichi talking4
        show yoichi2_camp at right2
        show yoichi2 sigh1 at right2
        voice audio.yoichi_v_sigh1
        yi "It makes me miss the old, run-down Camp Buddy - when it was just the few of us."

        show keitaro grin1 at left2
        voice audio.keitaro_v_dontworry2
        k "Don’t worry, Yoichi. New things like this are what make our lives here at camp fun and exciting!"
        k "Besides, isn’t this what we all worked hard for last year? "

        show yoichi2 talking1 at right2

        yi "Yeah, and it paid off big time…"
        yi "Anyway~! The real Torch-head, Twinkerbell and Mr. Perfect are already inside~!"

        show keitaro panic1 at left2
        voice audio.keitaro_v_panic3
        k "W-Wah…! Really?! Why didn’t you tell me sooner?"

        show yoichi2 playful1 at right2
        voice audio.yoichi_v_conjunction1e
        yi "Well, you didn’t ask~"
        yi "And it’s not just them too, so we better not keep them waiting~"

        show keitaro talking1 at left2
        voice audio.keitaro_v_rush2
        k "Right! Let’s go!"

        hide keitaro talking1
        hide yoichi2 playful1
        hide keitaro_collar1
        hide yoichi2_camp
        hide keitaro_camp
        hide screen location
        hide screen timeline
        hide screen quick_menu


        show cg yoichi10 with dissolve

        voice audio.keitaro_vs27_line1
        k "It’s time for a new adventure in Camp Buddy!!!"

        window hide

        show cg yoichi10:
            yalign 1.0 xalign 0.5
            linear 10 yalign 0.0

        $ renpy.music.stop(channel='music', fadeout = 9.0)
        $ renpy.pause(9, hard=True)
        scene cg white with dissolve
        $ renpy.pause(5, hard=True)

        $ persistent.routes_completed.append("yoichi")
        $ renpy.save_persistent()

        scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
