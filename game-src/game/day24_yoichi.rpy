label day24_yoichi:
    $ day = timeline_day24
    $ day_num = "Day 24"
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
    voice audio.keitaro_v_yawn1c
    k "*yawn* "
    k "I woke up a little late again… I wonder where everyone is… "

    show keitaro talking2 at center
    voice audio.keitaro_v_oh4
    k "Oh, I can hear people talking outside…! Has everyone started on their activities already?"

    show keitaro thinking2
    voice audio.keitaro_v_thinking5a
    k "I better get dressed and catch up!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (1.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show keitaro_camp at p9_1
    show keitaro normal1 at p9_1
    show hiro_camp at p9_3
    show hiro laugh1 at p9_3
    show yuki_normal at p9_4
    show yuki normal at p9_4
    show hunter_camp at p9_5
    show hunter laugh1 at p9_5
    show yoichi2_camp at p9_6
    show yoichi2 annoyed1 at p9_6
    show natsumi_camp at p9_7
    show natsumi normal1 at p9_7
    show yoshinori2_camp at p9_9
    show yoshinori2 talking2 at p9_9
    voice audio.yoshinori_v_campers1a
    yo "Okay, now we move on to “How to Properly Care for a Maternal Dog”."
    yo "Bullet number one! When a dog is pregnant, it requires maximum attention and care!"

    show yoichi2 talking4 at p9_6
    voice audio.yoichi_v_whatever1
    yi "I know, I know… You already said that three times…"

    show natsumi talking4 at p9_7
    voice audio.natsumi_v_yoichi2
    n "Shh, Yoichi… Scoutmaster Yoshi is still talking."

    show yoichi2 angry3 at p9_6
    voice audio.yoichi_v_apology6
    yi "Then tell that to Twinkerbell and Torch-head!"

    show hunter smile1 at p9_5
    voice audio.hunter_v_laugh2
    hu "Aww~ Yuki, you’re so fluffy~"

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at p9_3
    show hiro2 laugh2 at p9_3
    voice audio.hiro_v_laugh2
    hi "Hehe~! She's so nice and well behaved, unlike Wolfboy over here."

    show natsumi sigh1 at p9_7
    voice audio.natsumi_v_sigh3
    n "*sigh* It’s times like this when I need Keitaro to agree with me…"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p9_6
    show yoichi talking5 at p9_6
    voice audio.yoichi_v_hey1
    yi "Oh, speaking of which, there he is! Get over here, sleepyhead!"

    show keitaro talking1 at p9_1
    voice audio.keitaro_v_greeting1
    k "A-Ah…! Hey, everyone! Good morning!"

    show hiro2_camp at p8_1a
    show hiro2 laugh2 at p8_1a
    show yuki_normal at p8_2a
    show yuki normal at p8_2a
    show hunter_camp at p8_3a
    show hunter smile1 at p8_3a
    show keitaro_camp at p8_4a
    show keitaro talking2 at p8_4a
    show yoichi_camp at p8_5a
    show yoichi normal1 at p8_5a
    show natsumi_camp at p8_6a
    show natsumi sigh1 at p8_6a
    show yoshinori2_camp at p8_8a
    show yoshinori2 talking2 at p8_8a
    with move

    voice audio.keitaro_v_confused2
    k "What’s going on here?"

    show hunter talking1 at p8_3a
    voice audio.hunter_v_surprised1
    hu "Oh, Scoutmaster Yoshi is just briefing us on how to take care of Yuki! She’s gonna need some extra attention during her pregnancy."

    show hiro2 awkward3 at p8_1a
    voice audio.hiro_v_well1
    hi "He’s really taking his time, though… We’ve been listening to him talk for almost half an hour now…"

    show yoichi angry1 at p8_5a
    voice audio.yoichi_v_bored1a
    yi "This is stupid… He just keeps saying the same thing over and over!"

    show keitaro talking2 at p8_4a
    voice audio.keitaro_v_oh4
    k "Oh, how is Yuki this morning by the way? Is her appetite back?"

    show yoichi talking2 at p8_5a
    voice audio.yoichi_v_yeah2
    yi "Yeah, I made sure to get up extra early to feed her."
    yi "She actually ate really well, and she’s been so nice to everyone – she didn’t even freak out at Snowball or Tech-geek."

    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_doubt3
    k "That’s great, Yoichi! I knew Yuki was a sweetheart!"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p8_5a
    show yoichi2 angry1 at p8_5a
    voice audio.yoichi_v_annoyed2
    yi "You know what you should worry about? Sheriff and his long-ass monologue. I doubt we’ll get anything done again today if this keeps up."

    show hunter surprised1 at p8_3a
    voice audio.hunter_v_surprised2
    hu "I’m surprised you even know the word 'monologue', Yoichi… "

    show hiro2 worry1 at p8_1a
    voice audio.hiro_v_thinking3a
    hi "Hmm… If this briefing is gonna take much longer, I guess I should sneak away to the kitchen – Bro-Aiden and I are gonna set up our sales booth and sell cookies today! "

    show keitaro surprised1 at p8_4a
    voice audio.keitaro_v_oh3
    k "Oh, right! We’re going door to door today too! Are you all ready to go, Yoichi?"

    show yoichi2 annoyed1 at p8_5a
    voice audio.yoichi_v_apology3
    yi "I’ve been ready, but if Sheriff keeps talking we might as well stay here forever."

    show hiro2 talking2 at p8_1a
    voice audio.hiro_v_conjunction2
    hi "I gotta go either way – if Scoutmaster Yoshi asks, just say I took note of the important stuff! "

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at p8_3a
    show hunter2 worry1 at p8_3a
    voice audio.hunter_v_panic1
    hu "I feel bad that he’s so distracted he doesn’t even notice we’re not listening…"

    show hiro2 talking2 at p8_1a
    voice audio.hiro_v_goodbye1
    hi "See you guys later!"

    hide hiro2_camp
    hide hiro2 talking2
    with dissolve

    show natsumi angry2 at p8_6a
    voice audio.natsumi_v_hiro1
    n "H-Hey, Hiro! "
    n "Come on, guys. We have to listen and be respectful when Scoutmaster Yoshi is speaking!"

    show yoichi2 angry3 at p8_5a
    voice audio.yoichi_v_annoyed2
    yi "Look who’s talking. I bet you weren’t listening either."

    show natsumi angry2 at p8_6a
    voice audio.natsumi_v_agree4a
    n "O-Of course, I am! "

    show yoichi2 playful1 at p8_5a
    voice audio.yoichi_v_agree1
    yi "Oh yeah? Then can you tell me what Sheriff has been going on about for the last ten minutes?"

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at p8_6a
    show natsumi2 shy1 at p8_6a
    voice audio.natsumi_v_unsure2
    n "W-Well…"

    show yoichi2 playful3 at p8_5a
    voice audio.yoichi_v_hah1
    yi "See?"

    show natsumi2 angry1 at p8_6a
    voice audio.natsumi_v_angry2b
    n "H-Hey! I don’t have to tell you what he said!"

    show yoichi2 playful1 at p8_5a
    voice audio.yoichi_v_hah1
    yi "Heh. Guilty~! Might as well rename you Mr. Not-So-Perfect."

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p8_6a
    show natsumi sigh1 at p8_6a
    voice audio.natsumi_v_sigh2
    n "*sigh* I don’t have time to squabble with you, Yoichi."

    show natsumi talking2 at p8_6a
    voice audio.natsumi_v_comeon3
    n "C-Come on, Hunter! We have better things to do."

    hide hunter2_camp
    hide hunter2 worry1
    show hunter_camp at p8_3a
    show hunter talking1 at p8_3a
    voice audio.hunter_v_wait2
    hu "W-Wait…! Why am I getting dragged away too?"

    show natsumi annoyed3 at p8_6a
    voice audio.natsumi_v_sigh4
    n "We have to work on our activities!"

    show hunter worry1 at p8_3a
    voice audio.hunter_v_denial2
    hu "But what about listening and respecting Scoutmaster Yo-"

    hide hunter_camp
    hide hunter worry1
    hide natsumi_camp
    hide natsumi annoyed3
    with dissolve

    show yuki_normal at p4_1
    show yuki normal at p4_1
    show keitaro_camp at p4_2
    show keitaro awkward1 at p4_2
    show yoichi2_camp at p4_3
    show yoichi2 playful1 at p4_3
    show yoshinori2_camp at p4_4
    show yoshinori2 talking3 at p4_4
    with move

    voice audio.yoshinori_v_conjunction3a
    yo "Furthermore, dogs tend to eat more when they are pregnant due to their offspring sharing the nutrients that their mother—"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    voice audio.yoichi_v_hey2
    yi "HEY, SHERIFF! Quit your blabbering! Can’t you see everyone’s gone already?!" with vpunch

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p4_4
    show yoshinori surprised1 at p4_4
    voice audio.yoshinori_v_surprised3a
    yo "W-What? H-How did that happen..? "

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_3
    show yoichi2 annoyed4 at p4_3
    voice audio.yoichi_v_sigh2
    yi "*sigh* Is this guy for real…?"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway! It seems like everyone has been well informed of the precautions and how to care for Yuki over here!"

    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_sarcastic3
    yi "DUH. You’ve been going on about them forever."

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh2
    yo "Hahaha! Well, I think it’s time for us to resume our fundraiser activities! We’re supposed to go out into the town today after all!"
    yo "Did you guys gather everything like I asked yesterday?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! It’s all in the wagon inside the office! We left them there yesterday once we finished. "

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree6c
    yo "That’s great! Let’s retrieve it and head outside then!"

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
    play music camping_time loop
    play bgsound birds loop

    show yoshinori_camp at left
    show yoshinori normal1 at left
    show yoichi2_camp at center
    show yoichi2 normal1 at center
    show keitaro_camp at p8_8a
    show keitaro tired2 at p8_8a

    play sound wagon
    show keitaro_camp at right
    show keitaro sigh2 at right
    with move

    voice audio.keitaro_v_relief3
    k "*pant* *pant*"

    show yoichi2 confused1 at center
    voice audio.yoichi_v_thinking2
    yi "That thing too heavy for you?"

    show keitaro shy2 at right
    voice audio.keitaro_v_oh3
    k "O-Oh, no, no. It’s alright, Yoichi! I can—"

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at center
    show yoichi confident2 at center
    voice audio.yoichi_v_confident2
    yi "Here, let me do it."

    show yoichi_camp at right
    show yoichi confident2 at right
    show keitaro_camp at center
    show keitaro talking1 at center
    with move

    voice audio.keitaro_v_gratitude2
    k "Thank you, Yoichi…"

    show yoshinori amazed1 at left
    voice audio.yoshinori_v_relief2
    yo "Ahh~! It’s so nice to see Yoichi being so gallant and responsible!"

    show yoichi angry1 at right
    voice audio.yoichi_v_rage2
    yi "Shut up! I’m only helping Keitaro!"

    show yoshinori talking2 at left

    yo "Well, by helping Keitaro with this activity, you’re helping the camp too!"

    show yoichi angry3 at right
    voice audio.yoichi_v_whatever1
    yi "…Whatever."

    show keitaro excited2 at center
    voice audio.keitaro_v_laugh4
    k "Hehe, this is gonna be fun! Where are we going first, Scoutmaster Yoshi?"

    show yoshinori smile1 at left
    voice audio.yoshinori_v_agree2b
    yo "Oh, I drafted us a route we can follow for our first day excursion~! We should be able to cover most of the nearby houses in one run this way! "

    show yoshinori talking2 at left
    voice audio.yoshinori_v_campers1b
    yo "Are you ready, scouts?"

    show keitaro excited1 at center
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    scene bg_yoichifx
    show fx_yoichifr1 at fx_pos with dissolve
    play music op_minigame loop
    $ location = location_town

    voice audio.keitaro_v_excited1
    k "Oh, boy! This is really exciting! I’m a little bit nervous to talk to strangers, though…"

    voice audio.keitaro_v_laugh4
    k "I hope we don’t meet anyone mean…"

    voice audio.yoshinori_v_request2
    yo "Don’t worry, Keitaro! We can just politely excuse ourselves from anyone who’s rude anyway."

    voice audio.keitaro_v_oh3
    k "Oh, what are you doing, Scoutmaster Yoshi?"

    voice audio.yoshinori_v_laugh2
    yo "I’m just placing these posters! We want to make sure they’re visible for anyone passing by!"
    yo "Make sure not to post them on private property though! That would be vandalism!"

    hide fx_yoichifr1
    show fx_yoichifr2 at fx_pos
    voice audio.yoshinori_v_agree6a
    yo "Oh~ I think I see our first house over there! "

    voice audio.keitaro_v_panic3
    k "Wah! Now I’m really, really nervous! "

    voice audio.yoshinori_v_laugh1
    yo "Don’t worry. I’ll take this first one! You guys stand back and see how an expert does it!"

    voice audio.yoichi_v_sigh2
    yi "Oh, please! "

    hide fx_yoichifr2
    show fx_yoichifr3 at fx_pos
    voice audio.yoshinori_v_panic1
    yo "*ehem* "

    play sound doorbell
    hide fx_yoichifr3
    show fx_yoichifr4 at fx_pos
    ol "What? Who are you?"

    voice audio.yoshinori_v_goodmorning1c2
    yo "H-Hello! We’re an organization called Camp Bu—"
    ol "I don’t want any."
    hide fx_yoichifr4
    show fx_yoichifr5 at fx_pos
    play sound slamdoor2
    yo "..."

    voice audio.yoichi_v_happy3
    yi "HAHAHA! So much for watch and learn! Great job getting dumped at first sight, Mr. “Expert”! "

    voice audio.yoshinori_v_sigh2
    yo "L-Like I said, there will be houses like this where someone is cranky… We can’t do anything about them but move on!"

    voice audio.yoichi_v_unsure1
    yi "Seriously?! We’re not gonna get any donations if you give up that quick."

    voice audio.yoshinori_v_conjunction8b
    yo "W-Well, I’m pretty sure she made up her mind. She doesn’t want anything that we’re offering."

    voice audio.yoichi_v_rush4a
    yi "Oh, please! She hasn’t even heard what you wanted to say."

    voice audio.yoichi_v_thinking2
    yi "Old gals like her need a bit more care when you deal with 'em. They don't get as much love as they used to, so they can get pretty cranky."
    yi "We gotta use that to our advantage."

    voice audio.yoshinori_v_confused4a
    yo "But when she heard the word 'organization', she slammed the door on me… I’m not sure she’ll listen to us…"

    voice audio.yoichi_v_apology5
    yi "Maybe she’s just hungry. Offer her the cookies. That’s what they’re for, right? "

    voice audio.yoichi_v_sigh2
    yi "Let me show you how it’s really done."

    hide fx_yoichifr5
    show fx_yoichifr6 at fx_pos
    yi "Ehem…"
    play sound doorbell
    hide fx_yoichifr6
    show fx_yoichifr7 at fx_pos
    ol "What?! You boys again?! I already told you, I don’t want anything you’re selling!"

    show cg_fade at truecenter
    show fx_yoichi8 at fx_pos with Dissolve(0.25)
    voice audio.yoichi_v_thinking4b
    yi "H-Hey, ma’am… W-We’re selling these cookies so we can raise some money for our camp…"
    yi "It would really help us out if you could donate a few bucks in exchange for these delicious Buddy Cookies!"

    voice audio.yoichi_v_conjunction1a2
    yi "We’ve already been outside for a long time and my little legs are really sore from all the walking… But we can’t give up until we reach our goal for the day…"

    voice audio.yoichi_v_thinking1
    yi "M-Maybe I could offer you the whole cart…? It would save me, and our camp! You’d be our hero!"
    ol "Good heavens! You poor little thing! How much for a box?"

    voice audio.yoichi_v_soo1a
    yi "One box would be ten bucks, please."
    ol "Oh my! That’s quite expensive…"

    voice audio.yoichi_v_conjunction1a2
    yi "W-Well, one cookie is two bucks… S-So the box really is a deal for such a generous and kind-hearted woman like you…"
    ol "Oh stop it, you~"
    ol "Okay, I’ll take one box."

    voice audio.yoichi_v_confused1
    yi "Just one…?"
    ol "My dear, I won’t have any more money left for groceries if I—"

    voice audio.yoichi_v_but1a
    yi "But… But…"
    ol "Oh dear… Don’t cry!"
    ol "Okay, okay! I’ll buy three boxes."

    voice audio.yoichi_v_celebrate2
    yi "Yay~! Thank you for doing business with us, ma’am!"

    hide cg_fade
    hide fx_yoichi8
    with dissolve

    hide fx_yoichifr7
    show fx_yoichifr8 at fx_pos
    k "..."

    voice audio.yoichi_v_hah1
    yi "Now, that’s how it’s done!"

    voice audio.yoichi_v_confident2
    yi "So, am I great or am I great?"

    voice audio.yoshinori_v_yoichi4
    yo "Y-Yoichi… I didn’t… know you could act like that…"

    voice audio.keitaro_v_agree1
    k "M-Me too… I’m really surprised."


    yi "I know, I know~ Keep the compliments coming!"


    k "Where did you learn how to talk like that, Yoichi?!"

    voice audio.yoichi_v_hah2
    yi "How did you think I survived back on the streets?! You gotta know how to do stuff like this!"

    voice audio.keitaro_v_impressed1
    k "That’s really cool, though! With Yoichi’s secret weapon, we can convince a lot of strangers to come and donate!"

    voice audio.yoshinori_v_thinking1
    yo "B-But wouldn’t we be deceiving those people using… erm… cuteness?"

    voice audio.yoichi_v_hey1
    yi "Hey! Do you want us to raise funds or not?!"

    voice audio.yoichi_v_annoyed2
    yi "Besides, we ain’t tricking anyone! We really do need help and it just so happens that we have to put a little show on so they’ll listen to us!"

    voice audio.yoshinori_v_conjunction8a
    yo "Well... If you put it that way… "
    yo "I can’t help but remember that old lady’s face when you were doing that…"

    voice audio.yoshinori_v_laugh2
    yo "She swooned at Yoichi’s puppy act… I would’ve given in if I was in her shoes too…"

    voice audio.keitaro_v_excited1
    k "Now, I’m kinda excited to try it out myself!"

    voice audio.yoichi_v_scheming1
    yi "Hehe! The whole 'cutesy' act fits you a lot better than me. I bet they'll be head over heels for whatever you can pull off."

    voice audio.keitaro_v_laugh4
    k "Haha, we’ll see! Let’s go to the next house, shall we?"

    hide fx_yoichifr8
    show fx_yoichifr9 at fx_pos
    voice audio.yoichi_v_hah1
    yi "Hah! If we keep this up, we’ll be able to sell out before lunch!"

    voice audio.yoshinori_v_yoichi5
    yo "N-Now, now. We should only use that kind of act if we encounter a customer like that again."

    voice audio.yoichi_v_confused1
    yi "No way! If we use it all the time, we’ll be selling cookies like hotcakes! "

    voice audio.yoshinori_v_sigh2
    yo "W-We don’t want the camp to have that kind of brand associated with it, Yoichi…"

    voice audio.yoichi_v_rush4c
    yi "Oh, come on. Don’t be such a killjoy, Sheriff!"

    voice audio.keitaro_v_yoshinori1
    k "Don’t worry, Scoutmaster Yoshi! I’ll try my best to stick to our system~!"

    voice audio.yoichi_v_hah1
    yi "But if they start to get mean, bring out the big guns!"

    voice audio.keitaro_v_agree1
    k "Yeah! I’ll try!"

    hide fx_yoichifr9
    show fx_yoichifr10 at fx_pos
    voice audio.yoshinori_v_keitaro5
    yo "I see our next target now. Are you ready, Keitaro?"

    voice audio.yoichi_v_hah2
    yi "Think you can top what I did a while ago?"

    voice audio.keitaro_v_confident2
    k "I don’t know if I can, but I’ll do my best."

    voice audio.yoichi_v_thinking2
    yi "Just relax! People easily get turned off when you’re nervous in front of them."

    voice audio.yoshinori_v_agree1b
    yo "That’s right! Just say the lines we’ve practiced before and you’ll be fine!"

    hide fx_yoichifr10
    show fx_yoichifr11 at fx_pos
    voice audio.keitaro_v_agree5a
    k "A-Alright! Here goes…"

    play sound doorbell
    hide fx_yoichifr11
    show fx_yoichifr12 at fx_pos
    rh "Hello! Can I help you?"

    voice audio.keitaro_v_greeting2
    k "Good morning! My name is Keitaro and we're here from Camp Buddy, a scout-themed adventure camp that you may have heard of! "

    voice audio.keitaro_v_thinking2
    k "We’re currently running a fundraiser, selling cookies and accepting donations for our camp. We are also looking for anybody who would be interested in joining for next year's program!"

    voice audio.keitaro_v_laugh4
    k "We offer a wide range of activities from a challenging obstacle course to outdoor camping experiences! "


    k "There are so many different, fun things to do at Camp Buddy that you’re sure to have a good time! Any help you can provide would be greatly appreciated!"

    rh "What?"
    rh "I-I’m sorry you lost me at “Good morning.”"

    voice audio.keitaro_v_oh5
    k "O-Oh, I’m sorry… W-Would you like me to start over?"

    hide fx_yoichifr12
    show fx_yoichifr13 at fx_pos
    bl "Tofu, what’s going on here?"
    bl "Huh…? Who are you?"

    voice audio.keitaro_v_thinking3
    k "I- uhh…"
    bl "Are you trying to flirt with my boyfriend here?"
    to "I-Ichiru! That’s embarrassing! A-And no… I think they’re just trying to promote something…"
    ic "Huh? What do you mean?"

    voice audio.keitaro_v_oh4
    k "Oh, Mr. Tofu is right! We’re here to promote Camp Buddy! Would you like to have a brochure?"
    to "I-It’s Toshu…"
    ic "Eh…? A summer camp…?"
    ic "Are you interested in this kind of stuff, Tofu?"
    to "Well, we did go camping one time with the team~ But I’ve never been to an actual summer camp before."

    voice audio.keitaro_v_thinking5a
    k "Oh, you should totally check out our camp! All the activities are listed in this brochure~"
    to "Do you guys have any sports activities like baseball?"

    voice audio.keitaro_v_well1
    k "Umm… Well, most of our activities focus on outdoors such as camping, hiking, and other recreational activities!"
    to "Oh, I see…"
    ic "Well, Tofu and I are avid baseball players! If you guys don’t have it, then I guess there’s no point in us joining~"
    to "I think they’re just getting the word out, Ichiru… And I heard him say that their camp is asking for donations too, isn’t that right?"

    voice audio.keitaro_v_agree3
    k "Oh, yes! Our primary goal is to put up posters and raise some funds from the neighborhood! We need help in order to keep the camp running!"
    to "Awww… I kinda want to help them out even just a little… but I don’t have any money right now… I’m really sorry…"
    ic "You really wanna help them out, eh…? That’s so you, Tofu~"
    ic "Alright~! I’ll donate for both of us then! Here you go Mr… uhh… Guy. Take it all and keep the change!"

    hide fx_yoichifr13
    show fx_yoichifr14 at fx_pos
    voice audio.keitaro_v_panic2
    k "A… thousand BUCKS?!? W-Wait… W-What?! "
    to "Y-Yeah, Ichiru… Don’t you think that’s too much…?"
    ic "Nah~! We want to help them, don’t we? I’m sure they’ll put that to good use!"

    voice audio.keitaro_v_gratitude2
    k "W-We definitely will, Mr. Ichiru! T-Thank you so much…! The camp will be so happy to accept your donation!"
    k "O-Oh! Would you like to have a box of cookies as a thank-you gift from the camp?"
    ic "What?! Why didn’t you tell me you guys have cookies?"
    to "Well, it’s the first thing he mentioned to me a while ago…"
    ic "Then give me five boxes of them, at least~"

    voice audio.keitaro_v_well1
    k "Y-You can actually take the whole wagon after your donation…"
    ic "Haha! It’s alright. I’ll just take five. I’ll get a toothache if I eat too many sweets after all!"
    to "And five-dozen cookies aren’t too many...?"
    ic "Plus, these guys are still gonna go around town, right? I don’t wanna leave them empty-handed while they keep at their campaign!"

    voice audio.keitaro_v_gratitude1
    k "T-Thank you so much for your patronage again!"
    ic "Alright, see you! And thanks for the cookies~!"
    to "Good luck on your fundraising, mister!"

    hide fx_yoichifr14
    show fx_yoichifr15 at fx_pos
    voice audio.yoichi_v_celebrate4a
    yi "OH MY GOD! YOU GOT A THOUSAND BUCKS! What the hell?!" with vpunch

    voice audio.yoshinori_v_amazed3
    yo "Whoa… I-Is that real…?!"

    hide fx_yoichifr15
    show fx_yoichifr16 at fx_pos
    voice audio.keitaro_v_agree2
    k "I-I’m surprised too… I didn’t expect to earn this much in one go…"

    voice audio.yoichi_v_hehe3
    yi "Hehe, that blonde-haired guy must be loaded."

    voice audio.yoichi_v_happy1
    yi "Hahaha! Keitaro is really a natural at this! You’ve already earned more than I ever could!"


    yo "Indeed… I’m quite impressed, Keitaro. You’ve outdone yourself this time."


    yo "We already reached beyond our quota for the fundraising! All that’s left is to sell these cookies and inform some more people about the camp! "

    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide fx_yoichifr16
    show fx_yoichifr17 at fx_pos
    voice audio.yoshinori_v_thinking1
    yo "Let’s stop here for a second – I need to put some posters up!"
    yo "You guys can take a short break."

    voice audio.keitaro_v_agree5a
    k "Alright, Scoutmaster Yoshi!"

    hide fx_yoichifr17
    show fx_yoichifr18 at fx_pos
    hb "Ooh, look at what they’re doing, guys!"
    cb "H-Hey, Jirou! Don’t go pointing at people…! "

    hide fx_yoichifr18
    show fx_yoichifr19 at fx_pos
    voice audio.keitaro_v_greeting2
    k "Oh! Hello there! Are you guys interested in Camp Buddy?"
    ji "Camp what???"

    voice audio.keitaro_v_laugh4
    k "Camp Buddy! It’s a scout-themed adventure camp! Would you like to hear more about it?"
    cb "*sigh* What did I tell you about talking with strangers, Jirou?"
    ji "But it looks cool, Avan! Look at those colorful posters they’re putting up!"
    nb "Oh! They must be like boy scouts! Look, they’re even selling cookies!!"
    ji "EHH!? COOKIES?! WHERE?! " with vpunch

    hide fx_yoichifr19
    show fx_yoichifr20 at fx_pos
    voice audio.yoichi_v_hey1
    yi "Hey! Hands off the merchandise!"

    hide fx_yoichifr20
    show fx_yoichifr21 at fx_pos
    voice audio.yoshinori_v_goodmorning1a
    yo "Are you boys interested in buying some of our cookies? They’re homemade and filled with lots of love!"
    fb "Food from a random stranger? Can’t say no to that!"
    ji "Guys! Can we buy some? Can we? Can we?!"
    fb "Hmm… but we just ate. Wah, what if we explode from eating too much?!?!"
    nb "But we didn’t have dessert, Yuuto! You can’t just forget about sweets, you know."
    yt "You guys are my friends though, I don’t want you to explode… "
    nb "Well, these cookies do look really good! I wanna try them all!"

    voice audio.Yoshinori_v_conjunction1a
    yo "We actually have some free samples here! Why don’t you try them?"
    nb "Oh, can I?! Jirou, let’s dig in!"
    ji "Yay! Free cookies!"

    hide fx_yoichifr21
    show fx_yoichifr22 at fx_pos
    ha "And there they go…."

    voice audio.keitaro_v_oh3
    k "Ah, mister! We have some brochures here for you to check out too!"

    hide fx_yoichifr22
    show fx_yoichifr23 at fx_pos
    ha "Oh...! Thanks, I guess…"
    ji "Yummmm~! These cookies are so good!"
    co "These are the best cookies I’ve ever had! Can we buy a box, please?!"
    ha "*sigh* I guess there’s really no stopping you two… "
    ha "Fine. But just one box, alright?"
    co "YAY!"
    yt "This place in the brochure seems super familiar… "
    yt "Oh, I remember! Camp Buddy is that crappy summer camp we saw on the news."
    ha "Camp Buddy? Yeah, that does sound familiar now that you mention it… "
    ji "It’s a camp that makes awesome cookies! That sounds super fun to me!"

    voice audio.keitaro_v_oh3
    k "Oh, it is! There are lots of exciting activities besides just making cookies all summer long! It’s really fun over there! You guys should join!"
    yt "Hmm… I dunno if I trust this dude. They literally called it ‘Camp Disaster’ on the news."

    voice audio.yoichi_v_confused1
    yi "Do you really believe everything you see in the news!? Camp Buddy is super awesome!"

    voice audio.keitaro_v_agree3
    k "Yes, that’s true! I’ve had fun every minute since I joined!"
    co "He does look really happy! And these cookies are really good, so they must be having a great time in there!"
    ji "I wanna learn how to make cookies too! Let’s all join!"
    ha "Hmm… I don’t know…"
    ji "Come on, Avan! We don’t have anything to do this summer! Besides, our previous club didn’t end on the best terms anyways…"
    co "Eh? You were in a club before?"
    ha "Ahaha, you can ignore Jirou! It’s nothing…"
    ha "I’m curious though, does your camp have swimming activities? If so, then I’m interested!"

    voice audio.yoichi_v_agree9a1
    yi "Hell yeah! We got an Olympic-sized pool! Heck, name any sport or activity you can think of, and we got it covered! "

    voice audio.yoshinori_v_conjunction8a
    yo "And, if you’re interested in joining, Camp Buddy is always taking in new scouts! We’ll gladly welcome you all as a part of our family anytime!"


    yo "We won’t deny that our camp has gone through some tough times… The media blew an incident way out of proportion, and really damaged our camp’s reputation…"

    hide fx_yoichifr23
    show fx_yoichifr24 at fx_pos
    voice audio.yoshinori_v_thinking1
    yo "But the true Camp Buddy is full of fun and adventure, unlike what they say in the news. We’ll definitely prove that to you if you join!"


    k "That’s right! Everyone in Camp Buddy is like a big family, and we accept everyone no matter what! I’m trying my best to show the world that Camp Buddy is a great place to be!"

    voice audio.keitaro_v_well1
    k "That’s why we’re out here promoting! I really want to help the camp stay open and strong, so that new, eager scouts can learn and have fun, just like I did!"
    ji "Aww, you guys! We should help them out! Let’s buy all their cookies!"
    yt "I’m in, Jirou! And if we do explode, just remember, I love you guys!"
    ha "But wait! We don't have that kind of money."
    co "Come on, guys! Just one box each! We all think the cookies were super good anyway!"
    ha "*sigh* There really is no arguing with you guys… We’ll take four boxes, please."

    voice audio.keitaro_v_amazed2
    k "Awesome! You guys are really doing a great thing! Our camp would love to have great people like you inside~"

    voice audio.yoshinori_v_conjunction4a
    yo "I actually have some pre-registration forms with me you can fill up to reserve yourselves a spot for the next batch!"
    ji "Wah! Sign me up!"
    co "Hey, me too! Me too!"
    ha "I think I want to join too…! What about you, Yuuto?"
    yt "Hmm… I dunno…"

    voice audio.yoichi_v_hey1
    yi "Hey, Overbite! You look like you like slapping balls around. We have a volleyball net."
    k "Y-Yoichi...!"
    yt "It’s going to take more than that to convince me…"
    yt "Wah, okay! I’ll admit, you had me at slapping balls."
    co "Here are the forms, mister! "
    ha "We’ll be sure to drop by and see what it’s like too! "
    ji "Thanks so much for letting us join! And for the delicious cookies too!"

    voice audio.yoshinori_v_response1
    yo "You’re welcome! I’ll look forward to seeing you all soon~"

    hide fx_yoichifr24
    show fx_yoichifr25 at fx_pos
    k "Wow, Scoutmaster Yoshi! We sold boxes and convinced them to join! "

    voice audio.yoichi_v_hah1
    yi "Hah! Who knew you had those registration forms all along?"

    voice audio.yoshinori_v_laugh1
    yo "Haha! I have my secret weapon too, you see!"

    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, we still have a long day ahead! Let’s go sell the remaining cookies and try to get more people to pre-register for next summer!"

    voice audio.yoichi_v_celebrate2
    yi "Bring it on! As long as Keitaro’s here, I’ll keep doing the best I can!"

    voice audio.keitaro_v_agree2
    k "Me too! Let’s keep working hard!"

    voice audio.yoshinori_v_agree6c
    yo "Alright, scouts! It’s good to hear that you’re fired up, because we’re just getting started~"
    yo "It’s gonna be a long week!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)


    $ persistent.sx_unlocked.append("Fundraiser Montage")
    play music greatest_memories_electric loop
    show montage_bg with fade
    show fx_montage1y with Dissolve(0.25)
    voice audio.keitaro_vsy10_line1
    k "{i}Just like Scoutmaster Yoshi said, we were busier than ever over the next several days!{/i}"

    voice audio.keitaro_vsy10_line2
    k "{i}We continued our door-to-door campaign and managed to spread the word about Camp Buddy to the entire community!{/i}"

    voice audio.keitaro_vsy10_line3
    k "{i}We did our best to post as many flyers as we could and of course, hand over the pre-registration forms for potential recruits for next year’s batch!{/i}"

    voice audio.keitaro_vsy10_line4
    k "{i}While Yoichi used his trick from time to time to sell some cookies, I can only say we had a successful streak with our campaign!{/i}"

    show fx_montage2 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line5
    k "{i}Of course we weren’t the only ones busy during the week!{/i}"

    voice audio.keitaro_vsy10_line5
    k "{i}Hiro and Sir Aiden’s cookie booth was flooded with customers. They kept selling out cookies and kept baking new batches.{/i}"

    voice audio.keitaro_vsy10_line6
    k "{i}And with us helping sell cookies out on the streets, we managed to raise more funds than we could ever imagine!{/i}"

    show fx_montage3 with Dissolve(0.25)
    voice audio.keitaro_vsy10_line7
    k "{i}Seeing how adorable the cookies were and how good they tasted, it’s no wonder they were a huge hit!{/i}"

    voice audio.keitaro_vsy10_line8
    k "{i}Who knew guys as manly as Hiro and Sir Aiden would be able to pull off something so cute and sweet a treat!{/i}"

    show fx_montage4hy with Dissolve(0.25)
    voice audio.keitaro_vsy10_line9
    k "{i}Hunter’s group managed to finish making all their posters and then went around town with us hanging them up for everyone to see!{/i}"
    voice audio.keitaro_vsh10_line10
    k "{i}There were businesses all over that let them put up the advertisements - I’m pretty sure the whole town will get a chance to see them!{/i}"

    show fx_montage5hy with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11a
    k "{i}Poor Hunter was so tired after everything… Though Eduard really pushed him to make sure everything turned out perfect!{/i}"

    show fx_montage6 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11b
    k "{i}Oh! We also got to watch the virtual tour Natsumi, Seto and Lee were making!{/i}"
    voice audio.keitaro_vsh10_line12
    k "{i}They posted it online, for all of Seto’s followers to see!{/i}"

    show fx_montage7 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line13
    k "{i}The video actually turned out to be hilarious… It wasn’t what I was expecting at all!{/i}"
    voice audio.keitaro_vsh10_line14
    k "{i}I couldn’t believe how popular Seto was online – because of his influence, the video went viral and was shared everywhere!{/i}"

    show fx_montage8 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line17
    k "{i}Sir Goro was genuinely happy – it was the first time I had ever seen him smile like that.{/i}"
    voice audio.keitaro_vsh10_line18
    k "{i}I think that look of pride in his own camp suits him a lot better!{/i}"

    show fx_montage9 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line15
    k "{i}After a week of hard work from all of us, we finally reached our goal!{/i}"
    voice audio.keitaro_vsh10_line16
    k "{i}Everyone was so happy! We all worked together and saved the camp!{/i}"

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
    $ time = timeline_timenight

    jump day30_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
