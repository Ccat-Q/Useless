label day33_yoichipe:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro_sleep at left2
    show keitaro sigh1 at left2
    with move

    show yoichi_camp at right2
    show yoichi normal1 at right2
    with dissolve

    yi "..."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, Yoichi. You’re already up and ready?"

    show yoichi talking1 at right2
    voice audio.yoichi_v_agree9c
    yi "Yeah, I wanted to check on the puppies before I did anything else today."
    yi "I've been waiting for you to get up before I leave… I want you to be with me when I see the puppies."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww2
    k "Aww~ That’s really sweet, Yoichi."

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_annoyed2
    yi "T-That’s not why I’m doing this, dummy!"
    yi "I just don’t want you to forget that you’re responsible for them too! You have to make sure and take care of them with me!"

    show keitaro compassion2 at left2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Yoichi! I made a promise to you, didn’t I? I’ll be with you every step of the way! "

    show yoichi talking4 at right2

    yi "Y-Yeah…! Of course I remember that!"
    yi "Now, quit with all this cheesy crap, and just come with me already!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, alright! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    play sound doorknock
    show yoshinori_camp at right2
    show yoshinori surprised1 at right2
    show goro_camp at left2
    show goro normal2 at left2
    voice audio.yoshinori_v_confused4c1
    yo "Oh, I’ll get it!"

    show goro_camp at p5_1
    show goro normal2 at p5_1
    show yoshinori_camp at p5_3
    show yoshinori talking2 at p5_3
    with move

    show keitaro_camp at p5_4
    show keitaro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with dissolve

    voice audio.yoshinori_v_keitaro6
    yo "Oh, Keitaro, Yoichi! "
    yo "You guys are just in time. We were just about to give milk to the puppies."

    show keitaro amazed1 at p5_4
    voice audio.keitaro_v_amazed1
    k "Wow! Can we try too, Scoutmaster Yoshi?"

    show goro talking7 at p5_1
    voice audio.goro_v_thinking2a
    g "Maybe we should let the boys feed the puppies, Yoshinori. Neither of us have a clue about what we’re doing anyway."

    show yoshinori laugh1 at p5_3
    voice audio.yoshinori_v_laugh2
    yo "Hehe, I suppose you’re right – Aiden was the one handling them yesterday, and he didn’t give us much for instructions before he left…"

    show yoichi_camp at p5_2
    show yoichi angry1 at p5_2
    with move

    voice audio.yoichi_v_grr2
    yi "You geezers are doing it all wrong! You’re supposed to hold the babies when you feed them! "

    show yoichi annoyed1 at p5_2
    voice audio.yoichi_v_annoyed1
    yi "Here, let me show you, Silverfox! "

    hide goro_camp
    hide goro talking7
    hide yoichi_camp
    hide yoichi annoyed1
    with dissolve

    show yoshinori_camp at left2
    show yoshinori relief4 at left2
    show keitaro_camp at right2
    show keitaro amazed1 at right2
    with move

    voice audio.yoshinori_v_relief2
    yo "It looks like Yoichi’s back to his old self again… Thank goodness…"

    hide keitaro_camp
    hide keitaro amazed1
    show keitaro2_camp at right2
    show keitaro2 awkward1 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah… I guess he is, sir…"
    k "I know he won’t be able to move on so easily, but at least he’s trying his best…"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_agree4a
    yo "You’re right about that…"
    yo "On the bright side, you managed to help Yoichi out of a crisis once again. You really are amazing, Keitaro."

    show keitaro2 talking1 at right2
    voice audio.keitaro_v_response3
    k "It was my pleasure, sir… I’m just happy that I was able to help him realize that he still has a family with us…"

    show keitaro2 smile1 at right2
    voice audio.keitaro_v_laugh4
    k "I believe you made a big difference yesterday too, sir. By the time I talked to Yoichi, he was so calm compared to when I left him in the forest."

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "So… you have my thanks for that too, Scoutmaster Yoshi…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_thinking1
    yo "I’m only doing my job as a scoutmaster after all…"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_compassion3
    k "I don’t think it’s just that though, Scoutmaster Yoshi. The way you took care of Yoichi was as if he was your son…"
    k "Yoichi is really lucky to have you, sir."

    show yoshinori confident1 at left2
    voice audio.yoshinori_v_conjunction8c
    yo "I guess I could say the same about you. Yoichi sees you more than just as a fellow camper, I believe."

    show yoshinori talking1 at left2
    voice audio.Yoshinori_v_conjunction1a
    yo "You seem to be great at influencing people towards the right path, Keitaro."
    yo "You know, that scoutmaster offer hasn’t expired yet~ I’d be honored to train you!"

    show keitaro2 awkward1 at right2
    voice audio.keitaro_v_well2
    k "Ah… Well… I think I have a ways to go before then… But I’ll definitely think about it, sir!"

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh1
    yo "Haha! That’s great!"

    $ renpy.pause (1.0, hard=True)
    show yoshinori sigh3 at left2
    voice audio.yoshinori_v_sigh1
    yo "*sigh* I can’t believe we’re already at the end of the term. I feel like I owe you so much… This camp wouldn’t be where it is now if it weren’t for you…"

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_yoshinori2
    k "You don’t owe me anything, Scoutmaster Yoshi! Everyone did their part to keep this camp alive! "

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_compassion1a
    yo "I just wish there was something that I could do for you…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction2b
    k "You’ve done more than enough for all of us scouts, sir! Besides, it’s not like this is the last time you’ll see me! I’ll be back next term for sure! "

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh2
    yo "Good point! But if you ever need anything from me, please don’t hesitate to ask!"

    show keitaro grin1 at right2
    voice audio.keitaro_v_gratitude1
    k "Thank you, sir! I won’t!"

    show yoshinori_camp at p6_4
    show yoshinori laugh2 at p6_4
    show keitaro_camp at p6_5
    show keitaro grin1 at p6_5
    with move

    show goro_camp at p6_1
    show goro surprised1 at p6_1
    show yoichi_camp at p6_2
    show yoichi confident2 at p6_2
    with dissolve

    voice audio.goro_v_surprised5
    g "O-Oh, I see… So, you have to hold them like that while you are feeding them…"


    yi "Of course! They’re still just pups! They’re too weak to move! Heck, I don’t think they can even see yet! "

    show yoshinori_camp at p4_3
    show yoshinori compassion3 at p4_3
    show keitaro_camp at p4_4
    show keitaro grin1 at p4_4
    show goro_camp at p4_1
    show goro surprised1 at p4_1
    show yoichi_camp at p4_2
    show yoichi confident2 at p4_2
    with move

    voice audio.yoshinori_v_laugh1
    yo "Well, everything seems to be going well here! "

    show goro talking3 at p4_1
    voice audio.goro_v_amazed2c
    g "This boy really knows what he’s doing. Honestly, this is the first time I’ve nursed an animal like this. They’re so fragile."

    show yoichi confident3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Hah! I guess I’m more of a dad than any of you guys here!"

    show yoshinori_camp at p7_3d
    show yoshinori compassion3 at p7_3d
    show keitaro_camp at p7_4d
    show keitaro grin1 at p7_4d
    show goro_camp at p7_1d
    show goro talking3 at p7_1d
    show yoichi_camp at p7_2d
    show yoichi confident2 at p7_2d
    with move

    show hiro_camp at p7_5d
    show hiro talking2 at p7_5d
    show natsumi_camp at p7_6d
    show natsumi normal1 at p7_6d
    show hunter_camp at p7_7d
    show hunter smile1 at p7_7d
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey, guys~"

    show goro sigh1 at p7_1d
    voice audio.goro_v_sigh3
    g "*sigh* Doesn’t anyone knock anymore?"

    show natsumi shy2 at p7_6d
    voice audio.natsumi_v_apology2
    n "I-I’m sorry, Sir Goro! I told him to knock. but he just went straight in!"

    show hiro talking1 at p7_5d
    voice audio.hiro_v_compassion2
    hi "It’s alright, Natsumi! We saw Yoichi and Keitaro coming in here, so we wanted to see what was going on."

    show hunter talking1 at p7_7d
    voice audio.hunter_v_agree4c3
    hu "Yeah, what are you guys up to?"

    show yoichi playful1 at p7_2d
    voice audio.yoichi_v_hah2
    yi "Hah~ I’m just teaching these oldies how to properly take care of a pup! "

    show hunter smile2 at p7_7d
    voice audio.hunter_v_laugh2
    hu "Aww, they’re so cute! Have you named them yet?"

    show yoichi confused1 at p7_2d
    voice audio.yoichi_v_conjunction1c
    yi "Actually, I was thinking about that this morning and I think I found the perfect names…!"

    show yoichi confident2 at p7_2d
    voice audio.yoichi_v_hiro1
    yi "Torch-head! "

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p7_5d
    show hiro2 angry3 at p7_5d
    voice audio.hiro_v_question3
    hi "Huh? What do you want now?"

    show yoichi talking1 at p7_2d
    voice audio.yoichi_v_hah1
    yi "I’m talking about the puppies! This one’s Torch-head, that one’s Twinkerbell, and this one’s Mr. Perfect! "

    show yoichi talking2 at p7_2d
    yi "I tried to name them based on their personalities! The loud and whiny one is Torch-head, since he’s just like Hiro~"

    show hiro2 angry1 at p7_5d
    voice audio.hiro_v_hey1
    hi "Hey!!! Wait… did you just call me by my name? "

    show yoichi talking4 at p7_2d
    voice audio.yoichi_v_conjunction1c
    yi "Well, since your nicknames belong to the puppies now, I don’t have any choice but to call you by your real names now~"

    show natsumi confused2 at p7_6d
    voice audio.natsumi_v_unsure3
    n "Are you sure, Yoichi? You always like to tease us with your nicknames!"

    hide hunter_camp
    hide hunter smile2
    show hunter2_camp at p7_7d
    show hunter2 talking1 at p7_7d
    voice audio.hunter_v_conjunction2c
    hu "I’ll admit, it’ll be weird hearing Yoichi call us by our real names… I’m so used to being called Twinkerbell now…"

    show yoichi annoyed1 at p7_2d
    voice audio.yoichi_v_annoyed2
    yi "See? I have to come up with something new now to try and trigger you!"

    show keitaro confused3 at p7_4d
    voice audio.keitaro_v_thinking5a
    k "What about the puppy Sir Goro is holding? What’s his name?"

    show yoichi confident3 at p7_2d
    voice audio.yoichi_v_hah1
    yi "Heh, that one’s really special – he looks the most like Yuki, and he has green eyes, just like you, Keitaro."

    show yoichi confident1 at p7_2d
    voice audio.yoichi_v_thinking3
    yi "I want you to name him for me."

    show hunter2 laugh2 at p7_7d
    voice audio.hunter_v_laugh2
    hu "Aww, that’s really sweet, Yoichi."

    show keitaro surprised1 at p7_4d
    voice audio.keitaro_v_doubt3
    k "W-What? R-Really? Are you sure, Yoichi…?"

    show yoichi angry3 at p7_2d

    yi "Yeah! "

    show keitaro shy4 at p7_4d
    voice audio.keitaro_v_well2
    k "W-Well… I actually did spend some time thinking about what I would name them before, and I did come up with one name…"

    show keitaro thinking2 at p7_4d
    voice audio.keitaro_v_keichi3a
    k "What about Keichi?"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at p7_2d
    show yoichi2 thinking1 at p7_2d
    voice audio.yoichi_v_thinking3
    yi "Keichi, huh?"

    show natsumi surprised1 at p7_6d
    voice audio.natsumi_v_surprised1
    n "Oh, it’s a combination of both of your names! That’s adorable!"

    show hiro2 annoyed3 at p7_5d
    voice audio.hiro_v_hmph2
    hi "Hmph, isn’t that kinda cheesy?"

    hide hunter2_camp
    hide hunter2 laugh2
    show hunter_camp at p7_7d
    show hunter talking1 at p7_7d
    voice audio.hunter_v_conjunction2a
    hu "Aww, I actually think it sounds really nice! I like it!"

    show keitaro talking2 at p7_4d
    voice audio.keitaro_v_yoichi5
    k "W-What do you think, Yoichi?"

    show yoichi2 talking2 at p7_2d
    voice audio.yoichi_v_agree6a
    yi "It’s perfect! This little guy will be Keichi from now on!"

    show yoichi2 grin1 at p7_2d
    voice audio.yoichi_v_hehe6
    yi "Do you like that name, little guy? Huh, Keichi?"

    ke "*whimpers*"

    hide yoichi2_camp
    hide yoichi2 grin1
    show yoichi_camp at p7_2d
    show yoichi playful1 at p7_2d
    voice audio.yoichi_v_hah1
    yi "Hah! He loves it!"

    hide hiro2_camp
    hide hiro2 annoyed3
    show hiro_camp at p7_5d
    show hiro confused2 at p7_5d
    voice audio.hiro_v_question1
    hi "As flattered as I am that Yoichi named the puppies after us, how come Keitaro is the only one who gets to pick the name?!"

    show hiro grin1 at p7_5d
    voice audio.hiro_v_scheming1
    hi "If you asked me to name one of the pups, I’d call him something cool like Fire Dragon!"

    show yoichi angry1 at p7_2d
    voice audio.yoichi_v_rage3
    yi "Shut up, Hiro! You’re not as special as Keitaro. "

    show hunter laugh1 at p7_7d
    voice audio.hunter_v_laugh1
    hu "Hehe, I think Yoichi naming them after us is really sweet… It’s his way of saying thank you~"

    show yoichi angry3 at p7_2d
    voice audio.yoichi_v_disagree4
    yi "N-No, it’s not! Y-You’re just reading way too much into it, Hunter!"

    show yoichi pout1 at p7_2d
    voice audio.yoichi_v_apology5
    yi "Hmph! Like I’d want to thank you guys!"

    show natsumi laugh2 at p7_6d
    voice audio.natsumi_v_laugh1
    n "Haha! Yoichi is adorable when he’s flustered like that~"

    show goro talking8 at p7_1d

    g "Ehem… I’m sorry to interrupt, but this pup has finished drinking its milk… "

    show goro talking3 at p7_1d
    g "He’s a hungry little fella, isn’t he? "

    show yoshinori surprised1 at p7_3d
    voice audio.yoshinori_v_surprised3a
    yo "W-What? Already? I thought for sure that one bottle was good for all of them…"

    show yoichi talking4 at p7_2d
    voice audio.yoichi_v_conjunction1c
    yi "All they can eat is milk, so they need tons of it!"

    show yoshinori talking2 at p7_3d
    voice audio.yoshinori_v_agree2b
    yo "A-Ah, you’re right! I’ll go get some more from the mess hall!"

    show goro talking2 at p7_1d
    voice audio.goro_v_hey1a
    g "Maybe you should take the puppies with you? They can eat and sleep there, since it’s warm."
    g "You won’t have to keep running around like this either."

    show natsumi talking2 at p7_6d
    voice audio.natsumi_v_surprised2
    n "Oh, and we can help you carry them, Scoutmaster Yoshi!"

    show yoshinori talking1 at p7_3d
    voice audio.yoshinori_v_gratitude1
    yo "R-Right! Thank you all for the help!"

    show natsumi talking2 at p7_6d
    voice audio.natsumi_v_rush2
    n "Come on, guys. Let’s go!"

    hide yoshinori_camp
    hide yoshinori talking2
    hide natsumi_camp
    hide natsumi talking2
    hide hunter_camp
    hide hunter laugh1
    hide hiro_camp
    hide hiro grin1
    with dissolve

    show goro_camp at left
    show goro talking2 at left
    show yoichi_camp at center
    show yoichi angry1 at center
    show keitaro_camp at right
    show keitaro panic2 at right
    with move

    voice audio.yoichi_v_hey2
    yi "H-Hey…! That’s not how you’re supposed to carry them…!"

    voice audio.keitaro_v_aah2
    k "A-Ah..! Let’s go after them, Yoichi…!"

    show yoichi_camp at right3
    show yoichi angry1 at right3
    show keitaro_camp at p8_8
    show keitaro panic2 at p8_8
    with move

    hide goro_camp
    hide goro talking2
    show goro2_camp at left
    show goro2 talking2 at left
    voice audio.goro_v_wait3a
    g "Hold on, you two."

    show yoichi_camp at center
    show yoichi angry1 at center
    show keitaro_camp at right
    show keitaro panic2 at right
    with move

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_oh3
    k "O-Oh… Yes, sir?"

    show goro2 talking8 at left
    voice audio.goro_v_yoichi1d
    g "I just want to say a few things to Mr. Yukimura…"

    show yoichi confused3 at center
    voice audio.yoichi_v_confused1
    yi "What’s up, Silverfox?"

    show goro2 talking9 at left
    voice audio.goro_v_amazed1c
    g "I’m pleased to see you are recovering so well from what happened the other day…"

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at center
    show yoichi2 talking2 at center
    voice audio.yoichi_v_conjunction1c
    yi "I owe it to Keitaro and Yoshi. They both helped me see that there was a future beyond Yuki. "

    show goro2 talking6 at left
    voice audio.goro_v_impressed3a
    g "I’m glad to hear that, young man. You really have matured."
    g "I’m sorry that I misunderstood you so much. I should have been more sensitive to how hard you had it growing up."

    show goro2 talking4 at left
    voice audio.goro_v_agree2b
    g "I know how hard it is to lose a loved one. I should have been more sympathetic with you from the beginning… "

    show goro2 talking6 at left
    voice audio.goro_v_amazed1a
    g "But I admire how strong you’ve been this whole time. You really are a model scout in your own way."

    show yoichi2 awkward2 at center
    voice audio.yoichi_v_gratitude1
    yi "T-Thanks… I guess."

    show goro2 talking8 at left
    voice audio.goro_v_ignored1
    g "Ahem. That’s all I wanted to say, so please don’t let me hold you two back any longer-"

    play sound doorknock
    show goro2 surprised2 at left
    voice audio.goro_v_surprised1
    g "Oh…? They’re back already?"

    show goro2_camp at p4_1
    show goro2 surprised2 at p4_1
    show yoichi2_camp at p4_2
    show yoichi2 awkward2 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 worry1 at p4_3
    with move

    show felix_camp at p4_4
    show felix talking4 at p4_4
    with dissolve

    voice audio.felix_v_greeting2b
    f "U-Um, hello…"

    hide keitaro2_camp
    hide keitaro2 surprised1
    show keitaro_camp at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh, Felix! That’s a surprise!"

    hide goro2_camp
    hide goro2 surprised2
    show goro_camp at p4_1
    show goro talking2 at p4_1
    voice audio.goro_v_confused3a
    g "What can I do for you, boy?"

    show felix talking1 at p4_4
    voice audio.felix_v_conjunction2a
    f "Ah, I just wanted to let you know that my father will be coming by the camp today, sir. He just informed me about it a little while ago."

    show goro confused2 at p4_1
    voice audio.goro_v_surprised2
    g "Your father? Are you being picked up early, Felix? We still have another day of camp left, you know."

    show felix awkward1 at p4_4
    voice audio.felix_v_thinking2c
    f "Umm… It’s not like that. My dad is actually just visiting to check out the camp."
    f "I know this is a weird time for him to visit, but I’ve been telling him stories about how much fun I’m having here. "

    show felix talking6 at p4_4
    voice audio.felix_v_thinking1b
    f "I figured it’d be nice to invite him here before the term ends so he can see for himself."

    show felix talking1 at p4_4
    voice audio.felix_v_conjunction2a
    f "I actually asked him to come during the campaign, but he’s usually really busy, and he just recently got the free time to pass by."

    show felix confused2 at p4_4
    voice audio.felix_v_thinking1a
    f "I was wondering if at least one of the scoutmasters could welcome him and give him a tour…"

    show goro talking2 at p4_1
    voice audio.goro_v_agree1b
    g "No problem. I’ll go and tell Yuri and the others to attend to your father."

    show felix talking3 at p4_4
    voice audio.felix_v_gratitude1a
    f "Thank you very much, sir!"

    show goro talking8 at p4_1
    voice audio.goro_v_agree3a
    g "Alright. You boys run along to the mess hall now. I can take it from here."

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide keitaro_camp
    hide keitaro talking2
    hide yoichi2_camp
    hide yoichi2 awkward2
    hide felix_camp
    hide felix talking3
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show goro_camp at center
    show goro confused1 at center
    with move

    voice audio.goro_v_thinking1a
    g "A parental visit, eh? It’s been a while since that happened."
    g "I have to look at his data sheet first so I’ll know how to cater to him properly while we give him a tour…"

    show goro confused1 at center
    voice audio.goro_v_thinking2a
    play sound filecabinet
    g "Hmm… let’s see… Who was that scout again…?"
    g "Ah, Felix Clermont…"

    show goro confused2 at center
    voice audio.goro_v_confused3b
    g "Clermont…?"

    hide goro_camp
    hide goro confused2
    show goro2_camp at center
    show goro2 panic3 at center
    voice audio.goro_v_angry1c
    g "WHAT?!!!" with vpunch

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
    play music summer_beetle loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show yoichi_camp at center
    show yoichi confident2 at center
    show felix_camp at right
    show felix normal1 at right
    voice audio.yoichi_v_hah1
    yi "I’m impressed, Snowball. I thought you’d be too scared to go and talk to Silverfox like that."

    show felix confident1 at right
    voice audio.felix_v_conjunction2a
    f "Well, a few weeks ago I would have been for sure! "
    f "But you really helped me to see that I can’t just be scared of everything. Sometimes I have to do things that I don’t want to."

    show felix talking2 at right
    voice audio.felix_v_yoichi1
    f "I really took your advice to heart, Yoichi! I’m really grateful for all your help!"

    hide yoichi_camp
    hide yoichi confident2
    show yoichi2_camp at center
    show yoichi2 playful3 at center
    voice audio.yoichi_v_annoyed2
    yi "I-It's no big deal, Snowball..."

    show felix talking2 at right
    voice audio.felix_v_conjunction1c
    f "B-By the way, Yoichi… are you alright now? I’m sure you were upset about… well… you know…"

    show yoichi2 talking2 at center
    voice audio.yoichi_v_agree5
    yi "I'll be alright. It's thanks to everyone helping me out, especially Keitaro here."

    show felix grin2 at right
    voice audio.felix_v_impressed3
    f "I'm so glad to hear that! "
    f "We knew we could count on Keitaro, given how well you two get along with each other."

    hide keitaro_camp
    hide keitaro normal1
    show keitaro_camp_blush1 at left
    show keitaro shy2 at left
    voice audio.keitaro_v_aah2
    k "A-Ah, Felix… "

    show yoichi2 confident3 at center
    voice audio.yoichi_v_conjunction1e
    yi "W-Well, he’s not wrong! Keitaro and I are together with those puppies, just like a family!"

    show keitaro shy3 at left
    voice audio.keitaro_v_yoichi6
    k "Yoichi! Don’t say embarrassing stuff too!"

    show felix compassion2 at right
    voice audio.felix_v_iunderstand4
    f "It’s alright, Keitaro! I’m just glad you two are ending the term so happy together~"

    hide keitaro_camp_blush1
    hide keitaro shy3
    show keitaro_camp at left
    show keitaro awkward1 at left
    voice audio.keitaro_v_conjunction1c
    k "AHEM! Anyway, it is a bit strange for your dad to be visiting so late in the term, Felix… Why did he wait till the end?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2a
    f "Well, like I said earlier, I wanted him to come during the campaign, but he was just so busy! "
    f "Older people are always so serious and busy…"

    show yoichi2 confused3 at center
    voice audio.yoichi_v_thinking2
    yi "What does your dad do anyway?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "Well… my dad is an author with his own publishing company."

    show keitaro amazed2 at left
    voice audio.keitaro_v_amazed2
    k "Wow! That’s awesome! I've always admired people who could write!"

    voice audio.yoichi_v_confused1
    yi "So what? Is your dad some super-famous writer? I didn't even know writers could be famous."

    show felix compassion2 at right
    voice audio.felix_v_agree1d
    f "I guess you could say that… He has sold over a million books worldwide and sponsored a lot of other independent authors as well."

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_agree8c1
    yi "Oh, so that explains why you’re so filthy rich."
    yi "Why are you at this run-down camp then? Shouldn’t you be off getting pampered somewhere?"

    show felix talking5 at right
    voice audio.felix_v_conjunction2c
    f "Well… I was always bullied at school for getting special treatment from the teachers, even though I went to an exclusive private school…"
    f "My dad thought it was best to have private tutors come over, so I’ve been taught at home for a really long time."

    show felix talking2 at right
    voice audio.felix_v_thinking1b
    f "I got so used to staying at home that I didn’t even go outside anymore… It made my dad worry so much that he thought he might have been depriving me of any real life as a boy."
    f "That’s when he came across an online article about this place and asked me if I wanted to spend my summer vacation here."

    show felix laugh1 at right
    voice audio.felix_v_laugh1a
    f "I thought trying something new like this may not be so bad, so I agreed to do it."

    show felix talking3 at right
    voice audio.felix_v_but1c
    f "However, I tried to keep my family profile a secret since I didn’t want the same thing that happened to me at school to happen here…"

    show keitaro confused1 at left
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure it’s alright for you to tell us all of this, Felix?"

    show felix compassion1 at right
    voice audio.felix_v_compassion4d
    f "It’s okay. You guys are my friends. Even if you did know, I don’t think it would have changed the way you see me."
    f "I’m just happy to get the same treatment as everyone else and finally feel like a normal person."

    show yoichi2 angry3 at center
    voice audio.yoichi_v_conjunction1a1
    yi "Well, good. It can only be good for you to be treated just like everyone else! Nobody should be super spoiled anyway!"


    f "You’re right, Yoichi… I never had real friends until I met all of you guys… "

    show felix talking1 at right
    voice audio.felix_v_disagree1a
    f "I know I’m not good at socializing… And on top of that I know I was obnoxious at first, complaining about almost everything… "

    show felix thinking1 at right
    voice audio.felix_v_thinking1b
    f "If it were any other people, I knew they would’ve left me right away. In fact, the people who stuck around me back then were only after my money…"

    show felix compassion1 at right
    voice audio.felix_v_but1c
    f "Well… my father’s money…"
    f "But like I said..! Everything is different here! I couldn’t really ask for more."

    show keitaro talking1 at left
    voice audio.keitaro_v_laugh7
    k "I’m so glad that you think that way, Felix! All of us learned a lot from each other here!"

    show felix talking4 at right
    voice audio.felix_v_agree1a
    f "You’re right. That’s why I thought it was necessary for my dad to really see this place for himself! "
    f "He needs to see just how good of an investment Camp Buddy can be!"

    show keitaro confused3 at left
    voice audio.keitaro_v_surprised7
    k "Ehh…? What do you mean, Felix?"

    show felix grin2 at right
    voice audio.felix_v_conjunction2a
    f "Well… When everyone was busy with the fundraising and advertisement campaign, I wanted to help out in any way I could too…"

    show felix talking3 at right
    voice audio.felix_v_thinking1b
    f "I know the campaign was successful, but I still didn’t want to leave the camp without my own contribution…"
    f "I explained the situation to my dad and asked him if he could help out the camp financially…"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at center
    show yoichi talking1 at center
    voice audio.yoichi_v_unsure1
    yi "Seriously?! Your dad’s going to just give away money like that?!"

    show keitaro amazed2 at left
    voice audio.keitaro_v_amazed4
    k "That’s unbelievable, Felix..! Did you tell the scoutmasters about this yet?"

    show felix talking1 at right
    voice audio.felix_v_conjunction2c
    f "I haven’t yet… I didn’t have enough time to explain it fully to Sir Goro before."
    f "That’s why I’m really worried about my dad’s visit. I wanted to impress him enough to persuade him to sponsor the camp."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Oh wow, Felix! This is great news for the scoutmasters! I’m sure they’ll win his approval with flying colors! "

    show felix worry1 at right
    voice audio.felix_v_thinking1b
    f "Let’s just hope we don’t run into any trouble…"
    f "I hope you don’t mind if I see the puppies a little bit later…"

    show yoichi talking1 at center
    voice audio.yoichi_v_agree8c1
    yi "Nah, it’s fine! They’re not going anywhere anyway! "

    show felix talking3 at right
    voice audio.felix_v_gratitude2a
    f "T-Thanks, Yoichi…! "

    hide felix_camp
    hide felix talking3
    with dissolve

    show yoichi talking1 at center
    voice audio.yoichi_v_rush4d
    yi "Let’s go check on those dorks in the mess hall – I doubt they know how to handle the puppies properly."

    show keitaro talking1 at left
    voice audio.keitaro_v_rush2
    k "A-Ah, you’re right..! Let’s go! "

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
    play bgsound birds loop

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal2 at p5_2
    show hunter_camp at p5_3
    show hunter normal2 at p5_3
    show hiro2_camp at p5_4
    show hiro2 normal2 at p5_4
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_greeting2
    n "Oh! There they are!"

    show hiro2 angry5 at p5_4
    voice audio.hiro_v_hmph2
    hi "What took you guys so long?!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_well2
    k "S-Sorry! We actually got caught up with Felix talking to Sir Goro before we could leave the office!"
    k "Where’s Scoutmaster Yoshi?"

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_surprised2
    n "Oh, he was called by Scoutmaster Yuri – apparently, it was something urgent!"

    show hunter talking2 at p5_3
    voice audio.hunter_v_conjunction1b2
    hu "Anyway, why did Felix come to the office? Did he get into some sort of trouble?"

    show keitaro grin1 at p5_1
    voice audio.keitaro_v_disagree3a
    k "Ah, no! Nothing like that. He was just telling Sir Goro that his father was going to visit our camp to check it out before this term ends!"

    show hiro2 confused2 at p5_4
    voice audio.hiro_v_question1
    hi "Huh? Why would he wanna come here all out of the blue?"

    show yoichi playful1 at p5_2
    voice audio.yoichi_v_hah2
    yi "Hah! That guy’s gonna give us tons of dough! "

    show natsumi confused1 at p5_5
    voice audio.natsumi_v_confused3a
    n "Huh? I thought we had plenty of food here… That seems like an odd thing to donate…"

    show hiro2 annoyed2 at p5_4
    voice audio.hiro_v_ugh2
    hi "Dough means money, Natsumi— "

    voice audio.natsumi_v_doubt1
    n "Money..? Why would Felix’s dad do that?"

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p5_2
    show yoichi2 annoyed2 at p5_2
    voice audio.yoichi_v_conjunction1c
    yi "I don’t know. I just heard some big words from him and Keitaro. I didn’t really understand."

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_oh4
    k "O-Oh, Felix told us about his dad planning to invest in Camp Buddy. "

    show natsumi surprised3 at p5_5
    voice audio.natsumi_v_doubt1
    n "Whoa! Really?! Just who is Felix’s dad anyways?"

    show hunter talking3 at p5_3
    voice audio.hunter_v_surprised2
    hu "Oh, Mr. Clermont is one of the best-selling authors around the world. He’s a billionaire."

    show hiro2 panic1 at p5_4
    voice audio.hiro_v_surprised1a
    hi "H-How could you say that with a straight face?! "

    show natsumi surprised3 at p5_5
    voice audio.natsumi_v_question3c
    n "W-What? I never knew…"

    show hiro2 confused1 at p5_4
    voice audio.hiro_v_hunter5
    hi "How did you know about that, Hunter? Did Felix tell you before?"

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at p5_3
    show hunter2 talking2 at p5_3
    voice audio.hunter_v_boastful2
    hu "No. I’ve known about it since I heard Felix’s last name. I’ve read some of his father’s books."

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at p5_5
    show natsumi2 thinking1 at p5_5
    voice audio.natsumi_v_isee2
    n "Now, everything about Felix makes sense…"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_3
    show hunter laugh1 at p5_3
    voice audio.hunter_v_laugh2
    hu "It’s great news that his father is a potential investor, though. If he offers a sponsorship, that would probably help liquidate all the camp’s financial liabilities."

    show yoichi2 sigh1 at p5_2
    voice audio.yoichi_v_sigh1
    yi "There we go again. Spouting business words that only you guys can understand."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_4
    show hiro compassion3 at p5_4
    voice audio.hiro_v_yoichi2
    hi "Heh~ I know, right Wolfboy? Let’s just pretend we understand! Haha!"

    show keitaro laugh2 at p5_1
    voice audio.keitaro_v_laugh1
    k "Hahaha! All Hunter is saying is that we could really use the help Felix’s dad can give if he sees Camp Buddy as a worthwhile investment. "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_happy2a
    n "I’m not sure why Mr. Clermont would think otherwise! Camp Buddy is a great place after all!"

    hide hunter_camp
    hide hunter laugh1
    show hunter2_camp at p5_3
    show hunter2 confused3 at p5_3
    voice audio.hunter_v_suspicious4
    hu "Do the scoutmasters know about this already?"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_disagree3c
    k "I don’t think so. But it shouldn’t be a problem, though! They treat all visitors with the same amount of respect, no matter who they are!"

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_agree3a
    n "That’s right! Mr. Clermont can also see for himself just how friendly and well mannered the campers are!"

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p5_2
    show yoichi excited1 at p5_2
    voice audio.yoichi_v_annoyed1
    yi "Enough of this stupid money talk. Where are my puppies? "

    hide hunter2_camp
    hide hunter2 confused3
    show hunter_camp at p5_3
    show hunter talking1 at p5_3
    voice audio.hunter_v_surprised2
    hu "Oh! They’re sleeping over there, next to the fridge. "

    show natsumi talking2 at p5_5
    voice audio.natsumi_v_unsure2
    n "We tried to let them play earlier, but they just all curled up over there to sleep. They must like how warm it is!"

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_what3
    yi "What?! That’s dangerous! Get them away from there!"

    show hiro laugh2 at p5_4
    voice audio.hiro_v_laugh1
    hi "Haha, relax Yoichi – it’s safe and clean over there! "

    show hunter laugh1 at p5_3
    voice audio.hunter_v_laugh2
    hu "Hehe, Yoichi’s so protective of his puppies~"

    show yoichi annoyed1 at p5_2
    voice audio.yoichi_v_annoyed2
    yi "A-At least put them in a box! There are other ways to warm them up, you know!"
    yi "Sheesh, you dorks would make such awful parents!"

    show yoichi talking1 at p5_2
    voice audio.yoichi_v_keitaro2
    yi "Keitaro! Help me get them to a comfier spot!"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_agree5a
    k "O-Okay..! "

    scene cg black with fade
    k "{i}It seems like everything is going well! I’m so happy to see that Yoichi back on his feet.{/i}"
    k "{i}I can’t believe that the camp term will be ending so soon, though…{/i}"
    k "{i}I’m really going to miss everyone here and the good times we spent together. {/i}"
    k "{i}Oh, and speaking of good times… I should really update my journal! I don’t think I’ll have any other day to write an entry! {/i}"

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
    play music outdoors loop
    play bgsound birds loop

    show yuri_camp at p4_1
    show yuri surprised1 at p4_1
    show goro2_camp at p4_2
    show goro2 amazed2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori surprised1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 surprised1 at p4_4
    voice audio.goro_v_amazed3b
    g "I-I… I can’t believe this! I can’t believe HE is actually going to visit our camp!"

    show yuri angry3 at p4_1
    voice audio.yuri_v_goro1c
    yu "D-Dad! Calm down! Tell us what’s going on first!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "Yeah, sir. I haven’t seen you this excited in a long time."

    show aiden2 annoyed2 at p4_4
    voice audio.aiden_v_sigh3c
    a "Sheesh, Gramps! Is that guy like a supermodel or something?"

    show goro2 angry2 at p4_2
    voice audio.goro_v_confused3c
    g "Weren’t you three listening? Mr. William Clermont will be visiting the camp!"

    show yuri surprised2 at p4_1
    voice audio.yuri_v_fear1
    yu "W-What?! The ‘Sir William Clermont’?!"

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I’m sorry, but I’m not following. Who is this William Clermont?"

    show yuri talking1 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "He’s an award-winning novel author and publisher! And if I’m not mistaken, he’s also one of the top ten wealthiest personalities in the world!"
    yu "My dad is an absolute, die-hard fan of Mr. Clermont!"

    show yuri talking3 at p4_1
    voice audio.yuri_v_conjunction2
    yu "Actually, I have to say, his works are really top-notch! I’ve read most of them from Dad’s collection!"

    show yoshinori confused1 at p4_3
    voice audio.yoshinori_v_worry1b
    yo "Are you sure this is the same person, sir?"

    show goro2 talking6 at p4_2
    voice audio.goro_v_agree4a
    g "I’m definitely sure! I pulled up our records and it seems that Mr. Clermont’s only son is enrolled in this batch!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh! You mean Felix?"

    show goro2 talking3 at p4_2
    voice audio.goro_v_agree6
    g "That’s right!"

    show yuri thinking1 at p4_1
    voice audio.yuri_v_suspicious1
    yu "Hmm… That explains why Felix seems to be new to everything that’s going on around here…"
    yu "I wonder why someone so wealthy would send their only son to such a run-down camp like this, though?"

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "To be fair, the camp had a great reputation up until last year! We’ve been an outstanding model summer camp for the last two decades!"
    yo "I can understand Mr. Clermont entrusting his son to us! But what I’m not sure of is why he would want to visit us."

    show goro2 grin1 at p4_2
    voice audio.goro_v_laugh2
    g "I’m not sure either, but it doesn’t matter! I get to finally meet Mr. Clermont in person!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_thinking1
    yu "Don’t get your hopes up too much, Dad. He’s probably here to visit his son, not the camp."

    show goro2 talking3 at p4_2
    voice audio.goro_v_cocky4
    g "I might actually get him to sign my collection of his books while he’s here! "
    g "I’ve actually just bought and finished his newest work!"

    hide aiden2_camp
    hide aiden2 annoyed2
    show aiden_camp at p4_4
    show aiden compassion5 at p4_4
    voice audio.aiden_v_goro16
    a "Relax, Gramps! "
    a "Now we know where Yuri's obsession over things came from…"

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_laugh2
    yo "I guess you could say that, Aiden."

    show goro2 talking5 at p4_2
    voice audio.goro_v_conjunction1c
    g "Anyway! Let’s make sure the entire camp is spotless and everything is in order before he arrives!"
    g "We have to make sure and impress him!"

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
    play music time_to_get_some_rest loop

    show keitaro_camp_camera at center
    show keitaro smile1 at center

    k "There we go! I’ve finished updating my journal!"

    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)

    k "{i}(I can’t believe that this new journal is almost full as well.){/i}"
    k "{i}(When I first came to Camp Buddy, the only thing on my mind was to make as many great memories as possible.){/i}"
    k "{i}(I wanted to keep those memories forever with the pictures I took and everything I wrote in my journal.){/i}"
    k "{i}(But when my first journal was ruined, I thought the memories I tried to preserve were gone as well.){/i}"
    k "{i}(I was wrong.){/i}"
    k "{i}(Everyone put their heart and soul into making this new journal. It’s proof that all the times we spent together were remembered and always will be.){/i}"
    k "{i}(To think that all of this happened in just the one month I’ve been staying here.){/i}"
    k "{i}(And now that there’s just a day left before the camp ends…){/i}"

    hide cg_fade
    hide fx_newjournal
    with dissolve

    show keitaro relief4 at center
    voice audio.keitaro_v_relief2
    k "Phew…! I guess I’m thinking about this a lot more than I should."

    show keitaro_camp_camera at p4_1
    show keitaro awkward1 at p4_1
    with move

    show goro2_camp at p4_2
    show goro2 talking3 at p4_2
    show william_casual at p4_3
    show william normal1 at p4_3
    show felix_camp at p4_4
    show felix normal1 at p4_4
    with dissolve

    voice audio.goro_v_william1
    g "And here’s one of the lodging cabins for our campers!"
    g "Complete with all basic facilities every camper needs and always well maintained!"

    show william smile1 at p4_3
    voice audio.william_v_amazed1a
    w "Interesting. It seems like everything is in good shape around here."

    show goro2 talking6 at p4_2
    voice audio.goro_v_agree5
    g "Yes, indeed! Ahaha…"

    show felix surprised1 at p4_4
    voice audio.felix_v_keitaro2
    f "Oh, Keitaro! You’re here!"

    show keitaro awkward2 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah..!"

    show felix laugh2 at p4_4
    voice audio.felix_v_dad1d
    f "Dad! I’d like you to meet Keitaro! He’s one of my friends that I told you about!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! It’s nice to meet you, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_keitaro1
    w "Ah, Keitaro! I’ve heard a lot of stories about you."

    show felix talking3 at p4_4
    voice audio.felix_v_conjunction3d1
    f "Keitaro here is like a leader among us! I can safely say that, if it weren’t for him, I wouldn’t be so close with everyone else!"

    show keitaro panic1 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah, Felix. It’s not like that, really..."

    show felix laugh1 at p4_4
    voice audio.felix_v_dad1a1
    f "I really want to be like Keitaro, Dad! He listens to everyone’s opinions and always tries to understand his fellow campers!"

    hide goro2_camp
    hide goro2 talking6
    show goro_camp at p4_2
    show goro talking3 at p4_2
    voice audio.goro_v_agree6
    g "I can’t help but agree with you, Felix. Keitaro here is a shining example of the spirit of this camp."

    show william talking3 at p4_3
    voice audio.william_v_agree1a
    w "I can see that. I’ve never seen my son introduce someone with such confidence."
    w "Keitaro, please accept my personal gratitude for being a true friend to my son."

    hide keitaro_camp_camera
    hide keitaro panic1
    show keitaro2_camp_camera at p4_1
    show keitaro2 shy1 at p4_1
    voice audio.keitaro_v_aah3
    k "A-Aah… You’re welcome, sir. But really, I can’t take all the credit."

    show keitaro2 laugh2 at p4_1
    k "Here at Camp Buddy, we all work together, scoutmasters and scouts alike."

    show william laugh2 at p4_3
    voice audio.william_v_laugh2
    w "Hahaha! I admire your humility!"
    w "But if you’d pardon the shift in topic, I can’t help but notice that book you’re carrying, Keitaro."

    hide keitaro2_camp_camera
    hide keitaro2 laugh2
    show keitaro_camp_camera at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! It’s my journal, Mr. Clermont! "

    show william excited2 at p4_3
    voice audio.william_v_thinking2b
    w "A journal, you say? I see we may have an aspiring writer here then."

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh4
    k "It’s nowhere near as good as your professional works, Mr. Clermont! I usually just write about all the memories I’ve shared with everyone here in Camp Buddy!"
    k "I get a little help from all my friends too whenever I update my journal! So it’s really a team effort!"

    show felix excited1 at p4_4
    voice audio.felix_v_dad1b
    f "Dad! Keitaro here is quite the photographer as well! "

    show william talking3 at p4_3
    voice audio.william_v_isee1b
    w "Oh really? That explains that camera then."

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! It’s a little hobby of mine, and I use some of the pictures I take to decorate my journal like a scrapbook!"
    k "This journal was actually a welcoming gift from the scoutmasters too!"

    show william talking4 at p4_3
    voice audio.william_v_impressed1a
    w "Impressive. I didn’t know how nurturing you were of your scouts’ creativity here, Mr. Nomoru!"

    show goro confident2 at p4_2
    voice audio.goro_v_conjunction4a
    g "It’s not just creativity, Mr. Clermont! We let our campers engage in activities that fit all their interests in order for them to excel at what they are most passionate about!"

    show william talking2 at p4_3
    voice audio.william_v_isee1a
    w "I see!"
    w "I know it’s your personal article, Keitaro. But may I take a peek?"

    voice audio.keitaro_v_sure1
    k "Sure thing, Mr. Clermont! You’re just in time, since I finished updating it before you guys entered!"
    k "*hands over the journal*"

    show william_casual at p4_2
    show william normal1 at p4_2
    show goro_camp at p4_3
    show goro confident2 at p4_3
    with move

    play sound pageflip
    w "..."

    play sound pageflip
    show william smile1 at p4_2
    voice audio.william_v_thinking1a
    w "Mmmhhhmm…"

    play sound pageflip
    show william talking1 at p4_2
    voice audio.william_v_happy1a
    w "Very interesting."

    play sound pageflip
    show william normal2 at p4_2
    w "..."
    w "......"
    w "........."

    show goro talking3 at p4_3
    voice audio.goro_v_william2
    g "U-Umm… Mr. Clermont…? We can continue the tour now…"

    show william talking3 at p4_2
    voice audio.william_v_wait1a
    w "Hold on."

    play sound pageflip
    show william smile2 at p4_2
    w "..."

    play sound pageflip
    show william laugh2 at p4_2
    voice audio.william_v_laugh2
    w "Hahaha…"

    show william normal2 at p4_2
    w "..."

    show william_casual at p4_3
    show william normal2 at p4_3
    show goro_camp at p4_2
    show goro talking2 at p4_2
    with move

    voice audio.goro_v_calling3
    g "Hey… Mr. Clermont seems to be enjoying your journal… Just what did you write in there…?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p4_1
    show keitaro2 thinking1 at p4_1
    voice audio.keitaro_v_thinking2
    k "U-Umm… Well—"

    show william laugh1 at p4_3
    voice audio.william_v_laugh3
    w "Haha! You’re quite a passionate writer, Keitaro!"
    w "I enjoyed the stories you put in your journal! They give off that innocent, boyhood expression that I feel is lacking in my own books."

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p4_1
    show keitaro amazed1 at p4_1
    voice audio.keitaro_v_amazed1
    k "Wow! It’s an honor to hear that from you, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_impressed1a
    w "You and your friends have done well!"
    w "Ah, I really wish that I could just sit back and read what you’ve cooked up in this little book of yours!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_compassion9
    k "Oh I don’t really mind, Mr. Clermont! You can borrow it if you like!"
    k "I won’t be adding any entries for the rest of the day, anyway!"

    show william excited1 at p4_3
    voice audio.william_v_amazed1a
    w "Oh, splendid! You truly are one interesting boy!"

    voice audio.william_v_goro1
    w "Mr. Nomoru, is it possible that you escort me to a quarter where I can just enjoy this book with a nice cup of tea by my side?"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking5 at p4_2
    voice audio.goro_v_william1
    g "But Mr. Clermont, the tour isn’t finished yet…!"

    show william laugh1 at p4_3
    voice audio.william_v_laugh1
    w "Hahaha! It’s quite alright. I’ve seen enough!"

    voice audio.william_v_keitaro1
    w "Keitaro, I will return your journal as soon as I finish reading it! Thank you very much again for lending it to me!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_response1
    k "You’re welcome, Mr. Clermont!"

    show william talking3 at p4_3
    voice audio.william_v_goodbye1a
    w "Now, if you’ll excuse us."

    show goro2 talking4 at p4_2
    voice audio.goro_v_agree3a
    g "This way, please."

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

    scene bg_office_night_lightson with fade
    $ location = location_office
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show yuri_camp at p4_1
    show yuri worry4 at p4_1
    show goro_camp at p4_2
    show goro sad1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4
    voice audio.yuri_v_worry1
    yu "What happened, Dad? Why do you look so down?"

    show goro sigh1 at p4_2
    voice audio.goro_v_sigh3
    g "*sigh* I’m just thinking about my tour with Mr. Clermont."

    show yuri confused2 at p4_1
    voice audio.yuri_v_thinking1
    yu "Oh, how did it go?"

    show goro sad4 at p4_2
    voice audio.goro_v_thinking2a
    g "I-It went alright… He just stopped halfway through the tour."

    show yuri confused3 at p4_1
    voice audio.yuri_v_question2
    yu "Huh…? What happened?"

    show goro talking1 at p4_2
    voice audio.goro_v_conjunction4a
    g "Well… I was just showing him around the camp the whole day. It was uneventful until we arrived at Cabin One."
    g "We met Keitaro inside, and he was holding his journal. Mr. Clermont was intrigued and asked Keitaro if he could borrow it for a while. "

    show goro confused1 at p4_2

    g "He then halted the tour just to rest and read Keitaro’s journal with some tea."

    show yoshinori confused3 at p4_3
    voice audio.yoshinori_v_disagree2
    yo "What’s wrong with that, sir? It sounds like it went well to me."

    show goro sad4 at p4_2
    voice audio.goro_v_conjunction4c
    g "I’m just afraid that I might have overworked him or something…"

    show yuri talking2 at p4_1
    voice audio.yuri_v_counsel3a
    yu "Dad, I think you’re being too paranoid about it! I’m sure he just really enjoyed Keitaro’s journal!"

    show aiden2 playful4 at p4_4
    voice audio.aiden_v_scheming2
    a "Or maybe he read something inappropriate! Like the time where Taiga snapped a photo of your butt!"

    hide goro_camp
    hide goro sad4
    show goro2_camp at p4_2
    show goro2 surprised3 at p4_2
    g "...!"

    show yuri angry2 at p4_1
    voice audio.yuri_v_annoyed2
    yu "Aiden! You’re not helping!"

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_sir1a2
    yo "Let’s not worry about it too much, sir. Maybe he’s tired, just like you said. He’s a pretty busy man after all."

    show yuri talking1 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yoshi’s right! And you’ve had a long day too!"
    yu "So, why don’t you go and get some sleep, Dad? We still have huge plans for the campers tomorrow after all!"

    hide goro2_camp
    hide goro2 surprised3
    show goro_camp at p4_2
    show goro sigh2 at p4_2
    voice audio.goro_v_sigh3
    g "*sigh* Maybe I should send him an email apologizing at lea-"

    show goro_camp at p10_10
    show goro sigh2 at p10_10
    show yuri_camp at p10_10
    show yuri angry1 at p10_10
    with move

    hide goro_camp
    hide goro sigh2
    with moveoutright

    voice audio.yuri_v_insult3
    yu "Sleeeeeeeep."

    show yuri_camp at left
    show yuri angry1 at left
    show yoshinori_camp at center
    show yoshinori talking5 at center
    show aiden2_camp at right
    show aiden2 playful2 at right
    with move

    voice audio.aiden_v_scheming1
    a "Hehe~ Your dad is a total fanboy of this Clermont guy, eh?"
    a "I guess it runs in the blood!"

    show yuri angry6 at left
    voice audio.yuri_v_fear1
    yu "You’re making it sound like it’s a bad thing, Aiden! Hmph!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, let’s all get some rest as well. We have to be ready tomorrow for our final activity with the scouts!"

    hide aiden2_camp
    hide aiden2 playful2
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_agree5f
    a "Yeah, you’re right! I’m already beat from cleaning the entire place for that Clermont guy!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    show yuri_camp at center
    show yuri talking5 at center
    with move

    voice audio.yuri_v_conjunction5a
    yu "Well, I should close up this place before I head out—"

    play sound phone
    show yuri confused2 at center
    voice audio.yuri_v_surprised1b
    yu "Oh, who could that be…?"

    show yuri talking2 at center
    voice audio.yuri_v_surprised1a
    yu "E-Eh?! Mr. Clermont?!"

    show yuri talking1 at center
    voice audio.yuri_v_yessir1a
    yu "Y-Yes! I’ll go get my dad right away!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day34_yoichipe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
