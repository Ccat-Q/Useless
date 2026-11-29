label day22_natsumi:
    $ day = timeline_day22
    $ day_num = "Day 22"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    voice audio.hiro_v_hey2
    hi "Get your foot off of me, Wolfboy!"

    voice audio.yoichi_v_grr2
    yi "Grr! Get your elbow out of my back first, Torch-head!"

    voice audio.hunter_v_confused1
    hu "Guys, I can't see! Is he awake yet?"

    voice audio.natsumi_v_thinking1
    n "Umm… Maybe we shouldn’t be so loud. We don’t want to spoil the surprise. "

    voice audio.yoichi_v_rush1
    yi "Just wake him up already, Mr. Perfect!"

    voice audio.keitaro_v_mnn1a
    k "Hnnnn…"

    scene bg_cabin_day with fade
    play bgsound birds loop
    play music outdoors loop

    show keitaro_sleep at p5_1
    show keitaro surprised3 at p5_1
    show hiro_camp at p5_2
    show hiro grin1 at p5_2
    show yoichi_camp at p5_3
    show yoichi grin1 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show natsumi_camp at p5_5
    show natsumi grin1 at p5_5
    voice audio.keitaro_v_panic3
    k "W-Wha…?"
    k "Why are all of you guys on my bed?!"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro!"

    show yoichi talking2 at p5_3
    voice audio.yoichi_v_rush1
    yi "Get up. We've got a surprise for you!"

    show hunter angry2 at p5_4
    voice audio.hunter_v_yoichi4
    hu "Yoichi...! You weren’t supposed to say that!"

    show yoichi angry2 at p5_3
    voice audio.yoichi_v_apology3
    yi "Who cares?! Mr. Perfect was too slow!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "You’ve ruined it now, Wolfboy! You were only supposed to have one line!"

    show yoichi annoyed2 at p5_3
    voice audio.yoichi_v_annoyed1
    yi "Does it really matter who said it?!"

    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh2
    n "Come on, Yoichi… We've been rehearsing all morning!"

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p5_3
    show yoichi2 annoyed1 at p5_3
    voice audio.yoichi_v_nyeh1a2
    yi "“Oh look, I’m Mr. Perfect, and everything has to go exactly as planned!”"

    show hiro angry1 at p5_2
    voice audio.hiro_v_shush2c
    hi "Shut up! Wolfboy! Everything is ruined now because of you!"

    hide keitaro_sleep
    hide keitaro surprised3
    show keitaro2_sleep at p5_1
    show keitaro2 confused2 at p5_1
    voice audio.keitaro_v_guys1c
    k "G-Guys…? W-What’s going on…?"

    show hiro talking1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh, right! Go on and tell him, Natsumi!"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p5_5
    show natsumi2 sad1 at p5_5
    voice audio.natsumi_v_unsure1
    n "Well, we knew just how upset you were after you lost your journal the other day…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p5_5
    show natsumi compassion2 at p5_5
    voice audio.natsumi_v_conjunction8b
    n "So, we thought we’d give you this to make you feel better!"

    play music op_minigame loop
    show cg_fade at truecenter
    show fx_newjournal at fx_pos with Dissolve(0.25)

    voice audio.hiro_vs26_line1
    hi "Ta-da~! It’s your new journal!"
    voice audio.keitaro_vs26_line1
    k "Eh?! New journal?"
    voice audio.keitaro_vs26_line2
    k "Aww, guys! You didn’t have to get me a new one!"
    voice audio.hiro_vs26_line2
    hi "Oh, it’s not just new, Keitaro! Go ahead and look inside!"

    hide cg_fade
    hide fx_newjournal
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at p5_1
    show keitaro amazed1 at p5_1
    play sound pageflip
    voice audio.keitaro_vs26_line3
    k "Wow! It’s all here! I-It’s even up to date…!"

    show hiro grin1 at p5_2
    voice audio.hiro_vs26_line3
    hi "That’s right! We went and rewrote everything you had in there!"

    show hunter laugh1 at p5_4
    voice audio.hunter_vs26_line1
    hu "I also drew little pictures in there, where the photos used to be!"

    show natsumi laugh3 at p5_5
    voice audio.natsumi_vs26_line1
    n "We all helped to make sure we preserved all your experiences here at Camp Buddy so far!"

    show yoichi2 grin1 at p5_3
    voice audio.yoichi_vs26_line1
    yi "Yep! It was a ton of work! And it looks even better than the old one!"

    show keitaro amazed2 at p5_1
    voice audio.keitaro_vs26_line4
    k "You guys… this is amazing!"

    show keitaro compassion1 at p5_1
    voice audio.keitaro_vs26_line5
    k "You don’t know much this means to me, guys...!"

    show hiro laugh1 at p5_2
    voice audio.hiro_vs26_line4
    hi "Alright! I knew you would like it!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p5_3
    show yoichi talking2 at p5_3
    voice audio.yoichi_vs26_line2
    yi "We stayed up all night doing this for you! Seems like it was worth it."

    show natsumi talking1 at p5_5
    voice audio.natsumi_vs26_line2
    n "They may not be the exact same things you initially had in the journal, but we put in our own favorite experiences with you too!"

    show hunter compassion2 at p5_4
    voice audio.hunter_vs26_line2
    hu "We wanted to give you a replacement, to make you feel better about your old journal."

    show keitaro compassion3 at p5_1
    voice audio.keitaro_vs26_line6
    k "I-I don’t know what to say… You guys are the best!"
    voice audio.keitaro_vs26_line7
    k "B-But how did you guys know everything I wrote? I haven’t shown my journal to any of you for a long time…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at p5_2
    show hiro2 talking1 at p5_2
    voice audio.hiro_vs26_line5
    hi "Well… we had some help!"

    show keitaro_sleep at p6_1
    show keitaro surprised2 at p6_1
    show hiro2_camp at p6_3
    show hiro2 talking1 at p6_3
    show yoichi_camp at p6_4
    show yoichi talking2 at p6_4
    show hunter_camp at p6_5
    show hunter talking3 at p6_5
    show natsumi_camp at p6_6
    show natsumi talking1 at p6_6
    with move

    show taiga2_camp at p6_2
    show taiga2 normal4 at p6_2
    with dissolve

    voice audio.keitaro_vs26_line8
    k "Taiga?!"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p6_3
    show hiro grin3 at p6_3
    voice audio.hiro_vs26_line6
    hi "This sneaky little guy has been going through your stuff and reading your journal ever since camp started!"
    voice audio.hiro_vs26_line7
    hi "But thanks to him, we were able to successfully recreate your journal from scratch!"

    show natsumi grin2 at p6_6
    voice audio.natsumi_vs26_line3
    n "It was actually Taiga’s idea to patch it up too. He’s the one who came to us asking for help!"

    show hunter compassion3 at p6_5
    voice audio.hunter_vs26_line3
    hu "He even insisted that we use his own journal to replace yours…"

    hide taiga2_camp
    hide taiga2 normal4
    show taiga3_camp at p6_2
    show taiga grin3 at p6_2
    voice audio.taiga_vs26_line1
    t "I wouldn’t have been able to make it without everyone’s help…"
    voice audio.taiga_vs26_line2
    t "There were so many parts I didn't know about that you guys were able to put in too!"

    hide taiga3_camp
    hide taiga grin3
    show taiga2_camp at p6_2
    show taiga2 talking5 at p6_2
    voice audio.taiga_vs26_line3
    t "B-But anyways, Keitaro… I-I hope this can start to make up for everything I’ve done to you, especially your journal…"

    show taiga2 sad6 at p6_2
    voice audio.taiga_vs26_line4
    t "I-I am still sorry for what I did…"
    t "...!"

    play music red_tiger_slow loop
    scene cg grouphug1 with dissolve
    voice audio.keitaro_vs26_line9
    k "You’ve done more than enough to prove how sorry you really are."
    voice audio.keitaro_vs26_line10
    k "And I’m just so glad that, after everything, you’re finally my friend."
    voice audio.keitaro_vs26_line11
    k "That’s all I ever wanted."
    k "{i}(As I was hugging Taiga, I could feel his heart beating so fast…){/i}"
    k "{i}(I could tell that this time, all of his emotions, his remorse, and his happiness…){/i}"
    k "{i}(They were all real!){/i}"

    show cg grouphug2 with Dissolve(0.25)
    voice audio.hiro_vs26_line8
    hi "Aww, let me in too! Group hug!"
    voice audio.yoichi_vs26_line3
    yi "H-Hey…!! Let go of me, Mr. Perfect! You’re pulling me in too close!"
    voice audio.hunter_vs26_line4
    hu "Hehe. I guess coming to this camp has helped all of us out."
    voice audio.hiro_vs26_line9
    hi "See, Taiga? None of us are who you thought we were."
    voice audio.taiga_vs26_line5
    t "Y-Yes… It’s so nice to finally have friends again…"
    k "{i}(I’ve never seen Taiga smile like this before…){/i}"
    k "{i}(I’m so glad I didn’t give up on being his friend… It was all worth it in the end!){/i}"
    k "{i}(I’ll never forget this moment!){/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound birds loop

    show natsumi_camp at left
    show natsumi normal1 at left
    show keitaro_sleep at center
    show keitaro laugh3 at center
    show taiga3_camp at right
    show taiga compassion1 at right
    voice audio.keitaro_v_laugh7
    k "…And then Sir Goro showed up right after Hiro told his story, so we thought for sure we were gonna get murdered!"

    show taiga laugh3 at right
    voice audio.taiga2_v_laugh1a
    t "Haha, that explains why you were all screaming! It’s totally different actually hearing these stories from you than it is just reading them."

    show keitaro talking1 at center
    voice audio.keitaro_v_agree4a
    k "Yeah, but with the journal, I can remember it more clearly! Let’s see, what happened next…"

    show natsumi laugh2 at left
    voice audio.natsumi_v_surprised1
    n "Oh, Keitaro! How about you tell him about the badges we earned at the beach!"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree3
    k "Right! That’s a good one!"

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga laugh3 at p5_3
    with move

    show eduard_camp at p5_4
    show eduard surprised1 at p5_4
    show lee_camp at p5_5
    show lee normal4 at p5_5
    with dissolve

    voice audio.eduard_v_keitaro4
    e "Keitaro! We have a code red! I’ve looked everywhere, and I can’t find Ta-"

    show lee surprised2 at p5_5
    show eduard surprised3 at p5_4
    voice audio.eduard_v_taiga2
    e "Taiga?! What are you doing here?!" with vpunch

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_greeting1
    k "Hey, guys! Come and join us! I was just telling Taiga some stories from the first few days of camp~"

    show eduard confused4 at p5_4
    voice audio.eduard_v_surprised2e
    e "Say whaaaaat?"

    show lee surprised1 at p5_5
    voice audio.lee_v_apology1
    l "I apologize, but could you please repeat yourself – I could not comprehend what you just said."

    show taiga compassion5 at p5_3
    voice audio.taiga_v_greeting2a
    t "Oh come on, you guys… Don’t be such drama queens."

    show eduard talking3 at p5_4
    voice audio.eduard_v_doubt3
    e "Is this real?! Taiga is hanging out with Keitaro?! I’m shooketh!"

    show taiga talking4 at p5_3
    voice audio.taiga_v_conjunction2c
    t "Well, don’t be so surprised! You’re the ones who smacked some sense into me… "
    t "If it weren’t for you two, I don’t know if I would’ve approached Keitaro that night…"

    show eduard confused2 at p5_4
    voice audio.eduard_v_surprised2c
    e "Wait, wait, wait! So, you actually listened to me?! "
    e "I thought my little rant just went in one ear and out the other!"

    show lee worry2 at p5_5
    voice audio.lee_v_but1a4
    l "B-But how are you alright with this, Keitaro? Isn’t Taiga your sworn rival?"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_disagree3a
    k "No, not at all! Taiga and I were able to resolve our differences."

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at p5_2
    show keitaro2 compassion2 at p5_2
    k "He and I are friends now! Although, I do have to admit it still feels a little weird to hang out with him like this… "

    show eduard confident2 at p5_4
    voice audio.eduard_v_omg1
    e "How exactly did this happen?! I want to know every detail!"

    show lee talking2 at p5_5
    voice audio.lee_v_request2
    l "I have a request: Please relay to us all the events that lead to this situation!"

    show natsumi_camp at p6_1
    show natsumi normal1 at p6_1
    show keitaro2_sleep at p6_2
    show keitaro2 normal1 at p6_2
    show taiga3_camp at p6_3
    show taiga talking4 at p6_3
    show eduard_camp at p6_4
    show eduard confident2 at p6_4
    show lee_camp at p6_5
    show lee talking2 at p6_5
    with move

    show yuri_camp at p6_6
    show yuri talking2 at p6_6
    with dissolve

    voice audio.yuri_v_natsumi1
    yu "Excuse me, Natsumi?"

    show natsumi talking4 at p6_1
    voice audio.natsumi_v_yuri3
    n "Oh! Yes, Ms. Yuri? "

    show yuri talking3 at p6_6
    voice audio.yuri_v_thinking2
    yu "There seems to be someone at the entrance looking for you. He's really handsome as well~"
    yu "I think it’s a family member. He looks quite a lot like you. "

    show yuri talking1 at p6_6

    yu "He said he’s here to drop something off for you. "

    show natsumi surprised2 at p6_1
    voice audio.natsumi_v_surprised1
    n "Oh! That must be my big brother! I almost forgot!"
    n "He’s here to give me the video camera I requested for our activity!"
    n "I’d better prepare and meet him at the entrance quick!"

    show yuri talking1 at p6_6
    voice audio.yuri_v_agree3a3
    yu "Alright, Natsumi. Please do."
    yu "I’ll see you boys later then!"

    show natsumi talking1 at p6_1
    voice audio.natsumi_v_agree2a
    n "Yes, Scoutmaster Yuri!"

    hide yuri_camp
    hide yuri talking1
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 normal1
    show keitaro_sleep at p6_2
    show keitaro talking2 at p6_2
    voice audio.keitaro_v_natsumi2
    k "Want me to go with you to meet him, Natsumi?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p6_1
    show natsumi2 compassion1 at p6_1
    voice audio.natsumi_v_itsalright2
    n "Oh, that’s alright. You can just stay here!"
    n "I just need to get the camera from Naoto. I’ll be right back! "

    show keitaro talking1 at p6_2
    voice audio.keitaro_v_sure1
    k "S-Sure!"

    hide natsumi2_camp
    hide natsumi2 compassion1
    with dissolve

    show keitaro_sleep at p4_1
    show keitaro normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga talking4 at p4_2
    show eduard_camp at p4_3
    show eduard surprised1 at p4_3
    show lee_camp at p4_4
    show lee normal4 at p4_4
    with move

    hide taiga3_camp
    hide taiga talking4
    show taiga2_camp at p4_2
    show taiga2 thinking4 at p4_2
    voice audio.taiga2_v_thinking2a
    t "So, I guess I have a lot of explaining to do, huh?"

    show eduard angry2 at p4_3
    voice audio.eduard_v_agree2b
    e "You're darn right! The last time we saw you, you were so close to murdering those two, and now you're here laughing with Keitaro?! "
    e "What in the world happened?!"

    show lee compassion3 at p4_4
    voice audio.lee_v_amazed3
    l "Your change in behavior is most peculiar! Please provide an explanation as to what has caused a shift in attitude!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_well1
    k "Well... I can help you tell them all about it, Taiga."

    show taiga2 laugh2 at p4_2
    voice audio.taiga2_v_agree4a
    t "Sure! Let's do it together!"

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
    play music summer_beetle loop
    play bgsound birds loop

    show natsumi_camp at left
    show natsumi normal2 at left
    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_natsumi2
    yo "Ah~! There you are, Natsumi!"

    show natsumi surprised2 at left
    voice audio.natsumi_v_yoshinori3
    n "S-Scoutmaster Yoshi! W-What are you doing here…?!"

    show naoto_casual at right
    show naoto talking1 at right
    with dissolve

    voice audio.naoto_v_lilbro1
    na "Li’l bro! How have you been?"

    show natsumi surprised3 at left

    n "A-Ah, Naoto…!"

    show yoshinori_camp at right
    show yoshinori normal1 at right
    show naoto_casual at left3
    show naoto smile2 at left3
    with move

    show natsumi awkward1 at left
    na "*hugs*"

    show naoto amazed1 at left3
    voice audio.naoto_v_natsumi5a
    na "Aww, Natsumi! I missed you so much!"

    show naoto_casual at center
    show naoto normal1 at center
    with move

    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh1
    yo "Haha, you didn’t tell me we’d be having visitors, Natsumi!"

    show naoto talking2 at center
    voice audio.naoto_v_conjunction1a
    na "Well, Natsumi here wanted our meeting to be discreet for some reason, but really I just came here to deliver the video camera he asked for!"

    show naoto thinking1 at center
    voice audio.naoto_v_thinking2a
    na "Not only that, but I also brought some other stuff that you guys might need for filming. "
    na "I brought a tripod, some camera lights, reflectors, batteries, and some extra memory cards!"

    show naoto talking4 at center
    voice audio.naoto_v_surprised1a2
    na "Oh! I also brought a drone too in case you guys need to take some really cool aerial shots! "

    hide natsumi_camp
    hide natsumi awkward1
    show natsumi2_camp at left
    show natsumi2 sad1 at left

    n "Naoto…. You didn’t have to bring all of this…"

    show naoto talking1 at center
    voice audio.naoto_v_conjunction1b
    na "Well, it’s been a while since I saw my little bro! This is the least I could do!"

    show yoshinori laugh1 at right
    voice audio.yoshinori_v_laugh2
    yo "Haha! It looks like I know now where Natsumi got his resourceful and helpful sides from!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction2c
    yo "In any case, I assume this equipment you borrowed is all for the fundraising activity you asked me about yesterday, Natsumi? "

    show natsumi2 awkward2 at left
    voice audio.natsumi_v_agree7b
    n "Y-Yes, sir…"

    show naoto talking4 at center
    voice audio.naoto_v_surprised1c
    na "Oh! I didn’t know it was for a fundraising activity! I thought it was just for a promotional video or something."

    show yoshinori laugh1 at right
    voice audio.yoshinori_v_conjunction4a
    yo "Ah, it's both, actually! "
    yo "We’re having a campaign to advertise the camp in the hopes of gaining more recruits for the next summer terms! "

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction3a
    yo "We also want to raise some funds along the way to help us improve the camp overall!"

    show naoto amazed1 at center
    voice audio.naoto_v_impressed1a
    na "That sounds really interesting! "

    show naoto thinking1 at center
    voice audio.naoto_v_thinking1c
    na "I assume you guys pretty much have your hands full right now managing all this."
    na "I mean… a promotional campaign plus a fundraiser? That’s a huge thing to try and pull off!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction8b
    yo "Well, it’s a good thing we have all the scouts to help us make everything happen!"

    show yoshinori talking3 at right
    voice audio.yoshinori_v_conjunction6a
    yo "Though, I have to admit, we do need more helping hands around the camp. "
    yo "We’ve actually considered taking in some volunteers but we’re not sure that’s possible since we require very well-rounded people who can handle all kinds of tasks."

    show naoto thinking2 at center
    voice audio.naoto_v_thinking2d
    na "Perhaps I’m qualified to volunteer, Mr. Yoshinori."

    show naoto confident1 at center
    voice audio.naoto_v_conjunction2b
    na "I can do quite a bit of everything, you just name it! I’m a wiz at gardening, cooking, arts and crafts, medical aid, even film-making!"

    hide natsumi2_camp
    hide natsumi2 awkward2
    show natsumi_camp at left
    show natsumi talking2 at left
    voice audio.natsumi_v_but4
    n "But aren’t you really busy right now, Naoto?"

    show naoto talking3 at center
    voice audio.naoto_v_conjunction1a
    na "Well, I’ve just finished all my work yesterday, so my schedule’s pretty much free for the rest of the summer."
    na "Besides, I’m really interested in checking this place out since I know you guys do a lot of cool stuff here! It's probably why my little brother here keeps coming back every summer!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree2a
    yo "Oh, most definitely! In fact, you should know that Natsumi here is our best scout as well!"

    show naoto amazed1 at center
    voice audio.naoto_v_amazed1b
    na "Wow! I didn’t expect that! Good for you, li’l bro!"

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at left
    show natsumi2 panic1 at left
    voice audio.natsumi_v_panic1
    n "Ah…"

    show yoshinori talking5 at right
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, this is great news! We could really use your help around here for the rest of the summer term, Mr. Naoto!"

    show naoto talking1 at center
    voice audio.naoto_v_response1b
    na "It’s my pleasure! "
    na "Besides, working here means I get to spend more time you, Natsumi! Isn’t that awesome?"

    show natsumi2 talking2 at left
    voice audio.natsumi_v_but4
    n "Y-Yes, but…"

    show natsumi2 confused1 at left
    voice audio.natsumi_v_yoshinori3
    n "S-Scoutmaster Yoshi, are you sure about this…? "
    n "I mean, shouldn’t we get Sir Goro’s approval first before we let my big brother do volunteer work here at camp?"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree1b
    yo "Ah! You’re right about that, Natsumi!"
    yo "Let me report to him about this immediately! And I’ll see if he approves of Mr. Naoto’s offer to volunteer!"

    show yoshinori smile1 at right
    voice audio.yoshinori_v_conjunction8e
    yo "In the meantime, you two should head inside the camp while I hold a meeting with Sir Goro!"

    show naoto amazed1 at center
    voice audio.naoto_v_agree1b
    na "That’d be cool, Mr. Yoshinori. I'm excited to see how it looks!"

    show yoshinori laugh1 at right
    voice audio.yoshinori_v_laugh2
    yo "Haha, just call me Yoshi!"

    show naoto talking1 at center
    voice audio.naoto_v_agree2d
    na "Of course! You can just call me Naoto too."

    show yoshinori talking2 at right
    voice audio.yoshinori_v_ignored1
    yo "Now, if you don’t mind, Natsumi. Please assist your brother inside and show him around while I head to the office."

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at left
    show natsumi awkward1 at left
    voice audio.natsumi_v_agree7b
    n "Y-Yes, sir."

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show natsumi_camp at left2
    show natsumi awkward1 at left2
    show naoto_casual at right2
    show naoto talking1 at right2
    with move

    voice audio.naoto_v_agree1b
    na "Alright, bro. You wanna move all this stuff inside now? I’ll help you carry them!"

    show natsumi awkward1 at left2
    voice audio.natsumi_v_agree3b
    n "Ah, right…!"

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
    play music warm_touch loop
    play bgsound birds loop

    show naoto_casual at left2
    show naoto relief4 at left2
    show natsumi2_camp at right2
    show natsumi2 thinking2 at right2
    voice audio.naoto_v_relief2b1
    na "And that’s the last of it!"

    show naoto relief5 at left2
    voice audio.naoto_v_relief1b
    na "Whew! I sure brought in a lot of stuff for the filming! Bet your video's gonna turn out awesome now thanks to all this!"

    show natsumi2 awkward2 at right2
    voice audio.natsumi_v_agree8d
    n "Y-Yes, Naoto… Thanks."

    show naoto amazed1 at left2
    voice audio.naoto_v_amazed1b
    na "This place looks pretty cool so far! The cabins look so comfy!"
    na "No wonder you really like it here!"

    show natsumi2 talking2 at right2
    voice audio.natsumi_v_surprised4b
    n "Ah, yeah…"

    show naoto confused2 at left2
    voice audio.naoto_v_question1a
    na "Hm? What’s with the long face, bro? "

    show natsumi2 sad2 at right2
    voice audio.natsumi_v_unsure1b
    n "I’m just worried you’re going out of your way just to help with our campaign."

    show naoto laugh1 at left2
    voice audio.naoto_v_rush1c
    na "I already told you, didn’t I? I’m totally free! "
    na "Aren’t you happy we could be spending the summer together?"

    show natsumi2 awkward1 at right2
    voice audio.natsumi_v_i1
    n "I am… But are you sure you’re really going to do volunteer work here?"
    n "You might be surprised just how much work needs to be done around here every day…"

    show naoto compassion3 at left2
    voice audio.naoto_v_compassion1c2
    na "Aww~ My little’s brother really worried about me~!"

    show naoto grin1 at left2
    voice audio.naoto_v_conjunction2c
    na "You know me! I can handle whatever you throw at me and pull it off perfectly too!"
    na "Let’s hope that they approve of me working here so I can really help you guys out!"

    show natsumi2 awkward2 at right2

    n "Right…"

    show naoto_casual at p6_5
    show naoto normal1 at p6_5
    show natsumi2_camp at p6_6
    show natsumi2 normal2 at p6_6
    with move

    show yoichi_camp at p6_1
    show yoichi normal1 at p6_1
    show hiro_camp at p6_2
    show hiro normal1 at p6_2
    show hunter_camp_cap at p6_3
    show hunter normal1 at p6_3
    show keitaro_camp_camera at p6_4
    show keitaro talking1 at p6_4
    with dissolve

    voice audio.keitaro_v_natsumi2
    k "Natsumi, we were looking for y—"

    show keitaro surprised1 at p6_4
    voice audio.keitaro_v_oh3
    k "Oh!"

    show naoto talking1 at p6_5
    voice audio.naoto_v_surprised2c
    na "Ah, what do we have here? Are these your friends, Natsumi?"

    show natsumi2 talking2 at p6_6
    voice audio.natsumi_v_agree8c
    n "Y-Yeah."

    show naoto playful1 at p6_5
    voice audio.naoto_v_conjunction1a
    na "Well? Aren’t you gonna introduce me to them? "

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p6_6
    show natsumi surprised1 at p6_6
    voice audio.natsumi_v_agree3b
    n "O-Oh, right…!"

    show natsumi talking1 at p6_6
    voice audio.natsumi_v_guys1a
    n "Guys, this is my big brother, Naoto."

    show natsumi talking2 at p6_6

    n "Naoto, this is Keitaro, Hunter, Hiro and Yoichi."

    show hunter smile1 at p6_3
    voice audio.hunter_v_greeting1
    hu "Hello there, Mr. Naoto. Keitaro told us you were supposed to drop some film equipment off for Natsumi today!"

    show hunter laugh2 at p6_3
    voice audio.hunter_v_laugh2
    hu "It’s really nice to finally meet you! "

    show naoto compassion3 at p6_5
    show natsumi awkward1 at p6_6
    voice audio.naoto_v_compassion1c1
    na "Aww~ Aren’t you just a sweet ray of sunshine?"

    hide hunter_camp_cap
    hide hunter laugh2
    show hunter_camp_cap_blush1 at p6_3
    show hunter surprised3 at p6_3
    hu "...!"

    show hiro laugh2 at p6_2
    voice audio.hiro_v_laugh2
    hi "Natsumi told us a lot of stuff about you, Naoto!"

    show naoto talking1 at p6_5
    voice audio.naoto_v_surprised1c
    na "Oh! He has? Like what?"

    show hiro playful1 at p6_2
    voice audio.hiro_v_impressed2
    hi "Like how cool you are and how you can do all kinds of stuff!"

    show hiro confused1 at p6_2
    voice audio.hiro_v_conjunction2a
    hi "Although… you look a lot different than what I was thinking. "

    show naoto confused2 at p6_5
    voice audio.naoto_v_question1a
    na "Oh? And what did you think I looked like?"

    show naoto playful1 at p6_5
    na "Someone as cute and handsome as you maybe?"

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p6_2
    show hiro2 awkward1 at p6_2
    voice audio.hiro_v_aww1e2
    hi "Aww, stop it~ "

    show yoichi playful3 at p6_1
    voice audio.yoichi_v_hehe3
    yi "We kinda thought you'd just be another walking lamppost! But I guess you got some muscle! "

    show naoto talking1 at p6_5
    voice audio.naoto_v_yoichi3
    na "Well, I do work out in my spare time, and I see you do too! You got a rocking bod there, Yoichi!"

    show yoichi playful1 at p6_1
    voice audio.yoichi_v_hah2
    yi "Heh~! What can I say? I’m the only who really works out around here, anyway!"

    show naoto grin1 at p6_5
    voice audio.naoto_v_response2a
    na "If you want, I could teach you some toning exercises! I was a personal trainer in one of the gyms I used to go to. "

    show yoichi excited1 at p6_1
    voice audio.yoichi_v_celebrate2
    yi "Hell yeah! That’d be great!"
    yi "So, this is the cool, ripped guy you kept going on about, Mr. Perfect."

    show natsumi worry1 at p6_6
    show naoto laugh2 at p6_5
    voice audio.naoto_v_laugh1g
    na "Mr… Perfect? Hahahaha! "
    na "Is that what they call you here, Natsumi? It really suits you! "

    hide natsumi_camp
    hide natsumi worry1
    show natsumi2_camp at p6_6
    show natsumi2 shy2 at p6_6
    voice audio.natsumi_v_thinking2a
    n "U-Umm, well… "

    hide yoichi_camp
    hide yoichi excited1
    show yoichi2_camp at p6_1
    show yoichi2 annoyed1 at p6_1
    voice audio.yoichi_v_annoyed5a2
    yi "He never shuts up about chores and tries to do everything like some robot. So, that’s what I call him. "

    show naoto compassion2 at p6_5
    voice audio.naoto_v_conjunction2b
    na "Well, that does sound like him. I usually call him my sweet, baby bro ‘cuz he was just so cute back then! But I guess he’s all grown up now! "

    hide natsumi2_camp
    hide natsumi2 shy2
    show natsumi2_camp_blush1 at p6_6
    show natsumi2 panic1 at p6_6

    n "N-Naoto! T-That’s embarrassing…!"

    hide hiro2_camp
    hide hiro2 awkward1
    show hiro_camp at p6_2
    show hiro laugh1 at p6_2
    voice audio.hiro_v_laugh1
    hi "Hahaha! Natsumi, you’re as red as a tomato!"

    hide hunter_camp_cap_blush1
    hide hunter surprised3
    show hunter_camp_cap at p6_3
    show hunter surprised1 at p6_3
    voice audio.hunter_v_surprised4a1
    hu "Oh, my. This is the first time I’ve seen you embarrassed like this!"

    show naoto laugh1 at p6_5
    voice audio.naoto_v_laugh1b
    na "Haha, alright, alright. I’ll stop teasing my bro. Like I said, he’s all grown up after all! "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p6_1
    show yoichi confident2 at p6_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. Tease him all you want - that’s what we do around here! Welcome to the club, Coach! "

    show naoto laugh2 at p6_5
    voice audio.naoto_v_laugh1e
    na "Haha! I guess I earned my nickname too, huh?"

    show hiro amazed2 at p6_2
    voice audio.hiro_v_amazed2
    hi "Wow, I’ve never seen you get along with someone so fast, Wolfboy!"

    show hunter talking3 at p6_3

    hu "Well… it's because Mr. Naoto here is such a nice guy."

    show keitaro talking1 at p6_4
    voice audio.keitaro_v_agree2
    k "Yeah, he’s just like Natsumi, really!"

    hide hiro_camp
    hide hiro amazed2
    show hiro2_camp at p6_2
    show hiro2 talking1 at p6_2
    voice audio.hiro_v_surprised1a
    hi "Oh, man! I almost forgot!"
    hi "I’d love to stay and chat, but I gotta get back to the kitchen to finish the rest of the cookies, guys! I still have to make samples for everyone!"

    show hunter surprised2 at p6_3
    voice audio.hunter_v_surprised2
    hu "Oh, I have to get back too… I’m really having trouble getting on the same page with Eduard and his vision for the poster. I hope we get it done. "

    show naoto talking1 at p6_5
    voice audio.naoto_v_amazed1b
    na "Wow! I didn’t know you had friends who were chefs and artists! You could learn a lot from them, li'l bro!"

    hide natsumi2_camp_blush1
    hide natsumi2 panic1
    show natsumi2_camp at p6_6
    show natsumi2 talking1 at p6_6
    voice audio.natsumi_v_agree3a
    n "Y-Yeah, they’re all really talented."

    show naoto talking1 at p6_5
    voice audio.naoto_v_conjunction1b
    na "Well, we won’t take up any more of your time! Have fun with your activities, guys!"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p6_2
    show hiro talking2 at p6_2
    voice audio.hiro_v_agree3a
    hi "Alright! Thank you, Naoto! "

    show hunter talking1 at p6_3
    voice audio.hunter_v_goodbye2
    hu "Goodbye! If you're still here when we finish, I’ll show them to you first!"

    hide hunter_camp_cap
    hide hunter talking1
    hide hiro_camp
    hide hiro talking2
    with dissolve

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p6_1
    show yoichi2 annoyed1 at p6_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. I got my own stuff to do too, you know!"
    yi "But you owe me a workout session, Coach! Got that?!"

    show naoto talking1 at p6_5
    voice audio.naoto_v_agree2a
    na "Of course! Now, please go ahead. I know you’re all busy with your campaign!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p6_1
    show yoichi talking1 at p6_1
    voice audio.yoichi_v_goodbye2
    yi "Catch you later!"

    hide yoichi_camp
    hide yoichi talking1
    with dissolve

    show keitaro_camp_camera at left
    show keitaro normal1 at left
    show naoto_casual at center
    show naoto amazed1 at center
    show natsumi2_camp at right
    show natsumi2 awkward2 at right
    with move

    voice audio.naoto_v_impressed1a
    na "Your friends are all so interesting, Natsumi! I’m glad you’re getting to spend your summer with them!"

    show natsumi2 compassion5 at right
    voice audio.natsumi_v_agree8c
    n "Yeah… and it looks like you got along with them a lot faster than I did. You’re still that guy that everyone likes, Naoto."

    show naoto talking1 at center
    voice audio.naoto_v_conjunction1a
    na "Well, you’re still the star around here since they were your friends first!"

    show naoto thinking1 at center
    voice audio.naoto_v_thinking1d
    na "This dude right here has been pretty quiet, though! Your name was Keitaro, right? "

    show keitaro panic2 at left
    voice audio.keitaro_v_aah2
    k "A-Ah, yeah! Sorry I wasn't talking much earlier."

    show naoto laugh1 at center
    voice audio.naoto_v_laugh2b
    na "Haha! Well, it’s nice to meet you! So, tell me more about yourself, Keitaro!"

    $ shuffle_menu()
    $ working = False
    menu:
        na "Haha! Well, it’s nice to meet you! So, tell me more about yourself, Keitaro!{fast}"
        "I'm a big fan!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro talking1 at left
            show natsumi2 surprised1 at right
            voice audio.keitaro_v_well1
            k "Well, I’m a big fan of yours!"

            show keitaro smile2 at left
            voice audio.keitaro_v_laugh4
            k "Natsumi’s told me so many cool things about you that I’m just excited to meet you in person!"
        "I'm a photographer.":
            $ working = True
            show keitaro talking2 at left
            voice audio.keitaro_v_oh4
            k "Oh, I guess I’m kind of an amateur photographer!"

            show keitaro smile2 at left
            voice audio.keitaro_v_laugh4
            k "I like taking pictures of all sorts of things I’ve found interesting in camp for this summer!"
        "I'm Natsumi's partner for the activity.":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at left
            voice audio.keitaro_v_conjunction2a
            k "I’m Natsumi’s partner for the activity!"

            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh1
            k "Haha, we manage to get a lot of stuff done with him around. And I’m glad to be here in camp with him!"
        "I'm Natsumi's close friend.":
            $ working = True
            $ score_natsumi += 2
            show keitaro talking1 at left
            voice audio.keitaro_v_conjunction2b
            k "I’m Natsumi’s close friend, Naoto."

            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh1
            k "Haha, I’m really glad I got to meet your brother here in camp! I’ve been having such a fun time here because of him!"

    show naoto_casual at left3
    show naoto compassion3 at left3
    with move

    show keitaro surprised1 at left
    show natsumi2 awkward1 at right
    voice audio.naoto_v_compassion1d1
    na "Aww~! Aren’t you adorable? "
    na "*pinches Keitaro’s cheeks*"

    show natsumi2_camp at center
    show natsumi2 talking1 at center
    show naoto_casual at right
    show naoto surprised1 at right
    with move

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at center
    show natsumi_sweat1 at center
    show natsumi awkward4 at center
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, Naoto. I think Keitaro and I should go ahead and start filming now that we have all this equipment."

    show naoto talking4 at right
    voice audio.naoto_v_surprised1a2
    na "Oh! If you want, I can help you two set up and operate those while I’m waiting for Yoshi!"

    show natsumi talking2 at center
    n "Ah, it’s alright, Naoto. We can take things from here. I think it’s best if you just wait here to-"

    show keitaro_camp_camera at p5_3
    show keitaro awkward1 at p5_3
    show naoto_casual at p5_4
    show naoto normal1 at p5_4
    show natsumi_camp at p5_5
    show natsumi normal2 at p5_5
    with move

    show lee_camp at p5_1
    show lee normal1 at p5_1
    show seto_camp at p5_2
    show seto talking1 at p5_2
    with dissolve

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at p5_5
    show natsumi2 awkward1 at p5_5
    voice audio.seto_v_greeting1c
    s "There you two are! I found Lee here with Taiga and Eduard earlier, but you guys were separated too."

    show lee talking2 at p5_1
    voice audio.lee_v_surprised1a
    l "We’ve already completed our script, and oh- "

    show naoto confused2 at p5_4
    voice audio.naoto_v_question1a
    na "Is this your filming crew, Natsumi? "

    show lee thinking1 at p5_1
    voice audio.lee_v_thinking2a
    l "And may I ask who you might be? "

    show naoto laugh1 at p5_4
    voice audio.naoto_v_laugh2a
    na "Haha! Pardon the sudden intro - I’m Naoto, Natsumi’s big brother. I came here to deliver the film equipment for your activity!"
    na "And I heard from your scoutmaster that the camp could really use some more helping hands, so I figured I’d offer what I can."

    show naoto talking1 at p5_4
    voice audio.naoto_v_conjunction2c
    na "I actually learned how to operate all this stuff while I was studying film-making. If you guys want, I’d be glad to teach you all a thing or two while I’m still here."

    show lee surprised1 at p5_1
    voice audio.lee_v_surprised1c
    l "*jaw drops* "
    l "Where have you been all my life?! My name’s Lee and this one’s Seto, by the way!"

    show keitaro_camp_camera at p5_2
    show keitaro surprised1 at p5_2
    show seto_camp at p5_3
    show seto talking2 at p5_3
    with move

    voice audio.seto_v_wait2b
    s "W-Wait a minute… I… I recognize you! You’re Naoto Hamasaki! "

    show natsumi2 confused2 at p5_5
    voice audio.natsumi_v_confused1a
    n "W-Wait, have you guys met?"

    show naoto thinking1 at p5_4
    voice audio.naoto_v_thinking2b
    na "I… I’m not sure either. I’m sorry if I don’t remember you though, dude!"

    show seto thinking3 at p5_3
    voice audio.seto_v_thinking3f
    s "No, no, we haven’t met. But I saw your photo go ‘trending’ online a while back."

    show seto thinking3 at p5_3

    s "It was a picture of you, all sweaty and carrying a ton of stuff for a disaster relief program or something…"

    show seto playful1 at p5_3
    voice audio.seto_v_laugh2a
    s "It had a caption that said “Local Hunk Quenches Everyone’s Thirst Like A True Gentleman.” It had almost a million hits! "

    show naoto surprised2 at p5_4
    voice audio.naoto_v_question2a
    na "W-What? I didn’t know I had a picture floating around the internet… or something that popular!"

    show seto laugh2 at p5_3
    voice audio.seto_v_laugh1b
    s "Haha, I can’t believe that internet heartthrob is your brother, Natsumi!"

    show naoto thinking1 at p5_4
    voice audio.naoto_v_thinking2c
    na "It must be one of the charities I volunteered in months ago! I didn’t know who took that photo, though…"

    show seto laugh2 at p5_3
    voice audio.seto_v_amazed3
    s "Haha! Who knew I’d meet an online celebrity in person!"

    show lee talking2 at p5_1
    voice audio.lee_v_agree1c
    l "Alright, so Mr. Hunk here is an expeditious, law-abiding citizen! Going back to topic, I wouldn’t decline his offer to assist us with our activity!"
    l "My direction and our storyboard is all pre-planned! And thanks to the equipment retrieved for us, we can commence with filming right away!"

    show naoto laugh1 at p5_4
    voice audio.naoto_v_laugh1a
    na "Haha! Looks I got the director’s approval! Let’s get this activity started then!"

    show natsumi2 shy2 at p5_5
    voice audio.natsumi_v_naoto2a
    n "N-Naoto... Do you really have to join us in our activity…?"

    show natsumi2 thinking2 at p5_5
    voice audio.natsumi_v_denial3b
    n "I mean… you already brought all this equipment and offered to volunteer yourself for the camp with the scoutmasters…"
    n "You can at least count on us to do this on our own."

    show naoto compassion3 at p5_4
    voice audio.naoto_v_compassion2b
    na "It’s really alright, Natsumi! No need to worry about me!"
    na "Like I said, I can at least teach you guys what I know while I still can!"

    show lee talking2 at p5_1
    voice audio.lee_v_agree2a
    l "That’s right! We could really use an expert’s advice!"

    show lee talking1 at p5_1

    l "Here, Mr. Naoto! Would you kindly verify the storyboard and script we constructed yesterday?"

    show naoto talking1 at p5_4
    voice audio.naoto_v_agree1b
    na "Sure thing! Let me see…"

    show keitaro_camp_camera at p5_1
    show keitaro normal1 at p5_1
    show seto_camp at p5_2
    show seto normal1 at p5_2
    show lee_camp at p5_3
    show lee normal1 at p5_3
    with move

    show naoto thinking1 at p5_4
    na "..."

    show naoto thinking2 at p5_4
    na "..."

    show naoto thinking1 at p5_4
    voice audio.naoto_v_thinking1a
    na "Hmm, so you guys plan to have a virtual tour, huh?"

    show lee talking1 at p5_3
    voice audio.lee_v_agree1c
    l "Indeed! It’s all organized and ready for execution, correct? "

    show naoto thinking1 at p5_4
    voice audio.naoto_v_thinking2c
    na "Not quite yet. Some of these could use a little tweaking."

    show naoto talking2 at p5_4
    voice audio.naoto_v_conjunction1b
    na "For example, you should start filming at the entrance instead of panning through the cabins first so it has a more organic feel to it."

    show lee talking2 at p5_3
    voice audio.lee_v_surprised2b
    l "Oh?! How could we have missed that...? T-That’s a really good idea…"

    show naoto thinking1 at p5_4
    voice audio.naoto_v_thinking1d
    na "I am seeing a lot of things I can improve here and there! If you want, I can discuss this with you guys and help polish it."

    show lee talking1 at p5_3
    voice audio.lee_v_compassion2a
    l "Yes, please! We would adore that! "
    l "We can proceed to the mess hall to secure a table and rectify any mistakes right away! "

    show naoto talking1 at p5_4
    voice audio.naoto_v_agree1d
    na "Alright! But before anything else, it would be great if you guys can tour me around the camp!"
    na "I need to see the locations we can film before we revise the storyboard, after all."

    show seto smile1 at p5_2
    voice audio.seto_v_agree5a
    s "Sure, let’s go do that!"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_5
    show natsumi awkward2 at p5_5
    voice audio.natsumi_v_thinking2a
    n "You guys can go ahead. I’ll move this equipment to the mess hall and wait for you all there."

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_natsumi2
    k "I’ll help you carry them, Natsumi!"

    show natsumi surprised3 at p5_5
    voice audio.natsumi_v_panic1
    n "A-Ah… Are you sure, Keitaro? You can just join them walking around camp."

    show seto talking3 at p5_2
    voice audio.seto_v_confident2c
    s "We can handle showing your big bro around, Natsumi! You need help moving all those stuff!"

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at p5_5
    show natsumi2 awkward1 at p5_5
    voice audio.natsumi_v_agree5a
    n "Alright…"

    show lee talking1 at p5_3
    voice audio.lee_v_agree3a1
    l "That settles it then! We shall meet at the mess hall as soon as we finish with the tour!"

    show naoto talking1 at p5_4
    voice audio.naoto_v_goodbye1a
    na "See you guys later!"

    hide seto_camp
    hide seto talking1
    hide lee_camp
    hide lee talking1
    hide naoto_casual
    hide naoto talking1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro confused1 at left2
    show natsumi2_camp at right2
    show natsumi2 sigh1 at right2
    with move

    voice audio.natsumi_v_sigh2
    n "*sigh*"

    voice audio.keitaro_v_natsumi2
    k "N-Natsumi…? Are you okay?"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at right2
    show natsumi surprised3 at right2
    voice audio.natsumi_v_surprised4b
    n "A-Ah, Keitaro! "

    show natsumi compassion2 at right2
    voice audio.natsumi_v_agree3a
    n "Y-Yes, I’m totally fine… "

    hide keitaro_camp_camera
    hide keitaro confused1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_thinking1
    k "Obviously, you’re not…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Obviously, you’re not…{fast}"
        "Is this about your brother?":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "Is this about your brother?"

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_denial5
            k "I mean… I couldn’t help but notice something was off with you ever since he got here this morning…"

            hide natsumi_camp
            hide natsumi compassion2
            show natsumi2_camp at right2
            show natsumi2 sigh1 at right2
            voice audio.natsumi_v_isee3
            n "So, you noticed…"

            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_natsumi4
            k "Come on, Natsumi… You can tell me what’s on your mind."
        "You've been bothered since this morning.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_compassion4
            k "You’ve been bothered since your brother got here this morning…"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "Did something happen…?"

            hide natsumi_camp
            hide natsumi compassion2
            show natsumi2_camp at right2
            show natsumi2 sigh1 at right2
            voice audio.natsumi_v_isee3
            n "So, you noticed…"

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_natsumi4
            k "Come on, Natsumi… You can tell me what’s on your mind."
        "Tell me what's on your mind.":
            $ working = True
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_thinking1
            k "You can tell me what’s on your mind…"
        "You kept shrugging your brother off...":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_thinking4a
            k "Don’t think I haven't noticed how you kept trying to shrug your brother off a while ago…"

    hide natsumi_camp
    hide natsumi compassion2
    show natsumi2_camp at right2
    show natsumi2 awkward3 at right2
    n "..."

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_sigh2
    n "I just can’t believe this is happening all over again…"
    n "Naoto’s already won everyone’s hearts just after meeting them for the first time…"
    n "It took me a long time to even be friends with Yoichi. And if it weren’t for you, I wouldn’t even be friends with Hiro or Hunter."

    show natsumi2 shy2 at right2
    voice audio.natsumi_v_but4
    n "But everything just comes so naturally to him because he’s so likeable. More than I’ll ever be."

    hide keitaro2_camp_camera
    hide keitaro2 worry2
    show keitaro_camp_camera at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_well2
    k "Well, I think it’s only natural for people to be friendly with someone they just met. "
    k "I think your brother just has a little more experience dealing with different kinds of people."

    show keitaro worry2 at left2
    voice audio.keitaro_v_dontworry1
    k "But don’t worry. I don’t think he means anything bad by it. I can tell he really just wants to spend time with you. "
    k "You did say you guys were really close back then."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_compassion3
    k "I’m sure he’s just trying to find out about what you’ve been up to the past few weeks! "

    show natsumi2 sigh1 at right2
    voice audio.natsumi_v_apology2
    n "*sigh* I’m sorry, Keitaro… I didn’t mean to sound so spiteful to my own brother…"
    n "It’s just, ever since we were young, Naoto has always gone the extra mile for everybody."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at right2
    show natsumi sad1 at right2
    n "He’ll help in every way he can and always ends up looking like the better guy to everyone all the time. "

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… that sounds an awful lot like someone I met on my first day here in camp. And we both know how he turned out, right?"

    show natsumi compassion5 at right2
    voice audio.natsumi_v_laugh2
    n "Haha! Okay okay, I’m guilty. We’re pretty much the same when it comes to that."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Now there’s what I was looking for. That handsome, warm smile you always show everyone."
    k "You know, you don’t have to feel upset about your brother being around! You’re still the best in your own way, Natsumi! "

    show natsumi compassion2 at right2
    voice audio.natsumi_v_aww1
    n "Aww, Keitaro… You're so sweet as always."
    n "You really know how to brighten up my day. In fact, you’re the only reason I’m smiling right now."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, sure, Natsumi. Now, should we go and move all this stuff into the mess hall and wait for everyone there?"
    k "We can get your favorite popsicle to cool us down too~!"

    show natsumi amazed1 at right2
    voice audio.natsumi_v_happy2b
    n "That’d be great, Keitaro! Let’s go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Natsumi had always described his brother as someone who was better than him. But now that I’ve finally met him, things have started to make more sense.{/i}"
    k "{i}Naoto has this energy around him that outshines Natsumi in a way. I know he doesn’t mean it, but it’s got to be why Natsumi acted a little weird this morning.{/i}"
    k "{i}But for now, I don’t think there’s anything I should do about it. I should just watch over Natsumi and make sure he doesn’t overthink things.{/i}"
    $ renpy.pause (3.0, hard=True)
    k "{i}After having a meal and a cold treat at the mess hall with me, Natsumi was able to calm down and cheer up a little more…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    show seto_camp at p4_3
    show seto talking3 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    voice audio.seto_v_greeting1a
    s "Hey, guys! We’re back!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting2
    k "Welcome back, Seto and Lee! How did the tour go?"

    show lee thinking2 at p4_4
    voice audio.lee_v_thinking2a
    l "Phew… I didn’t think walking around the camp would be so physically taxing!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p4_2
    show natsumi2 thinking2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "Where’s Naoto by the way?"

    show seto confused2 at p4_3
    voice audio.seto_v_conjunction3a
    s "Scoutmaster Yoshi kinda cut into the tour to talk about his volunteer work here at camp or something."

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    voice audio.natsumi_v_surprised4d
    n "Ah, yes. He’s actually planning to help out the camp for the summer."

    show lee talking1 at p4_4
    voice audio.lee_v_excited1
    l "Now that I am highly anticipating! We could really use a guy like him around here!"
    l "And speaking of, he was able to conceptualize this new storyboard after seeing all the different locations and facilities of the camp!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 surprised1 at p4_2
    voice audio.natsumi_v_surprised2
    n "Oh… He did?"

    show seto talking6 at p4_3
    voice audio.seto_v_agree1d
    s "Yeah! You should check it out!"

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree5a
    n "Alright, let me see!"

    show seto_camp at p4_2
    show seto normal1 at p4_2
    with move

    show seto_camp at p4_3
    show seto normal1 at p4_3
    with move

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2
    voice audio.natsumi_v_thinking3a
    n "Hmm…"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p4_1
    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_oh4
    k "Oh, now I see."

    show lee grin1 at p4_4
    voice audio.lee_v_amazed3
    l "Isn’t it amazing? A lot of his ideas are improved versions of what we constructed yesterday!"

    show seto talking2 at p4_3
    voice audio.seto_v_conjunction2a
    s "Out of everyone’s ideas he only really kept Natsumi’s as is, though! Guess it’s no surprise you bros really know what you’re doing!"

    show lee angry2 at p4_4
    voice audio.lee_v_confused3
    l "Are you declaring I don’t know what I’m doing?!"

    show seto laugh2 at p4_3
    voice audio.seto_v_laugh1b
    s "Haha, no, Lee! Nothing like that! "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_2
    show natsumi talking3 at p4_2
    voice audio.natsumi_v_conjunction1
    n "Anyway, now that everything’s all set up, I guess we can start filming, right?"

    show lee talking3 at p4_4
    voice audio.lee_v_agree1c
    l "Indeed! Our first scene will take place at the entrance. We’ll show everyone what Camp Buddy’s exterior looks like before we take things inward bound."

    show lee thinking1 at p4_4
    voice audio.lee_v_thinking2b
    l "I will be acting as director for this project. So, I expect you all to listen and enact every word I say to maximize efficiency!"
    l "Let’s start off with the delegation of our specific roles for this production!"

    show lee talking1 at p4_4
    voice audio.lee_v_keitaro1
    l "Keitaro, you will be our cameraman!"
    l "I’d say you’re the perfect candidate for it since you’re the most experienced in operating a camera."

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_agree5a
    k "Alright!"

    show lee thinking1 at p4_4

    l "Seto will be our boom mic operator as well as the main editor of the video once all the raw footage has been filmed!"

    show seto confident2 at p4_3
    voice audio.seto_v_response2c
    s "No problem!"

    show lee talking2 at p4_4
    show natsumi surprised1 at p4_2
    voice audio.lee_v_natsumi1
    l "And lastly, Natsumi! You will be playing as our lead actor!"
    l "Out of all of us here, you are the most skilled with public formal speaking. And that’s not to mention all the necessary facial assets you have for the part!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p4_2
    show natsumi2 confused1 at p4_2
    voice audio.natsumi_v_thinking3d
    n "F-Facial assets…?"

    show keitaro laugh2 at p4_1
    voice audio.keitaro_v_laugh1
    k "Haha! He means you’re handsome, like an actor! I don’t think there’s anyone else who fits the role better, Natsumi!"

    show natsumi2 relief1 at p4_2
    voice audio.natsumi_v_unsure1a
    n "W-Well, if you guys insist… I don’t mind."

    show lee grin1 at p4_4
    voice audio.lee_v_giggle1
    l "Great! That’s settled then! Lights, camera, action!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Once we were all ready, our group finally started filming the first part of the virtual tour to promote Camp Buddy!{/i}"
    k "{i}All the equipment, including the new storyboard Naoto came up with, really helped us out shoot our scenes at a professional level!{/i}"
    k "{i}Everything went so smoothly! And by the end of our filming session, we were done with the first part of the video!{/i}"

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
    play music adventure loop
    play bgsound birds loop

    show seto_camp at p4_1
    show seto normal1 at p4_1
    show lee_camp at p4_2
    show lee angry2 at p4_2
    show natsumi_camp at p4_3
    show natsumi normal1 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro normal1 at p4_4
    voice audio.lee_v_cut1a1
    l "Aaand cut! Okay! That’s a wrap! "
    l "That should suffice for the day, gentlemen! "

    voice audio.natsumi_v_confused3a
    n "Huh? Isn’t it a bit too early to wrap things up? I can still work if you guys want."

    show lee talking2 at p4_2
    voice audio.lee_v_agree1c
    l "Alas, the sun will set in approximately an hour from now. And I presume we don’t want our film bogged down mid-shoot by suboptimal lighting."

    show keitaro talking1 at p4_4
    voice audio.keitaro_v_agree3
    k "I agree with Lee. The lighting won’t be as good as when we filmed earlier."

    show seto annoyed2 at p4_1
    voice audio.seto_v_relief2a
    s "Sheesh, Keitaro. You’re starting to sound like Lee now…"

    show natsumi laugh1 at p4_3
    voice audio.natsumi_v_laugh1
    n "Haha. Well, Keitaro is a photographer, so I guess he knows a thing or two about what looks good on camera."

    show lee thinking1 at p4_2
    voice audio.lee_v_thinking2b
    l "All things considered, I am positively engaged to show our progress to Naoto before we proceed any further."
    l "The rest of you may take your respite and head back whilst I review the footage!"

    show seto surprised1 at p4_1
    voice audio.seto_v_surprised3b
    s "Oh! I’ll transfer all the files to the PC. We need that spare memory for the next time we film after all. "

    show seto talking3 at p4_1
    voice audio.seto_v_goodbye2b
    s "See you guys tomorrow! "

    hide seto_camp
    hide seto talking3
    with dissolve

    show lee_camp at left
    show lee normal1 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show keitaro_camp_camera at right
    show keitaro confused1 at right
    with move

    voice audio.keitaro_v_thinking5a
    k "What about all this stuff?"

    show lee talking2 at left
    voice audio.lee_v_surprised1b
    l "Oh, right… the props and equipment… Maybe I'll let you two handle those…"

    show keitaro compassion3 at right
    voice audio.keitaro_v_compassion10
    k "It’s alright. We can just put it in our cabin for now. "

    show lee talking1 at left
    voice audio.lee_v_agree3a1
    l "Okay! I’m counting on you two for that."

    show lee talking1 at left
    voice audio.lee_v_goodbye1
    l "I must take my leave now. You’re all dismissed."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    play sound boxontable
    show natsumi_camp at left2
    show natsumi talking1 at left2
    show keitaro_camp_camera at right2
    show keitaro normal1 at right2
    voice audio.natsumi_v_agree5a
    n "There we go. That should be all of them."

    show keitaro relief4
    voice audio.keitaro_v_relief4
    k "Whew, your brother sure brought in a lot of stuff, Natsumi… I’m pretty sure some of these bags weren’t here before."

    show natsumi talking4 at left2
    voice audio.natsumi_v_surprised2
    n "Oh. Lee said that they were just some props Naoto handed down during the tour just in case we needed them."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_isee1
    k "I see! They’re probably some costumes and stuff, huh?"

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at left2
    show natsumi2 relief4 at left2
    voice audio.natsumi_v_relief2
    n "Man, my brother is really going the extra mile to help… I only asked him to bring the camera…"
    n "He didn’t have to bring an entire production’s worth of things with him."

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, he went all this way to bring this to us — we might as well check what’s inside!"

    show natsumi2 thinking2 at left2
    voice audio.natsumi_v_thinking2a
    n "Alright, I guess. I’m kinda curious to see as well."

    play sound unzip
    show natsumi2 thinking1 at left2
    n "..."

    show natsumi2 thinking2 at left2
    voice audio.natsumi_v_thinking3a
    n "W-Wait a minute…"

    show natsumi2 confused2 at left2
    voice audio.natsumi_v_keitaro4
    n "Keitaro… are you sure these are props…?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, that’s what Lee said. Why do you ask- "

    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "Oh!"

    show cg_fade at truecenter
    show fx_natsumi5 at fx_pos with dissolve

    voice audio.keitaro_v_thinking2
    k "Are all these… u-underwear?"

    voice audio.natsumi_v_unsure3
    n "Are you sure this came from my brother…?"

    voice audio.keitaro_v_unsure2
    k "I think so… isn’t this his bag?"

    voice audio.natsumi_v_confused1b
    n "That’s weird. I’ve never seen underwear packed like this…"

    voice audio.keitaro_v_thinking5a
    k "Hmm… They look really fancy. And I’m pretty sure they’re brand new too."

    voice audio.natsumi_v_thinking2a
    n "Did he really bring these for us to use as props…?"

    hide cg_fade
    hide fx_natsumi5
    with dissolve

    show natsumi2 talking2 at left2
    voice audio.natsumi_v_doubt3
    n "Maybe I should just return this to him. He might’ve given us the wrong bag…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_natsumi2
    k "W-Wait, Natsumi."

    show natsumi2 confused1 at left2
    voice audio.natsumi_v_question1
    n "Yes? What is it, Keitaro?"

    show keitaro playful1 at right2
    voice audio.keitaro_v_well1
    k "Well, some of these underwear kinda looks cool. Don’t you think?"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at left2
    show natsumi surprised1 at left2
    voice audio.natsumi_v_doubt1
    n "Really? You think so?"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, is that weird?"

    show natsumi thinking2 at left2
    voice audio.natsumi_v_disagree3a
    n "W-Well, no, it’s not. Maybe it is kind of cool in a way."

    show keitaro playful1 at right2
    voice audio.keitaro_v_scheming1a
    k "I wonder what you would look like wearing them… "

    hide natsumi_camp
    hide natsumi thinking2
    show natsumi2_camp at left2
    show natsumi2 confused3 at left2
    voice audio.natsumi_v_question3b
    n "W-What..? "

    show keitaro awkward1 at right2
    voice audio.keitaro_v_apology2
    k "O-Oh! I’m sorry! I didn’t mean to ask you something so awkward."

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking2a
    n "Umm… I actually don’t mind trying on some of them if you really want me to, Keitaro."

    show keitaro amazed1 at right2
    voice audio.keitaro_v_doubt1
    k "Wah…! Really?"

    show natsumi2 talking1 at left2
    voice audio.natsumi_v_yeah1
    n "Y-Yeah... But maybe you should choose which you think would really look good on me."

    k "{i}(I can’t believe Natsumi’s really playing along with this…! This is my chance… I should choose one that’ll fit him…){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(I can’t believe Natsumi’s really playing along with this…! This is my chance… I should choose one that’ll fit him…){/i}{fast}"
        "Something tight.":
            $ working = True
            $ day22_natsumi_costume = "speedo"
            $ persistent.sx_unlocked.append("Undies Foreplay (Swimwear)")
            $ persistent.sx_unlocked.append("Jugueteo espejo (Bañador)")
            $ persistent.sx_unlocked.append("Preliminares com Cueca (Sunga)")
            hide keitaro_camp_camera
            hide keitaro amazed1
            show keitaro2_camp_camera at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_natsumi1
            k "Here, Natsumi. Try this one on first…"

            jump day23_natsumispeedo
        "Something sporty.":
            $ working = True
            $ day22_natsumi_costume = "jock"
            $ persistent.sx_unlocked.append("Undies Foreplay (Jockstrap)")
            $ persistent.sx_unlocked.append("Jugueteo espejo (Suspensor)")
            $ persistent.sx_unlocked.append("Preliminares com Cueca (Jockstrap)")
            hide keitaro_camp_camera
            hide keitaro amazed1
            show keitaro2_camp_camera at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_natsumi1
            k "Here, Natsumi. Try this one on first…"

            jump day23_natsumijock
        "Something wild.":
            $ working = True
            $ day22_natsumi_costume = "thong"
            $ persistent.sx_unlocked.append("Undies Foreplay (Thong)")
            $ persistent.sx_unlocked.append("Jugueteo espejo (Tanga)")
            $ persistent.sx_unlocked.append("Preliminares com Cueca (Fio Dental)")
            hide keitaro_camp_camera
            hide keitaro amazed1
            show keitaro2_camp_camera at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_natsumi1
            k "Here, Natsumi. Try this one on first…"

            jump day23_natsumithong
        "Something comfortable.":
            $ working = True
            $ day22_natsumi_costume = "brief"
            $ persistent.sx_unlocked.append("Undies Foreplay (Brief)")
            $ persistent.sx_unlocked.append("Jugueteo espejo (Calzones)")
            $ persistent.sx_unlocked.append("Preliminares com Cueca (Briefs)")
            hide keitaro_camp_camera
            hide keitaro amazed1
            show keitaro2_camp_camera at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_natsumi1
            k "Here, Natsumi. Try this one on first…"

            jump day23_natsumibriefs

label day23_natsumispeedo:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene sx natsumi6a_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    voice audio.natsumi_vsxn6_line1a1
    n "Oh, swimwear! But this one is a little different from what I own…"

    voice audio.natsumi_vsxn6_line1a2
    n "I love the colors on it! It‘s got a really cool design, and feels like a perfect fit too! "

    voice audio.keitaro_vsxn6_line1a1
    k "*gulp*"

    show sx natsumi6a_2 with Dissolve(0.25)
    k "{i}(Natsumi really looks like a professional model in those briefs…){/i}"
    k "{i}(The way he’s posing is so confident too… He’s not shy at all to show me everything, from the way those undies hold onto his butt to how tight his-){/i}"

    show sx natsumi6a_3 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1a3
    n "Keitaro? Is something wrong?"

    voice audio.keitaro_vsxn6_line1a2
    k "A-Ah! N-No, Natsumi, not at all!"

    voice audio.keitaro_vsxn6_line1a3
    k "I just got a little distracted by how shiny that fabric looks… "

    voice audio.keitaro_vsxn6_line1a4
    k "H-How does it feel, though?"

    show sx natsumi6a_2 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1a4
    n "Hmm… It’s a little bit tight… I had some trouble getting it to fit me, hehe…"

    voice audio.natsumi_vsxn6_line1a5
    n "But I’m used to wearing tight suits like this~! In fact, I like the texture of the fabric. It feels really smooth against my skin! "

    voice audio.keitaro_vsxn6_line1a5
    k "O-Oh…! I’m glad I chose the right one…!"

    voice audio.natsumi_vsxn6_line1a6
    n "Why don’t you come over here and see it up close, Keitaro~?"

    show sx natsumi6a_4 with Dissolve(0.25)
    voice audio.keitaro_vsxn6_line1a6
    k "W-Wow… I-It is smooth…"

    voice audio.keitaro_vsxn6_line1a7
    k "A-And you’re right! It is really tight... but it still looks great on you, Natsumi! "

    voice audio.natsumi_vsxn6_line2
    n "Hehe~ Doesn’t this feel familiar, Keitaro?"

    voice audio.natsumi_vsxn6_line3
    n "It’s like the last time I felt something poking me from behind~ "

    voice audio.keitaro_vsxn6_line2
    k "I-I can’t help it, Natsumi… You just look so hot in these undies… "

    voice audio.keitaro_vsxn6_line3b
    k "Why don’t we pick up where we left off a few days ago…?"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Why don’t we pick up where we left off a few days ago…?{fast}"
        "Grab for the package.":
            $ working = True
            $ score_natsumi += 1
            voice audio.natsumi_vsxn6_line4a1
            hide sx natsumi6a_4
            show sx_natsumi6a_body1
            show sx natsumi6 face1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(I can feel Natsumi’s balls inside the underwear…. They’re so tight and squishy…){/i}"
            k "{i}(I haven’t really gotten to play with them since the sportsfest…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(Natsumi is really getting turned on… I can feel his heart beating faster in his chest…!){/i}"
            k "{i}(Maybe if I massage him up here too…){/i}"

            show sx_natsumi6a_body1h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(What’s that poking my arm…?){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4a2
            k "O-Oh! Natsumi, you’ve gotten hard…!"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Give a chest massage.":
            $ working = True
            $ score_natsumi += 1
            hide sx natsumi6a_4
            show sx_natsumi6a_body2
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Natsumi’s body is so muscular… and his pecs are so tight and manly… I can’t help but grope them like this…){/i}"
            k "{i}(His nipples are starting to stiffen against my palm too...){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4b1
            n "That feels so relaxing, Keitaro…"

            voice audio.keitaro_vsxn6_line4b1
            k "Let me massage a little harder for you…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I squeezed his chest tighter and it made him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I tease him a little more, he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4b2
            k "Your chest is so strong and sexy, Natsumi… I love the way it feels~"

            show sx_natsumi6a_body2h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Play with his nipples.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6a_4
            show sx_natsumi6a_body3
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Last time, Natsumi couldn’t contain himself when I played with his nipples... These must be really sensitive spots for him…){/i}"
            k "{i}(He must’ve been really excited, trying this underwear on in front of me… They’ve gotten hard…){/i}"
            k "{i}(It makes it so easy to pinch and play with them…){/i}"

            show sx natsumi6 face2
            n "That feels so good, Keitaro…"

            voice audio.keitaro_vsxn6_line4c1
            k "Hehe… That really is your favorite spot, huh?"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I fondled his nipples over and over, making him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I pinch them a little harder… he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4c2
            k "Hehe… You’re so sexy, Natsumi…"

            show sx_natsumi6a_body3h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Fondle his crotch.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6a_4
            show sx_natsumi6a_body4
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Putting my hand inside his underwear, I could feel the warmth of Natsumi’s dick and balls against my palm.){/i}"
            k "{i}(I always forget how big Natsumi’s dick is… I could barely hold the whole shaft in my hand, and it wasn’t even hard yet…){/i}"
            k "{i}(If I held it up though, my other hand could reach the tip…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I kept fondling his bulge, making him groan… With my hand resting on his chiseled abs, he was starting to tremble.){/i}"
            k "{i}(Rubbing the tip of his dick through the fabric must have felt really good for him… He was starting to get hard…){/i}"

            show sx_natsumi6a_body4h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(Finally his huge dick stood up hard and twitching, his underwear barely able to keep it contained.){/i}"
            k "{i}(I could feel his balls and shaft, warm and pulsing against my hands…){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4d1
            k "Hehe, you’ve gotten hard, Natsumi…"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"

    scene cg black with fade
    k "{i}Natsumi suddenly turned around and gripped at my body, pulling at my clothes to undress me… {/i}"
    k "{i}We both began fondling each other's bodies again, turning ourselves on even more. I could tell just how much we wanted to play with each other. {/i}"


    $ foreplay_bg = "cabin"
    $ character = "Natsumi"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day22_natsumi"
    $ foreplay_costume_char1 = "undie"
    $ foreplay_costume_char2 = day22_natsumi_costume
    jump foreplay

label day23_natsumijock:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene sx natsumi6b_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    voice audio.natsumi_vsxn6_line1b1
    n "Oh! So you prefer sporty stuff like this, Keitaro?"

    voice audio.keitaro_vsxn6_line1b1
    k "*gulp* Y-Yeah, it looks really good on you…"

    voice audio.keitaro_vsxn6_line1a4
    k "H-How does it feel though?"

    show sx natsumi6b_2 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1b2
    n "Hmm… I thought it would fit me tight like a usual jockstrap. But it actually has a really trendy design and all these little holes on the front pouch too…"

    voice audio.keitaro_vsxn6_line1b2
    k "O-Oh…"

    show sx natsumi6b_3 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1b3
    n "I have to admit, it also feels very chilly. I’m not used to having my butt exposed like this, haha! "
    k "..."

    show sx natsumi6b_4 with Dissolve(0.25)
    k "{i}(Natsumi looks so hot right now… Like he said, that jockstrap is barely holding his thing in place…){/i}"
    k "{i}(And I’ve never gotten such a good view of his butt before…){/i}"
    k "{i}(It’s so tight… and firm…){/i}"

    show sx natsumi6b_5 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1a3
    n "Keitaro? Is something wrong?"

    voice audio.keitaro_vsxn6_line1a2
    k "A-Ah! N-No, Natsumi, not at all!"

    voice audio.keitaro_vsxn6_line1b3
    k "Y-You said you were a little cold around your butt, right?"

    show sx natsumi6b_6 with Dissolve(0.25)
    voice audio.keitaro_vsxn6_line1b4
    k "W-Why don’t I warm you up a little back here~"

    voice audio.natsumi_vsxn6_line2
    n "Hehe~ Doesn’t this feel familiar, Keitaro?"

    voice audio.natsumi_vsxn6_line3
    n "It’s like the last time I felt something poking me from behind~ "

    voice audio.keitaro_vsxn6_line2
    k "I-I can’t help it, Natsumi… You just look so hot in these undies… "

    voice audio.keitaro_vsxn6_line3b
    k "Why don’t we pick up where we left off a few days ago…?"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Why don’t we pick up where we left off a few days ago…?{fast}"
        "Grab for the package.":
            $ working = True
            $ score_natsumi += 1
            voice audio.natsumi_vsxn6_line4a1
            hide sx natsumi6b_6
            show sx_natsumi6b_body1
            show sx natsumi6 face1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(I can feel Natsumi’s balls inside the underwear…. They’re so tight and squishy…){/i}"
            k "{i}(I haven’t really gotten to play with them since the sportsfest…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(Natsumi is really getting turned on… I can feel his heart beating faster in his chest…!){/i}"
            k "{i}(Maybe if I massage him up here too…){/i}"

            show sx_natsumi6b_body1h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(What’s that poking my arm…?){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4a2
            k "O-Oh! Natsumi, you’ve gotten hard…!"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Give a chest massage.":
            $ working = True
            $ score_natsumi += 1
            hide sx natsumi6b_4
            show sx_natsumi6b_body2
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Natsumi’s body is so muscular… and his pecs are so tight and manly… I can’t help but grope them like this…){/i}"
            k "{i}(His nipples are starting to stiffen against my palm too...){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4b1
            n "That feels so relaxing, Keitaro…"

            voice audio.keitaro_vsxn6_line4b1
            k "Let me massage a little harder for you…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I squeezed his chest tighter and it made him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I tease him a little more, he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4b2
            k "Your chest is so strong and sexy, Natsumi… I love the way it feels~"

            show sx_natsumi6b_body2h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Play with his nipples.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6b_4
            show sx_natsumi6b_body3
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Last time, Natsumi couldn’t contain himself when I played with his nipples... These must be really sensitive spots for him…){/i}"
            k "{i}(He must’ve been really excited, trying this underwear on in front of me… They’ve gotten hard…){/i}"
            k "{i}(It makes it so easy to pinch and play with them…){/i}"

            show sx natsumi6 face2
            n "That feels so good, Keitaro…"

            voice audio.keitaro_vsxn6_line4c1
            k "Hehe… That really is your favorite spot, huh?"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I fondled his nipples over and over, making him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I pinch them a little harder… he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4c2
            k "Hehe… You’re so sexy, Natsumi…"

            show sx_natsumi6b_body3h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Fondle his crotch.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6b_4
            show sx_natsumi6b_body4
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Putting my hand inside his underwear, I could feel the warmth of Natsumi’s dick and balls against my palm.){/i}"
            k "{i}(I always forget how big Natsumi’s dick is… I could barely hold the whole shaft in my hand, and it wasn’t even hard yet…){/i}"
            k "{i}(If I held it up though, my other hand could reach the tip…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I kept fondling his bulge, making him groan… With my hand resting on his chiseled abs, he was starting to tremble.){/i}"
            k "{i}(Rubbing the tip of his dick through the fabric must have felt really good for him… He was starting to get hard…){/i}"

            show sx_natsumi6b_body4h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(Finally his huge dick stood up hard and twitching, his underwear barely able to keep it contained.){/i}"
            k "{i}(I could feel his balls and shaft, warm and pulsing against my hands…){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4d1
            k "Hehe, you’ve gotten hard, Natsumi…"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"

    scene cg black with fade
    k "{i}Natsumi suddenly turned around and gripped at my body, pulling at my clothes to undress me… {/i}"
    k "{i}We both began fondling each other's bodies again, turning ourselves on even more. I could tell just how much we wanted to play with each other. {/i}"


    $ foreplay_bg = "cabin"
    $ character = "Natsumi"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day22_natsumi"
    $ foreplay_costume_char1 = "undie"
    $ foreplay_costume_char2 = day22_natsumi_costume
    jump foreplay

label day23_natsumithong:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene sx natsumi6c_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    voice audio.natsumi_vsxn6_line1c1
    n "A-Ah… This one is a little bit embarrassing… "

    voice audio.keitaro_vsxn6_line1c1
    k "*gulp* B-But you look really good in it…"

    voice audio.natsumi_vsxn6_line1c2
    n "What is this pattern, anyway…? It kinda looks like an animal skin…"

    voice audio.keitaro_vsxn6_line1c2
    k "I-It’s a giraffe… I thought it would fit your long… umm…"

    show sx natsumi6c_2 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1c3
    n "Hahaha! That makes sense, Keitaro. "

    voice audio.keitaro_vsxn6_line1a4
    k "H-How does it feel, though?"

    show sx natsumi6c_1 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1c4
    n "Hmm… It’s not tight at all, but it is really tiny… I could barely get it to fit me…"

    voice audio.natsumi_vsxn6_line1c5
    n "It’s also kind of digging into my butt… which feels a little strange…"
    k "..."
    k "{i}(I never thought I’d see Natsumi in a thong like this…){/i}"
    k "{i}(His butt looks so squeezable; teasing me with how little is covering them.){/i}"
    k "{i}(And looking at his crotch in the reflection… I feel like his dick could burst out any second…){/i}"

    show sx natsumi6c_4 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1a3
    n "Keitaro? Is something wrong?"

    voice audio.keitaro_vsxn6_line1a2
    k "A-Ah! N-No, Natsumi, not at all!"

    voice audio.keitaro_vsxn6_line1c3
    k "Y-You said it was a little tight back there, right?"

    show sx natsumi6c_5 with Dissolve(0.25)
    voice audio.keitaro_vsxn6_line1c4
    k "H-Here, why don’t I try and loosen it up some? "

    voice audio.natsumi_vsxn6_line2
    n "Hehe~ Doesn’t this feel familiar, Keitaro?"

    voice audio.natsumi_vsxn6_line3
    n "It’s like the last time I felt something poking me from behind~ "

    voice audio.keitaro_vsxn6_line2
    k "I-I can’t help it, Natsumi… You just look so hot in these undies… "

    voice audio.keitaro_vsxn6_line3b
    k "Why don’t we pick up where we left off a few days ago…?"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Why don’t we pick up where we left off a few days ago…?{fast}"
        "Grab for the package.":
            $ working = True
            $ score_natsumi += 1
            voice audio.natsumi_vsxn6_line4a1
            hide sx natsumi6c_5
            show sx_natsumi6c_body1
            show sx natsumi6 face1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(I can feel Natsumi’s balls inside the underwear…. They’re so tight and squishy…){/i}"
            k "{i}(I haven’t really gotten to play with them since the sportsfest…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(Natsumi is really getting turned on… I can feel his heart beating faster in his chest…!){/i}"
            k "{i}(Maybe if I massage him up here too…){/i}"

            show sx_natsumi6c_body1h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(What’s that poking my arm…?){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4a2
            k "O-Oh! Natsumi, you’ve gotten hard…!"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Give a chest massage.":
            $ working = True
            $ score_natsumi += 1
            hide sx natsumi6c_4
            show sx_natsumi6c_body2
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Natsumi’s body is so muscular… and his pecs are so tight and manly… I can’t help but grope them like this…){/i}"
            k "{i}(His nipples are starting to stiffen against my palm too...){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4b1
            n "That feels so relaxing, Keitaro…"

            voice audio.keitaro_vsxn6_line4b1
            k "Let me massage a little harder for you…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I squeezed his chest tighter and it made him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I tease him a little more, he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4b2
            k "Your chest is so strong and sexy, Natsumi… I love the way it feels~"

            show sx_natsumi6c_body2h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Play with his nipples.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6c_4
            show sx_natsumi6c_body3
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Last time, Natsumi couldn’t contain himself when I played with his nipples... These must be really sensitive spots for him…){/i}"
            k "{i}(He must’ve been really excited, trying this underwear on in front of me… They’ve gotten hard…){/i}"
            k "{i}(It makes it so easy to pinch and play with them…){/i}"

            show sx natsumi6 face2
            n "That feels so good, Keitaro…"

            voice audio.keitaro_vsxn6_line4c1
            k "Hehe… That really is your favorite spot, huh?"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I fondled his nipples over and over, making him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I pinch them a little harder… he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4c2
            k "Hehe… You’re so sexy, Natsumi…"

            show sx_natsumi6c_body3h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Fondle his crotch.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6c_4
            show sx_natsumi6c_body4
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Putting my hand inside his underwear, I could feel the warmth of Natsumi’s dick and balls against my palm.){/i}"
            k "{i}(I always forget how big Natsumi’s dick is… I could barely hold the whole shaft in my hand, and it wasn’t even hard yet…){/i}"
            k "{i}(If I held it up though, my other hand could reach the tip…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I kept fondling his bulge, making him groan… With my hand resting on his chiseled abs, he was starting to tremble.){/i}"
            k "{i}(Rubbing the tip of his dick through the fabric must have felt really good for him… He was starting to get hard…){/i}"

            show sx_natsumi6c_body4h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(Finally his huge dick stood up hard and twitching, his underwear barely able to keep it contained.){/i}"
            k "{i}(I could feel his balls and shaft, warm and pulsing against my hands…){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4d1
            k "Hehe, you’ve gotten hard, Natsumi…"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"

    scene cg black with fade
    k "{i}Natsumi suddenly turned around and gripped at my body, pulling at my clothes to undress me… {/i}"
    k "{i}We both began fondling each other's bodies again, turning ourselves on even more. I could tell just how much we wanted to play with each other. {/i}"


    $ foreplay_bg = "cabin"
    $ character = "Natsumi"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day22_natsumi"
    $ foreplay_costume_char1 = "undie"
    $ foreplay_costume_char2 = day22_natsumi_costume
    jump foreplay

label day23_natsumibriefs:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene sx natsumi6d_1 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    voice audio.natsumi_vsxn6_line1d1
    n "Hmm… This one is much looser than what I’m used to!"

    voice audio.natsumi_vsxn6_line1d2
    n "And this design kind of reminds me of the undies Hiro wears, don’t you think?"

    voice audio.keitaro_vsxn6_line1d1
    k "O-Oh yeah, it does look kinda like those…"

    voice audio.keitaro_vsxn6_line1a4
    k "H-How does it feel, though?"

    show sx natsumi6d_2 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1d3
    n "They’re pretty comfortable! But hmmm… I’m not sure how to describe it…"

    voice audio.keitaro_vsxn6_line1d2
    k "Eh? What is it?"

    show sx natsumi6d_1 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1d4
    n "W-Well, first off… it has a pouch inside that’s pushing my crotch up…"

    voice audio.natsumi_vsxn6_line1d5
    n "The garters are just the right fit, but the fabric is loose enough that my thing kind of… bounces around… "

    voice audio.keitaro_vsxn6_line1d3
    k "...!"

    show sx natsumi6d_2 with Dissolve(0.25)
    voice audio.natsumi_vsxn6_line1d6
    n "Hehe, it’s kind of why I wear tight underwear usually…"

    voice audio.keitaro_vsxn6_line1d4
    k "C-Can I come and check…?"

    show sx natsumi6d_3 with Dissolve(0.25)
    voice audio.keitaro_vsxn6_line1d5
    k "O-Oh, it is loose… Just like you said…!"

    voice audio.natsumi_vsxn6_line2
    n "Hehe~ Doesn’t this feel familiar, Keitaro?"

    voice audio.natsumi_vsxn6_line3
    n "It’s like the last time I felt something poking me from behind~ "

    voice audio.keitaro_vsxn6_line2
    k "I-I can’t help it, Natsumi… You just look so hot in these undies… "

    voice audio.keitaro_vsxn6_line3b
    k "Why don’t we pick up where we left off a few days ago…?"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Why don’t we pick up where we left off a few days ago…?{fast}"
        "Grab for the package.":
            $ working = True
            $ score_natsumi += 1
            voice audio.natsumi_vsxn6_line4a1
            hide sx natsumi6d_3
            show sx_natsumi6d_body1
            show sx natsumi6 face1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(I can feel Natsumi’s balls inside the underwear…. They’re so tight and squishy…){/i}"
            k "{i}(I haven’t really gotten to play with them since the sportsfest…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(Natsumi is really getting turned on… I can feel his heart beating faster in his chest…!){/i}"
            k "{i}(Maybe if I massage him up here too…){/i}"

            show sx_natsumi6d_body1h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(What’s that poking my arm…?){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4a2
            k "O-Oh! Natsumi, you’ve gotten hard…!"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Give a chest massage.":
            $ working = True
            $ score_natsumi += 1
            hide sx natsumi6d_4
            show sx_natsumi6d_body2
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Natsumi’s body is so muscular… and his pecs are so tight and manly… I can’t help but grope them like this…){/i}"
            k "{i}(His nipples are starting to stiffen against my palm too...){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4b1
            n "That feels so relaxing, Keitaro…"

            voice audio.keitaro_vsxn6_line4b1
            k "Let me massage a little harder for you…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I squeezed his chest tighter and it made him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I tease him a little more, he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4b2
            k "Your chest is so strong and sexy, Natsumi… I love the way it feels~"

            show sx_natsumi6d_body2h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Play with his nipples.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6d_4
            show sx_natsumi6d_body3
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Last time, Natsumi couldn’t contain himself when I played with his nipples... These must be really sensitive spots for him…){/i}"
            k "{i}(He must’ve been really excited, trying this underwear on in front of me… They’ve gotten hard…){/i}"
            k "{i}(It makes it so easy to pinch and play with them…){/i}"

            show sx natsumi6 face2
            n "That feels so good, Keitaro…"

            voice audio.keitaro_vsxn6_line4c1
            k "Hehe… That really is your favorite spot, huh?"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I fondled his nipples over and over, making him groan… His heart was beating faster in his chest.){/i}"
            k "{i}(Maybe if I pinch them a little harder… he’ll get really turned on…){/i}"

            voice audio.keitaro_vsxn6_line4c2
            k "Hehe… You’re so sexy, Natsumi…"

            show sx_natsumi6d_body3h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4b3
            k "Oh~? It looks like you’ve gotten hard without me even touching you down there, hehe~"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"
        "Fondle his crotch.":
            $ working = True
            $ score_natsumi += 2
            hide sx natsumi6d_4
            show sx_natsumi6d_body4
            show sx natsumi6 face1
            voice audio.natsumi_vsxn6_line4a1
            n "A-Ahh! K-Keitaro…!"
            k "{i}(Putting my hand inside his underwear, I could feel the warmth of Natsumi’s dick and balls against my palm.){/i}"
            k "{i}(I always forget how big Natsumi’s dick is… I could barely hold the whole shaft in my hand, and it wasn’t even hard yet…){/i}"
            k "{i}(If I held it up though, my other hand could reach the tip…){/i}"

            show sx natsumi6 face2
            voice audio.natsumi_vsxn6_line4a2
            n "K-Keitaro… If you keep squeezing me down there…"

            voice audio.keitaro_vsxn6_line4a1
            k "I-I can’t help it, Natsumi… They’re just so much fun to play with…"

            show sx natsumi6 face3
            voice audio.natsumi_vsxn6_line4a3
            n "N-Nghh…"
            k "{i}(I kept fondling his bulge, making him groan… With my hand resting on his chiseled abs, he was starting to tremble.){/i}"
            k "{i}(Rubbing the tip of his dick through the fabric must have felt really good for him… He was starting to get hard…){/i}"

            show sx_natsumi6d_body4h
            hide sx natsumi6 face3
            show sx natsumi6 face4
            voice audio.natsumi_vsxn6_line4a4
            n "K-Keitaro… H-Hahh…"
            k "{i}(Finally his huge dick stood up hard and twitching, his underwear barely able to keep it contained.){/i}"
            k "{i}(I could feel his balls and shaft, warm and pulsing against my hands…){/i}"

            show sx natsumi6 face5
            voice audio.keitaro_vsxn6_line4d1
            k "Hehe, you’ve gotten hard, Natsumi…"

            voice audio.natsumi_vsxn6_line4a5
            n "Y-You too, Keitaro… I can feel you poking me back there…"

            voice audio.natsumi_vsxn6_line4a6
            n "I can’t hold it any longer, Keitaro! I want to do more with you!"

    scene cg black with fade
    k "{i}Natsumi suddenly turned around and gripped at my body, pulling at my clothes to undress me… {/i}"
    k "{i}We both began fondling each other's bodies again, turning ourselves on even more. I could tell just how much we wanted to play with each other.{/i}"


    $ foreplay_bg = "cabin"
    $ character = "Natsumi"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day22_natsumi"
    $ foreplay_costume_char1 = "undie"
    $ foreplay_costume_char2 = day22_natsumi_costume
    jump foreplay

    label afterforeplay_day22_natsumi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        if minigame_success == True:
            scene cg black with fade
            k "{i}Eventually, Natsumi couldn’t take it anymore, and pushed me down onto the floor…{/i}"
            k "{i}He laid down next to me, lifting my leg and then positioning his crotch near my butt…{/i}"

            if day22_natsumi_costume == "speedo":
                jump day22_natsumi_7a

            elif day22_natsumi_costume == "jock":
                jump day22_natsumi_7b

            elif day22_natsumi_costume == "thong":
                jump day22_natsumi_7c

            elif day22_natsumi_costume == "brief":
                jump day22_natsumi_7d

    label day22_aftersxnatsumi:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ time_transition_day_to_sunset()

        scene bg_cabin_sunset with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music time_to_get_some_rest loop

        if minigame_success == False:
            show keitaro2_camp at right2
            show keitaro2 normal1 at right2
            show natsumi2_camp at left2
            show natsumi2 relief4 at left2
            voice audio.natsumi_v_relief2
            n "Whew… We almost lost control back there, Keitaro…"

            show keitaro2 talking1 at right2
            voice audio.keitaro_v_agree2
            k "Y-Yeah… I’m sorry I made you dress up in front of me like that…"

            show natsumi2 talking1 at left2
            voice audio.natsumi_v_dontworry1
            n "Don’t worry, Keitaro. I had fun doing that with you."

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_well1
            k "Though, I’m really surprised that your brother put this collection of undies here along with the props…"

            show natsumi2 confused2 at left2
            voice audio.natsumi_v_conjunction2
            n "Me too, actually. Maybe they don’t belong to him… It’d be strange if he owned something like this."
            n "If anything, I think this belongs to Ms. Yuri. Maybe the bags just got all mixed up."

            show natsumi2 thinking2 at left2
            voice audio.natsumi_v_thinking3a
            n "Unless… N-Never mind…"

            hide keitaro2_camp
            hide keitaro2 talking1
            show keitaro_camp at right2
            show keitaro sigh2 at right2
            voice audio.keitaro_v_sigh2
            k "I kinda feel bad now that we used these without permission, though."

            show natsumi2 talking2 at left2
            voice audio.natsumi_v_unsure1
            n "Well, I only tried on a few ones, and they didn’t get dirty at all. So, I guess it’s okay…"
        if minigame_success == True:
            show keitaro2_camp at right2
            show keitaro2 normal1 at right2
            show natsumi2_camp at left2
            show natsumi2 relief4 at left2
            voice audio.natsumi_v_relief2
            n "Whew… That was really… intense…"
            n "I never thought I’d be able to do something like that…"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_apology2
            k "I’m sorry, Natsumi! I made you do it with me out of nowhere."

            show natsumi2 talking1 at left2
            voice audio.natsumi_v_itsalright1
            n "I-It’s alright, Keitaro. You know I really like doing this kind of stuff with you."

            show natsumi2 laugh1 at left2
            voice audio.natsumi_v_laugh2
            n "And I really enjoyed dressing up like that too…"

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_well1
            k "Though, I’m really surprised that your brother put this collection of undies here along with the props…"

            show natsumi2 confused2 at left2
            voice audio.natsumi_v_conjunction2
            n "Me too, actually. Maybe they don’t belong to him… It’d be strange if he owned something like this."
            n "If anything, I think this belongs to Ms. Yuri. Maybe the bags just got all mixed up."

            show natsumi2 thinking2 at left2
            voice audio.natsumi_v_thinking3a
            n "Unless… N-Never mind…"

            hide keitaro2_camp
            hide keitaro2 talking1
            show keitaro_camp at right2
            show keitaro sigh2 at right2
            voice audio.keitaro_v_sigh2
            k "I kinda feel bad now that we used these without permission, though."

            show natsumi2 talking2 at left2
            voice audio.natsumi_v_unsure1
            n "Well, I did wash the ones we used. So, I guess it’s okay…"

        hide keitaro_camp
        hide keitaro sigh2
        show keitaro2_camp at right2
        show keitaro2 talking1 at right2
        voice audio.keitaro_v_relief3
        k "It’s a good thing no one came in here while we were doing that."

        hide natsumi2_camp
        hide natsumi2 talking2
        show natsumi_camp at left2
        show natsumi talking2 at left2
        voice audio.natsumi_v_unsure1d
        n "Well, everyone’s kind of busy with their activities out there too. So, I was sure no one would see us."

        hide natsumi_camp
        hide natsumi talking2
        show natsumi2_camp at left2
        show natsumi2 talking2 at left2
        voice audio.natsumi_v_conjunction1
        n "A-Anyway, maybe we can ask Naoto if this really does belong to him. Or if these are props or not."

        hide keitaro2_camp
        hide keitaro2 talking1
        show keitaro_camp at right2
        show keitaro talking1 at right2
        voice audio.keitaro_v_agree5a
        k "Alright!"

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
        play music fireside_fast loop

        show keitaro_camp_camera at p6_1
        show keitaro normal1 at p6_1
        show natsumi_camp at p6_2
        show natsumi talking4 at p6_2
        show naoto_casual at p6_5
        show naoto normal1 at p6_5
        show yoshinori_camp at p6_6
        show yoshinori normal1 at p6_6

        n "There you are, Naoto…!"

        show keitaro_camp_camera at p4_1
        show keitaro normal1 at p4_1
        show natsumi_camp at p4_2
        show natsumi normal1 at p4_2
        show naoto_casual at p4_3
        show naoto talking1 at p4_3
        show yoshinori_camp at p4_4
        show yoshinori normal1 at p4_4
        with move

        voice audio.naoto_v_greeting2a
        na "Hello there, you two!"

        show natsumi thinking1 at p4_2
        voice audio.natsumi_v_thinking3a
        n "We’ve been looking everywhere in the camp for you. Where have you been?"

        show keitaro surprised1 at p4_1
        voice audio.keitaro_v_surprised12
        k "Looks like he just got back from somewhere else, Natsumi. He’s got even more bags with him."

        show naoto talking1 at p4_3
        voice audio.naoto_v_agree3d
        na "That’s right, Keitaro! And you two are just in time for some great news Yoshi and I have for everyone."

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_v_request2
        yo "I have spoken to Sir Goro about Naoto’s volunteer work here at Camp Buddy, and I’m pleased to announce that his stay here for the rest of the term has been approved!"
        yo "He will be assisting us – both scouts and scoutmasters – with general tasks and the maintenance of the camp, just in time for the busy week of our campaign!"

        show yoshinori grin1 at p4_4
        voice audio.yoshinori_v_excited1
        yo "I’m sure we’ll be able to manage things even smoother and achieve greater results now that Naoto is here!"

        hide natsumi_camp
        hide natsumi normal1
        show natsumi2_camp at p4_2
        show natsumi2 confused1 at p4_2
        voice audio.natsumi_v_question1
        n "Does this mean that Naoto will become a scoutmaster…?"

        show yoshinori talking2 at p4_4
        voice audio.yoshinori_v_surprised4a
        yo "Oh, not an official scoutmaster, Natsumi. He’s just here as a volunteer, just like originally agreed upon!"

        hide natsumi2_camp
        hide natsumi2 confused1
        show natsumi_camp at p4_2
        show natsumi talking1 at p4_2
        voice audio.natsumi_v_agree5a
        n "I understand, sir! And congratulations on getting the job, Naoto!"

        show naoto compassion1 at p4_3
        voice audio.naoto_v_compassion1c1
        na "Aww, thanks, li’l bro! I’m really excited to work here with you every day!"
        na "We can finally make up for all those summers we haven’t been spending together, hahaha!"

        hide natsumi_camp
        hide natsumi talking1
        show natsumi2_camp at p4_2
        show natsumi2 compassion1 at p4_2
        voice audio.natsumi_v_agree8d
        n "Y-Yeah…!"

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_v_conjunction7b
        yo "Anyway, regular work should start for you tomorrow, Naoto! Although, I know you’ve helped out a lot of the other campers today. "

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_v_gratitude2
        yo "Thank you again for showing interest and so much commitment to the camp!"

        show naoto smile2 at p4_3
        voice audio.naoto_v_response1b
        na "It’s my pleasure, Yoshi! I’m looking forward to helping you guys out as best as I can!"

        show yoshinori talking2 at p4_4
        voice audio.yoshinori_v_ignored1
        yo "I know you’ve had a long day today travelling back to retrieve all your things. You can put them in your room now and get some rest for the night!"

        show naoto talking1 at p4_3
        voice audio.naoto_v_agree1d
        na "Understood! I’ll do that, right now! Thanks! "

        show yoshinori talking1 at p4_4
        voice audio.yoshinori_v_response2
        yo "No problem! If you’ll excuse me, I’ll go and take my leave. "

        hide yoshinori_camp
        hide yoshinori talking1
        with dissolve

        show keitaro_camp_camera at left
        show keitaro normal1 at left
        show natsumi2_camp at center
        show natsumi2 normal2 at center
        show naoto_casual at right
        show naoto laugh1 at right
        with move

        voice audio.naoto_v_laugh1g
        na "Haha! Your scoutmaster is one heck of a guy!"

        show natsumi2 thinking1 at center
        voice audio.natsumi_v_thinking2a
        n "So, you’re really staying, huh Naoto?"

        show naoto talking1 at right
        voice audio.naoto_v_agree3c
        na "That’s right! I went back home to pack my stuff as soon as the president approved of my stay!"

        show keitaro surprised1 at left
        voice audio.keitaro_v_oh3
        k "Ah! And speaking of your stuff, Naoto! We think this bag might be yours…!"

        show naoto surprised1 at right
        voice audio.naoto_v_surprised3a
        na "Whoa! That’s-"

        show naoto_casual at center
        show naoto surprised1 at center
        show natsumi2_camp at right
        show natsumi2 confused2 at right
        with move

        voice audio.naoto_v_amazed1b
        na "I’ve been looking for this bag for a while now! "

        show natsumi2 confused2 at right
        voice audio.natsumi_v_conjunction8c
        n "So, this bag really is yours, Naoto?"

        show naoto talking1 at center
        voice audio.naoto_v_agree3d
        na "Yes! How do you two have it, though…?"

        show natsumi2 thinking1 at right
        voice audio.natsumi_v_conjunction2
        n "It got mixed up with the props bag you handed over to Lee earlier. We thought they were costumes for filming…"

        show naoto talking4 at center
        voice audio.naoto_v_surprised1a2
        na "Oh…! So, you guys saw what was inside…?"

        hide keitaro_camp_camera
        hide keitaro surprised1
        show keitaro2_camp_camera at left
        show keitaro2 talking1 at left
        voice audio.keitaro_v_agree2
        k "Y-Yes."

        show natsumi2 confused1 at right
        voice audio.natsumi_v_naoto2a
        n "Naoto, w-why do you have so much underwear…?"

        show naoto laugh1 at center
        voice audio.naoto_v_laugh2e
        na "Oh! Haha! I can totally explain!"

        show naoto thinking2 at center
        voice audio.naoto_v_thinking2c
        na "Remember yesterday when you called in and I told you I had some work to finish before visiting?"
        na "It was actually a photoshoot for a modeling agency I work for!"

        show natsumi2 surprised2 at right
        voice audio.natsumi_v_question3a
        n "Y-You modeled for underwear, Naoto…?"

        show naoto talking1 at center
        voice audio.naoto_v_agree3d
        na "Yup! Pretty cool, right?~"

        show keitaro2 awkward1 at left
        show natsumi2 shy2 at right
        show naoto talking2 at center
        voice audio.naoto_v_conjunction1a
        na "They always call me in once they got new stuff for me to try on! And the ones in the bag are actually designer brands they gave me after I modeled for them."

        show natsumi2 awkward3 at right
        voice audio.natsumi_v_isee4
        n "A-Ah… I see. "

        show naoto talking1 at center
        voice audio.naoto_v_conjunction3a
        na "Anyway, Seto and Lee told me that you guys had a productive day today! I saw all the clips you guys filmed so far, and they’re looking great!"
        na "But get ready for tomorrow, though! Everyone’s gonna need a lot of energy, especially you, Mr. Actor."

        show natsumi2 relief1 at right
        voice audio.natsumi_v_agree5a
        n "R-Right!"

        show naoto normal1 at center
        voice audio.naoto_v_thinking1c
        na "Make sure to eat well, clean up and get plenty of rest. Alright, you two?"

        hide keitaro2_camp_camera
        hide keitaro2 awkward1
        show keitaro_camp_camera at left
        show keitaro talking1 at left
        voice audio.keitaro_v_okay1
        k "Okay, Mr. Naoto!"

        show naoto laugh1 at center
        voice audio.naoto_v_laugh2d
        na "No need for formalities. Just call me Naoto! Or maybe “big brother!” Since you are a close friend of Natsumi’s!"

        show naoto talking2 at center
        voice audio.naoto_v_conjunction3b
        na "Anyway, guess I’ll move to my room now! Thanks for returning my bag, you two~ "

        hide natsumi2_camp
        hide natsumi2 talking1
        show natsumi_camp at right
        show natsumi talking1 at right
        voice audio.natsumi_v_greeting4a
        n "Good night, Naoto."

        show naoto compassion3 at center
        voice audio.naoto_v_compassion1d3
        na "Aww~ Good night, Natsumi! I’m really happy to be here!"

        hide naoto_casual
        hide naoto compassion3
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        show natsumi_camp at right2
        show natsumi talking2 at right2
        with move

        voice audio.natsumi_v_keitaro2
        n "Should we go get some dinner and a bath, Keitaro?"

        show keitaro talking1 at left2
        voice audio.keitaro_v_agree5a
        k "Alright, Natsumi!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        $ time_transition_sunset_to_night()

        scene bg_cabin_night_lightson with fade
        $ location = location_cabin
        $ time = timeline_timenight
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound night loop
        play music summer_beetle_slow loop

        show keitaro_sleep at left2
        show keitaro relief1 at left2
        show natsumi_sleep at right2
        show natsumi normal1 at right2
        voice audio.keitaro_v_relief5a
        k "Fwaahh… That was such a nice bath… I feel so sleepy now, though."

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh2
        n "Hehe, you kept nodding off in the shower! I had to keep poking you to wake you up!"

        show keitaro talking1 at left2
        voice audio.keitaro_v_well1
        k "We should get ready for tomorrow… We still have a lot of scenes left to film! I’m sure it’s gonna be twice as tiring than today."

        show natsumi talking1 at right2
        voice audio.natsumi_v_theresmore2
        n "And with my brother staying here from now on, we’re all really going to be pushed to work perfectly. "

        show keitaro laugh2 at left2
        voice audio.keitaro_v_laugh1
        k "Haha! Looks like he’s where you got your habits from~"

        show natsumi compassion2 at right2
        voice audio.natsumi_v_unsure1b
        n "Well, I won’t deny it. Naoto has been such a strong influence on me for a while now."

        show keitaro talking2 at left2
        voice audio.keitaro_v_oh4
        k "Oh, that reminds me, how are you feeling about all of this now, Natsumi? About your brother staying, I mean."

        hide natsumi_sleep
        hide natsumi talking1
        show natsumi2_sleep at right2
        show natsumi2 talking2 at right2

        n "Well, I’m a little more okay about it now. Especially that I know that he’s only here as a volunteer."
        n "Even though I know he’s going to do well and impress everyone here at camp, I’m going to trust what you told me earlier."

        hide natsumi2_sleep
        hide natsumi2 talking2
        show natsumi_sleep at right2
        show natsumi talking2 at right2

        n "That he has no intentions of making me feel bad and he’s really just here to help the camp and spend time with me."

        $ shuffle_menu()
        $ working = False
        menu:
            n "That he has no intentions of making me feel bad and he’s really just here to help the camp and spend time with me.{fast}"
            "You shouldn't have thought that way.":
                $ working = True
                $ score_natsumi -= 1
                hide keitaro_sleep
                hide keitaro talking2
                show keitaro2_sleep at left2
                show keitaro2 worry2 at left2
                voice audio.keitaro_v_natsumi3
                k "You shouldn't have even thought that way about him in the first place, Natsumi."

                show keitaro2 talking1 at left2
                voice audio.keitaro_v_but1
                k "But I'm glad you know better now..."

                hide natsumi_sleep
                hide natsumi talking2
                show natsumi2_sleep at right2
                show natsumi2 thinking1 at right2
                voice audio.natsumi_v_surprised4b
                n "A-Ah, you're right..."

                hide keitaro2_sleep
                hide keitaro2 talking1
                show keitaro_sleep at left2
                show keitaro normal1 at left2
                hide natsumi2_sleep
                hide natsumi2 thinking2
                show natsumi_sleep at right2
                show natsumi relief1 at right2
                voice audio.natsumi_v_apology2a
                n "I guess I just got into my own head too much again..."
            "You should trust your brother too.":
                $ working = True
                show keitaro thinking2 at left2
                voice audio.keitaro_v_thinking5a
                k "I think you should just trust your brother more."

                show keitaro talking1 at left2
                voice audio.keitaro_v_conjunction2b
                k "He really doesn't seem like a bad guy after all."

                hide natsumi_sleep
                hide natsumi talking2
                show natsumi2_sleep at right2
                show natsumi2 thinking1 at right2
                voice audio.natsumi_v_surprised4b
                n "A-Ah, you're right..."

                hide keitaro2_sleep
                hide keitaro2 talking1
                show keitaro_sleep at left2
                show keitaro normal1 at left2
                hide natsumi2_sleep
                hide natsumi2 thinking2
                show natsumi_sleep at right2
                show natsumi relief1 at right2
                voice audio.natsumi_v_apology2a
                n "I guess I just got into my own head too much again..."
            "Just enjoy your time with your brother.":
                $ working = True
                $ score_natsumi += 1
                show keitaro thinking2 at left2
                voice audio.keitaro_v_thinking5a
                k "You should just relax and enjoy your time with Naoto!"

                show keitaro talking1 at left2
                voice audio.keitaro_v_conjunction2b
                k "I think it's really sweet that he was willing to come all the way out here to work with you."

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree3a
                n "Yeah, you're right."

                show natsumi laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "I'm sure I was just overthinking things!"
            "I'm glad you chose to see it that way.":
                $ working = True
                $ score_natsumi += 2
                show keitaro smile2 at left2
                voice audio.keitaro_v_laugh4
                k "Aww, I'm glad you see things differently now, Natsumi."
                k "Besides, this seems like a great time for you guys to really experience the camp together."

                show keitaro talking1 at left2
                voice audio.keitaro_v_well1
                k "Who knows? You guys might even get along a lot better than before!"

                show natsumi talking1 at right2
                voice audio.natsumi_v_agree3a
                n "Yeah, you're right."

                show natsumi laugh1 at right2
                voice audio.natsumi_v_laugh2
                n "I'm sure I was just overthinking things!"

        show keitaro_sleep at p5_4
        show keitaro normal1 at p5_4
        show natsumi_sleep at p5_5
        show natsumi normal1 at p5_5
        with move

        show hiro2_camp at p5_1
        show hiro2 tired1 at p5_1
        show hunter_camp at p5_2
        show hunter talking1 at p5_2
        show yoichi2_camp at p5_3
        show yoichi2 tired1 at p5_3
        with dissolve

        voice audio.hunter_v_greeting1
        hu "Hello, Keitaro and Natsumi! We’re back!"

        show keitaro talking1 at p5_4
        voice audio.keitaro_v_greeting2
        k "Welcome back, everyone! You guys look exhausted!"

        show yoichi2 talking1 at p5_3
        voice audio.yoichi_v_agree9a1
        yi "Hell yeah… I can’t believe I’m saying this, but I’m glad I’m back here!"

        show hiro2 tired3 at p5_1
        voice audio.hiro_v_hngh1a
        hi "Hnn… I just wanna go to sleep."

        show natsumi talking2 at p5_5
        voice audio.natsumi_v_compassion2
        n "How were your activities?"

        hide hiro2_camp
        hide hiro2 tired3
        show hiro_camp at p5_1
        show hiro talking1 at p5_1
        voice audio.hiro_v_conjunction2b
        hi "Mine was a little tiring, but still pretty great! I finally nailed my cookie recipe with Bro-Aiden even if it did take a while, haha!"

        show hiro talking2 at p5_1
        hi "Natsumi’s brother actually showed up and helped us find just the right taste for it earlier! "
        hi "He pointed out that we had to use softened butter instead of melted butter to make the perfect cookies! "

        show hiro grin1 at p5_1
        voice audio.hiro_v_impressed2
        hi "I didn’t know your brother knew how to bake too! He saved us a lot of time!"

        show hunter confused1 at p5_2
        voice audio.hunter_v_confused1
        hu "Oh? He was with you guys too?"

        show hunter talking1 at p5_2
        voice audio.hunter_v_conjunction4b1
        hu "He helped us make the poster too! I was having trouble understanding what Eduard wanted. ‘Pizzazz’ or something?"
        hu "And my hands are so numb from all the revisions I had to make… "

        show hunter laugh2 at p5_2
        voice audio.hunter_v_laugh2
        hu "Luckily, Mr. Naoto arrived just in time to tell me about using grids, single focal points, and rule of thirds."
        hu "Even I didn’t know about those techniques! And Eduard was so amazed, he started flirting with your brother. "

        show hunter talking2 at p5_2

        hu "But in the end, we were actually able to make official pieces for both the brochure and poster thanks to Naoto."
        hu "If there was even one mistake on the first drafts, Eduard would’ve thrown a fit! It’s a good thing Naoto was a perfectionist about them as well! "

        hide hunter_camp
        hide hunter talking2
        show hunter2_camp at p5_2
        show hunter2 thinking1 at p5_2

        hu "I didn’t know he had an eye for art as well."

        show natsumi talking1 at p5_5
        voice audio.natsumi_v_agree8d
        n "Me either, Hunter. But I’m just happy he was able to help you out."

        show yoichi2 confident2 at p5_3
        voice audio.yoichi_v_hah1
        yi "Looks like Coach got to everyone, huh?"

        show yoichi2 talking1 at p5_3
        voice audio.yoichi_v_conjunction1a2
        yi "He actually came by while Sheriff Brokeback was trying to teach me how to be nice or something for our door-to-door crap."
        yi "He saw me getting pissed so he gave me a good tip."

        hide yoichi2_camp
        hide yoichi2 talking1
        show yoichi_camp at p5_3
        show yoichi playful3 at p5_3
        voice audio.yoichi_v_hah2
        yi "“Just flash your abs and you can sell whatever you want!” "

        show yoichi laugh2 at p5_3
        voice audio.yoichi_v_happy2
        yi "Hahaha! You should’ve seen the look on Sheriff’s face when I did that! It was priceless. Coach and I were laughing our asses off!"
        yi "You better get your ‘A’ game on, Mr. Perfect, or you’re gonna lose to your big brother!"

        show natsumi surprised1 at p5_5
        yi "He’s got you beat in almost everything! "

        $ shuffle_menu()
        $ working = False
        menu:
            yi "He’s got you beat in almost everything!{fast}"
            "...":
                $ working = True
                $ score_natsumi -= 1
                show keitaro awkward1 at p5_4
                k "..."

                show natsumi annoyed1 at p5_5
                voice audio.natsumi_v_yoichi6
                n "That’s enough, Yoichi."
            "Stop that, Yoichi.":
                $ working = True
                show keitaro worry1 at p5_4
                voice audio.keitaro_v_yoichi5
                k "Stop that, Yoichi. You’re not helping…"
            "Natsumi doesn't have to prove anything.":
                $ working = True
                $ score_natsumi += 1
                show keitaro angry1 at p5_4
                voice audio.keitaro_v_yoichi6
                k "Natsumi doesn’t have to prove anything."

                show natsumi annoyed1 at p5_5
                voice audio.natsumi_v_agree3a
                n "K-Keitaro’s right, Yoichi."
            "Natsumi can do all that too.":
                $ working = True
                $ score_natsumi += 2
                show keitaro angry1 at p5_4
                voice audio.keitaro_v_yoichi6
                k "Natsumi can do all of that too!"

                show natsumi surprised1 at p5_5
                voice audio.natsumi_v_keitaro5
                n "Keitaro…"

        show yoichi surprised2 at p5_3
        voice audio.yoichi_v_hey2
        yi "Hey, I’m just saying! "

        hide yoichi_camp
        hide yoichi surprised2
        show yoichi2_camp at p5_3
        show yoichi2 tired2 at p5_3
        voice audio.yoichi_v_goodbye1
        yi "Anyway, I’m dead beat today! Catch ya losers in the morning!"

        hide yoichi2_camp
        hide yoichi2 tired2
        with dissolve

        show hiro laugh1 at p5_1
        voice audio.hiro_v_laugh2
        hi "Hehe, I guess we should all get ready for bed. We have another busy day tomorrow."

        hide hunter2_camp
        hide hunter2 thinking1
        show hunter_camp at p5_2
        show hunter sigh1 at p5_2
        voice audio.hunter_v_agree4a2
        hu "Yeah… I don’t know if I can even hold my toothbrush tonight…"

        show hiro laugh2 at p5_1
        voice audio.hiro_v_laugh2
        hi "Haha! Let me help you out, Hunter! I need to wash my face a little, anyway!"

        hide hiro_camp
        hide hiro laugh2
        hide hunter_camp
        hide hunter sigh1
        with dissolve

        show keitaro_sleep at left2
        show keitaro normal1 at left2
        show natsumi_sleep at right2
        show natsumi normal2 at right2
        with move

        hide keitaro_sleep
        hide keitaro normal1
        show keitaro2_sleep at left2
        show keitaro2 tired2 at left2
        voice audio.keitaro_v_yawn1c
        k "*yawn* I guess we should get some sleep too, Natsumi."

        hide natsumi_sleep
        hide natsumi normal2
        show natsumi2_sleep at right2
        show natsumi2 thinking1 at right2
        voice audio.natsumi_v_thinking3a
        n "I hope things turn out well tomorrow…"

        hide keitaro2_sleep
        hide keitaro2 tired2
        show keitaro_sleep at left2
        show keitaro talking1 at left2
        voice audio.keitaro_v_agree3
        k "Of course they will, Natsumi! Let’s just keep doing our best like we always do~!"

        hide natsumi2_sleep
        hide natsumi2 thinking1
        show natsumi_sleep at right2
        show natsumi talking1 at right2
        voice audio.natsumi_v_gratitude2
        n "R-Right, Keitaro! Thanks!"

        show keitaro grin1 at left2
        voice audio.keitaro_v_greeting6c3
        k "Good night, Natsumi!"

        show natsumi smile1 at right2
        voice audio.natsumi_v_greeting4a
        n "Good night, Keitaro."

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day23_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
