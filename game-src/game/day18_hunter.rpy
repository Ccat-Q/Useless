label day18_hunter:
    $ day = timeline_day18
    $ day_num = "Day 18"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show keitaro2_sleep at center
    show keitaro2 tired3 at center
    voice audio.keitaro_v_mnn1a
    k "Hnn… What time is it…?"

    show keitaro2_sleep at right3
    show keitaro2 tired3 at right3
    with move

    show hunter_sleep at left3
    show hunter smile1 at left3
    with dissolve

    voice audio.hunter_v_greeting3
    hu "Oh, good morning, Keitaro."

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at right3
    show keitaro panic1 at right3
    voice audio.keitaro_v_surprised7
    k "Eh…? What are you doing on the side of my bed, Hunter?"

    show hunter talking2 at left3
    voice audio.hunter_v_conjunction4a2
    hu "Well, I was waiting for you to get up."

    show hunter shy1 at left3
    hu "But it’s alright. I haven’t been up for too long. I just woke up around five minutes ago."

    show keitaro compassion3 at right3
    voice audio.keitaro_v_oh4
    k "Oh, I see… Where is everyone?"

    show hunter thinking2 at left3
    voice audio.hunter_v_thinking1
    hu "I think they went out to get some lunch. It’s about that time, anyway…"

    hide hunter_sleep
    hide hunter thinking2
    show hunter2_sleep at left3
    show hunter2 thinking1 at left3
    voice audio.hunter_v_doubt2
    hu "We really just woke up late from last night’s… uhmm…"

    hide keitaro_sleep
    hide keitaro compassion3
    show keitaro2_sleep at right3
    show keitaro2 laugh1 at right3
    voice audio.keitaro_v_laugh2
    k "Haha, yeah. Sorry if your sleep schedule is a bit off because of me."

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at left3
    show hunter talking1 at left3
    voice audio.hunter_v_disagree2
    hu "No! Not at all! I really enjoyed what we did last night!"

    voice audio.hiro_v_question2
    hi "Enjoyed what?"

    show hunter_sleep at p5_1
    show hunter surprised1 at p5_1
    show keitaro2_sleep at p5_2
    show keitaro2 laugh1 at p5_2
    with move

    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 laugh1
    show keitaro_sleep at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "O-Oh, hey guys! Good morning!"

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_surprised6
    k "Hmm? You guys are already in uniform… We didn’t miss any activity this morning, did we…?"

    show natsumi surprised1 at p5_3
    voice audio.natsumi_v_surprised1
    n "Oh, not at all, Keitaro! We just got dressed to have lunch at the mess hall."
    n "You and Hunter were sleeping so peacefully, so we didn’t bother to wake you up."

    show yoichi confused1 at p5_5
    voice audio.yoichi_v_hey1
    yi "Just where the hell did you two run off to last night? "

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_unsure1
    n "We were all up quite late waiting for you guys to come back to tell us any news… but we all fell asleep…"

    show hiro confused3 at p5_4
    voice audio.hiro_v_thinking3a
    hi "And what’s this stuff about you guys 'enjoying' last night? I thought Keitaro was upset?"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "For all we know, all that sulky crap last night might be just their act to ‘get some’ out there!"

    show keitaro panic1 at p5_2
    voice audio.keitaro_v_aah2
    k "A-Ahh… we… umm…"

    show hunter talking1 at p5_1
    voice audio.hunter_v_conjunction2c
    hu "We stumbled on a really nice spot last night to watch the stars, actually. I was hoping it would make Keitaro feel a little better."

    show yoichi talking3 at p5_5
    voice audio.yoichi_v_agree2
    yi "Okay, that actually sounds like something you’d do, Twinkerbell."

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_unsure1d
    n "Well, it looks like it worked at least! Keitaro looks a bit livelier today~!"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at p5_2
    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_apology2
    k "I’m sorry if I made you all worry… I was just really nervous about Sir Goro's decision to expel me from the camp."
    k "But I realized it would only upset me the more I think about it."

    show hunter smile2 at p5_1
    voice audio.hunter_v_agree1b
    hu "That’s right, Keitaro! There’s no use trying to solve something we have no control over."
    hu "We just have to trust our scoutmasters to make the right decision!"

    show natsumi amazed1 at p5_3
    voice audio.natsumi_v_impressed2
    n "Wow, Hunter! I didn’t expect you to say something like that!"

    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Heh. He’s starting to sound a lot like Frogboy here. Better not sulk again today, or Twinkerbell here’s gonna take your spot!"

    show keitaro2 laugh1 at p5_2
    voice audio.keitaro_v_dontworry1
    k "Haha, don’t worry about me, guys. I’m really fine.."

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree5a
    n "If that’s the case, maybe you should go get changed and have lunch! We already had ours since you guys were still asleep."

    show hunter surprised3 at p5_1
    voice audio.hunter_v_surprised2
    hu "Oh, right! You must be feeling hungry, Keitaro!"

    hide keitaro2_sleep
    hide keitaro2 laugh1
    show keitaro_sleep at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree4b
    k "A-Ah, yeah…! I should go get changed first! Let’s go Hunter!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_agree2a
    hu "Sure, Keitaro!"

    hide keitaro_sleep
    hide keitaro talking1
    with dissolve

    show hunter_sleep at p5_2
    show hunter smile1 at p5_2
    show natsumi_camp at p5_4
    show natsumi surprised1 at p5_4
    show hiro_camp at p5_5
    show hiro surprised1 at p5_5
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    with move

    voice audio.yoichi_v_hey1
    yi "Oh, no you don’t. You stay here."

    show hunter_sleep at p4_1
    show hunter confused1 at p4_1
    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    show natsumi_camp at p4_3
    show natsumi worry1 at p4_3
    show hiro_camp at p4_4
    show hiro surprised1 at p4_4
    with move

    voice audio.hunter_v_surprised3b
    hu "W-Wha—?"

    hide natsumi_camp
    hide natsumi worry1
    show natsumi2_camp at p4_3
    show natsumi2 talking2 at p4_3
    voice audio.natsumi_v_wait4
    n "Before you go with Keitaro, Hunter… we wanted to fill you in on what we talked about last night while you two were away…"

    show hunter talking2 at p4_1
    voice audio.hunter_v_surprised1
    hu "O-Oh…? What did you guys talk about?"

    show natsumi2 talking3 at p4_3
    voice audio.natsumi_v_unsure1b
    n "W-Well… ever since we found out there was a chance Keitaro would leave camp, we couldn’t help but get just as worried about him…"
    n "I mean, we've all been having so much fun together that it's hard to imagine the rest of this summer without him..."

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_4
    show hiro2 sad3 at p4_4
    voice audio.hiro_v_thinking3a
    hi "I was the one who dragged him to join this camp too… I don’t want his experience here end just like that…"
    hi "And since we’re all really close friends with Keitaro... we decided to try and do something about it."

    show yoichi talking1 at p4_2
    voice audio.yoichi_v_agree9a2
    yi "Yeah. Sitting around and waiting for a miracle wouldn’t solve a damn thing."

    show hunter thinking2 at p4_1
    voice audio.hunter_v_thinking1
    hu "What did you guys have in mind?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_4
    show hiro talking3 at p4_4
    voice audio.hiro_v_conjunction2a
    hi "W-Well, we were thinking we could try and prove Keitaro’s innocence ourselves! "

    show natsumi2 talking2 at p4_3
    voice audio.natsumi_v_conjunction4
    n "We’re not sure how since we don’t have any solid evidence to convince Sir Goro yet…"

    show natsumi2 talking3 at p4_3
    voice audio.natsumi_v_but3
    n "But we do agree on one thing: Taiga is the only one who had a motive to frame Keitaro like that."

    show yoichi playful1 at p4_2
    voice audio.yoichi_v_slapem1
    yi "You know, it'd be a lot easier if we could just smash that turd’s face in and make him admit what he did in front of the scoutmasters!"

    hide natsumi2_camp
    hide natsumi2 talking3
    show natsumi_camp at p4_3
    show natsumi angry2 at p4_3
    voice audio.natsumi_v_yoichi2
    n "Yoichi! I already told you so many times: we can’t resort to violence!"
    n "Not only will the scoutmasters punish us, it would also make Keitaro extremely upset if we attacked someone because of him."

    show hiro talking1 at p4_4
    voice audio.hiro_v_agree4e
    hi "Natsumi’s right, Wolfboy. As much as I wanna hit that bastard too, Keitaro would never forgive us if he found out. "
    hi "Plus, it would be really suspicious if Taiga went confessing to the scoutmasters with a bloody face."

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at p4_3
    show natsumi2 talking4 at p4_3
    voice audio.natsumi_v_idea1
    n "I was thinking we could just confront Taiga ourselves and convince him to confess everything."

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_insult4
    yi "That's stupid! Why would he wanna sell himself out just like that?!"

    show natsumi2 talking2 at p4_3
    voice audio.natsumi_v_unsure2
    n "Well, if he really did it, I’m sure he feels enough guilt to know that the consequence of his pranks could result in Keitaro’s expulsion!"

    show hiro confused1 at p4_4
    voice audio.hiro_v_but1d1
    hi "But that’s exactly what he wants, Natsumi!"
    hi "And if he did feel guilty, he would’ve stepped up by now and admitted his mistakes instead of gloating on our way back here to camp yesterday!"

    show hunter talking2 at p4_1
    voice audio.hunter_v_wait3
    hu "W-Wait a minute, guys… A-As much as I want to clear Keitaro’s name…"
    hu "D-Don’t you think that it would be a little rash for us to do something like this while Keitaro’s in the hot seat?"

    show hiro confused2 at p4_4
    voice audio.hiro_v_question1
    hi "Huh? Don’t you wanna help Keitaro too? "
    hi "You know we can’t just stand here doing nothing while Keitaro is about to be expelled…!"

    show hunter talking1 at p4_1
    voice audio.hunter_v_conjunction4e
    hu "Of course I wanna help Keitaro! I just don't think this is the right way to prove his innocence."

    show yoichi talking1 at p4_2
    voice audio.yoichi_v_rush4a
    yi "Got any better ideas then?!"
    yi "It's not like we can just straight up ask the old man not to expel Frogboy, can we?"

    show natsumi2 talking3 at p4_3
    voice audio.natsumi_v_conjunction2
    n "Actually, Yoichi… Now that things have started to settle, the scoutmasters might actually be willing to listen to reason."

    show hiro talking1 at p4_4
    voice audio.hiro_v_agree4c
    hi "Yeah! If they only knew how upset Keitaro and all of us are, who knows? They might really reconsider."

    hide hunter_sleep
    hide hunter talking1
    show hunter2_sleep at p4_1
    show hunter2 thinking1 at p4_1
    voice audio.hunter_v_thinking1
    hu "M-Maybe I ca-"

    show hunter2_sleep at p5_1
    show hunter2 thinking1 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show natsumi2_camp at p5_3
    show natsumi2 normal2 at p5_3
    show hiro_camp at p5_4
    show hiro serious1 at p5_4
    with move

    show keitaro_camp at p5_5
    show keitaro talking1 at p5_5
    with dissolve

    voice audio.keitaro_v_hey2a
    k "Hey, guys! I’m ready! "

    show keitaro surprised1 at p5_5
    voice audio.keitaro_v_oh3
    k "Oh! You’re still in your pajamas, Hunter. Aren’t you coming with me?"

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at p5_1
    show hunter talking1 at p5_1
    voice audio.hunter_v_keitaro2
    hu "Ah, you can go ahead, Keitaro! I still need to take a bath!"

    show keitaro surprised2 at p5_5
    voice audio.keitaro_v_agree5a
    k "Oh… Okay then."

    show hiro talking2 at p5_4
    voice audio.hiro_v_laugh2
    hi "I’ll come with you, Keitaro!"

    show keitaro confused3 at p5_5
    voice audio.keitaro_v_surprised7
    k "Eh, I thought you already had lunch, Hiro."

    show hiro talking2 at p5_4
    voice audio.hiro_v_conjunction2c
    hi "Well, I forgot to have dessert~! Plus, today’s a free day, so we can play some games after if you want!"

    show yoichi grin1 at p5_2
    voice audio.yoichi_v_hey2
    yi "Hey! If you guys are playing, count me in!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_rush3
    hi "Come on, Keitaro! Let’s go before this stupid Wolfboy catches us!"

    show keitaro panic1 at p5_5
    voice audio.keitaro_v_wait3
    k "H-Hiro, wait…!"

    hide keitaro_camp
    hide keitaro panic1
    hide hiro_camp
    hide hiro talking1
    with moveoutleft

    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey2
    yi "OI! Don’t leave me here with these losers!!"

    hide yoichi_camp
    hide yoichi angry1
    with moveoutleft

    show hunter_sleep at left2
    show hunter normal1 at left2
    show natsumi2_camp at right2
    show natsumi2 sigh1 at right2
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* Those two get distracted too easily. Guess we won’t be clearing Keitaro’s name anytime soon."

    show hunter worry1 at left2
    voice audio.hunter_v_err1a
    hu "Ah… About that… I’m thinking about what you guys said…"
    hu "I want to try and talk with Sir Goro today to see if I can convince him not to expel Keitaro…"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at right2
    show natsumi surprised3 at right2
    voice audio.natsumi_v_question3a
    n "What? That’s crazy, Hunter! You don’t have to that!"

    show hunter talking2 at left2
    voice audio.hunter_v_natsumi2
    hu "I don't want to get Keitaro into any more trouble by confronting Taiga even when we have no evidence against him. I have to try this at least."

    show natsumi serious1 at right2
    voice audio.natsumi_v_agree5a
    n "Let me come with you."

    show hunter smile1 at left2
    voice audio.hunter_v_compassion1a
    hu "I'll be fine, Natsumi. I'll meet with you guys right after."

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at right2
    show natsumi2 compassion2 at right2
    voice audio.natsumi_v_isee4
    n "A-Alright, Hunter… Just… Let us know if there’s anything we can do to help."
    n "We’re all in this together, after all."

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
    play bgsound birds loop

    show goro_camp at left2
    show goro normal1 at left2

    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    show yuri_camp at right2
    show yuri talking2 at right2
    with dissolve

    voice audio.yuri_vsu6_line1
    yu "Dad? "

    show goro talking2 at left2
    voice audio.goro_vsu6_line1
    g "What do you want, Yuri?"

    show yuri worry1 at right2
    voice audio.yuri_vsu6_line2
    yu "Oh, still grumpy today, are we?"

    show goro talking1 at left2
    voice audio.goro_vsu6_line2
    g "I don’t have time for games, Yuri. I’m busy."

    yu "..."

    play music where_am_i loop
    show yuri worry2 at right2
    voice audio.yuri_vsu6_line3
    yu "Well, I’ve come here to talk to you about what Yoshi was trying to say yesterday."

    show goro talking8 at left2
    voice audio.goro_vsu6_line3
    g "Then why doesn’t he come here and talk to me himself? "

    show goro annoyed3 at left2
    voice audio.goro_vsu6_line4
    g "What a coward."

    show yuri angry2 at right2
    voice audio.yuri_vsu6_line4
    yu "Because, no matter what he says or does, it never seems right to you."

    show goro confused1 at left2
    g "..."

    show yuri sad2 at right2
    voice audio.yuri_vsu6_line5
    yu "D-Dad… He’s not as bad as you think. "

    show yuri worry3 at right2
    voice audio.yuri_vsu6_line6
    yu "You know the reason he does things like that is to connect with the campers better. He works so hard just so every scout can have their best summer ever here. "

    show goro talking9 at left2
    voice audio.goro_vsu6_line5
    g "You’re wasting your breath. There’s no denying that he broke the rules."

    show yuri sad2 at right2
    voice audio.yuri_vsu6_line7
    yu "I understand. He broke your rules. There’s no excuse for that. "

    show yuri worry2 at right2
    voice audio.yuri_vsu6_line8
    yu "But is that really enough reason to drop the entire trip and expel one of our campers?"

    show yuri worry1 at right2
    voice audio.yuri_vsu6_line9
    yu "Don’t you think you’re being a bit too harsh?"

    show goro annoyed2 at left2
    voice audio.goro_vsu6_line6
    g "Need I remind you what that boy has done? He took a scandalous picture of me and passed it around for everyone to see! Is that not reason enough?!"

    show goro talking8 at left2
    voice audio.goro_vsu6_line7
    g "I told you yesterday, my decision is final. This should serve as a proper sanction for this kind of misbehavior."

    show yuri sad2 at right2
    voice audio.yuri_vsu6_line10
    yu "Well, it’s not ‘reasonable’ of you to expel Keitaro without even knowing his side of the story either…"

    show yuri angry3 at right2
    voice audio.yuri_vsu6_line11
    yu "Did you even listen to what he said? He took responsibility for something he didn’t even do!"

    show goro angry7 at left2
    voice audio.goro_vsu6_line8
    g "Hmph! That's just another way of saying he confessed to the deed! "

    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    show goro sigh2 at left2
    voice audio.goro_v_sigh3
    g "*sigh*… What is it this time…?"

    show yuri talking2 at right2
    voice audio.yuri_v_surprised1b
    yu "Come in."

    show yuri_camp at center
    show yuri talking2 at center
    show goro_camp at left
    show goro sigh2 at left
    with move

    show hunter_camp at right
    show hunter worry1 at right
    with dissolve

    voice audio.hunter_v_greeting1
    hu "E-Excuse me... I’m really sorry for interrupting…"

    show goro talking2 at left
    voice audio.goro_v_rush1b
    g "What’s your business here?"

    show hunter talking3 at right
    voice audio.hunter_v_doubt2
    hu "Umm… Sir Goro…"
    hu "F-First of all, thank you for letting me in your office and taking the time to listen, but..."

    show hunter worry2 at right
    voice audio.hunter_v_thinking1
    hu "I just wanted to ask… "
    hu "Could you please reconsider Keitaro’s expulsion…?"

    show yuri worry2 at center
    voice audio.yuri_v_hunter4a
    yu "Hunter…"

    show goro angry2 at left
    voice audio.goro_v_angry1a
    g "What?! Another one?! Am I the only one who’s acknowledging that Nagame boy has committed an act of perversion against my privacy?!" with vpunch

    show yuri worry1 at center
    voice audio.yuri_v_goro1b
    yu "Wait, Dad. There you go, making snap judgments without hearing the whole story again."
    yu "Can’t you at least hear out what Hunter has to say?"

    show yuri talking2 at center
    voice audio.yuri_v_hunter4c
    yu "Hunter, dear, do you know anything about the photograph?"

    show hunter talking1 at right
    voice audio.hunter_v_conjunction4b1
    hu "To be honest, none of us know who took that photo, how or when it happened… because Keitaro’s camera was missing the night before…"

    voice audio.hunter_v_denial4
    hu "But I am completely sure of one thing… "

    $ shuffle_menu()
    $ working = False
    menu:
        hu "But I am completely sure of one thing…{fast} "
        "Keitaro is devastated.":
            $ working = True
            $ score_hunter -= 1
            show hunter sad2 at right
            voice audio.hunter_v_conjunction4a1
            hu "I’ve been talking with Keitaro since yesterday… And I have to say, he was devastated over your decision to expel him, Sir Goro…"
        "Keitaro is scared of you.":
            $ working = True
            $ score_hunter -= 1
            show hunter sad2 at right
            voice audio.hunter_v_conjunction4a1
            hu "I’ve been talking with Keitaro since yesterday… And I have to tell you how scared he was over your decision to expel him, Sir Goro…"
        "Keitaro respects the scoutmasters.":
            $ working = True
            $ score_hunter += 1
            show hunter talking2 at right
            voice audio.hunter_v_confident1
            hu "Keitaro isn’t the one responsible for that photo! He respects all of his scoutmasters, especially you, Sir Goro…"

            show hunter smile1 at right
            voice audio.hunter_v_conjunction2c
            hu "He showed everyone just how much of a good scout he was in last week’s sportsfest… He wanted to impress you, sir…"

            show goro talking8 at left
            voice audio.goro_v_denial1a
            g "I can’t just base my decision on who that boy could have been pretending to be. "

            show goro angry2 at left
            voice audio.goro_v_rage1c
            g "And for the last time, he has already taken responsibility for the photo. Nothing less!"

            show hunter worry1 at right
            voice audio.hunter_v_denial4
            hu "But I’ve been talking with Keitaro since yesterday, sir… And I can only say, he was devastated over your decision to expel him, Sir Goro…"
        "Keitaro loves the camp.":
            $ working = True
            $ score_hunter += 2
            show hunter talking1 at right
            voice audio.hunter_v_confident3
            hu "Keitaro isn’t the one responsible for that photo! He loves this camp so much that he wouldn’t do anything to disrespect the scoutmasters, especially you, Sir Goro…"

            show hunter smile1 at right
            voice audio.hunter_v_conjunction2c
            hu "He showed everyone just how much of a good scout he was in last week’s sportsfest… He wanted to impress you, sir…"

            show goro talking8 at left
            voice audio.goro_v_denial1a
            g "I can’t just base my decision on who that boy could have been pretending to be. "

            show goro angry2 at left
            voice audio.goro_v_rage1c
            g "And for the last time, he has already taken responsibility for the photo. Nothing less!"

            show hunter worry1 at right
            voice audio.hunter_v_denial4
            hu "But I’ve been talking with Keitaro since yesterday, sir… And I can only say, he was devastated over your decision to expel him, Sir Goro…"
    hide goro_camp
    hide goro angry2
    show goro2_camp at left
    show goro2 angry2 at left
    voice audio.goro_v_angry2a
    g "Then he should’ve thought of that before he pulled this childish prank on me!"

    show yuri worry1 at center
    yu "..."

    show goro2 angry8 at left
    voice audio.goro_v_insult4a
    g "This is the very reason the camp was such a mess last year! Because I let Yoshinori go too soft on the rules and regulations!"
    g "I will not let it happen again! Starting from this violation! If I let this pass by, everyone else will be just as complacent with the rules. "
    g "And then everything else will spiral out of control."

    show yuri angry3 at center
    voice audio.yuri_v_goro7a
    yu "That’s it, Dad! "

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at left
    show goro angry4 at left
    g "!!!"

    show yuri angry1 at center
    voice audio.yuri_v_angry2
    yu "Can’t you see that a scout has taken the initiative to come here and literally beg you not to expel his friend?! "
    yu "I can’t believe how heartless you’ve become!"

    show yuri angry2 at center
    voice audio.yuri_v_hmph1b
    yu "Before you came here… you said you’d try to change yourself for the better and understand people a little more! "
    yu "Maybe Mom was right! Maybe you don’t have any compassion left!"

    hide goro_camp
    hide goro angry4
    show goro2_camp at left
    show goro2 angry2 at left
    voice audio.goro_v_insult1e
    g "Don’t you dare raise your voice at me! She has nothing to do with this!!!"

    show yuri angry3 at center
    voice audio.yuri_v_ugh1b
    yu "Ugh! "

    show yuri talking4 at center
    voice audio.yuri_v_hunter6b
    yu "Let’s go, Hunter!"

    show hunter worry1 at right
    voice audio.hunter_v_surprised3c1
    hu "A-Ahh…"

    hide hunter_camp
    hide hunter worry1
    hide yuri_camp
    hide yuri talking4
    with dissolve

    show goro2_camp at center
    show goro2 angry2 at center
    with move

    hide goro2_camp
    hide goro2 angry2
    show goro_camp at center
    show goro angry1 at center
    g "..."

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
    play bgsound birds loop
    play music spring_bunny loop

    show aiden2_camp at p5_1
    show aiden2 surprised3 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori surprised1 at p5_2
    show yuri_camp at p5_4
    show yuri angry1 at p5_4
    show hunter_camp at p5_5
    show hunter sad1 at p5_5
    voice audio.aiden_v_surprised3a
    a "Yoshi, they’re coming out!"

    show aiden2_camp at p4_1
    show aiden2 surprised3 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori surprised1 at p4_2
    show yuri_camp at p4_3
    show yuri surprised1 at p4_3
    show hunter_camp at p4_4
    show hunter sad1 at p4_4
    with move

    voice audio.yuri_v_surprised1b
    yu "O-Oh… So, you two have been listening, huh?"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_agree4a
    yo "Yes, Yuri… And judging from what we heard… I take it things didn’t go so well…"

    show yuri angry3 at p4_3
    voice audio.yuri_v_ugh1a
    yu "Ugh, my dad is such a pain sometimes!"

    hide aiden2_camp
    hide aiden2 surprisd3
    show aiden_camp at p4_1
    show aiden thinking1 at p4_1
    voice audio.aiden_v_thinking1
    a "More like, all the time… he’s always so grumpy."

    show yuri worry1 at p4_3
    voice audio.yuri_v_apology3
    yu "I’m sorry, Hunter… I don’t think words alone are enough to really get through that thick skull of my dad’s…"

    show hunter talking2 at p4_4
    voice audio.hunter_v_compassion1d
    hu "I understand, Ms. Yuri… I’m sorry if I meddled in between…"

    show yuri compassion3 at p4_3
    voice audio.yuri_v_thinking2
    yu "I’ll think of something else we can do for Keitaro, okay? P-Please run along now and go back to your cabin!"

    show hunter talking3 at p4_4
    voice audio.hunter_v_agree3a2
    hu "Yes, Ms. Yuri."

    hide hunter_camp
    hide hunter talking3
    with dissolve

    show aiden_camp at left
    show aiden confused1 at left
    show yoshinori_camp at center
    show yoshinori confused3 at center
    show yuri_camp at right
    show yuri thinking1 at right
    with move

    voice audio.yoshinori_v_thinking1
    yo "Why was Hunter inside with you and Sir Goro?"

    show yuri sad2 at right
    voice audio.yuri_v_conjunction5b
    yu "I was just as surprised as you are… While Dad and I were discussing Keitaro’s expulsion, Hunter came into the office to try and persuade my dad too..."
    yu "I never knew Hunter was the kind of person who was even capable of confronting his superiors like that."

    show aiden talking5 at left
    voice audio.aiden_v_saythat1
    a "That guy surprises me every time. He’s come a long way from the shy, nose-in-the-book scout he was when he first joined here. "

    show yoshinori talking3 at center
    voice audio.yoshinori_v_agree1a
    yo "That’s true… And I think it’s all because of Keitaro. "
    yo "Those two are always looking out for each other… It’s no wonder Hunter would go as far as to stand up for his friend..."

    show aiden sad1 at left
    show yoshinori sad2 at center
    show yuri sad1 at right
    all "..."

    show yoshinori sad1 at center
    voice audio.yoshinori_v_sad2
    yo "This is all my fault…"

    show aiden talking2 at left
    voice audio.aiden_v_surprised2a
    a "Whoa! Where did that come from, Yoshi?!"

    show yoshinori talking4 at center
    voice audio.yoshinori_v_conjunction8b
    yo "If I had only kept to Sir Goro's simple instruction, this issue wouldn’t have blown itself out of proportion."

    show yuri sad2 at right
    voice audio.yuri_v_disagree3b1
    yu "No, Yoshi, no… You were only trying to reach out and get closer with the campers when you swam with them that night… There’s nothing wrong with that…"

    show yoshinori sad6 at center
    voice audio.yoshinori_v_sigh2
    yo "It just frustrates me that the scout who’s done the most for this camp is about to be expelled… And I can’t do anything about it…"

    show yuri worry1 at right
    voice audio.yuri_v_yoshinori6
    yu "Yoshi… "

    show yoshinori angry1 at center
    voice audio.yoshinori_v_idea2
    yo "I’m going to try to talk to Sir Goro myself and make him decide otherwise! "

    show aiden_camp at center
    show aiden annoyed3 at center
    show yoshinori_camp at left
    show yoshinori angry1 at left
    with move

    voice audio.aiden_v_wait2
    a "Hold your horses, Yoshi! Don’t do anything rash… You’ll only get yourself AND the scouts into more trouble…"
    a "Yuri already tried talking to him, and she couldn’t do anything… What more can you do that she hasn't?"

    show yoshinori sad2 at left
    voice audio.yoshinori_v_conjunction8c
    yo "Well, I can’t just sit around here when something this terrible is about to happen! I’m a scoutmaster, and even my scouts know better than to just wait for Sir Goro to change his mind!"

    show yuri talking3 at right
    voice audio.yuri_v_yoshinori6
    yu "We know, Yoshi… But right now, my dad is really angry… I guess he needs more time to calm down…"

    show yoshinori confused3 at left
    voice audio.yoshinori_v_confused4a
    yo "Sir Goro can have Keitaro packing his bags any moment… do we even have any time left to spare?!"

    show aiden talking1 at center
    voice audio.aiden_v_point1a
    a "Well, look on the bright side, it’s too late for Gramps to expel Keitaro today. You probably still have until tomorrow to figure things out."

    show yoshinori sad1 at left
    yo "..."

    show yuri angry3 at right
    voice audio.yuri_v_aiden2
    yu "Aiden, you’re not helping…"

    show aiden sad1 at center
    voice audio.aiden_v_yoshinori2
    a "What I mean is, you’re stressed and desperate right now… It’s easy for anyone in your state of mind to do something rash and make the situation worse!"

    show yuri worry1 at right
    voice audio.yuri_v_agree1e2
    yu "Yoshi… Aiden is right… There really is nothing we can do for now…"
    yu "But we’ll still try… until the very end. Okay?"

    show yoshinori sad1 at left
    yo "..."

    show aiden talking5 at center
    voice audio.aiden_v_idea1
    a "Hey, I know! How about we go have a drink? I’ll shell out that booze I’ve been saving since last year! That should get you relaxed a little!"

    show yoshinori sigh3 at left
    voice audio.yoshinori_v_agree1a
    yo "A-Alright…"

    hide aiden_camp
    hide aiden talking5
    hide yoshinori_camp
    hide yoshinori sigh3
    with dissolve

    show yuri sigh2 at right
    voice audio.yuri_v_sigh2
    yu "*sigh* "

    hide yuri_camp
    hide yuri sigh2
    with dissolve

    show taiga3_camp at center
    show taiga angry3 at center
    with dissolve

    voice audio.taiga_v_what9
    t "W-What…?! That idiot still isn’t expelled?!"

    show taiga angry3 at center
    voice audio.taiga_v_angry3b
    t "I was so sure that the old man said he would expel him as soon as we got back!"

    show taiga angry6 at center
    t "It’s because of that stupid lady and that wimp butting in!"

    show taiga angry3 at center
    voice audio.taiga_v_rage2
    t "I just don’t get it!! It’s not fair!"
    t "Even though he got caught red-handed, how come he just keeps getting second chances?!"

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

    show hiro_camp at p4_2
    show hiro talking1 at p4_2
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    show natsumi_camp at p4_4
    show natsumi normal2 at p4_4
    show hunter_camp at p4_1
    show hunter normal1 at p4_1
    voice audio.hiro_v_hunter8
    hi "There you are, Hunter! Where have you been!? You said you’d catch up with us for lunch!"

    show yoichi angry2 at p4_3
    voice audio.yoichi_v_apology3
    yi "I’m not even surprised at this point. Twinkerbell always ditches us one way or the other."

    show hunter sad2 at p4_1
    voice audio.hunter_v_apology6c4
    hu "I’m sorry… I just had to talk to someone."
    hu "Where’s Keitaro?"

    show natsumi talking4 at p4_4
    voice audio.natsumi_v_surprised2
    n "He’s sleeping right over there. Hiro and Yoichi wore him out from all the playing they did today."

    show natsumi thinking1 at p4_4
    voice audio.natsumi_v_thinking3a
    n "How did your talk with Sir Goro go?"

    show hiro surprised1 at p4_2
    voice audio.hiro_v_panic1
    hi "W-Wait, wait! Hunter did what?!"

    show hunter talking2 at p4_1
    voice audio.hunter_v_hiro1
    hu "Ah, Hiro… I wanted to confront him and ask him to give Keitaro another chance… "

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p4_3
    show yoichi2 talking4 at p4_3
    voice audio.yoichi_v_conjunction1d
    yi "Well, how did that go?"

    show hunter sad1 at p4_1
    voice audio.hunter_v_doubt2
    hu "Not good. Even when Ms. Yuri took my side, I still couldn’t convince Sir Goro to let Keitaro stay… He’s really determined on expelling him…"

    show yoichi2 angry5 at p4_3
    voice audio.yoichi_v_annoyed2
    yi "I’m not even surprised at this point. That old man really is having an end-life crisis or something."

    hide yoichi2_camp
    hide yoichi2 angry5
    show yoichi_camp at p4_3
    show yoichi confident2 at p4_3
    voice audio.yoichi_v_hunter6e
    yi "But I gotta hand it to you, Twinkerbell. You’ve got guts for standing up to the old geezer like that!"

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_agree3a
    n "Y-Yeah, I could never imagine myself confronting him the way you did..."

    show hiro worry1 at p4_2
    voice audio.hiro_v_but1a
    hi "But does this mean Keitaro is still leaving Camp Buddy!?"
    hi "That sucks! "

    show hunter sad2 at p4_1
    voice audio.hunter_v_agree5a
    hu "Y-Yes, unfortunately… I’ve done my best to try and change Sir Goro’s mind…"

    show hunter worry2 at p4_1
    voice audio.hunter_v_denial3
    hu "But I haven’t given up yet…!"
    hu "There’s still that idea we all talked about this morning…"

    show yoichi playful1 at p4_3
    voice audio.yoichi_v_slapem1
    yi "Ready to knock that twerp out?"

    show hunter talking1 at p4_1
    voice audio.hunter_v_disagree2
    hu "N-No, Yoichi. What I meant was the idea we can still prove Keitaro’s innocence by ourselves!"

    voice audio.hunter_v_denial4
    hu "But to do that, we have to come up with a plan."
    hu "We can’t afford to make any more trouble than we already have.."

    show hunter surprised4 at p4_1
    show hiro surprised2 at p4_2
    show yoichi worry1 at p4_3
    show natsumi awkward1 at p4_4
    voice audio.keitaro_v_mnn1a
    k "Mm… hnn…"

    hide hiro_camp
    hide hiro surprised2
    show hiro2_camp at p4_2
    show hiro2 tired2 at p4_2
    voice audio.hiro_v_scared1b
    hi "*gulp*"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_doubt3
    n "M-Maybe we should talk about this somewhere else…?"

    show hunter talking1 at p4_1
    voice audio.hunter_v_agree1a
    hu "Natsumi’s right… Let’s not involve Keitaro in this… He’s already in too much trouble…"

    show hunter talking3 at p4_1
    hu "If we get caught, then at least we can spare Keitaro the blame of what we’re about to do."

    show natsumi sad1 at p4_4
    voice audio.natsumi_v_agree8c
    n "Y-You’re right."

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_followme2
    n "And I know just the place to discuss all of this!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show hiro_camp at p4_1
    show hiro serious1 at p4_1
    show yoichi2_camp at p4_2
    show yoichi2 normal1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 normal1 at p4_3
    show natsumi_camp at p4_4
    show natsumi talking2 at p4_4
    voice audio.natsumi_v_agree5a
    n "Alright. This should be the perfect spot to talk about our plan."

    show yoichi2 angry1 at p4_2
    voice audio.yoichi_v_doubt1
    yi "You call this a hiding place? We’re basically out in the open."

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Yoichi! Nobody really goes here unless there’s a fishing activity!"

    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh2
    n "Just think of it as our own private club!"

    show yoichi2 sigh1 at p4_2
    voice audio.yoichi_v_sigh2
    yi "You just keep getting lamer and lamer every day, don’t you?"

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, let’s get this started before Yoichi gets us distracted again."

    show hiro talking1 at p4_1
    voice audio.hiro_v_sooo3
    hi "So, what do we know so far? "

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction4b1
    hu "Well… right now, we all believe that Taiga is our main suspect here."

    show hunter2 talking1 at p4_3
    voice audio.hunter_v_doubt2
    hu "The problem is, we can’t really prove that he did it unless we have some sort of evidence. Accusing him blindly will only infuriate Sir Goro… "

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_1
    show hiro2 confused2 at p4_1
    voice audio.hiro_v_thinking3a
    hi "How do we prove that Taiga did it then?"

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_conjunction4c2
    hu "Well, we need to get some clues about how the photo was taken in the first place. Then we can maybe use those to help prove Keitaro’s innocence."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_4
    show natsumi2 confused2 at p4_4
    voice audio.natsumi_v_confused3e
    n "But how do we get any kind of clues? We’re already too far from the crime scene…"

    show hunter2 thinking2 at p4_3
    voice audio.hunter_v_thinking1
    hu "Maybe we can find some kind of clue on the actual photo? It’s the only real piece of evidence we have after all…"

    hide yoichi2_camp
    hide yoichi2 angry4
    show yoichi_camp at p4_2
    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Hah! Good luck getting that thing – it’s probably in that old man’s office by now."

    show natsumi2 talking2 at p4_4
    voice audio.natsumi_v_agree8c
    n "That’s true… Sir Goro was really embarrassed by that photo… He probably won’t want anyone to ever see it again."
    n "But on the bright side, I didn’t see the scoutmasters dispose or destroy that picture, so I’m sure they’ve kept it safe and hidden somewhere."

    show hiro2 talking2 at p4_1
    voice audio.hiro_v_idea1
    hi "Natsumi, you know the scoutmasters better than us! You must know where they keep confiscated items, right?"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure2
    n "Well, yes…"
    n "You see, I was cleaning the office one day when I stumbled across the drawer…"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_4
    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Since I wanted the whole place cleaned, I went in and organized it!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_2
    show yoichi2 playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "Hah! \"Organize,\" my ass! It sounds like you were just snooping around!"

    show natsumi surprised1 at p4_4
    voice audio.natsumi_v_disagree2
    n "N-No! That’s not it! I would never!"

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_doubt1
    hi "Are you sure that’s where the photo would even be?"

    show natsumi confident1 at p4_4
    voice audio.natsumi_v_iguaranteeit1
    n "There’s nowhere else I think it could be…"

    show hiro2 confused2 at p4_1
    voice audio.hiro_v_conjunction2c
    hi "Well, it sounds like that’s the best lead we have right now."

    show hunter2 normal1 at p4_3
    voice audio.hunter_v_suspicious2
    hu "But how do we get the picture? Isn’t the office always occupied by at least one of the scoutmasters?"
    hu "And with Sir Goro here, it’s going to be even harder to get inside and grab that photograph…"

    hide yoichi2_camp
    hide yoichi2 playful3
    show yoichi_camp at p4_2
    show yoichi excited1 at p4_2
    voice audio.yoichi_v_conjunction1e
    yi "I say we sneak in tonight!"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p4_1
    show hiro surprised1 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Oh! Good idea, Wolfboy! If we break in at night while they’re sleeping, there won’t be anyone inside the office!"

    show natsumi panic1 at p4_4
    voice audio.natsumi_v_wait2
    n "W-Wait! You guys can’t be really considering breaking into the scoutmaster’s office!"
    n "If we get caught, we’ll be expelled from the camp for sure! Besides, there aren’t many things worse than stealing!"

    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Heh, says the guy who constantly snatches ice pops from the cafeteria freezer when nobody is looking."

    show natsumi panic2 at p4_4
    voice audio.natsumi_v_annoyed2
    n "H-Hey, Sir Aiden clearly told us we’re free to take food whenever we’re hungry...! "

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, even if we wanted to go inside, we wouldn't be able to. The doors are locked, and Scoutmaster Yuri usually keeps the keys in her bag."

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_2
    show yoichi2 pout1 at p4_2
    voice audio.yoichi_v_confused1
    yi "You sure do know a lot about the scoutmasters, huh?"

    show hunter2 confused2 at p4_3
    voice audio.hunter_v_thinking2
    hu "Hmmm… Are there any other doors that lead to the scoutmaster’s office, Natsumi?"

    voice audio.natsumi_v_disagree3a
    n "No… The only entrance it has is the front door…"
    n "A-Although…"

    show natsumi sigh2 at p4_4
    voice audio.natsumi_v_annoyed3c
    n "N-Nevermind, it’s a bad idea…"

    show hiro confused2 at p4_1
    voice audio.hiro_v_question1
    hi "W-What? What is it, Natsumi?!"

    show natsumi sad2 at p4_4
    voice audio.natsumi_v_disagree1
    n "N-No… I really don’t want to—"

    hide yoichi2_camp
    hide yoichi2 pout1
    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    voice audio.yoichi_v_rush4b
    yi "Come on! Just tell us already!"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_worry2c
    n "A-Alright, alright… calm down, Yoichi…"

    hide natsumi_camp
    hide natsumi worry2
    show natsumi2_camp at p4_4
    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure1a
    n "T-There’s a low-hanging window right behind the office. The lock on it is broken right now…"
    n "Only me, Sir Aiden and Scoutmaster Yoshi know about this… Sir Aiden said that he’ll fix it, but he hasn’t been able to work on it yet…"

    show hunter2 surprised1 at p4_3
    voice audio.hunter_v_wow1
    hu "Wow, Yoichi's right… Natsumi does know a lot about the camp!"

    show yoichi grin1 at p4_2
    voice audio.yoichi_v_agree8c1
    yi "Then that’s our way in! "

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_soo1a
    hu "So, who’s going inside the office to get the picture…?"

    show hiro grin2 at p4_1
    voice audio.hiro_v_idea5
    hi "Good question! Since Natsumi is the most familiar with the office and the camp, I think he should go in."
    hi "That way, we can find the picture as quickly as possible."

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_4
    show natsumi worry2 at p4_4
    voice audio.natsumi_v_but3
    n "I’ve already said way more than I should about the office! I’m now complicit in a crime against the scoutmasters!"
    n "If they find out, I could lose my best scout reputation! I’ve had it for three years now!"

    show yoichi sigh1 at p4_2
    voice audio.yoichi_v_sigh1
    yi "Wow, you really are just the most disappointing guy."

    show natsumi worry1 at p4_4
    voice audio.natsumi_v_conjunction5
    n "B-Besides… I won’t fit through the window anyways! "

    hide hiro_camp
    hide hiro grin2
    show hiro2_camp at p4_1
    show hiro2 pout1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmm… You have a point…"

    show natsumi smile1 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Any of you can definitely fit through that window, I can just tell the three of you where the picture is stored exactly!"

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction2c
    hu "Actually… I don’t think I should go inside either…"
    hu "I-I can’t move well within the dark… I'll probably trip or make a loud noise that could get us caught…"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter sigh1 at p4_3
    hu "I don't want to be the one who gets us all in trouble…"

    show yoichi annoyed4 at p4_2
    voice audio.yoichi_v_annoyed5a2
    yi "What a bunch of chickens! If you guys won’t do it, I’ll just do it myself!"

    voice audio.yoichi_v_sigh2
    yi "You lame-os can just stand watch outside and tell me if anyone is coming."

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at p4_1
    show hiro angry1 at p4_1
    voice audio.hiro_v_hey2
    hi "H-Hey! I’m coming with you! There’s no way I can trust you to find the picture by yourself!"

    show yoichi annoyed3 at p4_2
    voice audio.yoichi_v_annoyed2
    yi "Psh. You better not slow me down, Torch-head!"

    show hiro playful2 at p4_1
    voice audio.hiro_v_celebrate1
    hi "So that settles it! We’ll break into that office and get the picture!"

    hide natsumi_camp
    hide natsumi smile1
    show natsumi2_camp at p4_4
    show natsumi2 sigh1 at p4_4
    voice audio.natsumi_v_sigh3
    n "I can’t believe we’re doing this…"
    n "I can’t wear my ‘Good Noodle’ badge in good conscience now…"

    hide hunter_camp
    hide hunter sigh1
    show hunter2_camp at p4_3
    show hunter2 compassion3 at p4_3
    voice audio.hunter_v_sympathy2
    hu "It’ll all be worth it when we prove Keitaro’s innocence, Natsumi."

    show natsumi2 talking1 at p4_4
    voice audio.natsumi_v_agree3a
    n "You’re right… I guess if we’re gonna do it for Keitaro’s sake…"

    show hiro grin2 at p4_1
    voice audio.hiro_v_encourage3
    hi "Alright, guys! We can do this, tonight!"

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

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at p4_1
    show hiro annoyed3 at p4_1
    show natsumi2_sleep at p4_2
    show natsumi2 normal1 at p4_2
    show yoichi_sleep at p4_3
    show yoichi annoyed1 at p4_3
    show hunter2_sleep at p4_4
    show hunter2 shy2 at p4_4
    with dissolve

    voice audio.yoichi_v_rush1
    yi "Hurry up, you slowpokes!"

    show natsumi2 worry1 at p4_2
    voice audio.natsumi_v_yoichi2
    n "W-We can’t just run around, Yoichi! We’re already making too much noise!"

    show natsumi2 worry2 at p4_2
    voice audio.natsumi_v_worry4d
    n "The scoutmasters have been extra tense all day… if they find us out here we’ll get punished for sure!"
    n "I can’t stand the thought of it… It gives me the chills…!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_doubt1
    hi "For real? Chill out, Natsumi. The scoutmasters are fast asleep. There’s no way they’ll notice us out of bed!"

    show hunter2 shy2 at p4_4
    voice audio.hunter_v_doubt3
    hu "Guys, we better get started… Where exactly can they find the photo, Natsumi?"

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_thinking3a
    n "The scoutmasters keep the confiscated items in the left drawer of the big desk in the room… You really can’t miss it."

    show hiro talking1 at p4_1
    voice audio.hiro_v_agree3a
    hi "Alright, that’s all we needed to know! Come on, Wolfboy. Let’s get inside!"

    show yoichi playful1 at p4_3
    voice audio.yoichi_v_hehe3
    yi "Hehe, now the real fun starts!"

    voice audio.hiro_v_hey4
    hi "Hunter, Natsumi – you two stand guard outside, and let us know if the scoutmasters or anyone else are coming, okay?"

    hide hunter2_sleep
    hide hunter2 shy2
    show hunter_sleep at p4_4
    show hunter talking1 at p4_4
    voice audio.hunter_v_agree2c
    hu "Got it, Hiro! You can count on us!"

    show natsumi2 worry3 at p4_2
    voice audio.natsumi_v_request1
    n "Please hurry, you two…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_office_night_lightsoff with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at center
    show hiro talking1 at center
    voice audio.hiro_v_hey2
    hi "What’s the holdup, Wolfboy?! Get in here already!"

    voice audio.yoichi_v_rage3
    yi "Shut up, will you?!"
    yi "This stupid thing won’t open all the way… "

    voice audio.yoichi_v_grr3
    yi "Grrhh! I think I’m stuck!"

    show hiro angry3 at center
    voice audio.hiro_v_boastful3a
    hi "It’s because of your huge butt!"

    voice audio.yoichi_v_rage4
    yi "S-Shut it, Torch-head! You better watch your mouth!"
    yi "Just pull me in already!"

    show hiro pain1 at center
    voice audio.hiro_v_hngh1a
    hi "I’m trying! Hnnnghhh!!!"

    play sound fallingbody
    show hiro_sleep at left2
    show hiro pain1 at left2
    show yoichi_sleep at right2
    show yoichi angry6 at right2
    voice audio.yoichi_v_surprised2a
    yi "GAH!" with vpunch

    voice audio.natsumi_v_annoyed4a
    n "You two are making a lot of noise!"

    show hiro angry6 at left2
    voice audio.hiro_v_ugh2
    hi "Hey! It’s Wolfboy’s fault for having such a giant butt!"

    show yoichi angry4 at right2
    voice audio.yoichi_v_rage3
    yi "I said shut it, Torch-head!!!"

    voice audio.natsumi_v_rush2
    n "Guys! Hurry up…! "

    show yoichi annoyed2 at right2
    voice audio.yoichi_v_annoyed1
    yi "Tsk! Mr. Perfect’s the one who chickened out of coming in here, so he has no right to complain!"

    show hiro angry4 at left2
    voice audio.hiro_v_shush2c
    hi "Shut up, Wolfboy! Just look for the picture! I’ll look through the bookcase and you look in the drawers!"

    show hiro_sleep at p5_1
    show hiro angry4 at p5_1
    show yoichi_sleep at p5_5
    show yoichi annoyed2 at p5_5
    with move

    yi "..."

    show hiro angry6 at p5_1
    voice audio.hiro_v_hey4
    hi "Hey! Quit dilly-dallying and hurry up!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage1
    yi "Stop pressuring me, Torch-head! I’m at the drawer, but I can’t find the photo! "
    yi "It’s too dark in this damn office!"

    show hiro annoyed3 at p5_1
    voice audio.hiro_v_hmph1
    hi "Where’s that search-dog-tier sense of smell when you need it?!"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_insult3
    yi "Are you freaking stupid? Why would I sniff a piece of paper?!"

    show hiro angry5 at p5_1
    voice audio.hiro_v_rush1
    hi "We don’t have all night! Just hurry up!!!"

    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_grr1
    yi "Then come over here and look too, you stupid Torch-head!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show natsumi2_sleep at left2
    show natsumi2 worry2 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    voice audio.natsumi_v_annoyed3b
    n "What is taking them so long…?! They should have been finished by now…"

    show hunter surprised2 at right2
    voice audio.hunter_v_natsumi5
    hu "Natsumi! It’s Scoutmaster Yoshi! And he's coming this way!"

    hide natsumi2_sleep
    hide natsumi2 worry2
    show natsumi_sleep at left2
    show natsumi panic2 at left2
    voice audio.natsumi_v_question3a
    n "WHAT?! No!! Oh no! I knew this was gonna happen! We’re doomed…" with vpunch
    n "What’s Scoutmaster Yoshi doing here anyway?! He should be asleep by now!"
    n "He’s gonna catch us and we’re going to be expelled! He’ll be so disappointed in me!"

    show hunter worry1 at right2
    voice audio.hunter_v_worry4c
    hu "Calm down, Natsumi! We just have to distract him until Hiro and Yoichi come out."

    show natsumi_sleep at center
    show natsumi panic2 at center
    show hunter_sleep at right
    show hunter worry1 at right
    with move

    show yoshinori2_camp_blush2 at left
    show yoshinori2 normal1 at left
    with dissolve

    voice audio.yoshinori_v_scout1d2
    yo "Hey! You two! What are you two doing out this late at night? You should both be in bed. "

    hide natsumi_sleep
    hide natsumi panic2
    show natsumi2_sleep at center
    show natsumi2 awkward3 at center
    voice audio.natsumi_v_unsure1a
    n "W-Well, y-you see, Scoutmaster Yoshi, t-there’s a perfectly logical, totally reasonable, 100 percent decent explanation for it!"

    show natsumi2 worry1 at center
    voice audio.natsumi_v_thinking2a
    n "We were just in our cabin, and then a thing happened, and now we’re out here, and well… yeah?"

    show yoshinori2 serious1 at left
    voice audio.yoshinori_v_natsumi7
    yo "That's weird. It's so unlike you to speak so nervously, Natsumi!"

    voice audio.yoshinori_v_thinking1
    yo "My best scout better not be up to no good!"

    hide natsumi2_sleep
    hide natsumi2 worry1
    show natsumi_sleep at center
    show natsumi panic1 at center
    voice audio.natsumi_v_panic2
    n "S-Sir, I... Ahh.."

    hide yoshinori2_camp_blush2
    hide yoshinori2 serious1
    show yoshinori_camp_blush1 at left
    show yoshinori serious1 at left
    voice audio.yoshinori_v_hiccups1b
    yo "As your scoutmaster, I must do- *hic* "
    yo "I must do my best to… *hic*"

    show yoshinori confused4 at left
    voice audio.yoshinori_v_drunkthinking1b
    yo "Uhh… What was I talking about…?"

    show hunter worry2 at right
    voice audio.hunter_v_worry3
    hu "…Huh? Scoutmaster Yoshi, are you alright?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yoshinori smile1 at left
    voice audio.yoshinori_v_surprised4a
    yo "Oh… I didn’t know you could talk… You’re so adorable. *hic*"

    play music fireside_fast loop

    hide yoshinori_camp_blush1
    hide yoshinori smile1
    show yoshinori2_camp_blush2 at left
    show yoshinori2 surprised1 at left
    voice audio.yoshinori_v_natsumi7
    yo "Has anybody seen my hat? Did you take my hat, Natsumi?! Is that why you’re looking so suspicious?!" with vpunch

    voice audio.natsumi_v_question3a
    n "W-What…? You’re wearing it, sir…"

    show yoshinori2 surprised1 at left
    voice audio.yoshinori_v_surprised3a
    yo "What?! I stole my own hat?!"

    show natsumi thinking2 at center
    voice audio.natsumi_v_thinking2a
    n "Umm…"

    show natsumi_sleep at right4
    show natsumi thinking2 at right4
    show hunter_sleep at right2
    show hunter worry2 at right2
    with move

    hide natsumi_sleep
    hide natsumi thinking2
    show natsumi2_sleep at right4
    show natsumi2 awkward2 at right4
    voice audio.natsumi_v_hunter1
    n "H-Hunter… I think there’s something wrong with Scoutmaster Yoshi…"

    hide hunter_sleep
    hide hunter worry2
    show hunter2_sleep at right2
    show hunter2 normal1 at right2
    voice audio.hunter_v_suspicious2
    hu "It looks like Scoutmaster Yoshi is just intoxicated… He reeks of alcohol…"

    hide natsumi2_sleep
    hide natsumi2 awkward2
    show natsumi_sleep at right4
    show natsumi surprised1 at right4
    voice audio.natsumi_v_question3a
    n "I-Intoxicated?! I didn’t know Scoutmaster Yoshi knew how to drink!"

    show hunter2 worry2 at right2
    voice audio.hunter_v_conjunction1c1
    hu "It’s not important! We have to shoo him away before he sees Hiro and Yoichi coming out of the window!"
    hu "I’ll try to reason out with him, so back me up, alright?"

    show natsumi_sleep at right4
    show natsumi awkward3 at right4
    voice audio.natsumi_v_sigh3
    n "R-Right…"

    show natsumi_sleep at center
    show natsumi awkward3 at center
    show hunter2_sleep at right
    show hunter2 worry2 at right
    with move

    show hunter2 surprised1 at right
    voice audio.hunter_v_yoshinori1
    hu "Ahh! Scoutmaster Yoshi! We saw a person running in the direction of the mess hall."

    show natsumi talking2 at center
    voice audio.natsumi_v_agree3a
    n "Y-Yeah! We’re afraid it could’ve been a burglar."

    show yoshinori2 laugh1 at left
    voice audio.yoshinori_v_drunkburger1a1
    yo "A burger?! Where?! I could use a burger right now! "

    hide yoshinori2_camp_blush2
    hide yoshinori2 laugh1
    show yoshinori_camp_blush1 at left
    show yoshinori compassion1 at left
    voice audio.yoshinori_v_compassion4e
    yo "Aww~ Did Aiden cook for me again? He’s just the sweetest guy!"
    yo "All the other staff already quit this camp except for him, you know?"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_hiccups1f
    yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking2a
    n "U-Umm…"

    show yoshinori smile1 at left
    voice audio.yoshinori_v_drunshh1b
    yo "And just between you and me, I’ve always liked how Aiden serves me his buns."

    hide yoshinori_camp_blush1
    hide yoshinori smile1
    show yoshinori2_camp_blush2 at left
    show yoshinori2 laugh1 at left
    voice audio.yoshinori_v_drunklaugh1b
    yo "HAHAHAA… HA!"

    hide yoshinori2_camp_blush2
    hide yoshinori2 laugh1
    with dissolve

    show natsumi2 confused2 at center
    voice audio.natsumi_v_confused3e
    n "W-What… just happened…?"

    hide hunter2_sleep
    hide hunter2 surprised1
    show hunter_sleep at right
    show hunter smile2 at right
    voice audio.hunter_v_err1b1
    hu "L-Let’s just pretend that we didn’t see any of that, Natsumi…"

    hide natsumi2_sleep
    hide natsumi2 confused2
    show natsumi_sleep at center
    show natsumi compassion2 at center
    voice audio.natsumi_v_agree8c
    n "R-Right…"

    show natsumi_sleep at p4_1
    show natsumi normal1 at p4_1
    show hunter_sleep at p4_2
    show hunter smile2 at p4_2
    with move

    show hiro_sleep at p4_3
    show hiro laugh1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    with dissolve

    voice audio.hiro_v_celebrate2
    hi "Hey, guys! We did it! We got the picture!"

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_guys1a
    n "What took you guys so long?!" with vpunch
    n "Scoutmaster Yoshi was here a while ago! Good thing we were able to brush him off!"

    show hiro annoyed1 at p4_3
    voice audio.hiro_v_hmph1
    hi "Don’t blame me! We could’ve gotten it faster if it weren’t for Yoichi‘s butt getting stuck in that window!"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5a2
    yi "Would you stop making fun of my butt already?!"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_rush2
    n "Come on, we need to go back to the cabins now! We’ll be in trouble for real this time if another scoutmaster sees us!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_cabin_night_lightsoff with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show natsumi_sleep at p4_1
    show natsumi tired1 at p4_1
    show hunter_sleep at p4_2
    show hunter normal1 at p4_2
    show hiro_sleep at p4_3
    show hiro normal1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.natsumi_v_pant1b
    n "Hah… Hah… T-That was too close… I don’t think I’ve ever been so scared in my life before…"
    n "I can’t believe we actually did something like that…! "

    show hiro talking1 at p4_3
    voice audio.hiro_v_conjunction2
    hi "Anyways, let’s take a look at the picture – maybe there’s something we can find."

    show hunter thinking2 at p4_2
    voice audio.hunter_v_thinking1
    hu "Hmm… I can’t really see it now. It’s too dark!"

    show yoichi2 annoyed3 at p4_4
    voice audio.yoichi_v_sarcastic2
    yi "Just turn on the lights, duh!"

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_disagree1
    n "No way! We’ve already crossed too many lines today! If the scoutmasters see lights on this late, we’ll get in trouble for sure!"

    show natsumi worry2 at p4_1
    voice audio.natsumi_v_doubt3
    n "M-Maybe we should just call it a day for now… I don’t think I can handle any more stress!"
    n "Plus Keitaro is sleeping tightly over there… We don’t want him to find out that we did this, right?"

    voice audio.hiro_v_alright3
    hi "Then I guess we should just check it out in the morning then?"

    show hunter sad2 at p4_2
    voice audio.hunter_v_agree4a
    hu "Yeah… I’m actually feeling sleepy… There was so much going on the whole day…"

    show natsumi sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "*yawn* That’s true… We won’t be able to learn anything else tonight, I guess. Let’s check it out first thing tomorrow when we wake up!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day19_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
