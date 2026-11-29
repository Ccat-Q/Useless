label day19_hunter:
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

    show hunter2_sleep at center
    show hunter2 thinking1 at center
    voice audio.hunter_v_thinking1
    hu "Hmm… "

    show hunter2_sleep at left2
    show hunter2 thinking1 at left2
    with move

    show hiro2_sleep at right2
    show hiro2 tired1 at right2
    with dissolve

    voice audio.hiro_v_yawn1d
    hi "*yawn*"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at right2
    show hiro talking1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh? You’re already awake, Hunter…?"

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at left2
    show hunter angry1 at left2
    voice audio.hunter_v_agree4b
    hu "Yeah, I’m trying to figure out what I can from the picture we got last night."

    show hunter_sleep at left
    show hunter angry1 at left
    show hiro_sleep at center
    show hiro talking1 at center
    with move

    show natsumi_sleep at right
    show natsumi talking1 at right
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Hey, guys. Good morning~ "

    show natsumi talking2 at right
    voice audio.natsumi_v_hunter3a
    n "Got any new info from the picture, Hunter?"

    show hunter_sleep at p4_1
    show hunter angry1 at p4_1
    show hiro_sleep at p4_2
    show hiro talking1 at p4_2
    show natsumi_sleep at p4_3
    show natsumi talking2 at p4_3
    with move

    show yoichi_sleep at p4_4
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_hey1
    yi "Would you nerds keep it down?! I’m trying to sleep!"

    show hiro angry3 at p4_2
    voice audio.hiro_v_shush1
    hi "Ssssh! You keep it down, Wolfboy! We might wake Keitaro up!"

    show natsumi talking3 at p4_3
    voice audio.natsumi_v_unsure1
    n "Well, knowing Keitaro, he’ll probably sleep through whatever we can discuss… I know he’s a really heavy sleeper."

    show hunter laugh1 at p4_1
    voice audio.hunter_v_laugh2
    hu "Haha, well he does usually wake up last…"

    show natsumi confused2 at p4_3
    voice audio.natsumi_v_conjunction1
    n "Anyway, Hunter. Is there anything you’ve found on the photo that might help us?"

    show hunter talking2 at p4_1
    voice audio.hunter_v_conjunction2c
    hu "Actually, I found-"

    show yoichi_sleep at p4_1
    show yoichi talking1 at p4_1
    with move

    show yoichi_sleep at p4_4
    show yoichi talking1 at p4_4
    with move

    voice audio.yoichi_v_annoyed5a2
    yi "Gimme that!"

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "Pfff… That old man sure has a lot of hair everywhere."

    show hiro angry1 at p4_2
    voice audio.hiro_v_hey2
    hi "Hey! You’re not helping at all, Wolfboy!"

    show yoichi playful1 at p4_4
    voice audio.yoichi_v_hiro3
    yi "Calm your balls, Torch-head, I’m just trying to look for clues here! "

    show yoichi laugh2 at p4_4
    voice audio.yoichi_v_happy3
    yi "Pffft, but this old geezer’s gorilla butt is distracting me! Wahaha!"

    show yoichi confused1 at p4_4
    voice audio.yoichi_v_confused1
    yi "Wait... What are these numbers at the back?"

    show hunter talking2 at p4_1
    voice audio.hunter_v_yoichi1
    hu "I was just about to get to that before you interrupted me, Yoichi…"
    hu "There isn’t much for clues on the front, but the numbers at the back do show the exact date and time of when it was taken."

    show hunter thinking2 at p4_1
    voice audio.hunter_v_thinking1
    hu "Maybe they can be of some help."

    hide natsumi_sleep
    hide natsumi confused2
    show natsumi2_sleep at p4_3
    show natsumi2 thinking1 at p4_3
    voice audio.natsumi_v_thinking1
    n "Hmm… So, it looks like it was taken exactly at 7:03 in the morning… "

    show yoichi confused3 at p4_4
    voice audio.yoichi_v_question1a
    yi "What? We already know it happened in the morning! How is this any help?!"

    show hunter talking1 at p4_1
    voice audio.hunter_v_conjunction4b1
    hu "There has to be something we can do with this information. We know exactly when and where it happened now after all."

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p4_3
    show natsumi talking4 at p4_3
    voice audio.natsumi_v_surprised2
    n "Oh, do you have something in mind, Hunter?"

    hide hunter_sleep
    hide hunter talking1
    show hunter2_sleep at p4_1
    show hunter2 talking2 at p4_1
    voice audio.hunter_v_err1a
    hu "I was thinking… Maybe we can ask around and find out what the other campers were doing at that time?"
    hu "If we check in with everyone, I’m sure we’ll find someone who saw Taiga with the camera in the morning."

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at p4_1
    show hunter talking1 at p4_1
    voice audio.hunter_v_conjunction2a
    hu "We can arrange everyone's stories into a time frame and then can crack the case from there!"

    show yoichi confused1 at p4_4
    voice audio.yoichi_v_confused1
    yi "You mean you guys are gonna be walking around the camp, harassing everyone with a bunch of questions from yesterday?"

    show yoichi talking3 at p4_4
    voice audio.yoichi_v_goodbye3
    yi "Count me out – I’m going back to sleep. Catch you nerds later."

    show hiro_sleep at p4_3
    show hiro annoyed4 at p4_3
    show natsumi_sleep at p4_2
    show natsumi talking4 at p4_2
    with move

    voice audio.hiro_v_disagree1
    hi "Oh no, you don’t! You’re coming with us!"

    show yoichi angry5 at p4_4
    voice audio.yoichi_v_hey2
    yi "H-Hey! Let go of me!"

    show hiro angry3 at p4_3
    voice audio.hiro_v_yoichi1
    hi "You’re helping us out whether you like it or not, Wolfboy!"

    show hiro grin1 at p4_3
    voice audio.hiro_v_muchfun1
    hi "Besides, don’t you think it sounds fun!? We get to go around investigating and stuff!"

    show hiro excited1 at p4_3
    hi "It’s kinda like one of those mystery movies! You know, Gaymes Bond!"

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_insult2
    yi "Stupid! He’s a spy, not a detective."

    show hiro angry1 at p4_3
    voice audio.hiro_v_nah2
    hi "Whatever! "

    show natsumi thinking1 at p4_2
    voice audio.natsumi_v_unsure2
    n "W-Well, before we get distracted again, I just have to say…"
    n "…don’t you guys think it would cause a fuss if we just went around asking everyone about the photo incident?"

    show hiro confused1 at p4_3
    voice audio.hiro_v_question1
    hi "Everyone already knows Keitaro’s getting expelled… It’s probably okay for people to see we're doing something to stop it."

    hide natsumi_sleep
    hide natsumi thinking1
    show natsumi2_sleep at p4_2
    show natsumi2 shy2 at p4_2
    voice audio.natsumi_v_surprised2
    n "I guess you’re right… But are we going to ask the scoutmasters too?"

    show hunter talking1 at p4_1
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, I think it’s important to ask everyone who might have been involved… And that might just include the scoutmasters."

    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "Ha! Mr. Perfect is just scared he’ll get in trouble! I guess you decided your Good Noodle Nerd Award is more important than Frogboy."

    hide natsumi2_sleep
    hide natsumi2 shy2
    show natsumi_sleep at p4_2
    show natsumi panic2 at p4_2
    voice audio.natsumi_v_question3a
    n "W-What?! N-No! Of course not! Keitaro is more important!"
    n "A-And didn’t you just say you weren’t going to do this with us?"

    show hunter worry1 at p4_1
    voice audio.hunter_v_doubt2
    hu "G-Guys, I don’t think we should argue about this any longer… Sir Goro could have Keitaro expelled at any moment!"

    show hiro talking1 at p4_3
    voice audio.hiro_v_rush3
    hi "That’s right! Let’s go!"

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
    show hiro excited2 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    voice audio.hiro_v_celebrate2
    hi "Alright! Let's do this!"

    show natsumi thinking1 at p4_1
    voice audio.natsumi_v_conjunction8c
    n "So, where do we go first?"
    jump day19_investigationhunter

label day19_investigationhunter:
    $ shuffle_menu()
    $ working = False
    menu:
        hu "{i}(Hmm... We should check...){fast}{/i}"
        "Kitchen." if inv_aiden == False:
            jump day19_kitchenhunter
        "Mess Hall." if inv_edlee == False:
            jump day19_messhallhunter
        "I don't know." if inv_yoshi == False:
            jump day19_dontknowhunter
        "Campgrounds." if inv_seto == False:
            jump day19_campgroundhunter

label day19_kitchenhunter:
    $ working = True
    $ inv_aiden = True
    $ inv_left -= 1
    show hunter talking1 at p4_2
    voice audio.hunter_v_idea1a
    hu "Oh! I have an idea! Why don’t we ask Sir Aiden?"
    hu "He’s usually awake before everyone else! He might have even come across our suspect!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_compliment1b
    n "I think that’s a good idea, Hunter! Sir Aiden usually wakes up at the same time as Scoutmaster Yoshi!"
    n "I’m positive that he knows what happened during the morning! "

    show hunter talking3 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "If that’s the case then we should head to the mess hall."

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree2a
    hi "Yup! He’s probably working in the kitchen right now."

    voice audio.hunter_v_agree3a2
    hu "Alright then. Let’s head there now."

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
    hi "Not really, bro!"
    hi "We just wanted to ask you some questions."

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
    a "Ohh, so that’s what’s going on here! "
    a "You guys are having a little investigation, huh? That’s really cute! "

    show hiro sad1 at p5_3
    voice audio.hiro_v_aiden9
    hi "We’re serious, bro! We really don’t want Keitaro to leave the camp like this!"
    hi "We know that nobody will believe us if we don’t have any proof, so we’re trying to get some answers!"

    show aiden2 compassion2 at p5_5
    voice audio.aiden_v_sad1
    a "Aww~ Don’t worry, boys! Your big bro Aiden is on your side! I knew from the start that Keitaro would never do something like that! "
    a "As much I want to defend him from Gramps, I just don’t have the proof, same as you guys."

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
    a "Don’t fret, Natsumi! I’m just kidding around!"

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
    a "{i}(As soon as Yoshi and I were prepped, we headed straight to the campfire site of the night before.){/i}"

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
    t "Yeah, that's it!"

    show taiga2a sad4 sepia at right2
    voice audio.taiga_v_sad1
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
    hu "Taiga seemed to act rather odd in Sir Aiden’s story…"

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

    jump day19_afterinvhunter

label day19_messhallhunter:
    $ working = True
    $ inv_edlee = True
    show hunter talking1 at p4_2
    voice audio.hunter_v_surprised2
    hu "We can check the mess hall if you guys want. Everyone’s still having lunch now, after all!"

    show hiro talking2 at p4_3
    voice audio.hiro_v_agree1
    hi "That makes sense! There’s gotta be someone there who can help us!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_agree3a2
    hu "Alright, then! Let’s head there now."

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
    show hiro hungry1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    voice audio.hiro_v_hungry1
    hi "Hngh… I’m already getting hungry just from smelling the food..."

    show hunter angry1 at p4_2
    voice audio.hunter_v_hiro1
    hu "Don’t get too distracted, Hiro. We came here to get some answers, remember?"

    show hiro awkward2 at p4_3
    voice audio.hiro_v_playful1b
    hi "Oh yeah! Right!"

    $ inv_left -= 1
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
    yi "Those two are always hanging around that twerp."
    yi "If anyone’s gonna know what he’s been up to it should be them, right?"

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
    n "Oh! I just wanted to talk with you two, if that’s alright."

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
    l "Hmmm… Given the fact that Keitaro is about to face expulsion due to his own mischief…"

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
    n "But it’s also possible that someone else used Keitaro’s camera."

    show eduard annoyed1 at p6_2
    voice audio.eduard_v_angry2
    e "So, you’re saying we stole Keitaro’s camera, and it just magically appeared back in your tent along with that embarrassing photo?"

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
    l "Let’s just get it over with, Eduard. I don’t want these nincompoops trailing us all day begging for answers."

    show natsumi talking3 at p6_3
    voice audio.natsumi_v_thinking2a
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
    e "Okay, okay, jeez! Your questions are too specific! "
    e "I’m having a hard time remembering what happened then exactly, but I’ll try…"

    scene cg white with Dissolve(2.0)
    scene bg_tent_day sepia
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

    scene cg white with Dissolve(2.0)
    scene bg_messhall_day_crowd with dissolve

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

    jump day19_afterinvhunter

label day19_dontknowhunter:
    $ working = True
    $ inv_yoshi = True
    $ inv_left -= 1
    hide hunter_camp
    hide hunter thinking2
    hide hunter normal1
    hide hunter normal2
    show hunter2_camp at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking3
    hu "Hmm… I’m not sure where to go."

    show yoichi talking1 at p4_4
    voice audio.yoichi_v_conjunction1a1
    yi "How about we just go and ask Sheriff Brokeback himself?"

    show hunter2 talking1 at p4_2
    voice audio.hunter_v_conjunction2c
    hu "That’s actually a good idea… Scoutmaster Yoshi is definitely on our side on this one…!"

    show natsumi sad1 at p4_1
    voice audio.natsumi_v_thinking2a
    n "Umm… I don’t want to sound negative but wouldn’t Scoutmaster Yoshi disapprove of us making this topic any bigger than it should be?"
    n "Shouldn’t we ask somebody else?"

    hide hunter2_camp
    hide hunter2 talking1
    show hunter_camp at p4_2
    show hunter talking2 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "Well… we’re not exactly scheming. We’re just trying to prove that Keitaro didn’t take the picture!"

    show natsumi panic1 at p4_1
    voice audio.natsumi_v_but3
    n "But he’ll be suspicious when he sees we have the picture, won’t he?!"

    show natsumi sigh3 at p4_1
    voice audio.natsumi_v_sigh4
    n "We can’t afford to let Scoutmaster Yoshi know about any of this…!"

    show natsumi shy1 at p4_1
    voice audio.natsumi_v_worry4a
    n "If he finds out about what we did last night… *shivers* I don’t even want to think about what kind of punishment we’ll get then!"

    show yoichi annoyed1 at p4_4
    voice audio.yoichi_v_unsure4
    yi "You gotta be kidding me… We don’t have to show him the photo at all, stupid! "
    yi "We just have to ask him what he was doing back then, like we planned!"

    show hiro confused2 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Hmm… Wolfboy does have a point. Scoutmaster Yoshi might actually know something. He usually wakes up early after all!"

    show natsumi thinking3 at p4_1
    voice audio.natsumi_v_but4
    n "B-But, if Scoutmaster Yoshi did see something, he would’ve defended Keitaro, right?"

    show hiro confident2 at p4_3
    voice audio.hiro_v_boastful2
    hi "That’s why we’re investigating! We gotta know everyone’s perspective!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_natsumi2
    hu "Natsumi? Do you know where Scoutmaster Yoshi is?"

    hide natsumi_camp
    hide natsumi thinking3
    show natsumi2_camp at p4_1
    show natsumi2 awkward3 at p4_1
    voice audio.natsumi_v_thinking2b
    n "You guys are really making this hard for me…"

    show yoichi angry5 at p4_4
    voice audio.yoichi_v_rush4b
    yi "Don’t be a wuss and just tell us!"

    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "*sigh* I really don’t have a choice, do I?"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_unsure1
    n "Well, according to his schedule, he has a cleaning cycle for each part of the camp…"
    n "Like on Mondays, he cleans the office… while on Tuesdays, he cleans the pier—"

    show yoichi angry6 at p4_4
    voice audio.yoichi_v_omg2
    yi "OH, FOR GOD’S SAKE! JUST TELL US WHERE HE IS!" with vpunch

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi panic1 at p4_1
    voice audio.natsumi_v_panic1
    n "H-He should be at the obstacle course today…"

    hide yoichi_camp
    hide yoichi angry6
    show yoichi2_camp at p4_4
    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_apology3
    yi "Now that wasn’t so hard, was it?"

    show hunter talking2 at p4_2
    voice audio.hunter_v_agree2c
    hu "Okay, let’s go check there then! "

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

    show natsumi_camp at p7_1
    show natsumi normal1 at p7_1
    show hunter_camp at p7_2
    show hunter normal1 at p7_2
    show hiro_camp at p7_3
    show hiro normal1 at p7_3
    show yoichi_camp at p7_4
    show yoichi normal2 at p7_4
    show yoshinori_camp at p7_6
    show yoshinori normal1 at p7_6
    show yuri_camp at p7_7
    show yuri normal1 at p7_7
    voice audio.hunter_v_surprised1
    hu "There he is…! "
    hu "And Ms. Yuri is with him too!"

    show yoichi grin1 at p7_4
    voice audio.yoichi_v_agree8c2
    yi "Alright! Two birds with one stone."

    show yoichi angry1 at p7_4
    voice audio.yoichi_v_hey2
    yi "OI! Crazy Lady! Sheriff Brokeback!"

    show natsumi_camp at p6_1
    show natsumi angry2 at p6_1
    show hunter_camp at p6_2
    show hunter normal1 at p6_2
    show hiro_camp at p6_3
    show hiro normal1 at p6_3
    show yoichi_camp at p6_4
    show yoichi annoyed4 at p6_4
    show yoshinori_camp at p6_5
    show yoshinori normal1 at p6_5
    show yuri_camp at p6_6
    show yuri surprised1 at p6_6
    with move

    voice audio.yuri_v_surprised1a
    yu "O-Oh...!"
    yu "What brings you boys out here on the course?"

    show yoichi talking2 at p6_4

    yi "Well, we just wanna ask one simple thing: What were you doing at 7:00 in the morning when that picture of the old man was taken?"

    show natsumi angry1 at p6_1
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi..! That’s too straightforward...!"

    show yuri thinking1 at p6_6
    voice audio.yuri_v_thinking1
    yu "W-Wait a minute… Are you guys…?"

    show hunter talking2 at p6_2
    voice audio.hunter_v_doubt1
    hu "We’re trying to figure out what actually happened that morning, Ms. Yuri…"

    show yoshinori serious1 at p6_5
    voice audio.yoshinori_v_isee1
    yo "Oh... So it’s about that…"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p6_4
    show yoichi2 angry1 at p6_4
    voice audio.yoichi_v_sarcastic2
    yi "Of course, it’s about that! None of us here except for the old man want Keitaro expelled, anyway!"

    show yoshinori sad1 at p6_5
    voice audio.yoshinori_v_conjunction2a
    yo "But, as much as I want to defend him from Sir Goro, I don't have any proof either…"

    show yoichi2 angry3 at p6_4
    voice audio.yoichi_v_sigh2
    yi "It’s because he didn’t do it! He was framed!"

    show yoshinori surprised1 at p6_5
    voice audio.yoshinori_v_surprised3a
    yo "Framed? Who among the campers would go that far to get Keitaro in trouble?"

    show yoichi2 annoyed1 at p6_4
    voice audio.yoichi_v_sarcastic2
    yi "DUH! It has to be that stupid Taiga!"

    show yuri confused2 at p6_6
    voice audio.yuri_v_doubt2
    yu "Mr. Akatora? Well... Now that you mention it, Taiga never really seemed to get along with Keitaro well…"

    show yoshinori angry1 at p6_5
    voice audio.yoshinori_v_but1
    yo "But pointing fingers at him without any evidence is not acceptable either. "

    show yoichi2 angry1 at p6_4
    voice audio.yoichi_v_celebrate4a
    yi "Just tell us what we wanna know and we’ll leave!"

    voice audio.yoshinori_v_thinking1
    yo "Hmmm… So you’re all conducting an investigation to prove Keitaro’s innocence."

    voice audio.yoichi_v_annoyed5a1
    yi "Way to point out the obvious! "
    yi "You think we’re all just gonna stand around and let the old man kick our friend out?!"

    show yoshinori laugh2 at p6_5
    voice audio.yoshinori_v_laugh1
    yo "Haha… Very well then."

    show yoichi2 angry4 at p6_4
    voice audio.yoichi_v_confused1
    yi "Huh?! What’s so funny?!"

    show yoshinori compassion1 at p6_5
    voice audio.yoshinori_v_conjunction8a
    yo "N-Nothing. I just can’t believe what I’m hearing right now…"
    yo "To see you would all go this far for Keitaro… it just shows how much you’ve really learned here in Camp Buddy."

    voice audio.yoshinori_v_impressed5c
    yo "I can’t help but be proud by how much all of you have matured."

    show yoshinori talking2 at p6_5
    voice audio.yoshinori_v_conjunction4a
    yo "To be quite honest, I’ve been thinking of how I can convince Sir Goro to withdraw Keitaro’s expulsion too…"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p6_5
    show yoshinori2 talking1 at p6_5
    voice audio.yoshinori_v_compassion2a
    yo "But now that I see the four of you taking action, I give you my full support!"

    show yoichi2 talking4 at p6_4
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah! Save your cheesy speech and just tell us what you know!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p6_5
    show yoshinori talking3 at p6_5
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
    show natsumi_camp at p6_1
    show natsumi awkward1 at p6_1
    show hunter_camp at p6_2
    show hunter confused1 at p6_2
    show hiro_camp at p6_3
    show hiro awkward2 at p6_3
    show yoichi_camp at p6_4
    show yoichi annoyed1 at p6_4
    show yoshinori_camp at p6_5
    show yoshinori normal1 at p6_5
    show yuri_camp at p6_6
    show yuri normal1 at p6_6
    with dissolve

    voice audio.natsumi_v_yoshinori3
    n "S-Scoutmaster Yoshi… I think we’re getting a little sidetracked…"

    show yoshinori confident1 at p6_5
    voice audio.yoshinori_v_surprised4a
    yo "Oh! I was just telling it exactly how it happened!"

    show natsumi sigh1 at p6_1
    voice audio.natsumi_v_sigh3
    n "*sigh* That does sound just like something Scoutmaster Yuri would say…"

    hide yuri_camp
    hide yuri normal1
    show yuri2_camp at p6_6
    show yuri2 fangirl1 at p6_6
    voice audio.yuri_v_conjunction5b
    yu "I mean who could resist right?! I just had to know all the details at that moment, so that I could—"

    show yoshinori talking3 at p6_5
    voice audio.Yoshinori_v_conjunction1a
    yo "EHEM! As I was saying…"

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
    hide yuri2_camp
    hide yuri2 fangirl1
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
    a "Jeez, they must’ve really been tired last night!"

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

    show natsumi_camp at p6_1
    show natsumi normal1 at p6_1
    show hunter_camp at p6_2
    show hunter normal2 at p6_2
    show hiro_camp at p6_3
    show hiro normal2 at p6_3
    show yoichi_camp at p6_4
    show yoichi annoyed1 at p6_4
    show yoshinori_camp at p6_5
    show yoshinori talking1 at p6_5
    show yuri_camp at p6_6
    show yuri normal1 at p6_6

    voice audio.yoshinori_v_thinking1
    yo "I think that’s all I can remember from that morning."
    yo "When I was headed towards your tent to wake you up, it seems that you guys were already awake and laughing."

    voice audio.yoichi_v_surprised2b
    yi "Well, that was useless!" with vpunch
    yi "You didn’t even see our suspect!"

    show hunter talking2 at p6_2
    voice audio.hunter_v_denial1
    hu "But there was a really important part in Scoutmaster Yoshi’s story!"
    hu "We now know that the camera was not in Keitaro’s possession during the time the picture was taken!"

    show yoshinori thinking1 at p6_5
    voice audio.yoshinori_v_thinking1
    yo "Now that I think about it, it is rather odd that Keitaro’s camera was not with him at that time. "

    show yuri thinking1 at p6_6
    voice audio.yuri_v_conjunction5a
    yu "Keitaro did defend himself from that at the beach then… which made him tell Sir Goro about the night swimming..."

    show yoshinori talking1 at p6_5
    voice audio.yoshinori_v_conjunction5a
    yo "Though I’m not exactly sure how our side of the story could contribute to your investigation."

    show hunter talking1 at p6_2
    voice audio.hunter_v_denial4
    hu "If we manage to piece all the stories together, Sir Goro will have no choice but to see that Keitaro isn't responsible for that picture!"

    show yuri smile1 at p6_6
    voice audio.yuri_v_conjunction6c2
    yu "That actually sounds like it'll work~!"

    show natsumi talking1 at p6_1
    voice audio.natsumi_v_agree3a
    n "R-Right… T-Thank you, Scoutmaster Yoshi and Scoutmaster Yuri! We really appreciate your help!"

    show yuri talking1 at p6_6
    voice audio.yuri_v_gratitude4a2
    yu "Thank you boys again for everything you’re doing for Keitaro…"

    show yuri smile1 at p6_6
    yu "It just goes to show how important Keitaro is to all of you and the camp."

    show natsumi smile1 at p6_1
    voice audio.natsumi_v_laugh4d
    n "It’s truly our pleasure! We’ll do our best with the investigation!"

    show yoshinori smile1 at p6_5
    voice audio.yoshinori_v_compassion1b
    yo "In the meantime, we, your scoutmasters, will come up with a way to try and talk with Sir Goro again to convince him to retract Keitaro’s expulsion."
    yo "We wish you well with your investigation! We’ll go ahead now!"

    hide yoshinori_camp
    hide yoshinori smile1
    hide yuri_camp
    hide yuri smile1
    with dissolve

    show natsumi_camp at p4_1
    show natsumi grin1 at p4_1
    show hunter_camp at p4_2
    show hunter talking2 at p4_2
    show hiro_camp at p4_3
    show hiro normal2 at p4_3
    show yoichi_camp at p4_4
    show yoichi annoyed1 at p4_4
    with move

    jump day19_afterinvhunter

label day19_campgroundhunter:
    $ working = True
    $ inv_seto = True
    $ inv_left -= 1
    hide hunter_camp
    hide hunter thinking2
    hide hunter normal1
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "I think I saw Felix and Seto walk by just a second ago…"
    hu "Maybe they’re still around? We could ask them."

    show hunter2 talking2 at p4_2
    hu "If I remember correctly, their tent was the closest to Sir Goro’s tent."
    hu "They might know something about the incident."

    show yoichi talking2 at p4_4
    voice audio.yoichi_v_agree8b2
    yi "Sounds like a plan, Twinkerbell."

    voice audio.hunter_v_agree2c
    hu "Alright, let’s go see them now. "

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
    s "We heard what happened with Keitaro…"

    show felix worry1 at p6_1
    voice audio.felix_v_agree1b
    f "Yeah… I’m really sorry that happened to him…"
    f "You guys must be really upset..."

    show hunter talking2 at p6_4
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, we were all shocked about what happened…"

    show felix amazed1 at p6_1
    voice audio.felix_v_amazed1c
    f "But wow, Hunter! I was really surprised by how you defended Keitaro from Sir Goro back then!"

    show seto talking3 at p6_2
    voice audio.seto_v_agree2b
    s "Me too! I wouldn’t have the balls to talk back to the old man like that!"

    show felix talking5 at p6_1
    voice audio.felix_v_thinking1b
    f "I wish I had the courage to stand up for my friends too…!"

    show seto talking3 at p6_2
    voice audio.seto_v_conjunction1c
    s "Anyways, you guys looked like you needed something from us?"

    show hunter talking1 at p6_4
    voice audio.hunter_v_surprised1
    hu "Oh, right! We were wondering if you could help us."

    show seto confused2 at p6_2
    voice audio.seto_v_surprised6c1
    s "Oh? With what?"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p6_4
    show hunter2 thinking1 at p6_4
    voice audio.hunter_v_doubt1
    hu "We think that Keitaro might have been framed for taking that picture, and we’re trying to help clear his name."

    voice audio.seto_v_confused1a
    s "Framed, huh? I guess I wasn’t the only one who thought that too."
    s "I don’t believe Keitaro would pull a prank like that, especially on the camp president."

    show felix talking2 at p6_1
    voice audio.felix_v_agree1c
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
    hu "Did you guys notice anything suspicious around 7:00AM on our third day back at the beach?"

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
    s "Hey, it’s not my fault! There’s always some steamy action going on in the game, and it’s not like you can stop in the middle of a scene!"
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
    s "Alright, alright! You caught me… Sheesh! I was just trying to help you guys; you didn’t have to go full bad cop on me!"

    show seto talking4 at p6_2
    voice audio.seto_v_thinking2d
    s "I swear I didn’t take that picture! But I was also outside that time because… well…"

    voice audio.yoichi_v_rush4b
    yi "Just spill the beans already!"

    show seto talking4 at p6_2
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
    voice audio.natsumi_v_unsure1d
    n "Well, that is perfectly understandable! Masturbation is part of a healthy morning routine!"

    hide hiro_camp
    hide hiro panic1
    show hiro2_camp at p6_5
    show hiro2 talking1 at p6_5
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
    s "It’s already embarrassing just admitting all of this, so would you all just let me finish my story?"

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

    show hunter talking3 at p6_4
    voice audio.hunter_v_agree1b
    hu "Yes, I’m sure this information will be useful one way or another."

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

    hide hiro2_camp
    hide hiro2 relief1
    show hiro_camp at p4_3
    show hiro normal1 at p4_3
    show hunter compassion5 at p4_2
    voice audio.hunter_v_gratitude3
    hu "T-Thanks Yoichi. I just wanted to help clear Keitaro’s name too…"
    hu "Although, I wouldn’t have been able to admit something like that if I were in his shoes…"

    jump day19_afterinvhunter

label day19_afterinvhunter:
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

        show hunter talking2 at p4_2
        voice audio.hunter_v_doubt1
        hu "I think we still need to gather more information."

        show natsumi talking3 at p4_1
        voice audio.natsumi_v_agree3a
        n "I agree… There could still be more people we can ask about this."

        show hunter thinking2 at p4_2
        voice audio.hunter_v_thinking4
        hu "Hearing from just one witness isn't enough evidence to justify our speculations about Taiga…"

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
        yi "Fine…"

        hide hiro2_camp
        hide hiro2 confused1
        show hiro_camp at p4_3
        show hiro normal1 at p4_3
        hide yoichi2_camp
        hide yoichi2 sigh1
        show yoichi_camp at p4_4
        show yoichi normal1 at p4_4
        show natsumi talking1 at p4_1
        voice audio.natsumi_v_agree5a
        n "Alright! Now where do we go next?"

        jump day19_investigationhunter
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
        n "However… Taiga was in both of their stories. We seem to be getting somewhere…"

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
        show yoichi talking1 at p4_4
        voice audio.yoichi_v_agree8b2
        yi "Alright, so where do we go this time?"

        jump day19_investigationhunter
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
        show hiro confused1 at p4_3
        voice audio.hiro_v_thinking1
        hi "Hmmm… Where else haven’t we checked?"

        if inv_aiden == False and inv_edlee == True and inv_yoshi == True and inv_seto == True:
            jump day19_kitchenhunter
        elif inv_aiden == True and inv_edlee == False and inv_yoshi == True and inv_seto == True:
            jump day19_messhallhunter
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == False and inv_seto == True:
            jump day19_dontknowhunter
        elif inv_aiden == True and inv_edlee == True and inv_yoshi == True and inv_seto == False:
            jump day19_campgroundhunter

    show hiro confident1 at p4_3
    voice audio.hiro_v_thinking3a
    hi "I think we’ve asked enough people!"

    hide hiro_camp
    hide hiro confident1
    show hiro2_camp at p4_3
    show hiro2 talking1 at p4_3
    voice audio.hiro_v_thinking1
    hi "Although we might need a little bit of thinking to put all the pieces together."

    show yoichi angry1 at p4_4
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
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* I overslept again…"

    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh4
    k "I guess I was really exhausted with all that’s happened…"

    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "Huh… Where is everybody?"

    show keitaro2 thinking3 at center
    voice audio.keitaro_v_thinking5a
    k "Hmmm… Maybe they’re all about to have lunch in the mess hall?"

    play sound doorknock
    show keitaro2_sleep at right
    show keitaro2 thinking3 at right
    with move

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking5 at center
    with dissolve

    voice audio.yoshinori_v_greeting3a
    yo "Hello, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 thinking3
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

    show keitaro confused3 at right
    voice audio.keitaro_v_surprised6
    k "Haha, well, I guess I do, Ms. Yuri. "
    k "Is there something you guys needed, Scoutmaster Yoshi?"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_conjunction8a
    yo "Well, Keitaro… It’s about the decision Sir Goro has made regarding you and the incident from the beach…"

    show keitaro panic2 at right
    voice audio.keitaro_v_aah2
    k "A-Ah…"

    hide keitaro_sleep
    hide keitaro panic2
    show keitaro2_sleep at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_apology2
    k "I-I’m really sorry for all the trouble I’ve caused… But I don’t know how else I can prove that I wasn’t the one who did it…"

    show yuri compassion1 at left
    voice audio.yuri_v_keitaro6
    yu "No, Keitaro… If anyone should be sorry, it should be us. Even as your scoutmasters, we’re powerless to do anything about your expulsion…"

    voice audio.keitaro_v_well2
    k "I was allowed to bring that camera with me, and to find out that it was the cause of all this… I can’t help but feel responsible…"

    show yoshinori talking5 at center
    voice audio.yoshinori_v_conjunction6a
    yo "But we’re here to tell you, that none of us here really believe that you could’ve ever committed such a prank like that."

    show yuri talking2 at left
    voice audio.yuri_v_conjunction5c2
    yu "In fact... all your friends are asking all around the camp trying to prove your innocence…"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at right
    show keitaro surprised1 at right
    voice audio.keitaro_v_surprised7
    k "They’re doing what…?"

    show yuri talking1 at left
    voice audio.yuri_v_agree2a
    yu "You heard right, Keitaro. They went to us a while ago asking us about what we were doing the morning the incident happened."

    show yoshinori compassion1 at center
    voice audio.yoshinori_v_keitaro5
    yo "Your friends really care about you. They don’t want you to leave no matter what…"
    yo "I can assure you that they are doing their best to fix things."

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at right
    show keitaro2 shy3 at right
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
    yo "And we will be asking you to join us to speak with him, face to face, and settle this once and for all."

    show keitaro2 sad2 at right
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
    yu "T-That’s right… When Yoshi told me, it all made perfect sense."

    show yuri sigh1 at left
    voice audio.yuri_v_sigh1
    yu "*sigh* I just hope Dad isn't so closed-minded when we do discuss this all with him again… It’s ridiculous, the way he handles things now…"
    yu "I kinda miss the old days, when he wasn’t this moody and unreasonable…"

    show yoshinori sad2 at center
    voice audio.yoshinori_v_sigh1
    yo "I still remember how honorable he was back then. He was the one who molded me to be as righteous as he was in the first place."

    show yuri angry2 at left
    voice audio.yuri_v_ugh1a
    yu "I just can’t get why he would be this furious over one embarrassing picture…"

    $ shuffle_menu()
    $ working = False
    menu:
        yu "I just can’t get why he would be this furious over one embarrassing picture…{fast}"
        "I would have done the same thing.":
            $ working = True
            $ score_hunter -= 1
            show keitaro2 worry1 at right
            voice audio.keitaro_v_well2
            k "I would’ve probably done the same thing if I were in Sir Goro’s shoes, though…"

            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at right
            show keitaro talking2 at right
            voice audio.keitaro_v_but2
            k "But I think we’re doing what’s right by reaching out to him."
        "No one deserves to be humiliated like that.":
            $ working = True
            show keitaro2 worry1 at right
            voice audio.keitaro_v_well2
            k "He didn’t deserve to be humiliated like that in front of everyone…"

            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at right
            show keitaro talking2 at right
            voice audio.keitaro_v_but2
            k "But I think we’re doing what’s right by reaching out to him."
        "He's our camp president.":
            $ working = True
            $ score_hunter += 1
            show keitaro2 worry1 at right
            voice audio.keitaro_v_well2
            k "Though I do understand why Sir Goro acted the way he did…"
            k "I mean… he’s the camp president, and everyone should respect him…"

            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at right
            show keitaro talking2 at right
            voice audio.keitaro_v_but2
            k "But that just means it’s worth reaching out to him as our scoutmaster as well."
        "He's only doing what he thinks is best for the camp.":
            $ working = True
            $ score_hunter += 1
            show keitaro2 worry1 at right
            voice audio.keitaro_v_well2
            k "Though I do understand why Sir Goro acted the way he did…"
            k "I mean… he’s only doing what he thinks is best for the camp..."
            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at right
            show keitaro talking2 at right
            voice audio.keitaro_v_but2
            k "But that just means it’s worth reaching out to him as our scoutmaster as well."
    k "I really want to believe that Sir Goro is someone who can see past beyond this… "

    show yoshinori talking1 at center
    voice audio.yoshinori_v_surprised2c
    yo "I can’t believe that, even after this whole mess, you’re still looking up to him with such respect."
    yo "This is exactly the reason why I wanted you to come with us when we talk to Sir Goro again."

    show yuri talking1 at left
    voice audio.yuri_v_goodbye2b
    yu "Now, you should get dressed so we can settle this issue for good! "

    show keitaro talking1 at right
    voice audio.keitaro_v_yesmaam1a
    k "Yes, ma’am!"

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
    voice audio.hunter_v_conjunction4b1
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
    n "Lets see, if we put everything together… Taiga got up really early and left. "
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
    n "It’s true, the times all fit together…. But the problem is even after all that we still don’t have anything solid to show Sir Goro."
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

    show natsumi2 sad6 at p5_1
    voice audio.natsumi_v_unsure1
    n "You know why we had to do it, Keitaro… "

    show hunter talking2 at p5_4
    voice audio.hunter_v_encourage2
    hu "We knew from the start that you wouldn’t do something like that, so we had to do something to prove to the scoutmasters you were innocent."
    hu "I’m quite relieved we were able to clear your name in the end…"

    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_agree3a
    n "We wouldn’t have been able to stand it if we had let you get expelled for something you didn’t do, after all."

    show yoichi talking1 at p5_5
    voice audio.yoichi_v_agree9a1
    yi "Yeah! This camp wouldn’t be fun at all without you around!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_3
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

    show hunter laugh2 at p5_4
    voice audio.hunter_v_laugh2
    hu "I’m just glad to see you smiling again, Keitaro."

    show yoichi relief1 at p5_5
    voice audio.yoichi_v_hehe2
    yi "It’s about time! That emo look doesn’t suit you, Frogboy!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi talking2 at p5_1
    voice audio.natsumi_v_thinking2a
    n "I’m curious, why were you with Sir Goro, Keitaro?"

    show keitaro worry1 at p5_3
    voice audio.keitaro_v_well1
    k "Well, Scoutmaster Yoshi and Ms. Yuri came by to visit me earlier. They explained how they wanted me to go with them to speak to Sir Goro."
    k "They told me no one believed I could’ve pulled that prank on him and that you guys were all asking people around for proof to save me from getting expelled."

    show keitaro thinking2 at p5_3
    voice audio.keitaro_v_thinking5a
    k "Then we all went to the office together to try and convince him we were telling the truth."
    k "When we went to talk to him, Sir Goro was as furious as you’d expect."

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_thinking1
    k "It actually got heated for a while… but then Ms. Yuri somehow calmed Sir Goro down."
    k "Scoutmaster Yoshi then began explaining his suspicions of Taiga, which made Sir Goro want to go find Taiga and ask for the truth himself… "

    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_but2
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
    yi "Are you for real? After all he put us through, you’re still worried about him?"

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
    hi "Jeez, Keitaro really is a saint… There’s no way I could have that much patience."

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

    show yuri_camp at p6_6
    show yuri talking1 at p6_6
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Hello, boys~"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at p6_3
    show keitaro talking1 at p6_3
    voice audio.keitaro_v_yuri2
    k "S-Scoutmaster Yuri!"

    show yuri talking2 at p6_6
    voice audio.yuri_v_conjunction5d1
    yu "That was quite the scene you all had with Taiga back there."
    yu "But… it’s safe to finally say you boys were right all along."

    show yoichi confident2 at p6_5
    voice audio.yoichi_v_hah1
    yi "Hah! Of course, we were!"

    show yuri talking1 at p6_6
    voice audio.yuri_v_conjunction2
    yu "Anyway, Keitaro, if you don’t mind, could you come with me for a moment?"
    yu "My father wants to speak with you."

    show keitaro talking2 at p6_3
    voice audio.keitaro_v_agree5a
    k "Yes, Ms. Yuri."

    hide keitaro_camp
    hide keitaro talking2
    hide yuri_camp
    hide yuri talking1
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
    show yoichi2 angry2 at p4_4
    voice audio.yoichi_v_apology3
    yi "That old geezer better not be doing anything stupid to Frogboy!"

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_disagree3a
    n "You heard Scoutmaster Yuri; it won’t be anything like that.…"

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p4_1
    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_unsure2
    n "Although I do have to admit, I’m a bit worried as well…"

    hide hiro_camp
    hide hiro worry1
    show hiro2_camp at p4_2
    show hiro2 sigh2 at p4_2
    voice audio.hiro_v_sigh1
    hi "*sigh* I hope everything turns out okay…"

    voice audio.hunter_v_keitaro6a
    hu "Keitaro…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_office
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

    show taiga2_camp at p5_5
    show taiga2 shy1 at p5_5
    show goro_camp at p5_4
    show goro talking1 at p5_4
    with move

    show yuri_camp at p5_1
    show yuri talking2 at p5_1
    show keitaro2_camp at p5_2
    show keitaro2 normal2 at p5_2
    show yoshinori_camp at p5_3
    show yoshinori talking1 at p5_3
    with dissolve

    yu "Dad, I’ve brought Keitaro like you asked."

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p5_2
    show keitaro surprised3 at p5_2
    k "{i}(Taiga!){/i}"

    show keitaro normal2 at p5_2
    voice audio.keitaro_vs24_line1
    k "G-Good evening, sir…"

    show goro talking2 at p5_4
    voice audio.goro_vs24_line2
    g "I’ve been speaking to Mr. Akatora here, and it’s clear to me now that you didn’t take the photo we accused you of taking."

    show goro talking7 at p5_4
    voice audio.goro_vs24_line3
    g "You shouldn’t have taken the punishment onto yourself for everyone else, though."

    hide goro_camp
    hide goro talking7
    show goro2_camp at p5_4
    show goro2 talking5 at p5_4
    voice audio.goro_vs24_line4
    g "I didn’t bring you here to give you a lecture. I want to let you know that my decision to expel you has been lifted."

    show keitaro talking1 at p5_2
    voice audio.keitaro_vs24_line2
    k "T-thank you, sir…!"

    show goro2 angry8 at p5_4
    voice audio.goro_vs24_line5
    g "I will instead be expelling Mr. Akatora. His reckless behavior this year, as well as his record from last year, proves that he’s unfit to be a camper here."

    show taiga2 sad4 at p5_5
    t "..."

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_2
    show keitaro2 worry1 at p5_2
    voice audio.keitaro_vs24_line3
    k "Y-You’re expelling Taiga?"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at p5_4
    show goro talking8 at p5_4
    voice audio.goro_vs24_line6
    g "That’s right. He has already caused so much trouble at this camp this year. If he is allowed to stay here, he will only disrupt the camp further."

    show keitaro2 worry3 at p5_2
    voice audio.keitaro_vs24_line4
    k "S-Sir… if I may? I don’t think Taiga should be kicked out."
    voice audio.keitaro_vs24_line5
    k "I think you should give him another chance."

    show taiga2 worry1 at p5_5
    t "...!"

    hide goro_camp
    hide goro talking8
    show goro2_camp at p5_4
    show goro2 confused3 at p5_4
    voice audio.goro_vs24_line7
    g "What are you saying, boy? "

    show goro2 talking5 at p5_4
    voice audio.goro_vs24_line8
    g "You do realize that if it weren’t for what he did, you wouldn’t have faced expulsion."
    voice audio.goro_vs24_line9
    g "Why do you possibly think that he shouldn’t be expelled?"

    show keitaro2 worry1 at p5_2
    voice audio.keitaro_vs24_line6
    k "W-Well… I know what Taiga did was wrong. And I am upset that we aren’t really the friends I thought we were…"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_vs24_line7
    k "But… if we kick him out of the camp, he’ll never learn anything..."

    show yoshinori talking5 at p5_3
    voice audio.yoshinori_vs24_line2
    yo "I have to agree with Keitaro, sir."

    show goro2 surprised4 at p5_4
    voice audio.goro_vs24_line10
    g "Do you seriously want this boy to stay here after all he’s done? He has caused so much trouble for you and everyone else."

    show yoshinori talking2 at p5_3
    voice audio.yoshinori_vs24_line3
    yo "I am their leader; it is my duty to teach my scouts and guide them to do the right thing. "
    voice audio.yoshinori_vs24_line4
    yo "Taiga wouldn’t have done this in the first place if I had done my job properly…"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p5_3
    show yoshinori2 talking3 at p5_3
    voice audio.yoshinori_vs24_line5
    yo "Forcing him out of the camp would just mean I gave up on him. I believe it’s still worth giving him another chance!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p5_2
    show keitaro2 talking1 at p5_2
    voice audio.keitaro_vs24_line8
    k "And besides, everybody deserves a second chance right, Taiga? "

    show taiga2 sad1 at p5_5
    t "..."

    hide goro2_camp
    hide goro2 surprised4
    show goro_camp at p5_4
    show goro talking7 at p5_4
    voice audio.goro_vs24_line11
    g "You surprise me, Mr. Nagame. I wouldn’t expect you to defend and forgive this boy after everything he’s done to you."

    show goro talking2 at p5_4
    voice audio.goro_vs24_line12
    g "Perhaps I was wrong about you, after all."
    voice audio.goro_vs24_line13
    g "You really are a shining example of what a scout should be."

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_vs24_line9
    k "T-Thank you, sir…"

    show goro talking8 at p5_4
    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p5_3
    show yoshinori compassion1 at p5_3
    voice audio.goro_vs24_line14
    g "The same goes for you, Yoshinori."
    voice audio.goro_vs24_line15
    g "This boy is proof that you have guided your scouts well, and that at least some of them have learned what it means to be a good camper."

    show goro talking9 at p5_4
    voice audio.goro_vs24_line16
    g "I will respect both of your wishes, as I believe it’s only fitting that the one most affected by his mischief should decide his punishment."
    voice audio.goro_vs24_line17
    g "Let me be clear, though - this is your last chance, Mr. Akatora."

    show goro angry8 at p5_4
    voice audio.goro_vs24_line18
    g "If you wish to stay in this camp, I insist you apologize to Mr. Nagame right here."

    show taiga2 sad4 at p5_5
    t "..."

    show goro annoyed2 at p5_4
    voice audio.goro_vs24_line19
    g "Well? What will it be boy? "

    show taiga2 shy4 at p5_5
    voice audio.taiga_vs24_line1
    t "I-I’m s-sorry…"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p5_2
    show keitaro2 sad2 at p5_2
    voice audio.keitaro_vs24_line10
    k "Taiga…"

    hide goro_camp
    hide goro annoyed2
    show goro2_camp at p5_4
    show goro2 talking9 at p5_4
    voice audio.goro_vs24_line20
    g "Now, go back to your cabin and think about what you’ve done. Be thankful that Mr. Nagame here is kind enough to give you another chance."
    voice audio.goro_vs24_line21
    g "I’ll be here watching you to make sure you don’t stir up any more trouble. You’re dismissed."

    show taiga2 angry7 at p5_5
    voice audio.taiga_vs24_line2
    t "Tch… "

    hide taiga2_camp
    hide taiga2 angry7
    with dissolve

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show goro2_camp at p4_4
    show goro2 talking4 at p4_4
    with move

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p4_2
    show keitaro normal2 at p4_2
    voice audio.goro_vs24_line22
    g "My previous scouts would have thought about nothing but revenge for the actions Mr. Akatora committed against you."
    voice audio.goro_vs24_line23
    g "And the dedication your friends showed in standing up for you and never giving into pressure is admirable."

    show goro2 talking5 at p4_4
    voice audio.goro_vs24_line24
    g "It’s been a very long time since we’ve seen something like that in this camp..."
    voice audio.goro_vs24_line25
    g "You truly remind me of how things used to be when I was still a scoutmaster myself."

    show goro2 talking6 at p4_4
    voice audio.goro_vs24_line26
    g "I now see what Yoshinori here sees in you. He made the right decision to take you in."

    show goro2 talking3 at p4_4
    voice audio.goro_vs24_line27
    g "Thank you for behaving so responsibly. You have my formal apology for the accusation I made against you and all the trouble that came with it."
    voice audio.goro_vs24_line28
    g "In addition, be sure to thank your friends. If they hadn't pursued this, I would have never known what really happened."

    show goro2 talking2 at p4_4
    voice audio.goro_vs24_line29
    g "Their dedication to you as their friend is quite commendable."

    show keitaro talking1 at p4_2
    voice audio.keitaro_vs24_line11
    k "Thank you too, sir! I apologize for all the trouble we’ve caused!"

    show goro2 talking9 at p4_4
    voice audio.goro_vs24_line30
    g "Yoshinori, I’d like you to resume the activities first thing in the morning. We are not letting this issue halt your productive streak so far."

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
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
    $ location = location_campsite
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
    t "Well two can play at that game, Keitaro! I’m not done with you yet!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day20_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
