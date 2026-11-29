label day19_natsumi:
    $ day = timeline_day19
    $ day_num = "Day 19"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Hmm…"

    show natsumi2_sleep at right2
    show natsumi2 thinking1 at right2
    with move

    show hunter_sleep at left2
    show hunter surprised1 at left2
    with dissolve

    voice audio.hunter_v_surprised1
    hu "Oh? Awake already, Natsumi…?"

    show natsumi2 talking2 at right2
    voice audio.natsumi_v_agree8c
    n "Yeah, I’m trying to figure out what I can from the picture we got last night."

    show hunter_sleep at left
    show hunter normal1 at left
    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    with move

    show hiro2_sleep at right
    show hiro2 tired2 at right
    with dissolve

    voice audio.hiro_v_yawn1d
    hi "*yawn* You guys are up early… "

    hide hiro2_sleep
    hide hiro2 tired2
    show hiro_sleep at right
    show hiro confused2 at right
    voice audio.hiro_v_thinking3a
    hi "Got any new info from the picture?"

    show hunter_sleep at p4_1
    show hunter normal1 at p4_1
    show natsumi2_sleep at p4_2
    show natsumi2 thinking1 at p4_2
    show hiro_sleep at p4_3
    show hiro annoyed2 at p4_3
    with move

    show yoichi_sleep at p4_4
    show yoichi angry1 at p4_4
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Would you nerds keep it down?! I’m trying to sleep!"

    show hiro angry3 at p4_3
    voice audio.hiro_v_shush1
    hi "Ssssh! You keep it down, Wolfboy! We might wake Keitaro up!"

    show hunter talking2 at p4_1
    voice audio.hunter_v_conjunction4b1
    hu "Well, knowing Keitaro, he’ll probably sleep through whatever we can discuss… "

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p4_2
    show natsumi compassion1 at p4_2
    voice audio.natsumi_v_agree8d
    n "Yeah… Keitaro’s quite the heavy sleeper."

    show hiro confused1 at p4_3
    voice audio.hiro_v_conjunction2a
    hi "But like I was saying, did you guys find anything on the photo?"

    show natsumi thinking1 at p4_2
    voice audio.natsumi_v_conjunction2
    n "Actually, I found-"

    show yoichi_sleep at p4_2
    show yoichi angry1 at p4_2
    with move

    show yoichi_sleep at p4_4
    show yoichi annoyed3 at p4_4
    with move

    voice audio.yoichi_v_apology2
    yi "Gimme that!"

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "Pfff… That old man sure has a lot of hair everywhere."

    show hiro angry1 at p4_3
    voice audio.hiro_v_hey2
    hi "Hey! You’re not helping at all, Wolfboy!"

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_hiro2
    yi "Calm your balls, Torch-head, I’m just trying to look for clues here! "
    yi "Like these numbers at the back that took me like two seconds to see."

    show natsumi thinking2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "I was just about to get to that before you interrupted me, Yoichi…"
    n "There isn’t much for clues on the front, but the numbers at the back do show the exact date and time of when it was taken."

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_doubt3
    n "Maybe they can be of some help."

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p4_1
    show hunter2 normal1 at p4_1
    voice audio.hunter_v_thinking1
    hu "Hmm… So, it looks like it was taken at exactly 7:03 in the morning… "

    show yoichi confused3 at p4_4
    voice audio.yoichi_v_what1
    yi "What? We already know it happened in the morning! How is this any help?!"

    show natsumi thinking1 at p4_2
    voice audio.natsumi_v_thinking3a
    n "It had to be useful somehow. We know exactly when and where it happened now after all. "

    show hunter2 talking1 at p4_1
    voice audio.hunter_v_surprised1
    hu "Oh, do you have something in mind, Natsumi?"

    hide natsumi_sleep
    hide natsumi thinking1
    show natsumi2_sleep at p4_2
    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_unsure1
    n "Well… I was thinking… Maybe we can ask around and find out what the other campers were doing at that time?"
    n "If we check in with everyone, I’m sure we’ll find someone who saw Taiga with the camera in the morning."

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p4_2
    show natsumi talking1 at p4_2
    voice audio.natsumi_v_theresmore2
    n "We can arrange everyone's stories into a time frame and then can crack the case from there!"

    show yoichi confused3 at p4_4
    voice audio.yoichi_v_confused1
    yi "You mean you guys are gonna be walking around the camp, harassing everyone with a bunch of questions from yesterday?"

    show yoichi_sleep at p5_5
    show yoichi talking3 at p5_5
    with move

    voice audio.yoichi_v_goodbye3
    yi "Count me out – I’m going back to sleep. Catch you nerds later."

    show hiro_sleep at p5_4
    show hiro annoyed4 at p5_4
    with move

    voice audio.hiro_v_disagree1
    hi "Oh no, you don’t! You’re coming with us!"

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_hey2
    yi "H-Hey! Let go of me!"

    show hiro angry3 at p5_4
    voice audio.hiro_v_yoichi1
    hi "You’re helping us out whether you like it or not, Wolfboy!"

    show hiro grin1 at p5_4
    voice audio.hiro_v_muchfun1
    hi "Besides, don’t you think it sounds fun!? We get to go around investigating and stuff!"

    show hiro excited1 at p5_4
    hi "It’s kinda like one of those mystery movies! You know, Gaymes Bond!"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_insult2
    yi "Stupid! He’s a spy, not a detective."

    show hiro angry1 at p5_4
    voice audio.hiro_v_nah2
    hi "Whatever! "

    show hiro_sleep at p4_3
    show hiro normal1 at p4_3
    show yoichi_sleep at p4_4
    show yoichi normal1 at p4_4
    with move

    show hunter2 confused3 at p4_1
    voice audio.hunter_v_unsure5
    hu "Don’t you guys think it would cause a fuss if we just went around asking everyone about the photo incident?"

    show hiro confused1 at p4_3
    voice audio.hiro_v_question1
    hi "Everyone already knows Keitaro’s getting expelled… It’s probably okay for people to see we're doing something to stop it."

    show hunter2 confused1 at p4_1
    voice audio.hunter_v_thinking4
    hu "I guess you’re right… But are we going to ask the scoutmasters too?"

    hide natsumi_sleep
    hide natsumi thinking2
    show natsumi2_sleep at p4_2
    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_unsure1c
    n "W-Well, I think it’s important to ask everyone who might have been involved… And that might just include the scoutmasters."
    n "They might not agree with what we're doing, but we need all the info we can get."

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "Hah! Guess that ‘Good Noodle’ badge of yours doesn’t mean too much now, huh Mr. Perfect? "

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p4_2
    show natsumi talking2 at p4_2
    voice audio.natsumi_v_conjunction8a
    n "We’re Keitaro’s best shot at staying here in camp. That’s more important than anything else right now."

    hide hunter2_sleep
    hide hunter2 confused1
    show hunter_sleep at p4_1
    show hunter sigh1 at p4_1
    voice audio.hunter_v_sigh2
    hu "I sure hope we can find some proof before he wakes up, though."
    hu "We better go now if we're gonna ask everybody we need to about that photo. "

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree3a
    n "That’s right. Let’s go, guys."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show yoichi_camp at p4_4
    show yoichi annoyed4 at p4_4
    voice audio.yoichi_v_sigh3
    yi "*sigh* Are we really doing this lame interview thing?"

    show hunter talking1 at p4_2
    voice audio.hunter_v_confident3
    hu "We have to, Yoichi. It’s the only chance we have to gather leads and prove that Keitaro was framed."

    show natsumi smile2 at p4_1
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, though. We won’t be going around and pointing fingers! We can ask people casually, so we don’t raise any suspicion!"

    show hiro angry1 at p4_3
    voice audio.hiro_v_ugh2
    hi "Psh! Just ignore Wolfboy, guys!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_natsumi1
    hi "Natsumi, where do we go first?"

    jump day19_investigationnatsumi

label day19_kitchennatsumi:
    $ working = True
    $ inv_aiden = True
    $ inv_left -= 1
    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking3a
    n "Hmm… Why don’t we go and ask Sir Aiden?"
    n "He usually wakes up the same time as Scoutmaster Yoshi. He must know something about what happened that morning!"

    show hiro talking1 at p4_3
    voice audio.hiro_v_agree1
    hi "Oh, yeah! Maybe he even saw whoever did it!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree5a
    n "If that’s the case, then we should head to the mess hall. "

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree2a
    hi "Yup! He’s probably working in the kitchen right now."

    voice audio.hiro_v_rush3
    hi "Come on, guys! Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro_camp at p5_3
    show hiro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 smile2 at p5_5
    voice audio.aiden_v_impressed3a
    a "Oh! Look what we have here~"
    a "You boys hungry?"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p5_3
    show hiro2 smile2 at p5_3
    voice audio.hiro_v_disagree2
    hi "Not really, bro! We just wanted to ask you some questions."

    show aiden2 confused2 at p5_5
    voice audio.aiden_v_confused1a
    a "Questions? About what?"

    show hiro2 confused1 at p5_3
    voice audio.hiro_v_thinking1
    hi "It’s actually about what happened back at the beach. "

    show aiden2 surprised1 at p5_5
    voice audio.aiden_v_surprised3a
    a "Yikes! You mean all that drama yesterday? That was a heck of a scene back there, wasn’t it?"
    a "I haven’t seen Gramps that mad in a long time! "

    hide aiden2_apron2
    hide aiden2 surprised1
    show aiden_apron2 at p5_5
    show aiden thinking1 at p5_5
    voice audio.aiden_v_conjunction1b
    a "Anyways, what is it you wanted to ask me about?"

    show hiro2 talking1 at p5_3
    voice audio.hiro_v_conjunction2c
    hi "Well… We wanted to know if you noticed anything weird in the morning before that incident happened… "
    hi "Specifically around 7:00 AM."

    hide aiden_apron2
    hide aiden thinking1
    show aiden2_apron2 at p5_5
    show aiden2 thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Hmm… That’s a pretty specific question."
    a "I was probably just making breakfast around then…"

    show aiden2 confused1 at p5_5
    voice audio.aiden_v_suspicious1
    a "Why did you want to ask about that, anyway?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_3
    show hiro talking1 at p5_3
    voice audio.hiro_v_thinking1
    hi "I-It’s just that… we really think that Keitaro was framed! Somebody else took the picture and is trying to blame Keitaro for it!"

    show aiden2 surprised2 at p5_5
    voice audio.aiden_v_surprised2b
    a "Oh, so that’s what’s going on here! "
    a "You guys are having a little investigation, huh?"

    show hiro sad1 at p5_3
    voice audio.hiro_v_aiden9
    hi "We really don’t want Keitaro to leave the camp like this!"

    show aiden2 compassion2 at p5_5
    voice audio.aiden_v_sad1
    a "Aww~ Don’t worry, boys! Your big bro Aiden is on your side! I knew from the start that Keitaro would never do something like that! "
    a "But, as much as I want to defend him from Gramps, I don’t have any proof either, you guys."

    hide aiden2_apron2
    hide aiden2 compassion2
    show aiden_apron2 at p5_5
    show aiden thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Getting that old man to stop one of his tirades isn’t exactly easy."
    a "He’s probably in the middle of his midlife crisis, anyways!"

    show natsumi awkward1 at p5_1
    voice audio.natsumi_v_aiden1
    n "S-Sir Aiden!"

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "HAH! Buttcheeks has a point though – the old man really doesn’t know how to relax!"

    show aiden grin2 at p5_5
    voice audio.aiden_v_compassion2a
    a "Don’t worry, Natsumi! I’m just kidding around!"

    voice audio.aiden_v_conjunction1a
    a "Anyway, how do you all plan to sort this mess out?"

    hide hiro_camp
    hide hiro sad1
    show hiro2_camp at p5_3
    show hiro2 talking1 at p5_3
    voice audio.hiro_v_conjunction2a
    hi "Well... we’re trying to go around the camp, asking anyone who might have seen something."
    hi "I’m sure we’ll figure things out once we’ve gathered enough clues!"
    hi "That’s why we wanted to ask you what you saw that morning!"

    show aiden talking5 at p5_5
    voice audio.aiden_v_agree3d
    a "Oh. Alright… "

    hide aiden_apron2
    hide aiden talking5
    show aiden2_apron2 at p5_5
    show aiden2 thinking1 at p5_5
    voice audio.aiden_v_thinking1
    a "Hmm… Let me see if I can still remember anything…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_day sepia with dissolve
    play music beachside_day loop

    show yoshinori_naked sepia at left2
    show yoshinoria surprised1 sepia at left2
    show aiden2_naked sepia at right2
    show aiden2a tired1 sepia at right2
    voice audio.yoshinori_v_aiden1
    yo "Aiden, wake up. We still need to prepare breakfast for the campers."

    show aiden2a talking4 sepia at right2
    voice audio.aiden_v_sigh4a
    a "Hnghh… Five more minutes, Yoshi…"

    hide yoshinori_naked sepia
    hide yoshinoria surprised1 sepia
    show yoshinori2_naked sepia at left2
    show yoshinori2a talking2 sepia at left2
    voice audio.yoshinori_v_surprised3a
    yo "It’s 7:00 AM! You’re already late!"

    show aiden2a surprised3 sepia at right2
    voice audio.aiden_v_surprised1a
    a "S-Seven what…?"
    a "7:00 AM?!"

    show aiden2a surprised5 sepia at right2
    voice audio.aiden_v_woah1
    a "Woahh! We’re already late for today’s breakfast! Gramps is gonna be so mad about this!"

    hide yoshinori2_naked sepia
    hide yoshinori2a talking2 sepia
    show yoshinori_naked sepia at left2
    show yoshinoria sad2 sepia at left2
    voice audio.yoshinori_v_apology1
    yo "I’m sorry… This is probably my fault for not letting you get enough sleep last night."

    show aiden2a smile2 sepia at right2
    voice audio.aiden_v_compassion1a
    a "Hehe, it’s alright."
    a "I’ll be off now!"

    show yoshinoria talking2 sepia at left2
    voice audio.yoshinori_v_surprised1a
    yo "W-Wait! Put some clothes on at least!"

    show aiden2a compassion4 sepia at right2
    voice audio.aiden_v_oops1c
    a "Whoops! "

    show cg_blur
    show natsumi_camp at p5_1
    show natsumi awkward1 at p5_1
    show hunter2_camp at p5_2
    show hunter2 awkward1 at p5_2
    show hiro2_camp at p5_3
    show hiro2 awkward1 at p5_3
    show yoichi_camp at p5_4
    show yoichi surprised1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 smile2 at p5_5
    with dissolve

    voice audio.yoichi_v_doubt1
    yi "What the heck, Buttcheeks? Are you sure this story has anything to do with what we’re asking you about?!"

    show hunter2 shy2 at p5_2
    voice audio.hunter_v_really1
    hu "A-And you slept naked… beside Scoutmaster Yoshi?"

    hide aiden2_apron2
    hide aiden2 smile2
    show aiden_apron2 at p5_5
    show aiden annoyed3 at p5_5
    voice audio.aiden_v_angry1
    a "Hey! I worked really ‘hard’ the night before that! It was too hot to wear anything in that tent!"

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_whatever3
    yi "Whatever! Will you just hurry up with your story?"

    show aiden laugh2 at p5_5
    voice audio.aiden_v_conjunction1b
    a "Oh, right! Haha! Now going back to that morning…"

    hide natsumi_camp
    hide natsumi awkward1
    hide hunter2_camp
    hide hunter2 shy2
    hide hiro2_camp
    hide hiro2 awkward1
    hide yoichi2_camp
    hide yoichi2 annoyed2
    hide aiden_apron2
    hide aiden laugh2
    hide cg_blur
    with dissolve

    scene bg_beach_day_tent sepia with dissolve
    show aiden_apron2 sepia at right2
    show aidena thinking1 sepia at right2
    show yoshinoria_camp sepia at left2
    show yoshinoria confident1 sepia at left2
    a "{i}(As soon as Yoshi and I were prepped, we headed straight to the campfire site.){/i}"

    voice audio.aiden_v_thinking1
    a "Hmm… The campfire has already burned out. We’re gonna need some fresh firewood before I can get started with cooking!"

    voice audio.yoshinori_v_compassion2a
    yo "Oh, I chopped some extra pieces yesterday – I’ll go get them for you!"

    show aidena smile2 sepia at right2
    voice audio.aiden_v_agree2b
    a "Sure, Yoshi! Thanks for the help!"

    hide yoshinoria_camp sepia
    hide yoshinoria confident1 sepia
    with dissolve

    show aiden_apron2 sepia at center
    show aidena grin1 sepia at center
    with move

    voice audio.aiden_v_agree3m
    a "Alright, I should start prepping the ingredients while I’m at it."

    show taiga2_sleep sepia at right2
    show taiga2a shy1 sepia at right2
    with moveinright

    show aiden_apron2 sepia at left2
    show aidena surprised5 sepia at left2
    with move

    voice audio.aiden_v_taiga1
    a "Whoa, Taiga! Slow down! You’re up early! What’s up?"

    show taiga2a shy2 sepia at right2
    voice audio.taiga2_v_thinking1d
    t "Oh… Ummm… "

    hide aiden_apron2 sepia
    hide aidena surprised5 sepia
    show aiden2_apron2 sepia at left2
    show aiden2a confused1 sepia at left2
    voice audio.aiden_v_worry1b
    a "Is there anything I can help you with?"

    show taiga2a thinking1 sepia at right2
    voice audio.taiga_v_i1
    t "I, uh... just wanted to know when breakfast would be ready! "

    show taiga2a compassion6 sepia at right2
    voice audio.taiga_v_agree1b
    t "Yeah, that's it!"
    t "Is it soon? I'm super hungry!"

    show aiden2a worry2 sepia at left2
    voice audio.aiden_v_apology2
    a "Oh, sorry buddy. I’m still prepping the ingredients!"

    show aiden2a smile2 sepia at left2
    a "It’ll be done soon, though!"

    show aiden2a talking1 sepia at left2
    voice audio.aiden_v_idea1
    a "Why don't you go ahead and wake everyone up?"
    a "I should be done by then!"

    show taiga2a talking5 sepia at right2
    voice audio.taiga_v_agree2b
    t "R-Right…! Sure! Thanks!"

    hide taiga2_sleep sepia
    hide taiga2a talking5 sepia
    with dissolve

    show aiden2_apron2 sepia at center
    show aiden2a thinking4 sepia at center
    with move

    voice audio.aiden_v_thinking1
    a "Hmm... He seems to be in a hurry."

    show aiden2a grin2 sepia at center
    voice audio.aiden_v_conjunction2a
    a "I guess he’s probably really hungry."
    a "I should get some breakfast prepped quick!"

    show aiden2a confused2 sepia at center
    voice audio.aiden_v_confused1a
    a "E-Eh…? What’s that…?"

    show aiden2_apron2 sepia at p5_5
    show aiden2a confused2 sepia at p5_5
    with move

    hide aiden2_apron2 sepia
    hide aiden2a grin2 sepia
    show aiden_apron2 sepia at p5_5
    show aidena surprised4 sepia at p5_5
    voice audio.aiden_v_thinking2
    a "A bag…?"
    a "What’s this doing out here…? "

    show aidena normal1 sepia at p5_5
    voice audio.aiden_v_conjunction2b
    a "Oh, well. I guess I should just give it to Yoshi to find out who it belongs to."
    a "Someone must’ve left it outside by mistake."

    show yoshinoria_camp sepia at left2
    show yoshinoria talking1 sepia at left2
    with dissolve

    voice audio.yoshinori_v_aiden4
    yo "Hey, Aiden. Here’s the firewood you needed."

    show aiden_apron2 sepia at right2
    show aidena smile2 sepia at right2
    with move

    voice audio.aiden_v_gratitude1
    a "Oh thanks, Yoshi!"

    voice audio.aiden_v_conjunction1b
    a "By the way, Yoshi! Someone left this bag out here… I’m not sure who it belongs to though!"

    show yoshinoria thinking1 sepia at left2
    voice audio.yoshinori_v_thinking1
    yo "That’s weird… I didn’t see this here last night when I checked on everyone…"

    show aidena grin1 sepia at right2
    voice audio.aiden_v_request1
    a "Either way, can you take care of it? I’m sure someone will be looking for it sooner or later."

    show yoshinoria talking3 sepia at left2
    voice audio.yoshinori_v_compassion2a
    yo "Sure thing, Aiden! I was about to do some morning patrol work too!"

    voice audio.aiden_v_confident2
    a "Alright! I’ll just call everyone when it’s time for breakfast!"

    show yoshinoria talking1 sepia at left2
    voice audio.yoshinori_v_agree6a
    yo "Got it!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_kitchen_day with dissolve
    play music warm_touch loop

    show natsumi_camp at p5_1
    show natsumi thinking1 at p5_1
    show hunter2_camp at p5_2
    show hunter2 thinking1 at p5_2
    show hiro2_camp at p5_3
    show hiro2 confused1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show aiden2_apron2 at p5_5
    show aiden2 thinking4 at p5_5
    voice audio.aiden_v_conjunction2b
    a "And that’s about it…"
    a "I really don’t know what happened after that since I was already focused on cooking breakfast."

    show hiro2 confused2 at p5_3
    voice audio.hiro_v_thinking3a
    hi "The bag that you found, Bro-Aiden. Was Taiga the one holding it?"

    show aiden2 thinking3 at p5_5
    voice audio.aiden_v_disagree2
    a "I don’t think so… He wasn’t carrying anything as far as I remember!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_2
    show hunter confused3 at p5_2
    voice audio.hunter_v_thinking1
    hu "Taiga seemed pretty strange in Sir Aiden’s story…"

    show yoichi angry3 at p5_4
    voice audio.yoichi_v_agree5
    yi "Yeah, but it doesn’t prove anything! This is going nowhere!"

    show natsumi angry2 at p5_1
    voice audio.natsumi_v_comeon2
    n "Don’t think like that, Yoichi! I’m sure we’ll be able to figure this out!"

    show aiden2 sad4 at p5_5
    voice audio.aiden_v_apology2
    a "I’m sorry I couldn’t give you the answers you needed… That’s really everything I can remember…"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p5_3
    show hiro compassion3 at p5_3
    voice audio.hiro_v_relief1
    hi "Ah! Don’t worry, Bro-Aiden! We’re lucky enough to have you as a witness!"
    hi "I’m sure this is part of the big puzzle we’re trying to solve!"

    hide aiden2_apron2
    hide aiden2 sad4
    show aiden_apron2 at p5_5
    show aiden talking1 at p5_5
    voice audio.aiden_v_agree3b
    a "Alright! If you boys don’t mind then, I’ll get back to work!"

    show hiro smile2 at p5_3
    voice audio.hiro_v_gratitude2
    hi "Ah, that’s right..! Thanks for giving us your time, bro! See you later then!"

    show aiden grin1 at p5_5
    voice audio.aiden_v_goodbye1
    a "Good luck with your investigation! Seeya!"

    hide aiden_apron2
    hide aiden grin1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    show hunter_camp at p4_2
    show hunter confused3 at p4_2
    show hiro_camp at p4_3
    show hiro smile2 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry3 at p4_4
    with move

    jump day19_afterinvnatsumi

label day19_messhallnatsumi:
    $ working = True
    $ inv_edlee = True
    $ inv_left -= 1
    hide natsumi_camp
    hide natsumi smile2
    hide natsumi talking1
    hide natsumi agree1
    show natsumi2_camp at p4_1
    show natsumi2 thinking2 at p4_1
    voice audio.natsumi_v_thinking1
    n "How about we check the mess hall? I’m sure everyone’s still having breakfast there!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree1
    hi "That makes sense! There’s gotta be someone there who can help us! "

    show natsumi2 talking1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Alright, let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show hiro_camp at p4_3
    show hiro craving1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    voice audio.hiro_v_hungry1
    hi "Hngh… I’m already getting hungry just from smelling the food..."

    show natsumi annoyed1 at p4_1
    voice audio.natsumi_v_hiro5
    n "Hiro, let’s not forget why we came here in the first place, alright?"

    show hiro awkward2 at p4_3
    voice audio.hiro_v_playful1b
    hi "Oh yeah! Right!"

    show natsumi_camp at p8_5a
    show natsumi normal1 at p8_5a
    show hunter_camp at p8_6a
    show hunter normal1 at p8_6a
    show hiro_camp at p8_7a
    show hiro awkward2 at p8_7a
    show yoichi_camp at p8_8a
    show yoichi normal1 at p8_8a
    with move

    show lee_camp at p8_1a
    show lee normal2 at p8_1a
    show eduard_camp at p8_2a
    show eduard normal1 at p8_2a
    with dissolve

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p8_8a
    show yoichi2 playful1 at p8_8a
    voice audio.yoichi_v_hah1
    yi "I think we found our targets! Look at those two dunderheads over there!"
    yi "Those two are always hanging around our suspect."
    yi "If anyone’s gonna know what that twerp’s been up to, it’s them, right?"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p8_6a
    show hunter2 thinking2 at p8_6a
    voice audio.hunter_v_doubt2
    hu "Ummm… Wouldn’t that be a bad idea…?"
    hu "I mean… they’re Taiga’s closest friends. I’m not sure if we can even get any information from them that would get Taiga in trouble."

    show hiro talking1 at p8_7a
    voice audio.hiro_v_agree4c
    hi "Yeah! I bet they’ll even lie to us just to save Taiga’s ass!"

    show natsumi confident1 at p8_5a
    voice audio.natsumi_v_confident1
    n "Don’t worry, Hiro! It’s pretty easy to spot a liar."
    n "This is the perfect opportunity to ask Eduard and Lee, since Taiga doesn’t seem to be around them."

    show natsumi grin1 at p8_5a
    n "If they try to cover up for Taiga, they’ll only become accessories to the crime!"

    show hiro talking3 at p8_7a
    voice audio.hiro_v_agree3a
    hi "Alright, but you go talk to them. I don’t want to deal with those two."

    show natsumi grin3 at p8_5a
    voice audio.natsumi_v_relief1
    n "Leave it to me!"

    show natsumi_camp at p8_3a
    show natsumi talking1 at p8_3a
    with move

    voice audio.natsumi_v_greeting3b
    n "Good morning, Eduard and Lee!"

    show eduard annoyed2 at p8_2a
    voice audio.eduard_v_response2
    e "Eww… Why are you talking to us?"

    show natsumi surprised1 at p8_3a
    voice audio.natsumi_v_surprised1
    n "Oh! I just needed a minute of your time, if that’s alright."

    show eduard confused4 at p8_2a
    voice audio.eduard_v_confused4a
    e "Huh? Are you seriously that desperate to find new friends? "

    show natsumi talking2 at p8_3a
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, it won’t take long! I just want to ask you guys a few questions, and I’ll be on my way!"

    show eduard angry4 at p8_2a
    voice audio.eduard_v_agree3b
    e "Fineee. What do you want?"

    show natsumi talking1 at p8_3a
    voice audio.natsumi_v_conjunction8c
    n "Do the two of you happen to know anything about what happened back at the beach?"

    show lee confident3 at p8_1a
    voice audio.lee_v_thinking1
    l "He’s most assuredly asking about Keitaro’s misdeed."

    show eduard surprised1 at p8_2a
    voice audio.eduard_v_omg1
    e "Oh, my god. You really had the nerve to ask us about that?!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p8_3a
    show natsumi2 thinking3 at p8_3a
    voice audio.natsumi_v_thinking3b
    n "I just wanted to—"

    show eduard annoyed1 at p8_2a
    voice audio.eduard_v_disagree3
    e "Nope! Nuh-uh! We don’t know anything, thanks byeeeee!"

    show natsumi2_camp at p8_5a
    show natsumi2 sad1 at p8_5a
    with move

    show hiro playful1 at p8_7a
    voice audio.hiro_v_boastful1
    hi "See? I told you."

    show natsumi2 sad2 at p8_5a
    voice audio.natsumi_v_unsure1c
    n "W-Well, at least we tried…?"
    n "You were right, Hiro. There really was no point in asking these guys."

    show natsumi2 thinking2 at p8_5a
    voice audio.natsumi_v_thinking3a
    n "They probably helped Taiga take the picture, and are trying to cover for him…"

    show lee_camp at p6_1
    show lee angry1 at p6_1
    show eduard_camp at p6_2
    show eduard annoyed2 at p6_2
    show natsumi2_camp at p6_3
    show natsumi2 thinking2 at p6_3
    show hunter2_camp at p6_4
    show hunter2 thinking2 at p6_4
    show hiro_camp at p6_5
    show hiro playful1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 playful1 at p6_6
    with move

    voice audio.eduard_v_hashtag1a
    e "Umm, excuse me?! We’re still right here!"
    e "We can totally hear you badmouthing us!"

    show eduard angry2 at p6_2
    voice audio.eduard_v_rage3
    e "How dare you accuse us of such things!"

    show lee thinking2 at p6_1
    voice audio.lee_v_thinking2
    l "Hmm… Given the fact that Keitaro is about to face expulsion due to his own mischief…"

    show lee confident4 at p6_1
    voice audio.lee_v_unimpressed1
    l "They must have become desperate and are seeking to pass the blame onto anyone!"

    show hiro angry5 at p6_5
    voice audio.hiro_v_ugh2
    hi "Just admit it! You three were behind this! "

    show eduard angry5 at p6_2
    voice audio.eduard_v_celebrate2
    e "Oh my god! I can’t believe what I’m hearing! "
    e "There’s no one else in this camp who has a camera to take that picture of Sir Goro!"

    show natsumi2 talking2 at p6_3
    voice audio.natsumi_v_but3
    n "But it’s also possible that someone else used Keitaro’s camera. "

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_angry2
    e "So, you’re saying we stole Keitaro’s camera, and it just magically appeared back in your tent along with that embarrassing photo? "

    show natsumi2 panic1 at p6_3
    voice audio.natsumi_v_disagree1
    n "N-no… That’s not what we meant—"

    show natsumi2 angry2 at p6_3
    voice audio.natsumi_v_suspicious1
    n "W-Wait! How did you two know about the photo and Keitaro's missing camera…?"
    n "I could’ve sworn you guys weren’t there when it all happened."

    show eduard playful2 at p6_2
    voice audio.eduard_v_doubt1
    e "Duh?! Taiga gave us the news, you dummy!"

    show lee talking2 at p6_1
    voice audio.lee_v_agree1c
    l "That scandal was already widespread news around the camp. So, it’s only normal that Taiga would receive information about it."

    show natsumi2 angry1 at p6_3
    n "..."

    show eduard laugh5 at p6_2
    voice audio.eduard_v_laugh2
    e "It’s no wonder Sir Goro was so angry at you guys! "

    show lee talking1 at p6_1
    voice audio.lee_v_agree1a
    l "Indeed. It’s only natural that lawbreakers should be punished!"
    l "You are all just wasting your time. You should accept your punishment and move on."

    hide natsumi2_camp
    hide natsumi2 angry1
    show natsumi_camp at p6_3
    show natsumi serious1 at p6_3
    voice audio.natsumi_v_conjunction1
    n "Can we at least ask you one more question…?"

    show eduard sigh2 at p6_2
    voice audio.eduard_v_sigh5
    e "Ugh… You guys just don’t know when to give up, do you? "

    show lee sigh4 at p6_1
    voice audio.lee_v_sigh3
    l "Let’s just get it over with, Eduard. I don’t want these nincompoops trailing us all day begging for answers. "

    show natsumi talking3 at p6_3
    voice audio.natsumi_v_thinking3a
    n "All we want to know is, do you two remember anything from around 7:00 AM that day?"

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_surprised2d
    e "Like, why would anyone be up at 7:00 AM? I don’t even-"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at p6_6
    show yoichi angry6 at p6_6
    voice audio.yoichi_v_surprised2a
    yi "JUST ANSWER THE GODDAMN QUESTION!" with vpunch

    show eduard surprised2 at p6_2
    voice audio.eduard_v_surprised1d
    e "Okay, okay, sheesh! Your questions are too specific! "
    e "I’m having a hard time remembering what happened then exactly, but I’ll try…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_day sepia
    play music beachside_day loop

    show lee_sleep sepia at left2
    show leea tired1 sepia at left2
    show eduard_sleep sepia at right2
    show eduarda relief5 sepia at right2
    show eduard_cucumber3 sepia at right2
    with dissolve

    e "{i}(Umm… So… Lee and I were sleeping oh-so peacefully in our tent around then, until my bop morning alarm rang…){/i}"

    play sound fancyalarm
    emp "*alarm ringing*"

    voice audio.eduard_v_impressed1
    e "Oh, goody~ It’s already 7:00 AM~ Time to take off this moisturizing mud mask~"

    hide eduard_cucumber3 sepia
    show eduard_cucumber2 sepia at right2
    show eduarda sad4 sepia at right2
    voice audio.eduard_v_doubt3
    e "Oh? Taiga’s not here? He’s up quite early~ "
    e "Oh, well. Maybe he just went to the bathroom."

    hide eduard_cucumber2 sepia
    show eduard_cucumber1 sepia at right2
    show eduarda smile2 sepia at right2
    voice audio.eduard_v_conjunction2c
    e "Anyway~"

    hide eduard_cucumber1 sepia
    with dissolve
    show eduarda relief3 sepia at right2
    voice audio.eduard_v_celebrate10a
    e "Yasss, queen! Guess who’s gonna have baby-butt-soft cheeks today~"

    voice audio.eduard_v_celebrate7a
    e "Me, gurrrlll~"

    show cg_blur
    show lee_camp at p6_1
    show lee normal2 at p6_1
    show eduard_camp at p6_2
    show eduard annoyed2 at p6_2
    show natsumi_camp at p6_3
    show natsumi sad6 at p6_3
    show hunter_camp at p6_4
    show hunter normal2 at p6_4
    show hiro_camp at p6_5
    show hiro normal2 at p6_5
    show yoichi_camp at p6_6
    show yoichi annoyed1 at p6_6
    with dissolve

    voice audio.natsumi_v_confused1b
    n "I-I’m sorry, but… does this have anything to do with the question?"

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_thinking2c
    e "Ummm… Who’s telling the story here?"
    n "..."
    e "I thought so."

    show eduard talking1 at p6_2
    voice audio.eduard_v_conjunction2c
    e "Now, where was I?"
    e "Oh, yeah. Mud mask~"

    hide lee_camp
    hide lee normal2
    hide eduard_camp
    hide eduard talking1
    hide natsumi_camp
    hide natsumi sad6
    hide hunter_camp
    hide hunter normal2
    hide hiro_camp
    hide hiro normal2
    hide yoichi_camp
    hide yoichi annoyed1
    hide cg_blur
    with dissolve

    show eduarda laugh3 sepia at right2
    voice audio.eduard_v_agree5b
    e "There we go~ My skin feels so light and exfoliated!"
    e "Now, I just need to put on some essence and I’m done~"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_messhall_day_crowd with dissolve
    play music warm_touch loop

    show lee_camp at p6_1
    show lee normal2 at p6_1
    show eduard_camp at p6_2
    show eduard talking2 at p6_2
    show natsumi_camp at p6_3
    show natsumi serious1 at p6_3
    show hunter_camp at p6_4
    show hunter normal2 at p6_4
    show hiro_camp at p6_5
    show hiro normal2 at p6_5
    show yoichi_camp at p6_6
    show yoichi angry2 at p6_6
    with dissolve

    voice audio.eduard_v_thinking2b
    e "After I applied some essence, I went back to sleep."
    n "..."
    e "..."

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at p6_3
    show natsumi2 confused2 at p6_3
    voice audio.natsumi_v_conjunction6
    n "…And?"

    show eduard annoyed3 at p6_2
    voice audio.eduard_v_confused4a
    e "That’s it."

    show yoichi angry6 at p6_6
    voice audio.yoichi_v_annoyed5e1
    yi "I’M GONNA KILL THESE SHI—"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p6_3
    show natsumi angry2 at p6_3
    voice audio.natsumi_v_yoichi1
    n "C-Calm down, Yoichi! "

    show eduard angry4 at p6_2
    voice audio.eduard_v_doubt2
    e "I just told you what you asked! Jeez!"

    show hiro angry3 at p6_5
    voice audio.hiro_v_ugh2
    hi "Ugh. Let’s just go, Natsumi… We’re only wasting our time here…"

    show natsumi talking2 at p6_3
    voice audio.natsumi_v_wait5
    n "W-Wait… What about you, Lee?"

    show lee talking3 at p6_1
    voice audio.lee_v_sigh3
    l "As Eduard stated, I was sleeping peacefully at the time."
    l "I was unaware of any strange occurrences."

    show eduard relief4 at p6_2
    voice audio.eduard_v_agree1b
    e "Tuh-rue~! Lee was still sound asleep while I was doing my beauty routine."

    show lee tired2 at p6_1
    voice audio.lee_v_agree1c
    l "Yeah, you were so distracted, you even stepped on my foot!"

    show eduard angry5 at p6_2
    voice audio.eduard_v_surprised2c
    e "What?! No, I did not! My perfect pedicures would be ruined if I missed a step!"
    e "It must’ve been Taiga who stepped on your foot when he went outside!"

    show natsumi talking4 at p6_3
    voice audio.natsumi_v_wait3
    n "W-Wait… What time did Taiga step on your foot, Lee?"

    show lee talking3 at p6_1
    voice audio.lee_v_doubt1
    l "I don’t know. I didn’t have my glasses on, and it was still a bit dark outside…"
    l "Though, if I estimate it with my body clock, it must have been around 6:30 AM."

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at p6_3
    show natsumi2 thinking1 at p6_3
    voice audio.natsumi_v_thinking3a
    n "Don’t you guys think it’s rather odd that Taiga wasn’t in your tent from 6:00 AM to 7:00 AM?"

    show eduard angry6 at p6_2
    voice audio.eduard_v_unimpressed2
    e "So? He has a huge bladder. Big deal."

    show hiro confused2 at p6_5
    voice audio.hiro_v_thinking3a
    hi "Hmm… Something seems strange…"

    show natsumi2 talking2 at p6_3
    voice audio.natsumi_v_conjunction8b
    n "Did you at least happen to see if Taiga was carrying anything when he left your tent?"
    n "More importantly, what time did he come back to your tent?"

    show eduard angry3 at p6_2
    voice audio.eduard_v_omg2
    e "UGHH!! You people are giving me a headache! Just stop this game of twenty questions already and let us have our lunch in peace!"
    e "We already told you we had nothing to do with it!"

    show lee talking1 at p6_1
    voice audio.lee_v_eduard6
    l "Eduard, let’s just go change tables. Taiga might think we’re plotting with them if he sees us."

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard angry3
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 talking2 at p4_1
    show hunter_camp at p4_2
    show hunter normal2 at p4_2
    show hiro_camp at p4_3
    show hiro sigh1 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry6 at p4_4
    with move

    voice audio.hiro_v_sigh1
    hi "*sigh* I told you talking to them would be a waste of time…"

    hide yoichi_camp
    hide yoichi angry6
    show yoichi2_camp at p4_4
    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5b1
    yi "What kind of answers did you expect from them, anyway?"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_conjunction2
    n "Actually, I think we were able to get a good chunk of information from them!"

    show hiro annoyed2 at p4_3
    voice audio.hiro_v_unimpressed2
    hi "I wouldn’t believe them that easy, Natsumi… They might just be lying to get away with all of it!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_confident1
    hu "I don’t think they were lying… The way they were talking makes it sound like they really didn’t have anything to do with it."

    voice audio.natsumi_v_agree3a
    n "That is true. The way they’ve described the morning didn’t sound off to me at all, either."
    n "From the information that we’ve collected… we can now confirm that Taiga was outside his tent by the time it happened."

    show natsumi confident1 at p4_1
    voice audio.natsumi_v_happy2b
    n "That’s strong evidence enough that Taiga might have been at the crime scene!"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    show hiro talking1 at p4_3
    voice audio.hiro_v_compliment1a
    hi "I guess you’re onto something, Natsumi."

    jump day19_afterinvnatsumi

label day19_dontknownatsumi:
    $ working = True
    $ inv_yoshi = True
    $ inv_left -= 1
    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking3a
    n "Hmm… I’m actually not sure where to go."

    show yoichi talking2 at p4_4
    voice audio.yoichi_v_conjunction1a1
    yi "How about we just go and ask Sheriff Brokeback himself? He probably knows something."

    hide natsumi_camp
    hide natsumi thinking1
    show natsumi2_camp at p4_1
    show natsumi2 talking1 at p4_1
    voice audio.natsumi_v_compliment1a
    n "That’s actually a good idea, Yoichi."
    n "Scoutmaster Yoshi doesn’t think Keitaro did anything wrong either based on what he said to me yesterday. "

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at p4_1
    show natsumi talking1 at p4_1
    voice audio.natsumi_v_theresmore2
    n "He even went as far as going to Sir Goro just to convince him not to expel Keitaro from the camp."

    show hunter talking1 at p4_2
    voice audio.hunter_v_wait1
    hu "Hold on, guys… There is something I’m concerned about…"
    hu "Won’t he be suspicious that we have the photo?"

    show hunter sad1 at p4_2
    voice audio.hunter_v_itsok3
    hu "Even if Scoutmaster Yoshi is on our side, we’ll still get in trouble for sneaking inside the office and taking the photo."

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_hunter6a
    yi "You’ve gotta be kidding me, Twinkerbell! We don’t have to show him the photo at all! "
    yi "We just have to ask him what he was doing that morning, like we planned!"

    hide hiro_camp
    hide hiro normal1
    hide hiro talking1
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 confused3 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Hmm… Wolfboy does have a point. Scoutmaster Yoshi might actually know something. He usually wakes up early after all!"

    show hiro2 confused2 at p4_3
    voice audio.hiro_v_natsumi2
    hi "Natsumi? Do you know where Scoutmaster Yoshi is?"

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "He should be at the obstacle course today, based on his schedule."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    voice audio.hiro_v_rush3
    hi "Okay, let’s go check there then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show natsumi_camp at p6_1
    show natsumi awkward1 at p6_1
    show hunter_camp at p6_2
    show hunter talking1 at p6_2
    show hiro2_camp at p6_3
    show hiro2 normal1 at p6_3
    show yoichi_camp at p6_4
    show yoichi normal2 at p6_4
    show yoshinori_camp at p6_6
    show yoshinori angry3 at p6_6
    voice audio.hunter_v_surprised1
    hu "T-There he is! "

    show hiro2 confused2 at p6_3
    voice audio.hiro_v_thinking3a
    hi "Kinda looks like he’s zoned out, though…"

    show yoichi angry1 at p6_4
    voice audio.yoichi_v_yoshinori5c
    yi "Oi! Sheriff Brokeback!"

    show natsumi_camp at p5_1
    show natsumi serious1 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show hiro2_camp at p5_3
    show hiro2 normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed4 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori surprised1 at p5_5
    with move

    voice audio.yoshinori_v_surprised1a
    yo "A-Ah, yes! I’m sorry if I’m a little out of it this morning. I just have a little headache from last night…"

    show yoshinori confused1 at p5_5
    yo "What brings you guys here today?"

    show yoichi talking2 at p5_4
    voice audio.yoichi_v_conjunction1e
    yi "Well, we just wanna ask one simple thing: What were you doing at 7:00 in the morning when that picture of the old man was taken?"

    show natsumi angry1 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi..! That’s too straightforward...!"

    show yoshinori confused1 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "W-Wait a minute… Are you guys…?"

    hide natsumi_camp
    hide natsumi angry1
    show natsumi2_camp at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_unsure1
    n "We’re trying to figure out what actually happened that morning, sir…"

    show yoshinori surprised1 at p5_5
    voice audio.yoshinori_v_isee1
    yo "Oh... So it’s about that…"

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_sarcastic2
    yi "Of course, it’s about that! None of us here except for the old man want Keitaro expelled, anyway!"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction2c
    yo "Trust me. I’ve been doing my best to ask Sir Goro to reconsider."
    yo "I even wanted to conduct my own investigation to find proof for Keitaro. But Yuri said I should lay low while she tries to talk with her father for now."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p5_5
    show yoshinori2 sigh1 at p5_5
    voice audio.yoshinori_v_sigh2
    yo "*sigh* I can’t believe I’ve almost run out of solutions…"
    yo "Even my attempt to reason with him calmly didn’t work… "

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi shy2 at p5_1
    voice audio.natsumi_v_yoshinori4
    n "I-It’s alright, Scoutmaster Yoshi. You’ve done everything you can for Keitaro. We’re just trying to do the same. "

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_impatient2
    yi "So, quit your moping and answer our questions already!"

    hide yoshinori2_camp
    hide yoshinori2 sigh1
    show yoshinori_camp at p5_5
    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_agree2b
    yo "You’re right, Yoichi. I’m sorry."

    show yoshinori thinking1 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "Going back to the topic, do you boys have any leads as of now? "

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_conjunction2
    n "Yes, actually. We’ve have reason to believe Keitaro was framed, sir. "

    show yoshinori surprised1 at p5_5
    voice audio.yoshinori_v_surprised1a
    yo "Framed? Who among the campers would go that far to get Keitaro in trouble?"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed1 at p5_4
    voice audio.yoichi_v_sarcastic2
    yi "DUH! It has to be that stupid red-headed twerp!"

    show yoshinori talking4 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "Mr. Akatora? Well... Now that you mention it, Taiga never really seemed to get along with Keitaro well…"

    voice audio.yoshinori_v_but1
    yo "But pointing fingers at him without any evidence is not acceptable either. "

    show yoichi2 angry1 at p5_4
    voice audio.yoichi_v_celebrate4a
    yi "Just tell us what we wanna know and we’ll leave!"

    voice audio.yoshinori_v_thinking1
    yo "Hmmm… So you’re all conducting an investigation to prove Keitaro’s innocence."

    voice audio.yoichi_v_celebrate4a
    yi "Is this guy for real? That’s what we just said a while ago."

    show yoshinori compassion1 at p5_5
    voice audio.yoshinori_v_conjunction8a
    yo "I just can’t believe what I’m hearing right now, Yoichi…"

    show yoichi2 confused3 at p5_4
    voice audio.yoichi_v_confused1
    yi "Did you seriously think we were all just gonna stand around and let the old man kick our friend out?!"

    show yoshinori smile1 at p5_5
    voice audio.yoshinori_v_whatmatters1
    yo "To see you would all go this far for Keitaro… it just shows how much you’ve really learned here in Camp Buddy."
    yo "I can’t help but be proud by how much all of you have matured."
    yo "This investigation deserves my full support. "

    show yoichi2 talking4 at p5_4
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah! Save your cheesy speech and just tell us what you know!"

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_request2
    yo "Alright. Here’s how my morning went that day…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_tent_scoutmaster_day sepia with dissolve
    play music beachside_day loop

    show yoshinoria_camp sepia at left2
    show yoshinoria smile1 sepia at left2
    show yuri_camp sepia at right2
    show yuria normal1 sepia at right2
    yo "{i}(I was on my way to Sir Goro and Yuri’s tent to deposit a lost item Aiden found somewhere near the campfire that morning.){/i}"

    voice audio.yoshinori_v_panic1
    yo "Pardon my intrusion."

    show yuria talking1 sepia at right2
    voice audio.yuri_v_greeting2
    yu "Oh good morning, Yoshi! "

    show yoshinoria grin2 sepia at left2
    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning!"

    voice audio.yuri_v_thinking2
    yu "Is breakfast ready?"

    show yoshinoria talking1 sepia at left2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, not yet. Aiden has just started cooking it."

    hide yuri_camp sepia
    hide yuria talking1
    show yuri2a_camp sepia at right2
    show yuri2a fangirl5 sepia at right2
    voice audio.yuri_v_giggle1
    yu "Woke up late, huh? That’s a rare sight! I bet you and Aiden really got busy last night!"

    show yoshinoria laugh2 sepia at left2
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! There you go with your humor again, Yuri."

    show yuri2a fangirl4 sepia at right2
    voice audio.yuri_v_question1
    yu "I’m serious. Did you top him as usual?"

    show cg_blur
    show natsumi_camp at p5_1
    show natsumi awkward1 at p5_1
    show hunter_camp at p5_2
    show hunter confused1 at p5_2
    show hiro_camp at p5_3
    show hiro awkward2 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed1 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_yoshinori3
    n "S-Scoutmaster Yoshi… I think we’re getting a little sidetracked…"

    show yoshinori confident1 at p5_5
    voice audio.yoshinori_v_surprised4a
    yo "Oh! I was just telling it exactly how it happened!"

    show natsumi sigh1 at p5_1
    voice audio.natsumi_v_sigh3
    n "*sigh* That does sound just like something Scoutmaster Yuri would say…"

    show yoshinori talking3 at p5_5
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying…"

    hide natsumi_camp
    hide natsumi sigh1
    hide hunter_camp
    hide hunter awkward1
    hide hiro_camp
    hide hiro awkward1
    hide yoichi_camp
    hide yoichi awkward1
    hide yoshinori_camp
    hide yoshinori talking3
    hide cg_blur
    with dissolve

    show yoshinoria normal1 sepia at left2
    hide yuri2a_camp sepia
    hide yuri2a fangirl4 sepia
    show yuri_camp sepia at right2
    show yuria normal1 sepia at right2
    voice audio.yuri_v_thinking2
    yu "So, what brings you here, Yoshi?"

    show yoshinoria talking1 sepia at left2

    yo "Oh, I was just looking for your dad."

    show yuria talking1 sepia at right2
    voice audio.yuri_v_surprised1b
    yu "Well, he went out a while ago to change into his old scoutmaster uniform!"
    yu "He’s been having trouble putting it on recently."

    show yuria laugh2 sepia at right2
    voice audio.yuri_v_giggle2
    yu "I think he got fatter, hehe."

    show yoshinoria thinking1 sepia at left2
    voice audio.yoshinori_v_disagree2
    yo "I-I don’t think he got fatter, Yuri… Sir Goro has just grown quite a few more muscles."

    show yuria thinking1 sepia at right2
    voice audio.yuri_v_thinking1
    yu "I told him to go to the tailor to have a new one made already. But he really likes that old one."

    show yuria sigh1 sepia at right2
    voice audio.yuri_v_sigh1
    yu "*sigh* Men at his age can get really sentimental."

    show yuri_camp sepia at right
    show yuria sigh1 sepia at right
    show yoshinoria_camp sepia at left
    show yoshinoria thinking1 sepia at left
    with move

    show goro_camp sepia at center
    show goroa talking7 sepia at center
    with dissolve

    voice audio.goro_v_ignored1
    g "Hey, I’m not that old…"

    show yuria surprised1 sepia at right
    voice audio.yuri_v_giggle2
    yu "Oh hey, Dad! Hihi~!"

    hide goro_camp sepia
    hide goroa talking7 sepia
    show goro2_camp sepia at center
    show goro2a talking2 sepia at center
    voice audio.goro_v_rush1b
    g "What brings you here, Yoshinori?"

    show yoshinoria talking2 sepia at left
    voice audio.yoshinori_v_goro1
    yo "Sir! I just wanted to deposit this lost item for safekeeping!"

    show goro2a confused2 sepia at center
    voice audio.goro_v_confused3b
    g "You’re the scoutmaster here, are you not? You can take care of this matter on your own."

    show yoshinoria surprised2 sepia at left
    voice audio.yoshinori_v_thinking1
    yo "O-Oh… Umm…"

    show yuria talking2 sepia at right
    voice audio.yuri_v_goro1c
    yu "Come on, Dad! I’m sure Yoshi here is just acknowledging your presence here as superior. Just like the good old days!"

    show goro2a sigh2 sepia at center
    voice audio.goro_v_sigh3
    g "*sigh* Would you all stop using the word ‘old’ already?"

    show yuria talking1 sepia at right
    voice audio.yuri_v_conjunction3
    yu "Anyways, let’s see that bag, Yoshi! Maybe I know who it belongs to!"

    show yuri_camp sepia at center
    show yuria surprised1 sepia at center
    show goro2_camp sepia at right
    show goro2a sigh2 sepia at right
    with move

    voice audio.yuri_v_surprised1b
    yu "Oh! Isn’t this Keitaro’s camera?"

    show yoshinoria talking1 sepia at left
    voice audio.yoshinori_v_agree4a
    yo "You’re right. That is his camera."

    show goro2a surprised4 sepia at right
    voice audio.goro_v_confused3a
    g "What's the meaning of this? Did I not make it clear that no gadgets are allowed on this trip?"

    show yoshinoria thinking1 sepia at left
    voice audio.yoshinori_v_thinking1
    yo "I uhh…"

    show yuria talking1 sepia at center
    voice audio.yuri_v_conjunction5a
    yu "Well, you see, Dad… We kinda gave an exception to this gadget since it’s not going to affect our activities here negatively!"
    yu "And besides, Keitaro only uses this camera for his creative imagination."

    show yoshinoria talking2 sepia at left
    voice audio.yoshinori_v_agree4a
    yo "That’s right, sir! We believe all the pictures he takes serve to give all the campers fond memories of their experiences here!"

    hide goro2_camp sepia
    hide goro2a surprised4 sepia
    show goro_camp sepia at right
    show goroa talking8 sepia at right
    voice audio.goro_v_thinking2a
    g "Hmm… As long as it doesn’t become a distraction, then I guess it’s alright."

    voice audio.yuri_v_conjunction2
    yu "Anyway! Yoshi, why don’t you return this to Keitaro? We’ll catch up when breakfast is ready!"

    show yoshinoria smile1 sepia at left
    voice audio.yoshinori_v_agree6a
    yo "Sure! If you’ll excuse me."

    scene bg_beach_day_tent sepia with fade
    show yoshinoria_camp sepia at center
    show yoshinoria relief4 sepia at center

    voice audio.yoshinori_v_gratitude2
    yo "Whew… Yuri saved me again back there…"
    yo "Now, time to return this camera…"

    show yoshinoria confused1 sepia at center
    voice audio.yoshinori_v_thinking1
    yo "Let’s see… Where’s Keitaro’s tent…"

    show yoshinoria_camp sepia at right
    show yoshinoria confused2 sepia at right
    with move

    voice audio.yoshinori_v_isee1
    yo "Oh... Everyone still’s asleep… I guess I can let these boys sleep a little longer since breakfast isn’t ready yet."
    yo "I’ll just put the camera back in its rightful place…"

    show yoshinoria normal1 sepia at right
    voice audio.yoshinori_v_agree6e
    yo "There we go! Now, time to continue my morning patrol!"

    show yoshinoria_camp sepia at right2
    show yoshinoria talking1 sepia at right2
    with move

    show aiden_apron2 sepia at left2
    show aidena normal1 sepia at left2
    with dissolve

    voice audio.yoshinori_v_aiden1
    yo "Mmm~ Smells good, Aiden! Is breakfast ready?"

    show aidena confident2 sepia at left2
    voice audio.aiden_v_wait2
    a "Almost!"

    show aidena thinking1 sepia at left2
    voice audio.aiden_v_thinking1
    a "Did you take care of the bag I gave you?"

    show yoshinoria talking1 sepia at right2
    voice audio.yoshinori_v_agree2b
    yo "Yup! Turns out that was Keitaro’s camera bag. He must've left it when we were swimming last night."

    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, want me to wake the scouts up? Looks like you're already setting up the plates."

    show aidena relief6 sepia at left2
    voice audio.aiden_v_surprised2b
    a "Oh, no need for that! I already asked Taiga to do that a little while ago!"

    show yoshinoria confused1 sepia at right2
    voice audio.yoshinori_v_confused4c1
    yo "Really? That's odd. I wonder why the scouts are still asleep then…"

    show aidena surprised5 sepia at left2
    voice audio.aiden_v_surprised1b
    a "W-What?! So that means nobody's awake yet?!"
    a "Jeez, they must be really tired from last night!"

    show aidena talking3 sepia at left2
    voice audio.aiden_v_conjunction2a
    a "Well since breakfast is already done... could you go and wake them up for me?"

    show yoshinoria grin2 at right2
    voice audio.yoshinori_v_agree6a
    yo "No problem, Aiden!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_obstacle_day with dissolve
    play music warm_touch loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hunter_camp at p5_2
    show hunter normal2 at p5_2
    show hiro_camp at p5_3
    show hiro normal2 at p5_3
    show yoichi_camp at p5_4
    show yoichi annoyed1 at p5_4
    show yoshinori_camp at p5_5
    show yoshinori talking1 at p5_5

    voice audio.yoshinori_v_thinking1
    yo "I think that’s all I can remember from that morning."
    yo "When I was headed towards your tent to wake you up, it seems that you guys were already awake and laughing."

    voice audio.yoichi_v_surprised2b
    yi "Well, that was useless!" with vpunch
    yi "You didn’t even see our suspect!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_but4
    n "But there was a really important part in Scoutmaster Yoshi’s story!"
    n "We now know that the camera was not in Keitaro’s possession when the picture was taken!"

    show yoshinori thinking1 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "Now that I think about it, it is rather odd that Keitaro’s camera was not with him at that time. "
    yo "Natsumi did use that fact to defend Keitaro… "

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction5a
    yo "Though I’m not exactly sure how my side of the story could contribute to your investigation."

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_unsure1
    n "If we manage to piece all the stories together, Sir Goro will have no choice but to see that Keitaro isn't responsible for that picture!"

    show yoshinori compassion1 at p5_5
    voice audio.yoshinori_v_impressed1
    yo "What you boys are doing to help Keitaro is admirable. "

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_gratitude2
    n "T-Thank you, Scoutmaster Yoshi! We really appreciate your help! We’ll do our best with the investigation!"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_compassion1a
    yo "Please let me know if there's anything else I can provide to help."
    yo "Having this talk actually gave me a little insight about what might have really happened…"

    show yoshinori thinking1 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "I may go talk to Yuri about this…"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_agree6a
    yo "I’ll see you boys later, okay?"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree7a
    n "Yes, sir!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter normal1 at p4_2
    show hiro_camp at p4_3
    show hiro normal2 at p4_3
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    with move

    jump day19_afterinvnatsumi

label day19_campgroundnatsumi:
    $ working = True
    $ inv_seto = True
    $ inv_left -= 1
    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "I think I saw Felix and Seto walk by just a while ago…"

    hide hunter_camp
    hide hunter thinking2
    hide hunter normal1
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "Maybe they’re still around? We could ask them."

    show hunter2 talking2 at p4_2
    hu "If I remember correctly, their tent was the closest to Sir Goro’s tent."
    hu "They might know something about the incident."

    show natsumi amazed1 at p4_1
    voice audio.natsumi_v_compliment1b
    n "Good idea, Hunter! Let’s go ask them then! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campfence_day with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound birds loop

    show felix_camp at p8_1a
    show felix normal2 at p8_1a
    show seto_camp at p8_2a
    show seto normal2 at p8_2a
    show natsumi_camp at p8_5a
    show natsumi normal1 at p8_5a
    show hunter_camp at p8_6a
    show hunter normal1 at p8_6a
    show hiro_camp at p8_7a
    show hiro talking1 at p8_7a
    show yoichi_camp at p8_8a
    show yoichi normal1 at p8_8a

    voice audio.hiro_v_hey2
    hi "There they are! Seto! Felix!"

    show felix_camp at p6_1
    show felix normal2 at p6_1
    show seto_camp at p6_2
    show seto talking3 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter normal1 at p6_4
    show hiro_camp at p6_5
    show hiro talking1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with move

    voice audio.seto_v_greeting1c
    s "Oh, hey guys! "

    show felix talking1 at p6_1
    voice audio.felix_v_guys1a
    f "We heard the news about Keitaro…"

    show seto sigh2 at p6_2
    voice audio.seto_v_relief2b
    s "Sheesh… Yesterday was a mess, huh?"
    s "I really didn’t think that picture would cause this much trouble…"

    show seto thinking3 at p6_2
    voice audio.seto_v_thinking2b
    s "And you kinda took a ton of the heat too, Natsumi. "

    show natsumi surprised2 at p6_3
    voice audio.natsumi_v_surprised1b
    n "O-Oh… I’m fine. We’re really more worried about Keitaro right now."

    show natsumi shy2 at p6_3
    voice audio.natsumi_v_conjunction2a
    n "Actually… We were wondering if you guys could help us out."

    show seto confused2 at p6_2
    voice audio.seto_v_doubt1d
    s "Oh? How can we help?"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p6_4
    show hunter2 thinking1 at p6_4
    voice audio.hunter_v_doubt1
    hu "We think that Keitaro might have been framed for taking the picture, and we’re trying to help clear his name."

    show seto confused2 at p6_2
    voice audio.seto_v_confused1c
    s "Framed, huh? I guess I wasn’t the only one who thought that."

    show seto confused3 at p6_2
    s "I don’t think Keitaro could’ve pulled a prank like that either, especially not on the camp president. "

    show felix talking1 at p6_1
    voice audio.felix_v_agree1a
    f "Yeah… It did seem really weird that Keitaro was the one who took that embarrassing picture…"

    show hunter2 confused1 at p6_4
    voice audio.hunter_v_mnn1c1
    hu "We were hoping that you two might know something that could help us figure out what really happened…"

    show seto sad4 at p6_2
    voice audio.seto_v_thinking2a
    s "We’d love to help you guys out, but we really don’t know anything about it…"
    s "Our tent is really far from you guys."

    hide hunter2_camp
    hide hunter2 confused1
    show hunter_camp at p6_4
    show hunter talking2 at p6_4
    voice audio.hunter_v_suspicious2
    hu "Did you guys notice anything suspicious around 7:00 AM on our third day back at the beach?"

    show seto panic2 at p6_2
    voice audio.seto_v_confused2c
    s "7:00 AM…? I was probably still asleep that early!"

    show felix awkward1 at p6_1
    voice audio.felix_v_thinking1a
    f "Me too…"

    show felix talking1 at p6_1
    voice audio.felix_v_unsure3
    f "The last thing I remember was falling asleep waiting on Seto to finish playing his game…"

    show hunter talking2 at p6_4
    voice audio.hunter_v_isee1
    hu "Ahh… I see…"

    show felix sad7 at p6_1
    voice audio.felix_v_apology1
    f "Sorry we’re not much help, guys… Maybe if Seto here wasn’t playing games all night long we would’ve woken up earlier."

    show seto annoyed2 at p6_2
    voice audio.seto_v_angry4b
    s "Hey, it’s not my fault! There’s always some steamy action going on in that game, and it’s not like you can stop in the middle of a scene!"
    s "Plus, every time a scene ends, there’s an even better one waiting after, so I have to keep playing!"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p6_4
    show hunter2 thinking2 at p6_4
    voice audio.hunter_v_doubt1
    hu "From what we observed in the photo, we know your tent was right next to Sir Goro’s tent…"

    show hunter2 talking2 at p6_4
    voice audio.hunter_v_conjunction2a
    hu "The angle from where the photo was taken could only come from behind your tent…"
    hu "Are you sure you guys didn’t notice anything around that time?"

    show seto thinking1 at p6_2
    voice audio.seto_v_conjunction3c
    s "Well… I did hear a strange sound while I was outside. It sounded like a camera shot. I thought it was just from my game, but I guess it wasn’t."

    show felix surprised1 at p6_1
    voice audio.felix_v_surprised3b
    f "What? I thought you were already asleep when the picture was taken…? Why were you outside?"

    show seto panic1 at p6_2
    voice audio.seto_v_denial3
    s "W-What?! N-No, I mean, I wasn’t outside, but I- well, I was just umm…."

    show felix sad1 at p6_1
    voice audio.felix_v_worry2b
    f "Oh no… Could it be that you were actually the one who took that photo, Seto?! "

    show seto angry2 at p6_2
    voice audio.seto_v_disagree2c
    s "W-What? No, I didn’t! "

    show felix angry2 at p6_1
    voice audio.felix_v_surprised1c
    f "How could you do something like that to Keitaro, Seto?!"

    show seto panic2 at p6_2
    voice audio.seto_v_doubt2c
    s "Come on! What would I get for framing Keitaro in the first place? I mean, we get along really well!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p6_6
    show yoichi2 angry3 at p6_6
    voice audio.yoichi_v_hah1
    yi "Maybe that’s just what you want us to think!"

    show seto panic1 at p6_2
    voice audio.seto_v_disagree3c
    s "I swear, I didn’t do anything!"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p6_4
    show hunter talking1 at p6_4
    voice audio.hunter_v_sarcastic4
    hu "Is there something you’re not telling us…?"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p6_6
    show yoichi angry1 at p6_6
    voice audio.yoichi_v_conjunction1e
    yi "Don’t tell me this little punk is the one who framed Keitaro?!"

    voice audio.seto_v_disagree4d
    s "N-No way, I wouldn’t do that!"

    show felix angry4 at p6_1
    voice audio.felix_v_seto4
    f "Seto… Just tell us the truth then! If you don’t, you sound really guilty!"

    show seto sigh1 at p6_2
    voice audio.seto_v_sigh1
    s "*sigh*"

    voice audio.seto_v_agree4g1
    s "Alright, alright! You caught me… Sheesh! I was just trying to help you guys; you didn’t have to go full bad cop on me!"

    show seto shy1 at p6_2
    voice audio.seto_v_thinking2d
    s "I swear I didn’t take that picture! But I was also outside that time because… well…"

    voice audio.yoichi_v_rush4b
    yi "Just spill the beans already!"

    show seto shy4 at p6_2
    voice audio.seto_v_sigh1
    s "Look. The game I was playing was reaching its climax. I couldn’t fall asleep 'cause of this stupid boner I had…"
    s "So, I had to go outside and ‘take care’ of it, if you know what I mean."

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p6_4
    show hunter2 shy3 at p6_4
    voice audio.hunter_v_surprised1
    hu "Oh."

    show seto sigh2 at p6_2
    voice audio.seto_v_sigh5
    s "Ugh… This is embarrassing…"

    show natsumi smile2 at p6_3
    voice audio.natsumi_v_surprised1d
    n "Oh I think I know what you mean, Seto! I’ve been regularly doing ‘that’ every morning for a while now! "

    hide hiro_camp
    hide hiro panic1
    show hiro2_camp at p6_5
    show hiro2 sigh1 at p6_5
    voice audio.hiro_v_natsumi4
    hi "You just made it a lot more awkward, Natsumi."

    hide hunter2_camp
    hide hunter2 shy3
    show hunter_camp at p6_4
    show hunter talking2 at p6_4
    voice audio.hunter_v_wait3
    hu "H-Hold on… You mentioned that you heard a camera sound before, right?"

    show seto talking1 at p6_2
    voice audio.seto_v_agree3d
    s "Y-Yeah, I was just umm… doing my business when I heard it."

    show hunter talking1 at p6_4
    voice audio.hunter_v_scheming3
    hu "Could you tell us exactly what you remember?"

    show seto panic2 at p6_2
    voice audio.seto_v_doubt2d
    s "S-Seriously? You wanna know how I wanked?"

    show hunter angry4 at p6_4
    voice audio.hunter_v_disagree3
    hu "No! Not that! I meant the sound you heard."

    show seto talking1 at p6_2
    voice audio.seto_v_conjunction3a
    s "Oh, r-right… Well…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_beach3_day sepia with dissolve
    play music beachside_day loop

    show seto_sleep sepia at center
    show setoa thinking3 sepia at center
    s "{i}(After getting to the climax of the game I was playing, I really couldn’t help myself and needed to find a private place to do my business…){/i}"

    voice audio.seto_v_thinking1b
    s "Hmm… Let’s see…"
    s "Maybe the bushes over there will work…"

    show seto_sleep sepia at p5_1
    show setoa thinking3 sepia at p5_1
    with move

    hide seto_sleep sepia
    hide setoa thinking3 sepia
    show seto_naked_hard sepia at p5_1
    show setoa playful2 sepia at p5_1
    with dissolve


    s "I sure hope no one sees me here…"

    voice audio.seto_v_sigh7
    s "Haa…"
    s "A-Aah… Almost there…"

    show cg_blur
    show felix_camp at p6_1
    show felix angry1 at p6_1
    show seto_camp at p6_2
    show seto normal2 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter shy1 at p6_4
    show hiro2_camp at p6_5
    show hiro2 awkward2 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with dissolve

    voice audio.hunter_v_doubt2
    hu "Umm… Seto? You don’t have to explain this much to us… "

    show felix angry2 at p6_1
    voice audio.felix_v_annoyed5b
    f "I’m more concerned about why you had to do it in the bushes!"
    f "What if you were bitten by insects while doing that…?"

    show felix sigh1 at p6_1
    voice audio.felix_v_sigh2
    f "A-And, it could’ve been you who got caught doing something embarrassing in the photo!"

    show seto annoyed3 at p6_2
    voice audio.seto_v_confused2c
    s "What? You prefer I just jack off beside you while you sleep, Felix?"

    show felix shy1 at p6_1
    voice audio.felix_v_denial2c
    f "N-No… I mean…"

    show seto annoyed1 at p6_2
    voice audio.seto_v_impatient1c
    s "It’s already embarrassing to be admitting all of this, so would you all just let me finish my story?"

    show hunter talking2 at p6_4
    voice audio.hunter_v_agree3d1
    hu "R-Right… Please carry on."

    hide cg_blur
    hide felix_camp
    hide felix angry1
    hide seto_camp
    hide seto normal2
    hide natsumi_camp
    hide natsumi normal1
    hide hunter_camp
    hide hunter shy1
    hide hiro2_camp
    hide hiro2 awkward2
    hide yoichi_camp
    hide yoichi normal1
    with dissolve

    show setoa pain1 sepia at p5_1
    voice audio.seto_v_surprised3g
    s "Hnnghh!"

    hide seto_naked_hard sepia
    hide setoa pain1 sepia
    show seto_sleep sepia at p5_1
    show setoa smile2 sepia at p5_1
    with dissolve

    voice audio.seto_v_relief2e
    s "Whew… Glad that’s taken care of…"

    play sound camerashot
    show setoa thinking4 sepia at p5_1
    voice audio.seto_v_confused1c
    s "H-Huh…? What was that sound…?"

    show setoa panic1 sepia at p5_1
    voice audio.seto_v_surprised4a
    s "Crap! I gotta clean this up before someone sees me!"

    show seto_sleep sepia at center
    show setoa panic1 sepia at center
    with move

    show taiga_sleep sepia at center
    show taigaa angry2 sepia at center
    with vpunch

    show seto_sleep sepia at left2
    show setoa surprised2 at left2
    show taiga_sleep sepia at right2
    show taigaa angry2 sepia at right2
    with move

    voice audio.seto_v_surprised2b
    s "Wha!"

    voice audio.taiga2_v_hey1f
    t "Hey! Watch where you’re going!"

    show setoa confused2 sepia at left2
    voice audio.seto_v_taiga6
    s "T-Taiga? What are you doing here?"

    show taigaa surprised3 sepia at right2
    voice audio.taiga_v_surprised2b
    t "I should be asking you that! "
    t "And why are you sweating so much? "

    show setoa panic1 sepia at left2
    voice audio.seto_v_surprised3d
    s "Oh this? Well… You see…"

    show setoa angry3 sepia at left2
    voice audio.seto_v_angry4b
    s "Wait a minute! You haven’t answered my question yet! Why are you here in the first place?! Your tent is waaaay over on the other side! And you’re sweating just as much as I am!"

    show taigaa confident4 sepia at right2
    voice audio.taiga_v_conjunction2c
    t "Obviously, I’m out here to do some morning exercises! Scoutmaster Yoshi gave me a special activity a while ago to jog along the shore, and I just happened to pass by here."

    show setoa talking3 sepia at left2
    voice audio.seto_v_surprised3d
    s "O-Oh… R-Right! I was doing some exercises as well…"

    show taigaa annoyed2 sepia at right2
    voice audio.taiga2_v_annoyed1b
    t "Ugh, everyone in this camp is fucking weird."

    hide taiga_sleep sepia
    hide taigaa annoyed2 sepia
    with dissolve

    show seto_sleep sepia at center
    show setoa confused6 sepia at center
    with move

    voice audio.seto_v_thinking3c
    s "W-What was that all about…?"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg white with Dissolve(2.0)
    scene bg_campfence_day with dissolve
    play music warm_touch loop

    show felix_camp at p6_1
    show felix shy1 at p6_1
    show seto_camp at p6_2
    show seto talking2 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp at p6_4
    show hunter shy1 at p6_4
    show hiro2_camp at p6_5
    show hiro2 awkward2 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    voice audio.seto_v_thinking2b
    s "T-That’s about it…"
    s "After that, I went straight back to our tent and fell asleep!"

    show seto talking6 at p6_2
    voice audio.seto_v_conjunction1c
    s "The next thing I knew, you guys were showing me that picture."
    s "If you guys still aren’t convinced that I didn’t take that picture then I don’t know how else I would explain it."

    show hunter talking1 at p6_4
    voice audio.hunter_v_agree3a
    hu "I think the testament you gave us is more than enough."

    hide hiro2_camp
    hide hiro2 awkward2
    show hiro_camp at p6_5
    show hiro talking2 at p6_5
    voice audio.hiro_v_gratitude1
    hi "Yeah, Seto! Thanks for cooperating with us!"

    show seto compassion3 at p6_2
    voice audio.seto_v_relief1d
    s "Well, it’s not like you guys gave me much of a choice…"
    s "But I can’t blame you… I know you just wanted to help your friend out."

    show felix smile2 at p6_1
    voice audio.felix_v_conjunction1b
    f "I hope we were able to help some with the investigation you guys are doing…"

    show natsumi talking1 at p6_3
    voice audio.natsumi_v_agree3a
    n "Yes, I’m sure this information will be useful one way or another."

    show seto talking3 at p6_2
    voice audio.seto_v_amazed3
    s "Cool! If you’ll excuse me, I'm gonna head back to my cabin..."
    s "I think I might have left my PnesP on."

    show seto talking2 at p6_2
    voice audio.seto_v_felix3
    s "You coming with me, Felix?"

    show felix talking4 at p6_1
    voice audio.felix_v_agree4a
    f "S-Sure..!"

    show felix grin2 at p6_1
    voice audio.felix_v_goodbye2c
    f "See you guys again..! Bye!"

    hide seto_camp
    hide seto talking2
    hide felix_camp
    hide felix grin2
    with dissolve

    show natsumi_camp at p4_1
    show natsumi normal1 at p4_1
    show hunter_camp at p4_2
    show hunter smile1 at p4_2
    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    with move

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 relief1 at p4_3
    voice audio.hiro_v_relief5
    hi "Phew! For a second there, I thought Seto was lying to us."

    show yoichi confident2 at p4_4
    voice audio.yoichi_v_hunter6e
    yi "You’re pretty good at this detective stuff, Twinkerbell!"

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "You really squeezed everything out of that Tech-geek!"

    show hunter compassion5 at p4_2
    voice audio.hunter_v_gratitude3
    hu "T-Thanks, Yoichi. I just wanted to help clear Keitaro’s name too…"
    hu "Although, I wouldn’t have been able to admit something like that if I were in his shoes…"

    hide hiro2_camp
    hide hiro2 relief1
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    jump day19_afterinvnatsumi

label day19_investigationnatsumi:
    $ shuffle_menu()
    $ working = False
    menu:
        n "{i}(Hmm... We should check...){fast}{/i}"
        "Kitchen." if inv_aiden == False:
            jump day19_kitchennatsumi
        "Mess Hall." if inv_edlee == False:
            jump day19_messhallnatsumi
        "I don't know." if inv_yoshi == False:
            jump day19_dontknownatsumi
        "Campgrounds." if inv_seto == False:
            jump day19_campgroundnatsumi

label day19_afterinvnatsumi:
    if inv_left == 3:
        hide hiro_camp
        hide hiro smile2
        hide hiro talking1
        hide hiro normal2
        hide hiro grin1
        show hiro2_camp at p4_3
        show hiro2 confused1 at p4_3
        voice audio.hiro_v_confused1
        hi "So… what do you guys think?"

        show natsumi thinking1 at p4_1
        voice audio.natsumi_v_thinking3a
        n "I think we still need to gather more information."

        show hunter talking2 at p4_2
        voice audio.hunter_v_agree4c
        hu "I agree… There could still be more people we can ask about this."

        show natsumi talking2 at p4_1
        voice audio.natsumi_v_conjunction6
        n "Hearing from just one witness isn't enough evidence to justify our speculations about Taiga…"

        hide yoichi_camp
        hide yoichi angry3
        hide yoichi normal1
        hide yoichi annoyed1
        show yoichi2_camp at p4_4
        show yoichi2 annoyed2 at p4_4
        voice audio.yoichi_v_annoyed5b2
        yi "Ughhh... This is just so boring… "

        show natsumi grin1 at p4_1
        voice audio.natsumi_v_yoichi2
        n "Stay with us, Yoichi! Who knows? You might be able to contribute something too!"

        show yoichi2 sigh1 at p4_4
        voice audio.yoichi_v_agree3c
        yi "Fine…! So, where do we go next?"

        hide hiro2_camp
        hide hiro2 confused1
        show hiro_camp at p4_3
        show hiro normal1 at p4_3
        hide yoichi2_camp
        hide yoichi2 sigh1
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4
        show natsumi normal1 at p4_1
        show hunter normal1 at p4_2

        jump day19_investigationnatsumi
    if inv_left == 2:
        show yoichi talking1 at p4_4
        voice audio.yoichi_v_soo1a
        yi "I guess we’ve already heard enough, haven’t we?"

        hide hiro2_camp
        hide hiro2 relief1
        show hiro_camp at p4_3
        show hiro angry1 at p4_3
        voice audio.hiro_v_disagree1
        hi "No! It’s still not enough! We don’t have anything that really pins Taiga down yet…"

        show natsumi talking2 at p4_1
        voice audio.natsumi_v_conjunction4
        n "However… Taiga was in both of their stories… We seem to be getting somewhere…"

        show hiro talking1 at p4_3
        voice audio.hiro_v_agree4c
        hi "Yeah… But what they said about Taiga doesn’t really add up either…"

        hide hunter_camp
        hide hunter confused3
        hide hunter talking2
        hide hunter compassion5
        show hunter2_camp at p4_2
        show hunter2 talking2 at p4_2
        voice audio.hunter_v_unsure5
        hu "Maybe we still need to investigate further…"

        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree3a
        n "You’re right, Hunter!"

        hide hunter2_camp
        hide hunter2 talking2
        show hunter_camp at p4_2
        show hunter normal1 at p4_2
        show yoichi annoyed4 at p4_4
        voice audio.hiro_v_sooo2
        hi "Alright. So, where do we go this time?"

        jump day19_investigationnatsumi
    if inv_left == 1:
        show natsumi thinking3 at p4_1
        voice audio.natsumi_v_question1
        n "Any thoughts yet…?"

        hide hiro_camp
        hide hiro normal1
        hide hiro normal2
        hide hiro talking1
        hide hiro grin1
        show hiro2_camp at p4_3
        show hiro2 talking1 at p4_3
        voice audio.hiro_v_conjunction2a
        hi "Well… Everything seems to be falling in place except for everyone’s testimonies about Taiga…"

        hide yoichi_camp
        hide yoichi normal1
        hide yoichi annoyed1
        show yoichi2_camp at p4_4
        show yoichi2 talking4 at p4_4
        voice audio.yoichi_v_sarcastic3
        yi "That proves who our culprit really is then! Case closed!"

        show natsumi talking3 at p4_1
        voice audio.natsumi_v_wait4
        n "Not just yet, Yoichi! I think we still have to interrogate one last witness to connect all the evidence we have!"

        hide hiro2_camp
        hide hiro2 talking1
        show hiro_camp at p4_3
        show hiro talking2 at p4_3
        voice audio.hiro_v_agree4e
        hi "I guess it won’t hurt to do that!"

        show hunter confident1 at p4_2
        voice audio.hunter_v_confident3
        hu "We’re so close to solving this case…"
        hu "I think we’re just one step away from having the full picture!"

        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree3a
        n "Hunter’s right. I think we just need something to fit all the stories together!"

        hide yoichi2_camp
        hide yoichi2 talking4
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4
        show hunter thinking2 at p4_2
        voice audio.hunter_v_thinking1
        hu "Hmmm… Is there anywhere else we haven’t checked yet?"

        if inv_aiden == False and inv_edlee == True and inv_yoshi == True and inv_seto == True:
            jump day19_kitchennatsumi
        elif inv_aiden == True and inv_edlee == False and inv_yoshi == True and inv_seto == True:
            jump day19_messhallnatsumi
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == False and inv_seto == True:
            jump day19_dontknownatsumi
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == True and inv_seto == False:
            jump day19_campgroundnatsumi

    show hiro confident1 at p4_3
    voice audio.hiro_v_thinking3a
    hi "I think we’ve asked enough people!"

    hide hiro_camp
    hide hiro confident1
    show hiro2_camp at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_thinking1
    hi "Although we might need a little bit of thinking to put all the pieces together."

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "Once we do that, we’ll finally be able to pin that little brat down!"

    show hunter talking3 at p4_2
    voice audio.hunter_v_scheming1
    hu "I wrote everything down, too… Why don’t we go and take a look at it?"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_3
    show hiro confident2 at p4_3
    voice audio.hiro_v_agree3a
    hi "Alright! We should discuss this somewhere no one can see or hear us."

    show hunter talking1 at p4_2
    voice audio.hunter_v_agree1c
    hu "Right…! We can’t let anyone else know, especially Keitaro!"

    show natsumi grin3 at p4_1
    voice audio.natsumi_v_followme2
    n "I think I know just the perfect place. Guys, follow me!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired2 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* I overslept again…"

    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh1
    k "I guess I was really exhausted by everything that’s happened…"

    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "Huh… Where is everybody?"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… Maybe they’re all about to have lunch in the mess hall?"

    play sound doorknock
    show keitaro2_sleep at right
    show keitaro2 normal2 at right
    with move

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking5 at center
    with dissolve

    voice audio.yoshinori_v_greeting3a
    yo "Hello, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "Ah! Good morning, Scoutmaster Yoshi and Ms. Yuri! "

    show yuri surprised1 at left
    voice audio.yuri_v_surprised1a
    yu "Oh my~ Did we wake you up?"

    show keitaro talking1 at right
    voice audio.keitaro_v_compassion10
    k "Ah, it’s okay, Ms. Yuri. I should've gotten up hours ago."

    show yuri smile2 at left
    voice audio.yuri_v_giggle2
    yu "Hihi~ You sure always sleep in a lot, don’t you?"

    show keitaro panic1 at right
    voice audio.keitaro_v_aah2
    k "A-Ah… I guess I do, Ms. Yuri. "
    k "Am I already late for an activity?"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, we came here to talk to you about something, Keitaro. "

    show keitaro confused3 at right
    voice audio.keitaro_v_surprised6
    k "Huh? About what…?"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_conjunction8a
    yo "Well, Keitaro… It’s about the decision Sir Goro has made regarding you and the incident from the beach…"

    hide keitaro_sleep
    hide keitaro confused3
    show keitaro2_sleep at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_aah2
    k "A-Ah…"

    show keitaro2 worry1 at right
    voice audio.keitaro_v_apology2
    k "I-I’m really sorry for all the trouble I’ve caused… But I don’t know how else I can prove that I wasn’t the one who did it…"

    show yoshinori sad2 at center
    voice audio.yoshinori_v_disagree2
    yo "No, Keitaro… If anyone should be sorry, it’s us. Even as your scoutmasters, we’re powerless to do anything to stop your expulsion…"

    show keitaro2 worry2 at right
    voice audio.keitaro_v_well2
    k "I was allowed to bring that camera with me, and to find out that it was the cause of all this… I can’t help but feel responsible…"

    show yoshinori talking5 at center
    voice audio.yoshinori_v_conjunction6a
    yo "But we’re here to let you know that your friends are asking all around the camp for proof of your innocence… "

    hide keitaro2_sleep
    hide keitaro2 worry2
    show keitaro_sleep at right
    show keitaro surprised1 at right
    voice audio.keitaro_v_surprised7
    k "They’re doing what…?"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree4a
    yo "You heard right, Keitaro. They even came to us a while ago asking us about what we were doing the morning the incident happened."

    show yoshinori compassion1 at center
    voice audio.yoshinori_v_keitaro5
    yo "Your friends really care about you. They don’t want you to leave no matter what…"
    yo "I can assure you that they are doing their best to fix things."

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at right
    show keitaro2 shy1 at right
    voice audio.keitaro_v_oh4
    k "I… didn’t know…"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_conjunction8a
    yo "I’m sure your friends didn’t tell you immediately since they knew you’d be worried over it."
    yo "But as much as I believe that your friends will find out the truth soon, I don’t want this situation to get bigger than it already is by having more and more people involved."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at center
    show yoshinori2 talking1 at center
    voice audio.yoshinori_v_conjunction3a
    yo "That’s why I’ve decided that we, as your scoutmasters, should try to convince Sir Goro to reconsider your expulsion one last time."
    yo "And we will be asking you to join us."

    show keitaro2 talking2 at right
    voice audio.keitaro_v_but2
    k "B-But… what else can we say to him, sir…?"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_conjunction8b
    yo "Well, thanks to your friends, I've come to a certain conclusion about who could’ve done such a thing to you."

    show yuri talking4 at left
    voice audio.yuri_v_agree1b
    yu "T-That’s right… When Yoshi told me about it… it all made perfect sense."

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at right
    show keitaro confused1 at right
    voice audio.keitaro_v_confused1
    k "W-What do you guys mean…?"

    show yoshinori talking2 at center

    yo "We’ll let you know once we’re there… "

    show yuri talking1 at left
    voice audio.yuri_v_goodbye2b
    yu "Now, please get dressed so we can settle this issue for good! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_pier_day with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound sfxloop_lake loop

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 normal2 at p4_3
    show hiro_camp at p4_4
    show hiro normal1 at p4_4

    voice audio.natsumi_v_agree5a
    n "Alright! Let’s lay out all the information we’ve gathered!"
    n "We should arrange the events in chronological order! We all know that the picture was taken at 7:03 AM, right?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 thinking3 at p4_2
    voice audio.natsumi_v_thinking1
    n "Based on everyone’s testimonies, Eduard and Lee’s story seemed to have occurred first out of all the events!"
    n "Now, what did they say that could have been important?"

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction2a
    hu "Based on the notes I’ve taken down, Eduard and Lee said that Taiga went to the bathroom at around 6:30 AM."
    hu "Eduard said that Taiga was still outside at 7:00 AM… The time fits since the photo was shot at that exact moment."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_1
    show yoichi2 annoyed2 at p4_1
    voice audio.yoichi_v_apology3
    yi "Since Spaghetti-boy was still doing his weirdo routine, that probably took him a while before he went back to sleep."

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_2
    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_but3
    n "Eduard never mentioned Taiga coming back… So that means he finished his routine before Taiga returned."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_4
    show hiro2 talking1 at p4_4
    voice audio.hiro_v_sooo4
    hi "That means the only ones who could’ve seen Taiga that morning are the ones who were outside their tents! "

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter talking2 at p4_3
    voice audio.hunter_v_surprised1
    hu "That’s where we can connect Seto’s story. "
    hu "He went outside to do his… business. And while he was doing so, he heard something similar to a camera shot."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_2
    show natsumi talking3 at p4_2
    voice audio.natsumi_v_conjunction8c
    n "After being startled by the sound, Seto rushed to go back and that’s when he bumped into Taiga."
    n "Even though Seto didn’t say a specific time, I think it’s safe to assume that the time Taiga and Seto met was immediately after Taiga took the photo."

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_theresmore2
    n "Now, based on Seto’s testament… Taiga told him that the reason he was outside was because Scoutmaster Yoshi gave him a morning exercise activity."

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p4_1
    show yoichi angry1 at p4_1
    voice audio.yoichi_v_disagree3
    yi "That’s bullshit! "

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_2
    show natsumi2 confused2 at p4_2
    voice audio.natsumi_v_confused2b
    n "H-Huh? Why is that…?"

    show yoichi talking1 at p4_1
    voice audio.yoichi_v_thinking3
    yi "Don’t you remember Buttcheeks’ story? They both woke up around seven too, didn't they?!"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_4
    show hiro talking1 at p4_4
    voice audio.hiro_v_surprised1a
    hi "Oh! Oh! That would mean that there was no way for Scoutmaster Yoshi to give Taiga an activity that morning!"

    show hunter talking2 at p4_3
    voice audio.hunter_v_agree1a
    hu "This shows that Taiga’s alibi really doesn’t fit within any of the time frames."

    show hiro angry1 at p4_4
    voice audio.hiro_v_boastful3a
    hi "See?! He’s lying! I knew it was Taiga! Let’s tell Sir Goro already!"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p4_2
    show natsumi annoyed2 at p4_2
    voice audio.natsumi_v_hiro4
    n "Hiro… Let’s finish assembling the statements before we jump to conclusions, alright?"
    n "We’ll definitely get to the part where we undoubtedly prove Taiga’s mischief!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_4
    show hiro2 confused2 at p4_4
    voice audio.hiro_v_thinking3a
    hi "Umm… okay."

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_agree5a
    n "Let’s bring up Scoutmaster Yoshi’s testament next! "
    n "I think I remember him saying that Sir Aiden found a bag somewhere…"

    show hunter talking2 at p4_3
    voice audio.hunter_v_agree1c
    hu "Right, and he asked Scoutmaster Yoshi to deposit it with Sir Goro."

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p4_4
    show hiro confused1 at p4_4
    voice audio.hiro_v_wait1
    hi "Wait, what does the bag have to do with anything?"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_2
    show natsumi2 thinking2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "It’s not just any normal bag, Hiro. It’s Keitaro’s camera bag!"
    n "Don’t you remember Scoutmaster Yoshi’s side of the story, Hiro? He told us that he and Ms. Yuri discovered Keitaro’s camera inside the bag."

    hide hunter_camp
    hide hunter talking1
    hide hunter talking2
    show hunter2_camp at p4_3
    show hunter2 thinking2 at p4_3
    voice audio.hunter_v_scheming2
    hu "And if we backtrack a little from Sir Aiden’s story, don’t you think it’s weird that that bag suddenly popped out of nowhere after his encounter with Taiga?"

    show hiro angry4 at p4_4
    voice audio.hiro_v_angry3
    hi "That sneaky little runt! He must’ve panicked and just threw it on the ground when he saw Bro-Aiden!"

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_doubt2
    hu "Sir Aiden probably didn’t notice it and just assumed it was there the entire night."

    show natsumi2 thinking1 at p4_2
    voice audio.natsumi_v_thinking1
    n "Let's see, if we put everything together… Taiga got up really early and left."
    n "Lee estimated it around 6:30 AM when Taiga stepped on him by accident. While Eduard assumed that Taiga was going to the toilet…"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter angry2 at p4_3
    voice audio.hunter_v_surprised1
    hu "…Then Taiga took the picture, and on his way back, he bumped into Seto!"
    hu "Taiga then lied and told Seto he was doing a special activity for Scoutmaster Yoshi…"

    hide yoichi2_camp
    hide yoichi2 angry1
    hide yoichi2 annoyed4
    show yoichi_camp at p4_1
    show yoichi confident3 at p4_1
    voice audio.yoichi_v_agree9a2
    yi "…Who wasn’t even awake yet! "

    show natsumi2 talking4 at p4_2
    voice audio.natsumi_v_conjunction3a
    n "And when he was heading back, he was seen by Sir Aiden, and that’s when he panicked and dropped the camera nearby the campfire area!"

    show yoichi angry5 at p4_1
    voice audio.yoichi_v_grr3
    yi "He even made that lame excuse about asking if breakfast was ready!"
    yi "And he didn't wake everyone up like Buttcheeks told him to 'cuz he was trying to get away as fast as he could!"

    show hiro angry5 at p4_4
    voice audio.hiro_v_boastful3b
    hi "Then that settles it! Taiga is guilty!"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p4_2
    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree3a
    n "It’s true. The times all fit together…. But the problem is, even after all that, we still don’t have anything solid to show Sir Goro."
    n "Worst case, we’ll have to bring all the witnesses and have them declare their testimonies again in front of Sir Goro. All the lies that Taiga made will definitely be exposed, proving Keitaro’s innocence once and for all."

    hide hunter_camp
    hide hunter angry2
    show hunter2_camp at p4_3
    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_thinking2
    hu "How do we know he’ll even listen to us try and explain all of this?"

    show yoichi angry6 at p4_1
    voice audio.yoichi_v_hah1
    yi "I guess it’s time to confront the little bastard himself!"
    yi "I don’t think he’ll be able to make up any excuse for all the things we learned by now!"
    yi "We’ll corner the little runt and grill him until he confesses!"

    show hiro angry4 at p4_4
    voice audio.hiro_v_agree4c
    hi "For once, I agree with Wolfboy! We have the full story now, so there’s no way Taiga can lie to us anymore!"
    hi "Let’s go and pay him a visit!"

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
    play music where_am_i loop

    show hunter_camp at p6_1
    show hunter angry1 at p6_1
    show natsumi_camp at p6_2
    show natsumi angry1 at p6_2
    show yoichi_camp at p6_3
    show yoichi angry1 at p6_3
    show hiro_camp at p6_4
    show hiro talking1 at p6_4
    show taiga2_camp at p6_6
    show taiga2 normal2 at p6_6
    voice audio.hiro_vs23_line1
    hi "There he is!"

    show hunter_camp at p5_1
    show hunter angry1 at p5_1
    show natsumi_camp at p5_2
    show natsumi angry1 at p5_2
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    show hiro_camp at p5_4
    show hiro talking1 at p5_4
    show taiga2_camp at p5_5
    show taiga2 talking5 at p5_5
    with move

    voice audio.taiga_vs23_line1
    t "Oh hey, guys! Eduard and Lee told me all of you were pretty busy today."

    show taiga2 thinking2 at p5_5
    voice audio.taiga_vs23_line2
    t "Hmm… Looks like someone’s missing from your group…"

    hide taiga2_camp
    hide taiga2 thinking2
    show taiga_camp at p5_5
    show taiga excited1 at p5_5
    voice audio.taiga_vs23_line3
    t "Oh, I know! Keitaro isn't with you guys! Hm... I wonder why?"

    show yoichi angry6 at p5_3
    voice audio.yoichi_vs23_line1
    yi "Cut the crap! We know what you did back at the beach!"

    show taiga panic1 at p5_5
    voice audio.taiga_vs23_line4
    t "Me? What did I do? I’ve been as nice as I possibly can to all of you!"

    show yoichi angry1 at p5_3
    voice audio.yoichi_vs23_line2
    yi "We know you’re the one who took that photo of Gramps!"

    show taiga angry2 at p5_5
    voice audio.taiga_vs23_line5
    t "Whoa, whoa, whoa! Hold on a second! Why are you guys suddenly blaming me?"

    show natsumi angry2 at p5_2
    voice audio.natsumi_vs23_line1
    n "There’s no point in defending yourself, Taiga. We’ve asked everyone, and all leads point back to you."
    voice audio.natsumi_vs23_line2
    n "Also, there’s nobody else in the camp who has any motive to hurt Keitaro like that!"

    show hunter angry1 at p5_1
    voice audio.hunter_vs23_line1
    hu "We know that you stole Keitaro’s camera, took the picture the next morning, and tried put it back in our tent!"

    voice audio.hunter_vs23_line2
    hu "You thought quickly and dropped it in plain sight so the scoutmasters would just report it as a missing item!"

    show taiga surprised2 at p5_5
    voice audio.taiga_vs23_line6
    t "What? I don’t know what you’re talking about!"
    voice audio.taiga_vs23_line7
    t "Can’t you just accept the fact that Keitaro isn’t really who you think he is?!"

    show hiro angry4 at p5_4
    voice audio.hiro_vs23_line2
    hi "Just tell us the truth already! All of the people here in the camp know that Keitaro wouldn’t be able to do something like that!"

    show hiro angry1 at p5_4
    voice audio.hiro_vs23_line3
    hi "Why don’t you just tell the scoutmasters what really happened!? "

    show taiga angry2 at p5_5
    voice audio.taiga_vs23_line8
    t "This is fucking stupid! Keitaro does something wrong and everyone is there to defend him?!"

    show hunter angry4 at p5_1
    voice audio.hunter_vs23_line3
    hu "I-It’s because Keitaro is our friend...! A-And he didn’t even do anything wrong in the first place…!"

    show taiga panic4 at p5_5
    voice audio.taiga_vs23_line9
    t "Did you just say friend?! That little shit hasn’t done anything special ever since camp started, yet everyone thinks he’s the king of everything!"
    voice audio.taiga_vs23_line10
    t "This whole camp was better off without him!!!"

    show hiro angry5 at p5_4
    voice audio.hiro_vs23_line4
    hi "Stop changing the subject and just admit that you’re the one who took the photo!"

    show taiga angry2 at p5_5
    voice audio.taiga_vs23_line11
    t "Fuck you! You guys think you’re so smart just because you managed a stupid, little investigation."

    show taiga playful1 at p5_5
    voice audio.taiga_vs23_line12
    t "Well, guess what! Nobody in this stupid camp will ever believe you!"
    voice audio.taiga_vs23_line13
    t "So what if I took that picture, what was your plan? To get me to go grovel in front of Goro and say I’m sorry?"

    show taiga playful2 at p5_5
    voice audio.taiga_vs23_line14
    t "That old fart has already made his decision! I don’t think that dusty brain of his has the capacity to have second thoughts."

    show taiga excited2 at p5_5
    voice audio.taiga_vs23_line15
    t "And besides, I won’t go confessing anything to his ancient ass in a million years!"

    voice audio.goro_vs23_line1
    g "You don’t have to confess anything. I’ve already heard enough."

    show hunter_camp at p7_1d
    show hunter angry4 at p7_1d
    show natsumi_camp at p7_2d
    show natsumi angry2 at p7_2d
    show yoichi_camp at p7_3d
    show yoichi angry1 at p7_3d
    show hiro_camp at p7_4d
    show hiro angry5 at p7_4d
    show taiga_camp at p7_5d
    show taiga panic1 at p7_5d
    with move

    show goro_camp at p7_6d
    show goro angry1 at p7_6d
    show keitaro2_camp at p7_7d
    show keitaro2 awkward1 at p7_7d
    with dissolve

    show taiga panic4 at p7_5d
    voice audio.taiga_vs23_line16
    t "S-Shit…!"

    show taiga panic3 at p7_5d
    voice audio.taiga_vs23_line17
    t "I-It’s not what you think! W-We’re just play—"

    show goro angry2 at p7_6d
    voice audio.goro_vs23_line2
    g "Enough! I don’t want to hear another word from you."

    show goro angry8 at p7_6d
    voice audio.goro_vs23_line3
    g "In my office."

    hide taiga_camp
    hide taiga panic3
    show taiga2_camp at p7_5d
    show taiga2 angry7 at p7_5d
    voice audio.taiga_vs23_line18
    t "B-But…"

    hide goro_camp
    hide goro angry8
    show goro2_camp at p7_6d
    show goro2 angry5 at p7_6d
    voice audio.goro_vs23_line4
    g "NOW!!!" with vpunch

    hide taiga2_camp
    hide taiga2 angry7
    with dissolve

    show keitaro2 worry1 at p7_7d
    voice audio.keitaro_vs23_line1
    k "T-Taiga, I-"

    show goro2 angry8 at p7_6d
    voice audio.goro_vs23_line5
    g "Let me deal with him from here, Mr. Nagame. "

    show goro2 talking7 at p7_6d
    voice audio.goro_vs23_line6
    g "In the meantime, I'd like all of you to go back to your cabin."

    show keitaro2 sad2 at p7_7d
    voice audio.keitaro_vs23_line2
    k "Y-Yes, sir..."

    hide hunter_camp
    hide hunter angry4
    hide natsumi_camp
    hide natsumi angry2
    hide yoichi_camp
    hide yoichi angry1
    hide hiro_camp
    hide hiro angry5
    hide keitaro2_camp
    hide keitaro2 sad2
    with dissolve

    show goro2_camp at center
    show goro2 talking7 at center
    with move

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at center
    show goro sigh2 at center
    voice audio.goro_vs23_line7
    g "*sigh* Yoshinori was right all along…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}I’ve never seen Sir Goro that calm, handling a situation like that…{/i}"
    k "{i}But… he’s right… I should be thankful for what my friends did for me… {/i}"
    k "{i}I guess they were right all along about Taiga… {/i}"
    k "{i}Just when I thought that Taiga wanted to start over and be friends with me again…{/i}"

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

    show natsumi2_camp at p5_1
    show natsumi2 awkward1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 normal2 at p5_2
    show keitaro2_camp at p5_3
    show keitaro2 shy4 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.keitaro_v_thinking3
    k "Let me get this straight… You guys snuck into the scoutmaster’s office, stole the confiscated photo, and then interrogated everyone in the camp?!"

    show hiro2 awkward1 at p5_2
    voice audio.hiro_v_conjunction2b
    hi "W-Well, yeah… If you put it that way…"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_angry2
    k "You guys could have gotten into so much trouble!"

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_conjunction2a
    hi "Well… it was all Natsumi’s idea."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_3
    show keitaro surprised3 at p5_3
    voice audio.keitaro_v_doubt3
    k "Natsumi?! Really?!"

    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_thinking2a
    n "I… Umm…"

    show yoichi laugh2 at p5_5
    voice audio.yoichi_v_happy2
    yi "Haha! Shocker, huh? Guess Mr. Perfect has some guts after all."

    show hunter talking2 at p5_4
    voice audio.hunter_v_keitaro2
    hu "And you know why we had to do it, Keitaro… "
    hu "We knew from the start you would never do anything like that, so we had to do something to prove you were innocent."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_2
    show hiro talking1 at p5_2
    voice audio.hiro_v_agree1
    hi "Yeah! It’s not like you could leave us halfway through the term either! "

    show keitaro sigh2 at p5_3
    voice audio.keitaro_v_sigh5
    k "*sigh* Alright, fine… "

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_gratitude1
    k "I really appreciate what you all have done for me. Thank you all for caring so much. "
    k "But before you guys do anything risky like that, tell me first. Alright?"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh4
    k "I can’t let you guys have all the fun."

    show yoichi laugh3 at p5_5
    voice audio.yoichi_v_happy1
    yi "Haha! Of course! Next time we kick butt, I’ll let you know for sure! "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_1
    show natsumi laugh2 at p5_1
    voice audio.natsumi_v_laugh2
    n "I’m just glad to see you smiling again, Keitaro…"

    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_natsumi4
    k "Ah, Natsumi…"

    show hiro confused1 at p5_2

    hi "I kinda wanna know, though. Why were you with Sir Goro, Keitaro?"

    show keitaro worry1 at p5_3
    voice audio.keitaro_v_well1
    k "Well, Scoutmaster Yoshi and Ms. Yuri came by to visit me earlier and asked me to go with them to speak to Sir Goro."
    k "They told me no one believed I could’ve pulled that prank on him and that you guys were asking people around for proof to keep me from getting expelled."

    show keitaro thinking2 at p5_3
    voice audio.keitaro_v_thinking5a
    k "Then we all went to the office together to try and convince him we were telling the truth."
    k "When we went to talk to him, Sir Goro got as mad as we all expected."

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_thinking1
    k "It actually got heated for a while… but at least Ms. Yuri was able to calm him down right after."
    k "Scoutmaster Yoshi began explaining his suspicions of Taiga, which made Sir Goro want to go find Taiga and ask for the truth himself… "

    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_thinking5a
    k "So he asked me to go find you guys… But when we did, you were all already confronting him."

    hide hunter_camp
    hide hunter laugh2
    show hunter2_camp at p5_4
    show hunter2 talking2 at p5_4
    voice audio.hunter_v_soo1c
    hu "So, what do you think will happen to Taiga now that he’s proven guilty of all this…?"

    show keitaro2 worry2 at p5_3
    voice audio.keitaro_v_well2
    k "I hope nothing too bad… "

    hide yoichi_camp
    hide yoichi relief1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_confused1
    yi "Are you for real? After all he put you through, you’re still worried about him?"

    hide hiro_camp
    hide hiro laugh3
    show hiro2_camp at p5_2
    show hiro2 sigh1 at p5_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* Why am I even surprised? This is Keitaro we’re talking about…"

    show keitaro2 awkward2 at p5_3
    voice audio.keitaro_v_apology2
    k "I’m sorry. I know you all put in a lot of effort to expose Taiga, but I just can’t help but feel bad for him…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "If you ask me, they should’ve sent him packing already!"
    yi "That little shit has done nothing but cause trouble the entire time he’s been here!"

    hide hiro2_camp
    hide hiro2 sigh1
    show hiro_camp at p5_2
    show hiro sigh2 at p5_2
    voice audio.hiro_v_exhale1a
    hi "Jeez, Keitaro really is just too nice… There’s no way I could have that much patience."

    show natsumi_camp at p6_1
    show natsumi talking2 at p6_1
    show hiro_camp at p6_2
    show hiro annoyed3 at p6_2
    show keitaro2_camp at p6_3
    show keitaro2 awkward2 at p6_3
    show hunter2_camp at p6_4
    show hunter2 talking2 at p6_4
    show yoichi_camp at p6_5
    show yoichi angry1 at p6_5
    with move

    show yoshinori_camp at p6_6
    show yoshinori talking2 at p6_6
    with dissolve

    voice audio.yoshinori_v_goodeve1a
    yo "Good evening, scouts!"

    voice audio.yoshinori_v_keitaro5
    yo "Keitaro, if you don’t mind, can you come with me?"
    yo "Sir Goro wants to speak with you again."

    show yoichi angry1 at p6_5
    voice audio.yoichi_v_unsure1
    yi "You gotta be kidding me! We just proved to the old man he didn’t do it! "

    show hiro worry1 at p6_2
    voice audio.hiro_v_yoshinori1
    hi "Scoutmaster Yoshi, Keitaro isn’t in trouble again, is he? "

    voice audio.yoshinori_v_conjunction8a
    yo "I’ll let Keitaro fill you in on the details after Sir Goro speaks with him, alright?"

    show yoshinori talking3 at p6_6
    voice audio.yoshinori_v_ignored2
    yo "Now, Keitaro, if you don’t mind, please come with me."

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at p6_3
    show keitaro talking2 at p6_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir."

    hide keitaro_camp
    hide keitaro talking2
    hide yoshinori_camp
    hide yoshinori talking3
    with dissolve

    show natsumi_camp at p4_1
    show natsumi worry1 at p4_1
    show hiro_camp at p4_2
    show hiro worry1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 worry1 at p4_3
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    with move

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_4
    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_apology3
    yi "That old geezer better not be doing anything stupid to Frogboy!"

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at p4_2
    show hiro2 confused1 at p4_2
    voice audio.hiro_v_thinking1
    hi "Hmm, what do you think he wants, anyway?"

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_doubt2
    hu "I don’t really know, Hiro. Though, I hope Keitaro’s not in any more trouble because of us."

    show hiro2 talking3 at p4_2
    voice audio.hiro_v_conjunction2a
    hi "I mean, Taiga was already caught in the act. I’m sure Keitaro’s pretty much safe now… right?"
    hi "Unless… you think Sir Goro found out about what we were doing?"

    hide natsumi_camp
    hide natsumi worry1
    show natsumi2_camp at p4_1
    show natsumi2 sad1 at p4_1
    voice audio.natsumi_v_disagree3a
    n "I don’t think that’s the case, Hiro. Judging from his reaction earlier, I think Scoutmaster Yoshi spoke with Keitaro again…"
    n "After all, he said that he was going to take care of some business while we were doing our investigation… "

    show hunter2 worry2 at p4_3
    voice audio.hunter_v_panic1
    hu "I can’t help but feel like they’re still gonna punish Keitaro. The fact that the camera is Keitaro’s responsibility could mean he’s still in trouble."

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I can’t help but feel like they’re still gonna punish Keitaro. The fact that the camera is Keitaro’s responsibility could mean he’s still in trouble.{fast}"
        "We have to make sure that doesn't happen.":
            $ working = True
            $ score_natsumi -= 1
            hide natsumi2_camp
            hide natsumi2 shy3
            show natsumi_camp at p4_1
            show natsumi angry1 at p4_1
            voice audio.natsumi_v_unsure1d
            n "We have to make sure that doesn’t happen then."

            hide hiro2_camp
            hide hiro2 talking3
            show hiro_camp at p4_2
            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "I say we wait outside the office just to make sure they don’t do anything to Keitaro. "

            hide hunter2_camp
            hide hunter2 worry2
            show hunter_camp at p4_3
            show hunter talking2 at p4_3
            voice audio.hunter_v_hiro5
            hu "If all of us are there, it would seem really suspicious, Hiro. People might think we’re eavesdropping."

            show natsumi talking2 at p4_1
            voice audio.natsumi_v_agree3a
            n "Hunter’s right. This issue is still too fresh right now. We can’t take that kind of risk."

            show yoichi2 annoyed4 at p4_4
            voice audio.yoichi_v_natsumi1
            yi "Then you go, Mr. Perfect! I’m sure no one will bat an eye if they catch just you waiting outside."
        "We just have to wait and see what happens.":
            $ working = True
            hide natsumi2_camp
            hide natsumi2 shy3
            show natsumi_camp at p4_1
            show natsumi sigh1 at p4_1
            voice audio.natsumi_v_unsure1
            n "We just have to wait and see what happens…"

            hide hiro2_camp
            hide hiro2 talking3
            show hiro_camp at p4_2
            show hiro talking1 at p4_2
            voice audio.hiro_v_but1d1
            hi "But I’m with Hunter! Something still feels really off about this…!"

            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "I say we wait outside the office just to make sure they don’t do anything to Keitaro. "

            hide hunter2_camp
            hide hunter2 worry2
            show hunter_camp at p4_3
            show hunter talking2 at p4_3
            voice audio.hunter_v_hiro5
            hu "If all of us are there, it would seem really suspicious, Hiro. People might think we’re eavesdropping."

            show natsumi talking2 at p4_1
            voice audio.natsumi_v_agree3a
            n "Hunter’s right. This issue is still too fresh right now. We can’t take that kind of risk."

            show yoichi2 annoyed4 at p4_4
            voice audio.yoichi_v_natsumi1
            yi "Then you go, Mr. Perfect! I’m sure no one will bat an eye if they catch just you waiting outside."
        "Let's trust the scoutmasters.":
            $ working = True
            $ score_natsumi += 1
            hide natsumi2_camp
            hide natsumi2 shy3
            show natsumi_camp at p4_1
            show natsumi talking2 at p4_1
            voice audio.natsumi_v_guys1b2
            n "Let’s trust the scoutmasters, guys. I’m sure they’ll make the right decision this time, especially now that they know Keitaro is innocent."

            hide hiro2_camp
            hide hiro2 talking3
            show hiro_camp at p4_2
            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "But I’m with Hunter! Something still feels really off about this…!"

            show natsumi thinking1 at p4_1
            voice audio.natsumi_v_thinking2a
            n "If you guys want, one of us could wait by the office until they’re done to make sure Keitaro’s okay."

            show hiro confused2 at p4_2
            voice audio.hiro_v_question2
            hi "Why can’t we all come together?"

            hide hunter2_camp
            hide hunter2 worry2
            show hunter_camp at p4_3
            show hunter talking2 at p4_3
            voice audio.hunter_v_conjunction2a
            hu "If all of us are there, it would seem really suspicious, Hiro. People might think we’re eavesdropping."

            show natsumi talking2 at p4_1
            voice audio.natsumi_v_agree3a
            n "Hunter’s right. This issue is still too fresh right now. We can’t take that kind of risk."

            show yoichi2 annoyed4 at p4_4
            voice audio.yoichi_v_natsumi1
            yi "Then you go, Mr. Perfect! I’m sure no one will bat an eye if they catch just you waiting outside."
        "There's nothing we should worry about.":
            $ working = True
            $ score_natsumi += 1
            hide natsumi2_camp
            hide natsumi2 shy3
            show natsumi_camp at p4_1
            show natsumi talking2 at p4_1
            voice audio.natsumi_v_unsure1
            n "There’s nothing we should worry about, guys. I’m sure the scoutmasters will make the right decision now that they know Keitaro is innocent."

            hide hiro2_camp
            hide hiro2 talking3
            show hiro_camp at p4_2
            show hiro confused1 at p4_2
            voice audio.hiro_v_thinking1
            hi "But I’m with Hunter! Something still feels really off about this…!"

            show natsumi thinking1 at p4_1
            voice audio.natsumi_v_thinking2a
            n "If you guys want, one of us could wait by the office until they’re done to make sure Keitaro’s okay."

            show hiro confused2 at p4_2
            voice audio.hiro_v_question2
            hi "Why can’t we all come together?"

            hide hunter2_camp
            hide hunter2 worry2
            show hunter_camp at p4_3
            show hunter talking2 at p4_3
            voice audio.hunter_v_conjunction2a
            hu "If all of us are there, it would seem really suspicious, Hiro. People might think we’re eavesdropping."

            show natsumi talking2 at p4_1
            voice audio.natsumi_v_agree3a
            n "Hunter’s right. This issue is still too fresh right now. We can’t take that kind of risk."

            show yoichi2 annoyed4 at p4_4
            voice audio.yoichi_v_natsumi1
            yi "Then you go, Mr. Perfect! I’m sure no one will bat an eye if they catch just you waiting outside."

    show hiro talking1 at p4_2
    voice audio.hiro_v_agree4c
    hi "Oh, yeah! The scoutmasters trust you the most, Natsumi."

    show natsumi confident1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Alright. I’ll see what I can do."
    n "If they do still try to expel Keitaro, I’ll make sure to defend him."

    show hunter smile1 at p4_3
    voice audio.hunter_v_natsumi2
    hu "Please be careful, Natsumi."

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_agree4a
    n "Of course. I’ll let you guys know as soon as possible."

    hide natsumi_camp
    hide natsumi talking1
    with dissolve

    show yoichi2 confident2 at p4_4
    voice audio.yoichi_v_hah1
    yi "Heh. Can't believe he'd actually go and put himself out there again."

    show hunter smile2 at p4_3
    voice audio.hunter_v_agree4c1
    hu "Yeah. Natsumi’s really growing out of his old self just for Keitaro… "

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_2
    show hiro2 sigh1 at p4_2
    voice audio.hiro_v_sigh2
    hi "*sigh* I just hope everything goes back to normal soon…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music fireside loop

    play sound doorknock
    show taiga2_camp at right2
    show taiga2 shy1 at right2
    show goro_camp at left2
    show goro talking1 at left2
    voice audio.goro_vs24_line1
    g "That must be them. Come in."

    show taiga2_camp at p4_4
    show taiga2 shy1 at p4_4
    show goro_camp at p4_3
    show goro talking1 at p4_3
    with move

    show keitaro2_camp at p4_1
    show keitaro2 normal2 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    with dissolve

    voice audio.yoshinori_vs24_line1
    yo "Hello, sir! I’ve brought Mr. Nagame like you asked."

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p4_1
    show keitaro surprised3 at p4_1
    k "{i}(Taiga!){/i}"

    show keitaro normal2 at p4_1
    voice audio.keitaro_vs24_line1
    k "G-Good evening, sir…"

    show goro talking2 at p4_3
    voice audio.goro_vs24_line2
    g "I’ve been speaking to Mr. Akatora here, and it’s clear to me now that you didn’t take the photo we accused you of taking."

    show goro talking7 at p4_3
    voice audio.goro_vs24_line3
    g "You shouldn’t have taken the punishment onto yourself for everyone else, though."

    hide goro_camp
    hide goro talking7
    show goro2_camp at p4_3
    show goro2 talking5 at p4_3
    voice audio.goro_vs24_line4
    g "I didn’t bring you here to give you a lecture. I want to let you know that my decision to expel you has been lifted."

    show keitaro talking1 at p4_1
    voice audio.keitaro_vs24_line2
    k "T-Thank you, sir…!"

    show goro2 angry8 at p4_3
    voice audio.goro_vs24_line5
    g "I will instead be expelling Mr. Akatora. His reckless behavior this year, as well as his record from last year, proves that he’s unfit to be a camper here."

    show taiga2 sad4 at p4_4
    t "..."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_vs24_line3
    k "Y-You’re expelling Taiga?"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at p4_3
    show goro talking8 at p4_3
    voice audio.goro_vs24_line6
    g "That’s right. He has already caused so much trouble at this camp this year. If he is allowed to stay here, he will only disrupt the camp further."

    show keitaro2 worry3 at p4_1
    voice audio.keitaro_vs24_line4
    k "S-Sir… If I may? I don’t think Taiga should be kicked out."
    voice audio.keitaro_vs24_line5
    k "I think you should give him another chance."

    show taiga2 worry1 at p4_4
    t "...!"

    hide goro_camp
    hide goro talking8
    show goro2_camp at p4_3
    show goro2 confused3 at p4_3
    voice audio.goro_vs24_line7
    g "What are you saying, boy? "

    show goro2 talking5 at p4_3
    voice audio.goro_vs24_line8
    g "You do realize that if it weren’t for what he did, you wouldn’t have faced expulsion."
    voice audio.goro_vs24_line9
    g "Why do you possibly think that he shouldn’t be expelled?"

    show keitaro2 worry1 at p4_1
    voice audio.keitaro_vs24_line6
    k "W-Well… I know what Taiga did was wrong. And I am upset that we aren’t really the friends I thought we were…"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_vs24_line7
    k "But… if we kick him out of the camp, he’ll never learn anything..."

    show yoshinori talking5 at p4_2
    voice audio.yoshinori_vs24_line2
    yo "I have to agree with Keitaro, sir."

    show goro2 surprised4 at p4_3
    voice audio.goro_vs24_line10
    g "Do you seriously want this boy to stay here after all he’s done? He has caused so much trouble for you and everyone else."

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_vs24_line3
    yo "I am their leader; it is my duty to teach my scouts and guide them to do the right thing. "
    voice audio.yoshinori_vs24_line4
    yo "Taiga wouldn’t have done this in the first place if I had done my job properly…"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_2
    show yoshinori2 talking3 at p4_2
    voice audio.yoshinori_vs24_line5
    yo "Forcing him out of the camp would just mean I gave up on him. I believe it’s still worth giving him another chance!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p4_1
    show keitaro2 talking1 at p4_1
    voice audio.keitaro_vs24_line8
    k "And besides, everybody deserves a second chance right, Taiga? "

    show taiga2 sad1 at p4_4
    t "..."

    hide goro2_camp
    hide goro2 surprised4
    show goro_camp at p4_3
    show goro talking7 at p4_3
    voice audio.goro_vs24_line11
    g "You surprise me, Mr. Nagame. I wouldn’t expect you to defend and forgive this boy after everything he’s done to you."

    show goro talking2 at p4_3
    voice audio.goro_vs24_line12
    g "Perhaps I was wrong about you, after all."
    voice audio.goro_vs24_line13
    g "You really are a shining example of what a scout should be."

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_vs24_line9
    k "T-Thank you, sir…"

    show goro talking8 at p4_3
    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p4_2
    show yoshinori compassion1 at p4_2
    voice audio.goro_vs24_line14
    g "The same goes for you, Yoshinori."
    voice audio.goro_vs24_line15
    g "This boy is proof that you have guided your scouts well, and that at least some of them have learned what it means to be a good camper."

    show goro talking9 at p4_3
    voice audio.goro_vs24_line16
    g "I will respect both of your wishes, as I believe it’s only fitting that the one most affected by his mischief should decide his punishment."
    voice audio.goro_vs24_line17
    g "Let me be clear, though - this is your last chance, Mr. Akatora."

    show goro angry8 at p4_3
    voice audio.goro_vs24_line18
    g "If you wish to stay in this camp, I insist you apologize to Mr. Nagame right here."

    show taiga2 sad4 at p4_4
    t "..."

    show goro annoyed2 at p4_3
    voice audio.goro_vs24_line19
    g "Well? What will it be, boy? "

    show taiga2 shy4 at p4_4
    voice audio.taiga_vs24_line1
    t "I-I’m s-sorry…"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_1
    show keitaro2 sad2 at p4_1
    voice audio.keitaro_vs24_line10
    k "Taiga…"

    hide goro_camp
    hide goro annoyed2
    show goro2_camp at p4_3
    show goro2 talking9 at p4_3
    voice audio.goro_vs24_line20
    g "Now, go back to your cabin and think about what you’ve done. Be thankful that Mr. Nagame here is kind enough to give you another chance."
    voice audio.goro_vs24_line21
    g "I’ll be here watching you to make sure you don’t stir up any more trouble. You’re dismissed."

    show taiga2 angry7 at p4_4
    voice audio.taiga_vs24_line2
    t "Tch… "

    hide taiga2_camp
    hide taiga2 angry7
    with dissolve

    show keitaro2_camp at left
    show keitaro2 normal2 at left
    show yoshinori_camp at center
    show yoshinori normal1 at center
    show goro2_camp at right
    show goro2 talking4 at right
    with move

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at left
    show keitaro normal2 at left
    voice audio.goro_vs24_line22
    g "My previous scouts would have thought about nothing but revenge for the actions Mr. Akatora committed against you."
    voice audio.goro_vs24_line23
    g "And the dedication your friends showed in standing up for you and never giving into pressure is admirable."

    show goro2 talking5 at right
    voice audio.goro_vs24_line24
    g "It’s been a very long time since we’ve seen something like that in this camp..."
    voice audio.goro_vs24_line25
    g "You truly remind me of how things used to be when I was still a scoutmaster myself."

    show goro2 talking6 at right
    voice audio.goro_vs24_line26
    g "I now see what Yoshinori here sees in you. He made the right decision to take you in."

    show goro2 talking3 at right
    voice audio.goro_vs24_line27
    g "Thank you for behaving so responsibly. You have my formal apology for the accusation I made against you and all the trouble that came with it."
    voice audio.goro_vs24_line28
    g "In addition, be sure to thank your friends. If they hadn't pursued this, I would have never known what really happened."

    show goro2 talking2 at right
    voice audio.goro_vs24_line29
    g "Their dedication to you as their friend is quite commendable."

    show keitaro talking1 at left
    voice audio.keitaro_vs24_line11
    k "Thank you too, sir! I apologize for all the trouble we’ve caused!"

    show goro2 talking9 at right
    voice audio.goro_vs24_line30
    g "Yoshinori, I’d like you to resume the activities first thing in the morning. We are not letting this issue halt your productive streak so far."

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    voice audio.yoshinori_vs24_line6
    yo "Yes, sir!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsite_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show taiga3_camp at center
    show taiga angry6 at center
    voice audio.taiga_v_wtf4
    t "What the fuck does that little shit think he’s doing?!"

    show taiga angry5 at center
    voice audio.taiga_v_rage3
    t "Dammit! He’s looking down on me again just like everyone else here does!"
    t "Why did he still want me here?! "

    show taiga angry3 at center
    voice audio.taiga_v_angry3a
    t "Grrr… He probably just wants to see me suffer! "
    t "Y-Yeah! That’s probably it! "

    show taiga playful2 at center
    voice audio.taiga_v_scheming2
    t "Well, two can play at that game, Keitaro! I’m not done with you yet!"

    hide taiga3_camp
    hide taiga playful2
    with dissolve

    play music winter_wolf_slow loop
    show natsumi2_camp at center
    show natsumi2 confused1 at center
    with dissolve

    voice audio.natsumi_v_confused3a
    n "W-Was that Taiga!? H-He looked so angry… I wonder if everything went alright in there…"
    n "Could Hiro be right? Is Keitaro still in trouble again…?"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at center
    show natsumi serious1 at center
    n "I have to do something…!"

    show natsumi_camp at right3
    show natsumi serious1 at right3
    with move

    show keitaro_camp at right
    show keitaro surprised1 at right
    with dissolve

    show natsumi surprised1 at right3
    voice audio.natsumi_v_panic2
    n "A-Ah, Keitaro…!"

    show natsumi_camp at left2
    show natsumi surprised1 at left2
    show keitaro_camp at right2
    show keitaro surprised2 at right2
    with move

    voice audio.keitaro_v_natsumi11
    k "Natsumi?! W-What are you doing here…?"

    show natsumi worry2 at left2
    voice audio.natsumi_v_i1
    n "I was just about to go inside the office to check up on you…!"

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at right2
    show keitaro2 sad1 at right2
    voice audio.keitaro_v_thinking1
    k "The meeting’s just finished."

    show natsumi surprised1 at left2
    voice audio.natsumi_v_surprised1
    n "O-Oh…! Did everything go alright…? We were worried you might’ve gotten into more trouble, Keitaro…"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at right2
    show keitaro compassion1 at right2
    voice audio.keitaro_v_well1
    k "Well, you guys won’t have to worry about me anymore! Sir Goro made up his mind and decided not to expel me!"

    show natsumi amazed1 at left2
    voice audio.natsumi_v_impressed1
    n "Wow! That’s great, Keitaro! I’m so relieved! "

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, thank you for caring so much about me though, Natsumi. I really appreciate it."
    k "Let’s go back to the cabin and tell everyone the good news!"

    show natsumi talking4 at left2
    voice audio.natsumi_v_wait4
    n "A-Ahh... before we do, Keitaro… is it okay if I talk with you for a moment…?"
    n "There’s something that’s been on my mind for a while…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_okay1
    k "O-Of course, Natsumi."

    show natsumi talking2 at left2
    voice audio.natsumi_v_comeon1
    n "Come with me. Let’s talk about it somewhere else…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_pier_night with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show keitaro_camp at left2
    show keitaro confused1 at left2
    show natsumi_camp at right2
    show natsumi serious1 at right2
    voice audio.keitaro_v_natsumi10
    k "What did you want to talk about, Natsumi…?"

    voice audio.natsumi_v_unsure1c
    n "Well…"

    play music summer_beetle_slow loop
    scene cg natsumi5_1 with dissolve
    voice audio.natsumi_vsn6_line1
    n "I wanted to apologize to you, Keitaro…"

    voice audio.keitaro_vsn6_line1
    k "F-For what…?"

    voice audio.natsumi_vsn6_line2
    n "For yesterday, back at the beach… When I couldn’t defend you from Sir Goro and made it worse by telling him about the night swimming…"

    voice audio.natsumi_vsn6_line3
    n "And I’m also sorry for being so distant to you and everyone else right after… "

    voice audio.natsumi_vsn6_line4
    n "I should’ve stayed by your side, knowing you were just as upset as I was… "

    show cg natsumi5_2 with Dissolve(0.25)
    voice audio.keitaro_vsn6_line2
    k "I understand, Natsumi…"

    voice audio.keitaro_vsn6_line3
    k "You were doing the right thing when you told the truth. And you needed some space to think about what happened too…"

    show cg natsumi5_3 with Dissolve(0.25)
    voice audio.keitaro_vsn6_line4
    k "And besides, I still can’t believe that you, out of everyone, risked so much to prove I was innocent… even if you had to break the rules…"

    voice audio.keitaro_vsn6_line5
    k "I can’t thank you enough for that!"

    show cg natsumi5_4 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line5
    n "But I’m just disappointed in myself. You couldn’t count on me when you needed me the most… "

    voice audio.natsumi_vsn6_line6
    n "When I found out that they were really going to expel you from camp… that’s when I had to think… "

    voice audio.natsumi_vsn6_line7
    n "Are the rules more important than you…? "

    show cg natsumi5_5 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line8
    n "Am I still doing the right thing…?"

    voice audio.keitaro_vsn6_line6
    k "Natsumi…"

    show cg natsumi5_6 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line9
    n "When I found out that not even Scoutmaster Yoshi could stop Sir Goro from expelling you… I'd never felt so anxious."

    voice audio.natsumi_vsn6_line10
    n "Just the thought of not seeing you again terrified me…"

    voice audio.natsumi_vsn6_line11
    n "And I knew I was going to regret it if I didn’t do anything to stop it…"

    voice audio.natsumi_vsn6_line12
    n "That’s why I tried to find a way even if it meant going against what I used to believe in…"

    voice audio.natsumi_vsn6_line13
    n "So, I’m really sorry… for not realizing what was on the line until it was almost too late…"

    show cg natsumi5_7 with Dissolve(0.25)
    voice audio.keitaro_vsn6_line7
    k "I understand, Natsumi… I felt the same way when I thought I was about to leave you behind. I just couldn't let that happen."

    voice audio.keitaro_vsn6_line8
    k "So, I did my best to join Scoutmaster Yoshi and Ms. Yuri to prove my own innocence as well…"

    show cg natsumi5_8 with Dissolve(0.25)
    voice audio.keitaro_vsn6_line9
    k "But what matters now is that things worked out in the end."

    voice audio.keitaro_vsn6_line10
    k "Now that I’ll be staying, I’m sure things will only get better from here on."

    show cg natsumi5_9 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line14
    n "I think so too, Keitaro…! I’m really glad that I get to be with you for the rest of this summer! "

    show cg natsumi5_10 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line15
    n "And there’s one more thing I’ve been wanting to tell you… It’s why I asked you to come with me here in private..."

    voice audio.keitaro_vsn6_line11
    k "W-What is it, Natsumi…?"

    show cg natsumi5_11 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line16
    n "W-Well… Umm… How do I put this…?"

    voice audio.natsumi_vsn6_line17
    n "You’ve been nothing but kind and understanding to me ever since we met. Nobody has ever treated me like that before…"

    show cg natsumi5_12 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line18
    n "…I’ve been wondering for a while now, how someone like me could even deserve your attention and care in the first place."

    voice audio.natsumi_vsn6_line19
    n "N-Not to mention all the lessons you taught me, including the ‘things’ we’ve done together…!"

    voice audio.keitaro_vsn6_line12
    k "T-Things…? I-I’m not sure I-"

    show cg natsumi5_13 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line20
    n "…I-I mean the stuff we did back at the sportsfest and that other time at the beach!"

    voice audio.keitaro_vsn6_line13
    k "O-Oh…"

    show cg natsumi5_14 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line21
    n "I’m not saying I didn’t enjoy it o-or that I think it’s wrong or anything…! I would definitely do it again with you!"

    voice audio.keitaro_vsn6_line14
    k "Umm…"

    voice audio.natsumi_vsn6_line22
    n "But I-I don’t mean right now of course! It’s not w-what I’m trying to say!"

    show cg natsumi5_15 with Dissolve(0.25)
    voice audio.keitaro_vsn6_line15
    k "I-It’s okay, Natsumi. I think you’re just a little tense, is all…"

    voice audio.natsumi_vsn6_line23
    n "*sigh* I’m really messing this up, huh…? This honestly played out better in my head…"

    voice audio.natsumi_vsn6_line24
    n "I didn’t know talking about feelings would be this complicated… "
    $ shuffle_menu()
    $ working = False
    menu:
        n "I didn’t know talking about feelings would be this complicated… {fast} "
        "Please just say it.":
            $ working = True
            $ score_natsumi -= 1
            voice audio.keitaro_vsn6_line16a1
            k "Please just say it already, Natsumi. "
        "Take your time.":
            $ working = True
            voice audio.keitaro_vsn6_line16b1
            k "Take your time, Natsumi…"
        "Feelings…?":
            $ working = True
            $ score_natsumi += 1
            voice audio.keitaro_vsn6_line16c1
            k "Feelings…?"
        "I’m right here. ":
            $ working = True
            $ score_natsumi += 2
            voice audio.keitaro_vsn6_line16d1
            k "You can do it, Natsumi… I’m right here, and I’m listening."

    show cg natsumi5_16 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line25
    n "W-Well… It’s just, after everything that's happened to us so far, I've started seeing you a little differently now…"

    voice audio.natsumi_vsn6_line26
    n "And I’ve never felt like this about anyone before."

    voice audio.natsumi_vsn6_line27
    n "The thing is… I…"

    show cg natsumi5_17 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line28
    n "I really, REALLY like you, Keitaro!"

    show cg natsumi5_18 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line29
    n "I mean, I’ve always liked you… but what I’m feeling is so much stronger right now!"

    voice audio.natsumi_vsn6_line30
    n "Do you feel the same way? "

    voice audio.keitaro_vsn6_line17
    k "N-Natsumi…"

    show cg natsumi5_19 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line31
    n "Y-You don’t have to answer me right away, Keitaro! I know this must be weird for you too!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.natsumi_vsn6_line32
    n "I just wanted you to know how I feel about-"
    show cg natsumi6_1 with Dissolve(0.25)
    voice audio.natsumi_vsn6_line33
    n "…Mh!"

    k "{i}(Without any hesitation, I made sure Natsumi knew my answer to his question…){/i}"
    show cg natsumi6_2 with Dissolve(0.25)
    k "{i}(I felt his lips press back against mine, like he was taking in my feelings for him as well.){/i}"
    show cg natsumi6_3 with Dissolve(0.25)
    k "{i}(I know I’ve only met Natsumi this summer, but I can’t deny how I always find myself looking out for him and staying by his side whenever I can…){/i}"
    k "{i}(And hearing him tell me how much he likes me… it’s made me realized just how much he means to me as well…){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}We continued to kiss, and I found myself laying Natsumi down on the grass, unbuttoning his clothes…{/i}"
    k "{i}I wanted nothing more in this moment but to get closer to him more than ever.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg black with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music seagaze loop
    play bgsound night loop

    jump day19_natsumi_4

label day19_aftersxnatsumi:

    scene cg black with fade
    k "{i}Eventually, we pulled ourselves apart from our embrace and cleaned up the cum that was dripping down our bodies…{/i}"
    k "{i}Natsumi gently dressed us both, and we sat back on the pier, watching the stars and leaning on each other…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_pier_night with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop

    show keitaro_camp_blush1 at left3
    show keitaro compassion2 at left3
    show natsumi_camp_blush1 at right3
    show natsumi compassion1 at right3
    voice audio.natsumi_v_keitaro5
    n "I’m really happy I spent this night with you, Keitaro… "
    n "It’s definitely something I’ll never forget…"

    show keitaro compassion1 at left3
    voice audio.keitaro_v_agree2
    k "Me too, Natsumi..."

    show natsumi relief1 at right3
    voice audio.natsumi_v_gratitude2
    n "This is why I’m glad I met you! You taught me everything I needed to learn like taking things less seriously and just enjoying myself like this more often."

    show natsumi compassion1 at right3
    voice audio.natsumi_v_unsure1b
    n "When I think about it, I was always so restless before… I’m a little embarrassed by it now that things have changed so much. "
    n "And you were always so patient with me, Keitaro. "

    show keitaro compassion3 at left3
    voice audio.keitaro_v_response1
    k "It was my pleasure, Natsumi… in more ways than you think~"

    hide keitaro_camp_blush1
    hide keitaro compassion3
    show keitaro_camp at left3
    show keitaro smile1 at left3
    hide natsumi_camp_blush1
    hide natsumi compassion1
    show natsumi_camp at right3
    show natsumi laugh1 at right3
    voice audio.natsumi_v_laugh1
    n "Haha, you always know what to say to make me smile, Keitaro~"

    show natsumi amazed1 at right3
    voice audio.natsumi_v_impressed2
    n "It’s amazing how you can stop me from going too deep in my own head with just a few words~!"

    show keitaro laugh1 at left3
    voice audio.keitaro_v_laugh2
    k "Anything to help, haha!"

    show keitaro compassion2 at left3
    voice audio.keitaro_v_conjunction1a
    k "I think we’ve spent enough time relaxing, though. We’ve been out here almost the entire night. "

    show natsumi surprised1 at right3
    voice audio.natsumi_v_surprised1
    n "Oh, yeah! I didn’t realize it was already this late…!"

    show natsumi panic1 at right3
    voice audio.natsumi_v_panic1
    n "Ah! And I completely forgot about everyone waiting back at the cabin! "

    show keitaro talking2 at left3
    voice audio.keitaro_v_well1
    k "Well… it’s almost midnight. I think everyone’s already asleep by now."

    show keitaro talking1 at left3
    voice audio.keitaro_v_rush1
    k "We should head back and call it a night as well. We’ve all had a long day today."

    show natsumi talking1 at right3
    voice audio.natsumi_v_yeah1
    n "Sure, Keitaro."

    show natsumi talking1 at right3
    voice audio.natsumi_v_gratitude2
    n "Thank you again for tonight…."

    show keitaro compassion2 at left3
    voice audio.keitaro_v_response3
    k "Of course, Natsumi!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day20_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
