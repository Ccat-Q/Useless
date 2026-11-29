label day23_yoichi:
    $ day = timeline_day23
    $ day_num = "Day 23"
    $ time = timeline_timeday
    $ location = location_cabin
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    voice audio.natsumi_v_yoichi1
    n "Yoichi, get off my foot!"

    voice audio.yoichi_v_confused1
    yi "What?! You’re the one whose bony butt is stabbing into me!"

    voice audio.hunter_v_confused1
    hu "Guys, I can’t see… Is he awake yet?"

    voice audio.yoichi_v_rage3
    yi "Shut up, you idiots! You’re going to wake him up!"

    voice audio.hiro_v_insult2
    hi "We’re here to wake him up, stupid! Did you forget already?!"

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
    voice audio.natsumi_v_greeting3a
    n "Good morning, Keitaro!"

    show yoichi talking2 at p5_3
    voice audio.yoichi_v_rush1
    yi "Get up. We've got a surprise for you!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_yoichi1
    hu "Yoichi... Weren't we supposed to say that later...?"

    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "Way to go, Wolfboy! You've ruined the surprise!"

    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh2
    n "*sigh* There's goes our rehearsal this morning..."

    show yoichi angry1 at p5_3
    voice audio.yoichi_v_rage2
    yi "Would you all shut up?! We didn't need a script anyway!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_shush2a
    hi "Shut up! Wolfboy! Everything is ruined now because of you!"

    hide keitaro_sleep
    hide keitaro surprised3
    show keitaro2_sleep at p5_1
    show keitaro2 confused2 at p5_1
    voice audio.keitaro_v_guys1c
    k "G-Guys…? W-What’s going on…?"

    show yoichi talking2 at p5_3
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I know you were totally bummed yesterday ‘bout that book of yours, so I thought of a really good way to fix it!"

    show hiro angry5 at p5_2
    voice audio.hiro_v_panic3
    hi "What?! You?! It was a group effort, you idiot!"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p5_3
    show yoichi2 angry3 at p5_3
    voice audio.yoichi_v_apology5
    yi "Hmph. You were the only one who didn’t agree to help to begin with! I bet you just didn’t want Keitaro to be happy again!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey2
    hi "Hey! Take that back! Keitaro, don’t listen to him! You know that’s not true!"

    show keitaro2 confused3 at p5_1
    voice audio.keitaro_v_thinking4a
    k "W-What are you guys talking about…?"

    show natsumi laugh2 at p5_5
    voice audio.natsumi_v_laugh2
    n "Haha… Now, you two really spoiled the surprise…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    voice audio.yoichi_v_surprised2a
    yi "GAH! Gimme that damn book, and I’ll show it to him already!"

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

    show yoichi grin1 at p5_3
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

    show keitaro_camp at left2
    show keitaro laugh3 at left2
    show taiga3_camp at right2
    show taiga compassion1 at right2
    voice audio.keitaro_v_laugh7
    k "…And then Sir Goro showed up right after Hiro told his story, so we thought for sure we were gonna get murdered!"

    show taiga laugh3 at right2
    voice audio.taiga2_v_laugh1a
    t "Haha, that explains why you were all screaming! It’s totally different actually hearing these stories from you than it is just reading them."

    show keitaro talking1 at left2

    k "Yeah, but with the journal I can remember it more clearly! Let’s see, what happened next…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! The next day was when the power went out, so we-"

    show keitaro_camp at p4_1
    show keitaro talking2 at p4_1
    show taiga3_camp at p4_2
    show taiga laugh3 at p4_2
    with move

    show eduard_camp at p4_3
    show eduard surprised1 at p4_3
    show lee_camp at p4_4
    show lee normal4 at p4_4
    with dissolve

    voice audio.eduard_v_keitaro4
    e "Keitaro! We have a code red! I’ve looked everywhere, and I can’t find Ta-"

    show lee surprised2 at p4_4
    show eduard surprised3 at p4_3
    voice audio.eduard_v_taiga2
    e "Taiga?! What are you doing here?!" with vpunch

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting1
    k "Hey, guys! Come and join us! I was just telling Taiga some stories from the first few days of camp~"

    show eduard confused4 at p4_3
    voice audio.eduard_v_surprised2e
    e "Say whaaaaat?"

    show lee surprised1 at p4_4
    voice audio.lee_v_apology1
    l "I apologize, but could you please repeat yourself – I could not comprehend what you just said."

    show taiga compassion5 at p4_2
    voice audio.taiga_v_greeting2b
    t "Oh come on, you guys… Don’t be such drama queens."

    show eduard talking3 at p4_3
    voice audio.eduard_v_doubt3
    e "Is this real?! Taiga is hanging out with Keitaro?! I’m shooketh!"

    show taiga talking4 at p4_2
    voice audio.taiga_v_conjunction2c
    t "Well, don’t be so surprised! You’re the ones who smacked some sense into me… "
    t "If it weren’t for you two, I don’t know if I would’ve approached Keitaro that night…"

    show eduard confused2 at p4_3
    voice audio.eduard_v_surprised2c
    e "Wait, wait, wait! So, you actually listened to me?! "
    e "I thought my little rant just went in one ear and out the other!"

    show lee worry2 at p4_4
    voice audio.lee_v_but1a4
    l "B-But how are you alright with this, Keitaro? Isn’t Taiga your sworn rival?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_disagree3a
    k "No, not at all! Taiga and I were able to resolve our differences."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p4_1
    show keitaro2 compassion2 at p4_1
    k "He and I are friends now! Although, I do have to admit it still feels a little weird to hang out with him like this… "

    show eduard confident2 at p4_3
    voice audio.eduard_v_omg1
    e "How exactly did this happen?! I want to know every detail!"

    show lee talking2 at p4_4
    voice audio.lee_v_request2
    l "I have a request: Please relay to us all the events that lead to this situation!"

    show taiga compassion2 at p4_2
    voice audio.taiga_v_conjunction3b
    t "It’s a long story, you two."

    show eduard playful3 at p4_3
    voice audio.eduard_v_sarcastic1
    e "Uh… well, yeah? We don’t mind hearing it out! We have all day~! "

    show keitaro2_camp at p5_2
    show keitaro2 normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga compassion2 at p5_3
    show eduard_camp at p5_4
    show eduard playful3 at p5_4
    show lee_camp at p5_5
    show lee talking2 at p5_5
    with move

    show yoichi_camp at p5_1
    show yoichi talking1 at p5_1
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey, Keitaro! Sheriff is already bugging me about you! We gotta go!"

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "Ah, right! I forgot we still have to work on the campaign!"

    show taiga grin1 at p5_3
    voice audio.taiga2_v_laugh2a
    t "Don’t mind us, Keitaro! Please go ahead! I’ll just fill in the blanks for these two."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree5a
    k "A-Alright! Let’s hang out more later then!"

    show yoichi annoyed4 at p5_1
    voice audio.yoichi_v_apology5
    yi "I’m still watching you, you got that?!"

    hide yoichi_camp
    hide yoichi annoyed4
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show taiga3_camp at left
    show taiga grin1 at left
    show eduard_camp at center
    show eduard confident2 at center
    show lee_camp at right
    show lee talking2 at right
    with move

    hide taiga3_camp
    hide taiga grin1
    show taiga2_camp at left
    show taiga2 thinking4 at left
    voice audio.taiga2_v_thinking2a
    t "So, I guess I have a lot of explaining to do, huh?"

    show eduard angry2 at center
    voice audio.eduard_v_agree2b
    e "You're darn right! The last time we saw you, you were so close to murdering Keitaro, and now you're here laughing with him?! "
    e "What in the world happened?!"

    show lee compassion3 at right
    voice audio.lee_v_amazed3
    l "Your change in behavior is most peculiar! Please provide an explanation as to what has caused a shift in attitude!"

    show taiga2 grin2 at left
    voice audio.taiga2_v_agree2b
    t "Haha, alright, alright. Come on, let’s go back to our cabin and we’ll talk about it."
    t "I’ll tell you guys everything."

    show eduard compassion2 at center
    voice audio.eduard_v_surprised1c
    e "Our...?"

    show lee compassion1 at right
    voice audio.lee_v_sigh3
    l "…cabin?"

    show taiga2 talking4 at left
    voice audio.taiga2_v_agree4a
    t "Of course. It’s been pretty lonely sleeping there alone, you know."

    show eduard_camp at left2
    show eduard relief4 at left2
    show taiga2_camp at center
    show taiga2 worry1 at center
    show lee_camp at right2
    show lee relief2 at right2
    voice audio.eduard_v_taiga3
    e "WAHHH TAIGA!! WE’VE MISSED YOU!" with vpunch

    voice audio.lee_v_taigaisthebest2
    l "T-THIS IS SO UNEXPECTED BUT SO WELCOMED!!"

    show taiga2 talking1 at center
    voice audio.taiga2_v_hey1a
    t "H-Hey! Watch it, guys!"

    show eduard laugh4 at left2
    voice audio.eduard_v_celebrate1
    e "I-I can’t! My makeup is gonna smear!! But I’m just so happyyyy! Hashtag blessed!"

    show lee talking1 at right2
    voice audio.lee_v_excited1c3
    l "I-I too am overjoyed by Taiga's change of heart!"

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
    play music camping_time loop

    show yoichi2_camp at p4_1
    show yoichi2 annoyed4 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show goro_camp at p4_4
    show goro normal1 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "“Thank you for buying our Buddy Cookies. Your donation is going to be a big help to our campaign.”"

    show yoichi2 annoyed1 at p4_1
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… How does that sound?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_impressed5b
    yo "Very good, Yoichi! But next time add a bit more enthusiasm to it!"

    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_agree1
    yi "Yeah, sure. Whatever."

    show goro confused2 at p4_4
    voice audio.goro_v_thinking2a
    g "Hmm… I suppose you’ve all trained enough for your activity."

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_goro1
    yo "We just need to gather our supplies, and we’ll be on our way, sir!"

    show goro talking8 at p4_4
    voice audio.goro_v_agree3a
    g "Very well. Once you do, you have my permission to go into town and begin promoting Camp Buddy."

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_gratitude2
    yo "Yes, sir! Thank you very much! "

    show yoshinori2 excited1 at p4_3
    voice audio.yoshinori_v_excited1
    yo "You heard that, Keitaro and Yoichi! I’ll need your help again today!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_thinking5a
    k "What do we have to do, Scoutmaster Yoshi?"

    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_request2
    yo "Nothing too tedious! I just need you two to get the cookies and pamphlets from Aiden and Yuri then load those into a wagon!"

    show keitaro excited2 at p4_2
    voice audio.keitaro_v_agree5a
    k "We can do that! Right, Yoichi?"

    show yoichi2 talking1 at p4_1
    voice audio.yoichi_v_yeah3
    yi "I guess so. I have to leave Yuki some food before we leave, though."

    show goro talking2 at p4_4
    voice audio.goro_v_yoichi1a
    g "Oh, Mr. Yukimura. I haven’t heard anything about your dog ever since we last talked. Is she doing alright?"

    show yoichi2 talking1 at p4_1
    voice audio.yoichi_v_yeah2
    yi "Yeah. She’s still at her usual spot in the forest. "
    yi "But she’s been pretty cranky lately, so I think I should go check on her…"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, Yoichi, I passed by her this morning. Weren’t you the one who left her those treats?"

    show yoichi2 worry2 at p4_1
    voice audio.yoichi_v_yeah1
    yi "Yeah, I did. But that was yesterday."

    show yoshinori sad1 at p4_3
    voice audio.yoshinori_v_conjunction8a
    yo "Well… the treats are still there… She must not have eaten them…"

    hide yoichi2_camp
    hide yoichi2 worry2
    show yoichi_camp at p4_1
    show yoichi confused3 at p4_1
    voice audio.yoichi_v_confused1
    yi "Huh? No way! She usually eats those things ‘til she gets sick!!"

    hide keitaro_camp
    hide keitaro excited2
    show keitaro2_camp at p4_2
    show keitaro2 worry1 at p4_2
    voice audio.keitaro_v_yoichi5
    k "Yoichi… I hate to say this but… is there something wrong with Yuki…? She has been acting really odd lately…"

    voice audio.keitaro_v_denial5
    k "I mean, I’m not trying to worry you or anything, but don’t you find it weird? It’s been a few days since she started acting up like that already."

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p4_1
    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_apology5
    yi "She’s probably just in a bad mood like I said."

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I understand what Keitaro is trying to say, Yoichi. Perhaps it’s best if we get someone to check on her just to make sure she’s really alright."
    yo "Aiden has some healthcare experience… Maybe he knows a little about animals as well. What do you think?"

    show yoichi2 confident2 at p4_1
    voice audio.yoichi_v_conjunction1a1
    yi "Well… I’m sure she’s fine; you guys don’t have to worry about her."

    show goro talking8 at p4_4
    voice audio.goro_v_thinking2a
    g "I know it’s not my place to interfere, but Yoshinori and Mr. Nagame here are only seeking for what’s best for your dog."
    g "They’re well aware of how important that dog is to you, so it’s only normal for them to worry."

    hide yoichi2_camp
    hide yoichi2 confident2
    show yoichi_camp at p4_1
    show yoichi surprised1 at p4_1
    yi "...!"

    show goro talking2 at p4_4
    voice audio.goro_v_conjunction3c
    g "And as these two have told me, we are a family. And what you see as a family here is a family to everyone."
    g "I want you all to go and check on Yuki immediately. I will not allow your group to proceed with the activity until she is secured. Understood?"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_goro3
    yo "Understood, sir!"

    show keitaro2 playful1 at p4_2
    voice audio.keitaro_v_laugh4
    k "It doesn’t look like we have a choice, Yoichi~ Sir Goro already gave us the order."

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p4_1
    show yoichi2 angry3 at p4_1
    voice audio.yoichi_v_agree3b
    yi "Fine…"

    show yoichi2 confused3 at p4_1
    voice audio.yoichi_v_thinking2
    yi "What’s with all of you being mushy so early in the morning…? "

    show yoichi2 talking1 at p4_1
    voice audio.yoichi_v_sigh2
    yi "I guess we should go see her now or we’ll miss out on the ‘exciting’ activity…"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_agree2a
    yo "That’s right! Let me go and fetch Aiden!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound birds loop

    show yoichi_camp at p5_1
    show yoichi worry1 at p5_1
    show keitaro_camp at p5_2
    show keitaro worry1 at p5_2
    show yoshinori_camp at p5_3
    show yoshinori confused3 at p5_3
    show aiden2_camp at p6_5
    show aiden2 thinking1 at p6_5
    show yuki_normal at p6_6
    show yuki growl at p6_6
    voice audio.yuki_v_growl1
    y "*growls*"

    voice audio.aiden_v_thinking1
    a "Hmm… "

    voice audio.yoshinori_v_conjunction8a
    yo "So? Is there something wrong with Yuki? "

    show aiden2 thinking2 at p6_5
    voice audio.aiden_v_conjunction2a
    a "Well… This is pretty weird, if you ask me…"
    a "I was expecting the opposite in terms of her behavior and appetite…"

    show aiden2 confused4 at p6_5
    voice audio.aiden_v_apology2
    a "But I don’t have much knowledge on animals, so I’m just assuming things from what I can observe. "
    a "There’s definitely something up with her, though. I think she needs to be looked at by a professional."

    show yoshinori confused2 at p5_3
    voice audio.yoshinori_v_confused4a
    yo "You think we should take her to the vet, Aiden?"

    show aiden2 thinking5 at p6_5
    voice audio.aiden_v_agree5d
    a "That would be the safest option. Has Yuki been vaccinated before?"

    hide yoichi_camp
    hide yoichi worry1
    show yoichi2_camp at p5_1
    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_sarcastic1
    yi "I found her in the streets. Why the hell would she be vacuumed?"

    show keitaro awkward1 at p5_2
    voice audio.keitaro_v_laugh4
    k "Hehe… I think Sir Aiden meant ‘vaccine’, Yoichi…"

    show yoichi2 confused3 at p5_1
    voice audio.yoichi_v_confused1
    yi "What’s that? "

    show aiden2 thinking6 at p6_5
    voice audio.aiden_v_thinking1
    a "It’s kinda like a shield to prevent certain diseases where the shield is actually caused by a weakened version of that disease."

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p5_1
    show yoichi panic1 at p5_1
    voice audio.yoichi_v_what3
    yi "Are you saying that Yuki is sick?! "

    show aiden2 confused2 at p6_5
    voice audio.aiden_v_conjunction2b
    a "We’re not sure. But considering that she hasn’t been vaccinated before, we really oughta take her and see, just in case."

    show yoichi talking1 at p5_1
    voice audio.yoichi_v_agree6a
    yi "Got it. Then Keitaro and I will go with you."

    show yoshinori talking3 at p5_3
    voice audio.yoshinori_v_disagree2
    yo "No need for that, Yoichi. You can leave Yuki to us!"
    yo "Besides, we’re supposed to go out later today, right? You two can proceed with the tasks I’ve assigned while Aiden and I get Yuki checked up!"

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_what3
    yi "B-But...!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "B-But...!{fast}"
        "You can't risk her health!":
            $ working = True
            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at p5_2
            show keitaro2 worry1 at p5_2
            voice audio.keitaro_v_yoichi5
            k "You can’t risk Yuki’s health, Yoichi…"
            k "We have to know what’s exactly going on with her…"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at p5_1
            show yoichi2 sigh1 at p5_1
            voice audio.yoichi_v_agree3b
            yi "I guess you’re right…"
        "It's gonna be cramped if we all go together.":
            $ working = True
            $ score_yoichi -= 1
            hide keitaro_camp
            hide keitaro awkward1
            show keitaro2_camp at p5_2
            show keitaro2 worry2 at p5_2
            voice audio.keitaro_v_yoichi5
            k "Scoutmaster Yoshi is right, Yoichi. It’s gonna be cramped in the car if we all go together, after all."

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at p5_1
            show yoichi2 sigh1 at p5_1
            voice audio.yoichi_v_agree3b
            yi "I guess you’re right…"
        "The scoutmasters won't hurt Yuki.":
            $ working = True
            $ score_yoichi += 1
            show keitaro compassion1 at p5_2
            voice audio.keitaro_v_compassion10
            k "I’m sure Scoutmaster Yoshi and Sir Aiden can handle Yuki better than we can!"

            hide aiden2_camp
            hide aiden2 confused2
            show aiden_camp at p6_5
            show aiden confident5 at p6_5
            voice audio.aiden_v_agree1a
            a "Yup! Two grown-ups should be strong enough to control her! These muscles aren’t just for show, you know~! "

            show yoshinori confident1 at p5_3
            voice audio.yoshinori_v_compassion2a
            yo "And you can count on us to make sure she won’t be hurt at all too! There’s totally nothing you should worry about!"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at p5_1
            show yoichi2 sigh1 at p5_1
            voice audio.yoichi_v_agree2b
            yi "*sigh* If you guys says so…"
        "Yuki won't hurt anyone.":
            $ working = True
            $ score_yoichi += 2
            show keitaro talking1 at p5_2
            voice audio.keitaro_v_compassion10
            k "If you’re worried about Yuki attacking anyone, she won’t."

            show yoichi worry2 at p5_1
            voice audio.yoichi_v_thinking2
            yi "Are you sure, Keitaro? This is Yuki we’re talking about. One wrong touch, and she’ll bite Sheriff, Buttcheeks or that doctor’s face off!"

            show keitaro compassion3 at p5_2
            voice audio.keitaro_v_dontworry1
            k "Yuki may be cranky, but she won’t hurt anyone who’s trying to help her."

            hide yoichi_camp
            hide yoichi worry3
            show yoichi2_camp at p5_1
            show yoichi2 sigh1 at p5_1
            voice audio.yoichi_v_agree3b
            yi "I guess you’re right about that…"

            hide aiden2_camp
            hide aiden2 confused2
            show aiden_camp at p6_5
            show aiden confident5 at p6_5
            voice audio.aiden_v_agree1a
            a "Yup! Two grown-ups should be strong enough to control her! These muscles aren’t just for show, you know~! "

            show yoshinori confident1 at p5_3
            voice audio.yoshinori_v_compassion2a
            yo "And you can count on us to make sure she won’t be hurt at all too! There’s totally nothing you should worry about!"

            hide yoichi_camp
            hide yoichi angry1
            show yoichi2_camp at p5_1
            show yoichi2 sigh1 at p5_1
            voice audio.yoichi_v_agree2b
            yi "*sigh* If you guys says so…"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_2
    show keitaro smile1 at p5_2
    voice audio.keitaro_v_confident2
    k "You can leave everything else to us, Scoutmaster Yoshi! We just need to load the cookies and pamphlets into a wagon, right? "

    show yoshinori talking1 at p5_3
    voice audio.yoshinori_v_agree3a
    yo "That’s correct! "

    hide aiden2_camp
    hide aiden2 confused2
    show aiden_camp at p6_5
    show aiden talking2 at p6_5
    voice audio.aiden_v_surprised2b
    a "Oh! You guys can get the cookies from Hiro - I left him in charge, and he knows which batches are meant for you guys!"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show yoshinori talking2 at p5_3
    voice audio.yoshinori_v_aiden2
    yo "Ready to go now, Aiden? "

    show aiden talking1 at p6_5
    voice audio.aiden_v_agree1a
    a "Yup! Let’s get her into a pet carrier and we’ll be good to go."

    show yoshinori grin1 at p5_3
    voice audio.yoshinori_v_agree6e
    yo "Good! Now, you boys try to have fun with your assignments, alright? We’ll take good care of Yuki!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}As we watched Scoutmaster Yoshi and Sir Aiden drive away, I saw how worried Yoichi was about Yuki… {/i}"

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
    play bgsound birds loop

    show yoshinori_casual at left2
    show yoshinori talking2 at left2
    show aiden_casual at right2
    show aiden normal1 at right2
    voice audio.yoshinori_v_aiden5
    yo "You ready to go, Aiden? "

    show aiden talking5 at right2
    voice audio.aiden_v_agree1a
    a "Yup! I put Yuki in her cage, nice and comfy in the backseat!"

    show yoshinori smile1 at left2
    voice audio.yoshinori_v_impressed5c
    yo "Great! It’s gonna be a long drive to the city."

    hide aiden_casual
    hide aiden talking5
    show aiden2_casual at right2
    show aiden2 thinking2 at right2
    voice audio.aiden_v_yoshinori2
    a "By the way, I’m curious, Yoshi… Knowing Yoichi, it’s pretty surprising that he let you take his dog to the vet just like that."
    a "I was so sure that he would argue with you… Why do you think he agreed so easily?"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_conjunction8b
    yo "Well, I have Keitaro to thank for that. He’s taught Yoichi how to think and listen before he acts!"

    show aiden2 talking4 at right2
    voice audio.aiden_v_agree3a
    a "I see…"
    a "Why didn’t you let me tell him about my possible idea, though? That Yuki might be pregnant?"

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking1
    yo "Well… it was only speculation, wasn’t it? I just thought that it would be better to break the news to him when we’re a hundred percent certain."

    show aiden2 thinking2 at right2
    voice audio.aiden_v_thinking1
    a "Hmm, you have a point. "

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_sigh2
    yo "I’m worried about what you said a while ago, though… about her symptoms being exactly the opposite of what you expected…"

    show aiden2 thinking3 at right2
    voice audio.aiden_v_conjunction2a
    a "Well, as far as I know, pregnant dogs usually exhibit maternal aggression after birth. "
    a "During pregnancy, she should have a higher appetite and behave much clingier than usual."

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_isee1
    yo "I see… Then it must mean that something else is going on with her…"

    show aiden2 talking1 at right2
    voice audio.aiden_v_compassion2b
    a "Don’t worry, Yoshi! I'm sure the vet can clear this right up for us! And you can give Yoichi the good news once we have her looked at!"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_agree4a
    yo "You’re right. Let’s go!"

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

    show yoichi2_camp at left2
    show yoichi2 sad1 at left2
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_agree5a
    k "Okay… So, there are three things we need to get before the scoutmasters come back: the wagon from the shed, the cookies from Hiro, and the pamphlets from Ms. Yuri."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Which one do you think we should get first, Yoichi?"

    show yoichi2 worry1 at left2
    yi "..."

    show keitaro worry1 at right2
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi…?"

    show yoichi2 worry2 at left2
    voice audio.yoichi_v_what2
    yi "Oh, what? "

    show keitaro worry2 at right2
    voice audio.keitaro_v_thinking5a
    k "Hmm… It’s so unusual to see you spacing out like that. Are you still worried about Yuki?"

    show yoichi2 sad2 at left2
    voice audio.yoichi_v_yeah1
    yi "K-Kinda. When Buttcheeks said all those big words about Yuki, it got me wondering whether she really is sick or not."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_dontworry1
    k "That’s why they’re bringing her to the vet, right? I’m sure she’ll be just fine!"
    k "Come on. Turn that frown upside down! You’re much more handsome when you’re smiling, you know~"

    show yoichi2 smile1 at left2
    voice audio.yoichi_v_whatever1
    yi "Whatever, Keitaro."
    yi "Let’s just get this over with. What should we do first?"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_well1
    k "Well… I was the one asking you that…"
    k "But I guess we should go get the wagon from the shed since we’ll need that to carry all the other stuff we’ll get."

    show yoichi2 confused3 at left2
    voice audio.yoichi_v_confused1
    yi "I didn’t know this camp had a shed…?"

    show keitaro talking2 at right2
    voice audio.keitaro_v_rush2
    k "It’s where they keep the gardening and cleaning materials if you remember! It’s about next to the obstacle course!"

    show yoichi2 talking1 at left2
    voice audio.yoichi_v_agree8c1
    yi "Let’s go then."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_shed_day with fade
    $ location = location_shed
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi_camp at left2
    show yoichi annoyed1 at left2
    show keitaro2_camp at right2
    show keitaro2 tired2 at right2
    voice audio.keitaro_v_sick2a
    k "*cough* *cough*"

    voice audio.yoichi_v_doubt1
    yi "What the hell?! It’s so dark and dusty in here… and something smells weird…"

    show keitaro2 panic1 at right2
    voice audio.keitaro_v_rush2
    k "Let’s hurry and find the wagon so we can get out of here quicker…"

    show yoichi confused3 at left2
    voice audio.yoichi_v_thinking1
    yi "What does that wagon look like anyway?"

    show keitaro2 talking3 at right2
    voice audio.keitaro_v_well1
    k "Well, it has wheels and it looks like a cart—"

    show yoichi angry1 at left2
    voice audio.yoichi_v_apology5
    yi "I know what a wagon is! I’m asking about the color or something!"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_thinking5a
    k "I’m not sure either, Yoichi. Scoutmaster Yoshi didn’t really give us any details…"

    show yoichi annoyed4 at left2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh. What else is new?"

    show keitaro2_camp at right
    show keitaro2 thinking1 at right
    with move

    voice audio.keitaro_v_thinking5a
    k "Hmm… Can you help me move these boxes over here? Maybe the wagon is underneath them."

    show yoichi_camp at right3
    show yoichi talking1 at right3
    with move

    voice audio.yoichi_v_confused1
    yi "Huh? This is heavy. What’s in this box anyway?"

    show cg_fade at truecenter
    show fx_yoichi7a at fx_pos with Dissolve(0.25)

    voice audio.keitaro_v_thinking5c
    k "I don’t know… but it says, “Don’t touch!” "
    k "And it looks like it was written by Ms. Yuri too… "

    voice audio.keitaro_v_unsure1
    k "Hmm… It’s tightly sealed… Whatever Ms. Yuri kept in here must be something really important."

    voice audio.yoichi_v_hah1
    yi "Let’s open it."

    voice audio.keitaro_v_surprised9
    k "E-Eh…? But the box specifically says not to! "
    k "There might be something dangerous inside! And knowing Ms. Yuri, it could be anything."

    voice audio.yoichi_v_doubt4a
    yi "Pfft, I doubt it."

    voice audio.yoichi_v_rush4f1
    yi "Come on! Don’t you wanna know what’s inside?"

    voice audio.keitaro_v_thinking3
    k "Well, to be honest… I do…"

    voice audio.yoichi_v_hehe5
    yi "Then let’s check it out!"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.keitaro_v_yoichi8
    k "Y-Yoichi, wait…!"

    show fx_yoichi7b at fx_pos with Dissolve(0.25)
    play music opposites_attract loop
    voice audio.yoichi_v_surprised2d
    yi "Khh! What the hell are these?"

    voice audio.keitaro_v_thinking5a
    k "Umm…. I see a whip, chain, leash, handcuffs… and what is this? A bottle with some weird liquid in it… a dog tail… and a squeeze toy?"

    voice audio.yoichi_v_yeah1
    yi "Hmm… Must be some kind of dog toy collection or something…"

    voice audio.yoichi_v_impressed1
    yi "Huh, what do you know…? Looks like that crazy lady has a thing for animals too!"

    hide cg_fade
    hide fx_yoichi7b
    hide fx_yoichi7a
    with Dissolve(0.25)

    show yoichi talking2 at right3
    voice audio.yoichi_v_hehe1
    yi "This collar actually looks kind of cool too…"

    play sound chain
    yi "*rustle*"

    show yoichi confident3 at right3
    voice audio.yoichi_v_soo1b
    yi "So? How does it look?"

    show keitaro2 confused1 at right
    voice audio.keitaro_v_yoichi5
    k "Y-You really put that on…?"

    show yoichi talking2 at right3
    voice audio.yoichi_v_yeah2
    yi "Of course! It's really cool 'cuz it's all black! And it has spikes around it too!"

    show keitaro2 worry1 at right
    voice audio.keitaro_v_thinking4a
    k "Be careful. You might hurt yourself."

    show yoichi confident2 at right3
    voice audio.yoichi_v_disagree2
    yi "Nah~ I’m good."

    show keitaro2 smile1 at right
    voice audio.keitaro_v_well1
    k "You know… With the chain hanging out like that, it really makes you look like a dog, Yoichi…"
    k "Well, a cute puppy for that matter."

    hide yoichi_camp
    hide yoichi confident2
    show yoichi2_camp at right3
    show yoichi2 annoyed2 at right3
    voice audio.yoichi_v_annoyed2
    yi "Psh…"

    hide keitaro2_camp
    hide keitaro2 smile2
    show keitaro_camp at right
    show keitaro talking1 at right
    voice audio.keitaro_v_conjunction1b
    k "Anyway! There’s a lot of other weird stuff in here… I’m starting to think these aren’t just some ordinary dog accessories…"

    show yoichi2 confused3 at right3
    voice audio.yoichi_v_confused1
    yi "What do you mean? The red ball says it all! Don’t you use that for fetch or something?"

    show keitaro angry1 at right
    voice audio.keitaro_v_disagree2
    k "Why would a fetch toy have a belt attached on it? The only way I can see it being used is if you strap it on someone’s face or something…"
    k "Besides, why would a dog need handcuffs anyway? "

    show yoichi2 thinking2 at right3
    voice audio.yoichi_v_thinking2
    yi "Handcuffs? Can I see?"

    show yoichi2_camp at right2
    show yoichi2 thinking2 at right2
    with move

    show keitaro talking2 at right
    voice audio.keitaro_v_conjunction1a
    k "Either way, I really don’t think these are for pets the more I look at them… They almost look like stuff from a horror movie…"

    show yoichi2_camp at center
    show yoichi2 thinking2 at center
    with move

    show keitaro thinking2 at right

    k "Oh, well. I guess we should just continue looking for that wago—"

    show keitaro surprised1 at right
    voice audio.keitaro_v_surprised6
    k "Huh?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene sx_yoichi8body1 1
    show sx yoichi8head1 1
    with fade
    $ location = location_shed
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop

    $ persistent.sx_unlocked.append("Bondage Foreplay")
    $ persistent.sx_unlocked.append("Jugueteo bondage")
    $ persistent.sx_unlocked.append("Preliminares com Bondage")

    voice audio.yoichi_vsxy8_line1
    yi "…C-Crap."

    voice audio.yoichi_vsxy8_line2
    yi "I think I’m stuck…"

    voice audio.keitaro_vsxy8_line1
    k "Yoichi?! What did you get yourself into? H-How did you even cuff yourself like that?"

    voice audio.yoichi_vsxy8_line3
    yi "Well… I was only testing if these were legit or not. "

    voice audio.keitaro_vsxy8_line2
    k "Hahaha! Look at you! "

    hide sx yoichi8head1 1
    show sx yoichi8head1 2
    voice audio.yoichi_vsxy8_line4
    yi "Quit laughing and look for the key already!"

    voice audio.keitaro_vsxy8_line3
    k "A-Alright…"

    play sound chain
    hide sx yoichi8head1 2
    show sx yoichi8head1 3
    k "..."

    play sound boxesdrop
    hide sx yoichi8head1 3
    show sx yoichi8head1 4
    yi "..."

    play sound chain
    hide sx yoichi8head1 4
    show sx yoichi8head1 5
    k "..."

    hide sx yoichi8head1 5
    show sx yoichi8head1 6
    voice audio.yoichi_vsxy8_line5
    yi "Hey! What the hell is taking you so long?! Are you looking for them?!"

    voice audio.keitaro_vsxy8_line4
    k "Y-Yes, I am..! I just don’t know what they look like exactly, and I’m sure they’re really small too…!"

    voice audio.yoichi_vsxy8_line6
    yi "Well, you better hurry ‘cuz I’m sweating bullets over here!!"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "Well, you better hurry ‘cuz I’m sweating bullets over here!!{fast}"
        "How about we go out for some fresh air?":
            $ working = True
            $ score_yoichi -= 1
            jump day23_yoichi1
        "Call of nature?":
            $ working = True
            jump day23_yoichi2
        "Let's loosen you up a little.":
            $ working = True
            $ score_yoichi += 1
            jump day23_yoichi3
        "Show off the goods.":
            $ working = True
            $ score_yoichi += 2
            jump day23_yoichi4

label day23_yoichi1:
    voice audio.keitaro_vsxy8_line5a1
    k "H-How about we go outside for a while and get some fresh air…?"

    hide sx yoichi8head1 6
    show sx yoichi8head1 7
    voice audio.yoichi_vsxy8_line7a1
    yi "You’ve gotta be kidding me! Can’t you see I’m freaking cuffed here? Do you want everyone to think I’m causing trouble again?!"

    voice audio.keitaro_vsxy8_line5a2
    k "A-Ah..! I’m sorry! I didn’t mean it like that, I just thought-"

    voice audio.yoichi_vsxy8_line7a2
    yi "Just look for the goddamn key!"

    hide sx yoichi8head1 7
    show sx yoichi8head1 10
    voice audio.keitaro_vsxy8_line6
    k "O-Okay!"
    k "..."

    play sound chain
    voice audio.keitaro_vsxy8_line7
    k "…Ah! I think I found it!"

    voice audio.yoichi_vsxy8_line8
    yi "Great. Now get me out of these."

    voice audio.keitaro_vsxy8_line8
    k "Hmmm… I dunno…"

    hide sx yoichi8head1 10
    show sx yoichi8head1 2
    voice audio.yoichi_vsxy8_line9
    yi "What?! You can’t leave me like this!"

    voice audio.keitaro_vsxy8_line9
    k "Why not? You look cute all bound up like that, anyway."

    voice audio.yoichi_vsxy8_line10
    yi "Shut up!!! I swear once I get out of this I’m gonna smack you real hard!"

    voice audio.keitaro_vsxy8_line10
    k "If you’re saying you’re gonna hit me then I dunno if I should unlock those cuffs~"

    voice audio.keitaro_vsxy8_line11
    k "Hmm… Looking at the stuff in this box more closely, I think I know what these are all for…"

    voice audio.yoichi_vsxy8_line11
    yi "Come on, Keitaro! Stop messing around!"

    voice audio.keitaro_vsxy8_line12
    k "Umm… Aren’t you the one who got yourself stuck in the first place?"

    voice audio.keitaro_vsxy8_line13
    k "I won’t let you go until you say “please”."

    hide sx yoichi8head1 10
    show sx yoichi8head1 11
    voice audio.yoichi_vsxy8_line12
    yi "No."

    voice audio.keitaro_vsxy8_line14
    k "Wrong answer!"

    hide sx yoichi8head1 11
    show sx yoichi8head1 12
    voice audio.yoichi_vsxy8_line13
    yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-{fast}"
        "Crack the whip.":
            $ working = True
            $ score_yoichi -= 2
            play sound whipcrack
            voice audio.keitaro_vsxy8_line15a1
            k "Now, watch me whip~!"

            hide sx yoichi8head1 12
            show sx yoichi8head1 15
            voice audio.yoichi_vsxy8_line14a1
            yi "WHAT THE FUCK, KEITARO?! You almost hit me with that!"

            voice audio.keitaro_vsxy8_line15a2
            k "O-Oops… I was just trying it out…"

            hide sx yoichi8head1 15
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Tickle his tummy.":
            $ working = True
            $ score_yoichi -= 1
            hide sx yoichi8head1 12
            show sx yoichi8head1 13
            voice audio.yoichi_vsxy8_line14b1
            yi "GAHAHHAHA!! F-FUCK!! HAHAHA!!! STOP!!!"

            hide sx yoichi8head1 13
            show sx yoichi8head1 14
            voice audio.yoichi_vsxy8_line14b2
            yi "Gaaah… Haaa… Hah…"

            hide sx yoichi8head1 14
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line14b3
            yi "WHAT THE FUCK?! I TOLD YOU TO STOP FOOLING AROUND! "

            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Yank the chain.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 1
            voice audio.yoichi_vsxy8_line15d1
            yi "KKH!!"

            voice audio.keitaro_vsxy8_line15d1
            k "Don't forget I'm in charge this time!"

            hide sx yoichi8head2 1
            show sx yoichi8head2 2
            voice audio.yoichi_vsxy8_line14d2
            yi "Easy on the chain! Are you trying to choke me?!"

            voice audio.keitaro_vsxy8_line15d2
            k "Ah, sorry! I just got carried away because you were yelling at me…"

            hide sx yoichi8head2 2
            show sx yoichi8head2 3
            voice audio.yoichi_vsxy8_line14d3
            yi "You’re enjoying this, aren’t you?"

            voice audio.keitaro_vsxy8_line15d3
            k "W-Well…"

            voice audio.yoichi_vsxy8_line14d4
            yi "If you’re trying to do some kinky shit, it’s not working for me."

            voice audio.keitaro_vsxy8_line15d4
            k "Eh? Really? Not even if I do this?"

            hide sx yoichi8head2 3
            show sx yoichi8head1 16
            k "*pinches Yoichi’s nipples*"

            voice audio.yoichi_vsxy8_line14d5
            yi "Hngh!!"
            k "{i}(Oh God… Yoichi’s really hot when he’s being teased like this… I can’t help but-){/i}"

            hide sx_yoichi8body1 1
            show sx_yoichi8body1 2
            hide sx yoichi8head1 16
            show sx yoichi8head2 4
            voice audio.yoichi_vsxy8_line14d6
            yi "Kghhkk!!!"

            voice audio.keitaro_vsxy8_line15d5
            k "You got turned on just by me doing that, Yoichi…?"

            voice audio.yoichi_vsxy8_line14d7
            yi "S-Stupid…! This is embarrassing… "

            voice audio.keitaro_vsxy8_line15d6
            k "Wah… I’ve never heard you say anything like that before, Yoichi…."

            voice audio.keitaro_vsxy8_line15d7
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            voice audio.yoichi_vsxy8_line14d8
            yi "Tch… I’m just playing along with your stupid game, you pervert…"

            voice audio.keitaro_vsxy8_line15d8
            k "Seeing you play along like this is new to me... I guess these toys really are made for doing stuff like this..."

            voice audio.keitaro_vsxy8_line15d9
            k "Hmm… Let’s see if there’s some more stuff I can use here…."

            hide sx yoichi8head2 4
            show sx yoichi8head2 5
            voice audio.yoichi_vsxy8_line14d9
            yi "Are you kidding me?! Take these cuffs off of me and let me put my dick inside you already! "

            voice audio.keitaro_vsxy8_line15d10
            k "Oh! I think I know now what this 'chew toy' is for!"

            hide sx yoichi8head2 5
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14d10
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15d11
            k "Wahhh…."

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14d11
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15d12
            k "What’s that? I can’t understand you~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 8
            voice audio.yoichi_vsxy8_line14d12
            yi "Grrr…"

            hide sx yoichi8head2 8
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9
        "Gag him.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14c1
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15c1
            k "That’s for noisy boys like you who don’t know how to be quiet~ "

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14c2
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15c2
            k "What’s that? I can’t understand what you’re trying to say~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 10
            voice audio.yoichi_vsxy8_line14c3
            yi "GRRRR!!! ERGHH!!!"

            voice audio.keitaro_vsxy8_line15c3
            k "C-Calm down, Yoichi… If you keep wriggling and grunting like that, someone might hear us outside…"

            voice audio.keitaro_vsxy8_line15c4
            k "Who knows what they’ll say if they see us like this..? "

            hide sx yoichi8head2 10
            show sx yoichi8head1 17
            yi "..."
            k "{i}(Looks like he finally realized what I’m trying to say…){/i}"
            k "{i}(I can tell from the look in his eyes that he’s gonna get back at me later for sure…){/i}"
            k "{i}(Maybe I should try calming him down a little…){/i}"

            hide sx yoichi8head1 10
            show sx yoichi8head1 18
            voice audio.keitaro_vsxy8_line15c5
            k "H-Hey, Yoichi…. Mind if I touch you a little here?"
            k "*pinches Yoichi’s nipples*"

            hide sx_yoichi8body1 1
            show sx_yoichi8body1 2
            hide sx yoichi8head1 8
            show sx yoichi8head1 19
            voice audio.yoichi_vsxy8_line14c4
            yi "Hngh!!"
            k "{i}(With just that soft touch, Yoichi’s dick stiffened up.){/i}"
            k "{i}(Yoichi’s really hot when he’s getting teased like this… I wanna keep on going…){/i}"

            voice audio.keitaro_vsxy8_line15c6
            k "What do you want me to do next, Yoichi…?"

            voice audio.yoichi_vsxy8_line14c5
            yi "Hnhh… Nnhh…"
            k "{i}(Looks like he’s not thinking straight… Maybe I should-){/i}"

            hide sx yoichi8head1 19
            show sx yoichi8head2 11
            play sound chainyank
            k "*yanks the chain*"

            voice audio.yoichi_vsxy8_line14c6
            yi "Nghk…!"

            voice audio.keitaro_vsxy8_line15c7
            k "I’m not hurting you, am I…?"

            voice audio.keitaro_vsxy8_line15c8
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            hide sx yoichi8head2 11
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9

label day23_yoichi2:
    voice audio.keitaro_vsxy8_line5b1
    k "Call of nature?"

    hide sx yoichi8head1 6
    show sx yoichi8head1 8
    voice audio.yoichi_vsxy8_line7b1
    yi "H-Hey…! What do you think you’re-"

    hide sx_yoichi8body1 1
    show sx_yoichi8body3 1
    hide sx yoichi8head1 8
    show sx yoichi8head1 9
    voice audio.keitaro_vsxy8_line5b2
    k "I-I thought you wanted to use the bathroom…"

    hide sx yoichi8head1 9
    show sx yoichi8head1 7
    voice audio.yoichi_vsxy8_line7b2
    yi "And what?! Take a piss right here?! You seriously think I’m a dog?!"

    voice audio.keitaro_vsxy8_line5b3
    k "A-Ah..! I’m sorry! I didn’t mean it like that, I just really thought-"

    voice audio.yoichi_vsxy8_line7b3
    yi "Just look for the goddamn key!"

    hide sx yoichi8head1 7
    show sx yoichi8head1 10
    voice audio.keitaro_vsxy8_line6
    k "O-Okay!"
    k "..."

    play sound chain
    voice audio.keitaro_vsxy8_line7
    k "…Ah! I think I found it!"

    voice audio.yoichi_vsxy8_line8
    yi "Great. Now get me out of these."

    voice audio.keitaro_vsxy8_line8
    k "Hmmm… I dunno…"

    hide sx yoichi8head1 10
    show sx yoichi8head1 2
    voice audio.yoichi_vsxy8_line9
    yi "What?! You can’t leave me like this!"

    voice audio.keitaro_vsxy8_line9
    k "Why not? You look cute all bound up like that, anyway."

    voice audio.yoichi_vsxy8_line10
    yi "Shut up!!! I swear once I get out of this I’m gonna smack you real hard!"

    voice audio.keitaro_vsxy8_line10
    k "If you’re saying you’re gonna hit me then I dunno if I should unlock those cuffs~"

    voice audio.keitaro_vsxy8_line11
    k "Hmm… Looking at the stuff in this box more closely, I think I know what these are all for…"

    voice audio.yoichi_vsxy8_line11
    yi "Come on, Keitaro! Stop messing around!"

    voice audio.keitaro_vsxy8_line12
    k "Umm… Aren’t you the one who got yourself stuck in the first place?"

    voice audio.keitaro_vsxy8_line13
    k "I won’t let you go until you say “please”."

    hide sx yoichi8head1 10
    show sx yoichi8head1 11
    voice audio.yoichi_vsxy8_line12
    yi "No."

    voice audio.keitaro_vsxy8_line14
    k "Wrong answer!"

    hide sx yoichi8head1 11
    show sx yoichi8head1 12
    voice audio.yoichi_vsxy8_line13
    yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-{fast}"
        "Crack the whip.":
            $ working = True
            $ score_yoichi -= 2
            play sound whipcrack
            voice audio.keitaro_vsxy8_line15a1
            k "Now, watch me whip~!"

            hide sx yoichi8head1 12
            show sx yoichi8head1 15
            voice audio.yoichi_vsxy8_line14a1
            yi "WHAT THE FUCK, KEITARO?! You almost hit me with that!"

            voice audio.keitaro_vsxy8_line15a2
            k "O-Oops… I was just trying it out…"

            hide sx yoichi8head1 15
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Tickle his tummy.":
            $ working = True
            $ score_yoichi -= 1
            hide sx yoichi8head1 12
            show sx yoichi8head1 13
            voice audio.yoichi_vsxy8_line14b1
            yi "GAHAHHAHA!! F-FUCK!! HAHAHA!!! STOP!!!"

            hide sx yoichi8head1 13
            show sx yoichi8head1 14
            voice audio.yoichi_vsxy8_line14b2
            yi "Gaaah… Haaa… Hah…"

            hide sx yoichi8head1 14
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line14b3
            yi "WHAT THE FUCK?! I TOLD YOU TO STOP FOOLING AROUND! "

            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Yank the chain.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 1
            voice audio.yoichi_vsxy8_line15d1
            yi "KKH!!"

            voice audio.keitaro_vsxy8_line15d1
            k "Don't forget I'm in charge this time!"

            hide sx yoichi8head2 1
            show sx yoichi8head2 2
            voice audio.yoichi_vsxy8_line14d2
            yi "Easy on the chain! Are you trying to choke me?!"

            voice audio.keitaro_vsxy8_line15d2
            k "Ah, sorry! I just got carried away because you were yelling at me…"

            hide sx yoichi8head2 2
            show sx yoichi8head2 3
            voice audio.yoichi_vsxy8_line14d3
            yi "You’re enjoying this, aren’t you?"

            voice audio.keitaro_vsxy8_line15d3
            k "W-Well…"

            voice audio.yoichi_vsxy8_line14d4
            yi "If you’re trying to do some kinky shit, it’s not working for me."

            voice audio.keitaro_vsxy8_line15d4
            k "Eh? Really? Not even if I do this?"

            hide sx yoichi8head2 3
            show sx yoichi8head1 16
            k "*pinches Yoichi’s nipples*"

            voice audio.yoichi_vsxy8_line14d5
            yi "Hngh!!"
            k "{i}(Oh God… Yoichi’s really hot when he’s being teased like this… I can’t help but-){/i}"

            hide sx_yoichi8body3 1
            show sx_yoichi8body3 2
            hide sx yoichi8head1 16
            show sx yoichi8head2 4
            voice audio.yoichi_vsxy8_line14d6
            yi "Kghhkk!!!"

            voice audio.keitaro_vsxy8_line15d5
            k "You got turned on just by me doing that, Yoichi…?"

            voice audio.yoichi_vsxy8_line14d7
            yi "S-Stupid…! This is embarrassing… "

            voice audio.keitaro_vsxy8_line15d6
            k "Wah… I’ve never heard you say anything like that before, Yoichi…."

            voice audio.keitaro_vsxy8_line15d7
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            voice audio.yoichi_vsxy8_line14d8
            yi "Tch… I’m just playing along with your stupid game, you pervert…"

            voice audio.keitaro_vsxy8_line15d8
            k "Seeing you play along like this is new to me... I guess these toys really are made for doing stuff like this..."

            voice audio.keitaro_vsxy8_line15d9
            k "Hmm… Let’s see if there’s some more stuff I can use here…."

            hide sx yoichi8head2 4
            show sx yoichi8head2 5
            voice audio.yoichi_vsxy8_line14d9
            yi "Are you kidding me?! Take these cuffs off of me and let me put my dick inside you already! "

            voice audio.keitaro_vsxy8_line15d10
            k "Oh! I think I know now what this 'chew toy' is for!"

            hide sx yoichi8head2 5
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14d10
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15d11
            k "Wahhh…."

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14d11
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15d12
            k "What’s that? I can’t understand you~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 8
            voice audio.yoichi_vsxy8_line14d12
            yi "Grrr…"

            hide sx yoichi8head2 8
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9
        "Gag him.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14c1
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15c1
            k "That’s for noisy boys like you who don’t know how to be quiet~ "

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14c2
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15c2
            k "What’s that? I can’t understand what you’re trying to say~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 10
            voice audio.yoichi_vsxy8_line14c3
            yi "GRRRR!!! ERGHH!!!"

            voice audio.keitaro_vsxy8_line15c3
            k "C-Calm down, Yoichi… If you keep wriggling and grunting like that, someone might hear us outside…"

            voice audio.keitaro_vsxy8_line15c4
            k "Who knows what they’ll say if they see us like this..? "

            hide sx yoichi8head2 10
            show sx yoichi8head1 17
            yi "..."
            k "{i}(Looks like he finally realized what I’m trying to say…){/i}"
            k "{i}(I can tell from the look in his eyes that he’s gonna get back at me later for sure…){/i}"
            k "{i}(Maybe I should try calming him down a little…){/i}"

            hide sx yoichi8head1 10
            show sx yoichi8head1 18
            voice audio.keitaro_vsxy8_line15c5
            k "H-Hey, Yoichi…. Mind if I touch you a little here?"
            k "*pinches Yoichi’s nipples*"

            hide sx_yoichi8body3 1
            show sx_yoichi8body3 2
            hide sx yoichi8head1 8
            show sx yoichi8head1 19
            voice audio.yoichi_vsxy8_line14c4
            yi "Hngh!!"
            k "{i}(With just that soft touch, Yoichi’s dick stiffened up.){/i}"
            k "{i}(Yoichi’s really hot when he’s getting teased like this… I wanna keep on going…){/i}"

            voice audio.keitaro_vsxy8_line15c6
            k "What do you want me to do next, Yoichi…?"

            voice audio.yoichi_vsxy8_line14c5
            yi "Hnhh… Nnhh…"
            k "{i}(Looks like he’s not thinking straight… Maybe I should-){/i}"

            hide sx yoichi8head1 19
            show sx yoichi8head2 11
            play sound chainyank
            k "*yanks the chain*"

            voice audio.yoichi_vsxy8_line14c6
            yi "Nghk…!"

            voice audio.keitaro_vsxy8_line15c7
            k "I’m not hurting you, am I…?"

            voice audio.keitaro_vsxy8_line15c8
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            hide sx yoichi8head2 11
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9

label day23_yoichi3:
    voice audio.keitaro_vsxy8_line5c1
    k "Let’s loosen you up a little then!"

    hide sx yoichi8head1 6
    show sx yoichi8head1 8
    voice audio.yoichi_vsxy8_line7c1
    yi "H-Hey…! What do you think you’re-"

    hide sx_yoichi8body1 1
    show sx_yoichi8body2 1
    hide sx yoichi8head1 8
    show sx yoichi8head1 9
    voice audio.keitaro_vsxy8_line5c2
    k "There! Now your muscles can breathe!"

    hide sx yoichi8head1
    show sx yoichi8head1 7
    voice audio.yoichi_vsxy8_line7c2
    yi "I just meant for you to look for the key faster, stupid!"

    voice audio.keitaro_vsxy8_line5c3
    k "Ahh, right, right..."

    voice audio.yoichi_vsxy8_line7c3
    yi "Just look for the goddamn key!"

    hide sx yoichi8head1 7
    show sx yoichi8head1 10
    voice audio.keitaro_vsxy8_line6
    k "O-Okay!"
    k "..."

    play sound chain
    voice audio.keitaro_vsxy8_line7
    k "…Ah! I think I found it!"

    voice audio.yoichi_vsxy8_line8
    yi "Great. Now get me out of these."

    voice audio.keitaro_vsxy8_line8
    k "Hmmm… I dunno…"

    hide sx yoichi8head1 10
    show sx yoichi8head1 2
    voice audio.yoichi_vsxy8_line9
    yi "What?! You can’t leave me like this!"

    voice audio.keitaro_vsxy8_line9
    k "Why not? You look cute all bound up like that, anyway."

    voice audio.yoichi_vsxy8_line10
    yi "Shut up!!! I swear once I get out of this I’m gonna smack you real hard!"

    voice audio.keitaro_vsxy8_line10
    k "If you’re saying you’re gonna hit me then I dunno if I should unlock those cuffs~"

    voice audio.keitaro_vsxy8_line11
    k "Hmm… Looking at the stuff in this box more closely, I think I know what these are all for…"

    voice audio.yoichi_vsxy8_line11
    yi "Come on, Keitaro! Stop messing around!"

    voice audio.keitaro_vsxy8_line12
    k "Umm… Aren’t you the one who got yourself stuck in the first place?"

    voice audio.keitaro_vsxy8_line13
    k "I won’t let you go until you say “please”."

    hide sx yoichi8head1 10
    show sx yoichi8head1 11
    voice audio.yoichi_vsxy8_line12
    yi "No."

    voice audio.keitaro_vsxy8_line14
    k "Wrong answer!"

    hide sx yoichi8head1 11
    show sx yoichi8head1 12
    voice audio.yoichi_vsxy8_line13
    yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-{fast}"
        "Crack the whip.":
            $ working = True
            $ score_yoichi -= 2
            play sound whipcrack
            voice audio.keitaro_vsxy8_line15a1
            k "Now, watch me whip~!"

            hide sx yoichi8head1 12
            show sx yoichi8head1 15
            voice audio.yoichi_vsxy8_line14a1
            yi "WHAT THE FUCK, KEITARO?! You almost hit me with that!"

            voice audio.keitaro_vsxy8_line15a2
            k "O-Oops… I was just trying it out…"

            hide sx yoichi8head1 15
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Tickle his tummy.":
            $ working = True
            $ score_yoichi -= 1
            hide sx yoichi8head1 12
            show sx yoichi8head1 13
            voice audio.yoichi_vsxy8_line14b1
            yi "GAHAHHAHA!! F-FUCK!! HAHAHA!!! STOP!!!"

            hide sx yoichi8head1 13
            show sx yoichi8head1 14
            voice audio.yoichi_vsxy8_line14b2
            yi "Gaaah… Haaa… Hah…"

            hide sx yoichi8head1 14
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line14b3
            yi "WHAT THE FUCK?! I TOLD YOU TO STOP FOOLING AROUND! "

            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            jump day23_aftersxyoichi
        "Yank the chain.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 1
            voice audio.yoichi_vsxy8_line15d1
            yi "KKH!!"

            voice audio.keitaro_vsxy8_line15d1
            k "Don't forget I'm in charge this time!"

            hide sx yoichi8head2 1
            show sx yoichi8head2 2
            voice audio.yoichi_vsxy8_line14d2
            yi "Easy on the chain! Are you trying to choke me?!"

            voice audio.keitaro_vsxy8_line15d2
            k "Ah, sorry! I just got carried away because you were yelling at me…"

            hide sx yoichi8head2 2
            show sx yoichi8head2 3
            voice audio.yoichi_vsxy8_line14d3
            yi "You’re enjoying this, aren’t you?"

            voice audio.keitaro_vsxy8_line15d3
            k "W-Well…"

            voice audio.yoichi_vsxy8_line14d4
            yi "If you’re trying to do some kinky shit, it’s not working for me."

            voice audio.keitaro_vsxy8_line15d4
            k "Eh? Really? Not even if I do this?"

            hide sx yoichi8head2 3
            show sx yoichi8head1 16
            k "*pinches Yoichi’s nipples*"

            voice audio.yoichi_vsxy8_line14d5
            yi "Hngh!!"
            k "{i}(Oh God… Yoichi’s really hot when he’s being teased like this… I can’t help but-){/i}"

            hide sx_yoichi8body2 1
            show sx_yoichi8body2 2
            hide sx yoichi8head1 16
            show sx yoichi8head2 4
            voice audio.yoichi_vsxy8_line14d6
            yi "Kghhkk!!!"

            voice audio.keitaro_vsxy8_line15d5
            k "You got turned on just by me doing that, Yoichi…?"

            voice audio.yoichi_vsxy8_line14d7
            yi "S-Stupid…! This is embarrassing… "

            voice audio.keitaro_vsxy8_line15d6
            k "Wah… I’ve never heard you say anything like that before, Yoichi…."

            voice audio.keitaro_vsxy8_line15d7
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            voice audio.yoichi_vsxy8_line14d8
            yi "Tch… I’m just playing along with your stupid game, you pervert…"

            voice audio.keitaro_vsxy8_line15d8
            k "Seeing you play along like this is new to me... I guess these toys really are made for doing stuff like this..."

            voice audio.keitaro_vsxy8_line15d9
            k "Hmm… Let’s see if there’s some more stuff I can use here…."

            hide sx yoichi8head2 4
            show sx yoichi8head2 5
            voice audio.yoichi_vsxy8_line14d9
            yi "Are you kidding me?! Take these cuffs off of me and let me put my dick inside you already! "

            voice audio.keitaro_vsxy8_line15d10
            k "Oh! I think I know now what this 'chew toy' is for!"

            hide sx yoichi8head2 5
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14d10
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15d11
            k "Wahhh…."

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14d11
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15d12
            k "What’s that? I can’t understand you~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 8
            voice audio.yoichi_vsxy8_line14d12
            yi "Grrr…"

            hide sx yoichi8head2 8
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9
        "Gag him.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14c1
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15c1
            k "That’s for noisy boys like you who don’t know how to be quiet~ "

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14c2
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15c2
            k "What’s that? I can’t understand what you’re trying to say~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 10
            voice audio.yoichi_vsxy8_line14c3
            yi "GRRRR!!! ERGHH!!!"

            voice audio.keitaro_vsxy8_line15c3
            k "C-Calm down, Yoichi… If you keep wriggling and grunting like that, someone might hear us outside…"

            voice audio.keitaro_vsxy8_line15c4
            k "Who knows what they’ll say if they see us like this..? "

            hide sx yoichi8head2 10
            show sx yoichi8head1 17
            yi "..."
            k "{i}(Looks like he finally realized what I’m trying to say…){/i}"
            k "{i}(I can tell from the look in his eyes that he’s gonna get back at me later for sure…){/i}"
            k "{i}(Maybe I should try calming him down a little…){/i}"

            hide sx yoichi8head1 10
            show sx yoichi8head1 18
            voice audio.keitaro_vsxy8_line15c5
            k "H-Hey, Yoichi…. Mind if I touch you a little here?"
            k "*pinches Yoichi’s nipples*"

            hide sx_yoichi8body2 1
            show sx_yoichi8body2 2
            hide sx yoichi8head1 8
            show sx yoichi8head1 19
            voice audio.yoichi_vsxy8_line14c4
            yi "Hngh!!"
            k "{i}(With just that soft touch, Yoichi’s dick stiffened up.){/i}"
            k "{i}(Yoichi’s really hot when he’s getting teased like this… I wanna keep on going…){/i}"

            voice audio.keitaro_vsxy8_line15c6
            k "What do you want me to do next, Yoichi…?"

            voice audio.yoichi_vsxy8_line14c5
            yi "Hnhh… Nnhh…"
            k "{i}(Looks like he’s not thinking straight… Maybe I should-){/i}"

            hide sx yoichi8head1 19
            show sx yoichi8head2 11
            play sound chainyank
            k "*yanks the chain*"

            voice audio.yoichi_vsxy8_line14c6
            yi "Nghk…!"

            voice audio.keitaro_vsxy8_line15c7
            k "I’m not hurting you, am I…?"

            voice audio.keitaro_vsxy8_line15c8
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            hide sx yoichi8head2 11
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            jump yoichi_9

label day23_yoichi4:
    voice audio.keitaro_vsxy8_line5d1
    k "Let’s show off the goods!"

    hide sx yoichi8head1 6
    show sx yoichi8head1 8
    voice audio.yoichi_vsxy8_line7d
    yi "H-Hey…! What do you think you’re-"

    hide sx_yoichi8body1 1
    show sx_yoichi8body4 1
    hide sx yoichi8head1 8
    show sx yoichi8head1 9
    voice audio.keitaro_vsxy8_line5d2
    k "There! All cooled off! "

    voice audio.yoichi_vsxy8_line7d2
    yi "What the hell, Keitaro?! Why did you freaking strip me?! "

    voice audio.keitaro_vsxy8_line5d3
    k "Eh? You said you were hot, didn't you? "

    hide sx yoichi8head1 9
    show sx yoichi8head1 7
    voice audio.yoichi_vsxy8_line7d3
    yi "I just meant for you to look for the key faster, stupid! "

    voice audio.keitaro_vsxy8_line5d4
    k "Ahh, right, right... Hehe.... "

    voice audio.yoichi_vsxy8_line7d4
    yi "What's so funny?!"

    voice audio.keitaro_vsxy8_line5d5
    k "I was just thinking how much hotter you are now... Hehe... "

    voice audio.yoichi_vsxy8_line7d5
    yi "...Were you seriously thinking with your dick just now?"

    voice audio.yoichi_vsxy8_line7d6
    yi "Can’t you read the room?! Find the damn key first, and then we can screw after, got that?!"

    hide sx yoichi8head1 7
    show sx yoichi8head1 10
    voice audio.keitaro_vsxy8_line6
    k "O-Okay!"
    k "..."

    play sound chain
    voice audio.keitaro_vsxy8_line7
    k "…Ah! I think I found it!"

    voice audio.yoichi_vsxy8_line8
    yi "Great. Now get me out of these."

    voice audio.keitaro_vsxy8_line8
    k "Hmmm… I dunno…"

    hide sx yoichi8head1 10
    show sx yoichi8head1 2
    voice audio.yoichi_vsxy8_line9
    yi "What?! You can’t leave me like this!"

    voice audio.keitaro_vsxy8_line9
    k "Why not? You look cute all bound up like that, anyway."

    voice audio.yoichi_vsxy8_line10
    yi "Shut up!!! I swear once I get out of this I’m gonna smack you real hard!"

    voice audio.keitaro_vsxy8_line10
    k "If you’re saying you’re gonna hit me then I dunno if I should unlock those cuffs~"

    voice audio.keitaro_vsxy8_line11
    k "Hmm… Looking at the stuff in this box more closely, I think I know what these are all for…"

    voice audio.yoichi_vsxy8_line11
    yi "Come on, Keitaro! Stop messing around!"

    voice audio.keitaro_vsxy8_line12
    k "Umm… Aren’t you the one who got yourself stuck in the first place?"

    voice audio.keitaro_vsxy8_line13
    k "I won’t let you go until you say “please”."

    hide sx yoichi8head1 10
    show sx yoichi8head1 11
    voice audio.yoichi_vsxy8_line12
    yi "No."

    voice audio.keitaro_vsxy8_line14
    k "Wrong answer!"

    hide sx yoichi8head1 11
    show sx yoichi8head1 12
    voice audio.yoichi_vsxy8_line13
    yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-"

    $ shuffle_menu()
    $ working = False
    menu:
        yi "TAKE THESE FUCKING CUFFS OFF OR ELSE I’LL-{fast}"
        "Crack the whip.":
            $ working = True
            $ score_yoichi -= 2
            play sound whipcrack
            voice audio.keitaro_vsxy8_line15a1
            k "Now, watch me whip~!"

            hide sx yoichi8head1 12
            show sx yoichi8head1 15
            voice audio.yoichi_vsxy8_line14a1
            yi "WHAT THE FUCK, KEITARO?! You almost hit me with that!"

            voice audio.keitaro_vsxy8_line15a2
            k "O-Oops… I was just trying it out…"

            hide sx yoichi8head1 15
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            $ persistent.sx_unlocked.append("Bondage Foreplay")

            jump day23_aftersxyoichi
        "Tickle his tummy.":
            $ working = True
            $ score_yoichi -= 1
            hide sx yoichi8head1 12
            show sx yoichi8head1 13
            voice audio.yoichi_vsxy8_line14b1
            yi "GAHAHHAHA!! F-FUCK!! HAHAHA!!! STOP!!!"

            hide sx yoichi8head1 13
            show sx yoichi8head1 14
            voice audio.yoichi_vsxy8_line14b2
            yi "Gaaah… Haaa… Hah…"

            hide sx yoichi8head1 14
            show sx yoichi8head1 12
            voice audio.yoichi_vsxy8_line14b3
            yi "WHAT THE FUCK?! I TOLD YOU TO STOP FOOLING AROUND! "

            voice audio.yoichi_vsxy8_line15a1
            yi "Seriously, Keitaro! I’ve had enough of these stupid games! Take these goddamn cuffs off already!"

            voice audio.keitaro_vsxy8_line16a1
            k "A-Ah… Alright…"

            $ persistent.sx_unlocked.append("Bondage Foreplay")

            jump day23_aftersxyoichi
        "Yank the chain.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 1
            voice audio.yoichi_vsxy8_line15d1
            yi "KKH!!"

            voice audio.keitaro_vsxy8_line15d1
            k "Don't forget I'm in charge this time!"

            hide sx yoichi8head2 1
            show sx yoichi8head2 2
            voice audio.yoichi_vsxy8_line14d2
            yi "Easy on the chain! Are you trying to choke me?!"

            voice audio.keitaro_vsxy8_line15d2
            k "Ah, sorry! I just got carried away because you were yelling at me…"

            hide sx yoichi8head2 2
            show sx yoichi8head2 3
            voice audio.yoichi_vsxy8_line14d3
            yi "You’re enjoying this, aren’t you?"

            voice audio.keitaro_vsxy8_line15d3
            k "W-Well…"

            voice audio.yoichi_vsxy8_line14d4
            yi "If you’re trying to do some kinky shit, it’s not working for me."

            voice audio.keitaro_vsxy8_line15d4
            k "Eh? Really? Not even if I do this?"

            hide sx yoichi8head2 3
            show sx yoichi8head1 16
            k "*pinches Yoichi’s nipples*"

            voice audio.yoichi_vsxy8_line14d5
            yi "Hngh!!"
            k "{i}(Oh God… Yoichi’s really hot when he’s being teased like this… I can’t help but-){/i}"

            hide sx_yoichi8body4 1
            show sx_yoichi8body4 2
            hide sx yoichi8head1 16
            show sx yoichi8head2 4
            voice audio.yoichi_vsxy8_line14d6
            yi "Kghhkk!!!"

            voice audio.keitaro_vsxy8_line15d5
            k "You got turned on just by me doing that, Yoichi…?"

            voice audio.yoichi_vsxy8_line14d7
            yi "S-Stupid…! This is embarrassing… "

            voice audio.keitaro_vsxy8_line15d6
            k "Wah… I’ve never heard you say anything like that before, Yoichi…."

            voice audio.keitaro_vsxy8_line15d7
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            voice audio.yoichi_vsxy8_line14d8
            yi "Tch… I’m just playing along with your stupid game, you pervert…"

            voice audio.keitaro_vsxy8_line15d8
            k "Seeing you play along like this is new to me... I guess these toys really are made for doing stuff like this..."

            voice audio.keitaro_vsxy8_line15d9
            k "Hmm… Let’s see if there’s some more stuff I can use here…."

            hide sx yoichi8head2 4
            show sx yoichi8head2 5
            voice audio.yoichi_vsxy8_line14d9
            yi "Are you kidding me?! Take these cuffs off of me and let me put my dick inside you already! "

            voice audio.keitaro_vsxy8_line15d10
            k "Oh! I think I know now what this 'chew toy' is for!"

            hide sx yoichi8head2 5
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14d10
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15d11
            k "Wahhh…."

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14d11
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15d12
            k "What’s that? I can’t understand you~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 8
            voice audio.yoichi_vsxy8_line14d12
            yi "Grrr…"

            hide sx yoichi8head2 8
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            $ persistent.sx_unlocked.append("Bondage Foreplay")

            jump yoichi_9
        "Gag him.":
            $ working = True
            $ score_yoichi += 1
            hide sx yoichi8head1 12
            show sx yoichi8head2 6
            voice audio.yoichi_vsxy8_line14c1
            yi "AHKKGHHH!!! "

            voice audio.keitaro_vsxy8_line15c1
            k "That’s for noisy boys like you who don’t know how to be quiet~ "

            hide sx yoichi8head2 6
            show sx yoichi8head2 7
            voice audio.yoichi_vsxy8_line14c2
            yi "GEFTHT THISH TFHIGNHG OFHFGHF MEE!!"

            voice audio.keitaro_vsxy8_line15c2
            k "What’s that? I can’t understand what you’re trying to say~"

            hide sx yoichi8head2 7
            show sx yoichi8head2 10
            voice audio.yoichi_vsxy8_line14c3
            yi "GRRRR!!! ERGHH!!!"

            voice audio.keitaro_vsxy8_line15c3
            k "C-Calm down, Yoichi… If you keep wriggling and grunting like that, someone might hear us outside…"

            voice audio.keitaro_vsxy8_line15c4
            k "Who knows what they’ll say if they see us like this..? "

            hide sx yoichi8head2 10
            show sx yoichi8head1 17
            yi "..."
            k "{i}(Looks like he finally realized what I’m trying to say…){/i}"
            k "{i}(I can tell from the look in his eyes that he’s gonna get back at me later for sure…){/i}"
            k "{i}(Maybe I should try calming him down a little…){/i}"

            hide sx yoichi8head1 10
            show sx yoichi8head1 18
            voice audio.keitaro_vsxy8_line15c5
            k "H-Hey, Yoichi…. Mind if I touch you a little here?"
            k "*pinches Yoichi’s nipples*"

            hide sx_yoichi8body4 1
            show sx_yoichi8body4 2
            hide sx yoichi8head1 8
            show sx yoichi8head1 19
            voice audio.yoichi_vsxy8_line14c4
            yi "Hngh!!"
            k "{i}(With just that soft touch, Yoichi’s dick stiffened up.){/i}"
            k "{i}(Yoichi’s really hot when he’s getting teased like this… I wanna keep on going…){/i}"

            voice audio.keitaro_vsxy8_line15c6
            k "What do you want me to do next, Yoichi…?"

            voice audio.yoichi_vsxy8_line14c5
            yi "Hnhh… Nnhh…"
            k "{i}(Looks like he’s not thinking straight… Maybe I should-){/i}"

            hide sx yoichi8head1 19
            show sx yoichi8head2 11
            play sound chainyank
            k "*yanks the chain*"

            voice audio.yoichi_vsxy8_line14c6
            yi "Nghk…!"

            voice audio.keitaro_vsxy8_line15c7
            k "I’m not hurting you, am I…?"

            voice audio.keitaro_vsxy8_line15c8
            k "You know only your hands are tied, right? If you really don’t want to do this, you can move…"

            hide sx yoichi8head2 11
            show sx yoichi8head2 9
            voice audio.yoichi_vsxy8_line15c1
            yi "*pant* *pant*"
            k "{i}(I didn’t know that seeing Yoichi so defenseless would be such a turn-on…){/i}"
            k "{i}(Well, it’s not like he doesn’t want it, though. It really seems like he enjoys getting dominated… He was the one who cuffed himself in the first place…){/i}"
            k "{i}(But I have to admit, I didn’t expect to be so into this stuff too…){/i}"
            k "{i}(Seeing him all tied up and submissive is just so hot… To have someone as wild as Yoichi in control… I’m getting all sorts of different ideas about what else I could do to him…){/i}"
            k "{i}(I know I’ll never get a chance like this again. I should really make the most out of it!){/i}"

            scene cg black with fade
            k "{i}(I couldn’t contain myself any longer. I pinned Yoichi down on the floor, placing his hands behind his head…){/i}"

            $ persistent.sx_unlocked.append("Bondage Foreplay")

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene cg black with fade
            $ location = location_shed
            show screen location
            show screen timeline
            show screen quick_menu

            jump yoichi_9

label day23_aftersxyoichi:

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_shed_day with fade
    $ location = location_shed
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi_camp at left2
    show yoichi angry4 at left2
    show keitaro2_camp at right2
    show keitaro2 pain4 at right2
    play sound headbonk
    yi "*hits Keitaro on the head*" with vpunch

    voice audio.keitaro_v_pain3
    k "Owieee! What was that for, Yoichi?!"

    show yoichi angry1 at left2
    voice audio.yoichi_v_unimpressed1
    yi "Don’t act dumb! That’s for bossing me around!"
    yi "You’ve got some balls and one hell of a kinky mind to do what you just did to me!"

    hide keitaro2_camp
    hide keitaro2 pain4
    show keitaro_camp at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe, but you seemed to like having someone take charge over you like that~"

    show yoichi angry1 at left2
    voice audio.yoichi_v_rage2
    yi "S-Shut up! Let’s just find that stupid wagon! I’m all messy and sweaty from staying in this shed for too long!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, the wagon’s right here. "

    show yoichi angry1 at left2
    voice audio.yoichi_v_what3
    yi "WHAT?! When did you find that?! "

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at right2
    show keitaro2 playful1 at right2
    voice audio.keitaro_v_thinking3
    k "Umm… A little while ago after we found that box…"

    show yoichi angry1 at left2

    yi "So, you kept me cuffed up on purpose all this time?!"

    show keitaro2 awkward1 at right2
    voice audio.keitaro_v_well1
    k "Well, you’ve been nervous all morning about Yuki… I figured you might need some kind of release…"

    show yoichi angry5 at left2
    voice audio.yoichi_v_unsure4
    yi "AND THAT WAS YOUR SOLUTION?! I WAS FRIKKING TIED UP! "

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at right2
    show keitaro angry2 at right2
    voice audio.keitaro_v_hey2
    k "H-Hey! I didn’t expect you to get yourself tied up like that in the first place…!"
    k "But I’m sorry… I just got so caught up in the moment… "

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at left2
    show yoichi2 angry2 at left2
    voice audio.yoichi_v_apology2
    yi "…Hmph!"
    yi "Just… Next time you wanna do something like that, let me know first. You got that?!"

    show keitaro_camp at right2
    show keitaro grin1 at right2
    voice audio.keitaro_v_scheming1c
    k "…So, you did enjoy it! "

    show yoichi2 shy3 at left2
    voice audio.yoichi_v_sympathy1
    yi "N-No, I mean-"

    show yoichi2 angry5 at left2
    voice audio.yoichi_v_surprised2a
    yi "GAH!! I’m outta here!"

    hide yoichi2_camp
    hide yoichi2 angry5
    with dissolve

    show keitaro_camp at center
    show keitaro angry1 at center
    with move

    voice audio.keitaro_v_hey2
    k "H-Hey! Help me get this wagon out!"
    yi "Do it yourself! You want to be in charge, right?!"

    show keitaro relief4 at center
    voice audio.keitaro_v_laugh4
    k "Haha… "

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

    show yoichi2_camp at left2
    show yoichi2 pout1 at left2
    show keitaro_camp at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Okay, now that we have our wagon, we can get the stuff we need from Hiro and Ms. Yuri!"
    k "Since it’s closest from here, let’s go to the cabin first. Ms. Yuri, Hunter and Eduard should be there to give us the pamphlets and posters."

    show yoichi2 worry1 at left2
    yi "..."

    show keitaro worry1 at right2
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi? What’s wrong?"

    hide yoichi2_camp
    hide yoichi2 worry1
    show yoichi2_camp_blush2 at left2
    show yoichi2 shy4 at left2
    voice audio.yoichi_v_sigh2
    yi "N-Nothing…"

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at right2
    show keitaro2 confused3 at right2
    voice audio.keitaro_v_unsure4a
    k "A-Are you sure? You can tell me if something’s bothering you!"

    show yoichi2 worry2 at left2
    voice audio.yoichi_v_sigh3
    yi "I-It's just... what you did to me back there... I..."
    yi "It's embarrassing now that I think about it..."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_apology1
    k "You didn't like it...? Maybe I went too far."

    show yoichi2 worry1 at left2
    voice audio.yoichi_v_surprised2
    yi "N-No...! I mean-"
    yi "It's not that I didn't like it... It's just-"

    hide yoichi2_camp_blush2
    hide yoichi2 worry1
    show yoichi_camp at left2
    show yoichi angry1 at left2
    voice audio.yoichi_v_surprised2a
    yi "GAH! Forget about it! "
    yi "Just don't you dare say a word about what happened back there to anyone else, you got that?!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_agree2
    k "O-Of course, Y-Yoichi! I haven’t told anyone about any of the times we’ve done it, you know! "

    show yoichi angry4 at left2
    voice audio.yoichi_v_apology5
    yi "I don’t know. I just thought that it’s… "

    show keitaro compassion3 at right2
    show yoichi annoyed4 at left2

    yi "ARGH! Nevermind!"

    show yoichi angry1 at left2
    voice audio.yoichi_v_annoyed2
    yi "Let’s just get the stupid posters.."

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
    play music fireside_fast loop

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    show yuri_camp at p4_3
    show yuri normal1 at p4_3
    show felix_camp at p4_4
    show felix normal1 at p4_4
    voice audio.keitaro_v_greeting1
    k "Hello, Ms. Yuri! And Felix!"

    show felix talking4 at p4_4
    voice audio.felix_v_greeting3b
    f "Hi…"

    show yuri talking1 at p4_3
    voice audio.yuri_v_giggle1
    yu "You two must be here for the posters and pamphlets, right? Yoshi told me you two would pass by to pick them up!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree3
    k "Yes, ma’am!"

    show yoichi confused3 at p4_1
    voice audio.yoichi_v_confused1
    yi "What is Snowball doing here, though? I thought Twinkerbell and Spaghetti-boy were the ones working on this stuff."

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p4_1
    show yoichi2 playful3 at p4_1
    voice audio.yoichi_v_hah1
    yi "Unless crazy lady here had something weird planned for him to do…"

    show yuri excited1 at p4_3
    voice audio.yuri_v_yoichi1
    yu "Mr. Yukimura, those kinds of activities are best saved for nighttime, don’t you think~?"

    show yoichi2 angry1 at p4_1
    voice audio.yoichi_v_cringe1b1
    yi "*shivers* You know just how to creep me out, don’t you…?"

    show felix talking1 at p4_4
    voice audio.felix_v_conjunction2b
    f "Well… Hunter and Eduard did make the posters, but now they’re in the office printing the other batches. I’m just helping Ms. Yuri organize what we have here so far..."

    show yuri talking4 at p4_3
    voice audio.yuri_v_agree1a
    yu "Ah, yes! I happened to notice little Felix here with no activities, so I asked if he could help me, and he happily volunteered~!"
    yu "Such a sweetheart, isn’t he~?"

    show yoichi2 playful1 at p4_1
    voice audio.yoichi_v_hah1
    yi "Heh. You better not fall for this predator’s trap, Snowball. If I were you, I’d run and hide while I still have the chance."

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yoichi6
    k "Come on, Yoichi~ Let Felix enjoy his activity!"

    show felix talking3 at p4_4
    voice audio.felix_v_agree1a
    f "I-I agree with Keitaro… "

    show felix talking1 at p4_4
    voice audio.felix_v_conjunction2a
    f "I noticed that everyone around seemed really excited about their own contributions for the camp, and I just wasn’t sure what to do… "
    f "I figured I could at least help with some of these smaller tasks."

    show yuri talking4 at p4_3
    voice audio.yuri_v_conjunction2
    yu "Anyway, these are the posters you need! There’s quite a lot… Are you sure you can carry them all?"

    show yoichi2 confident3 at p4_1
    voice audio.yoichi_v_hah2
    yi "Ha! Did you just question my muscles, crazy lady?"

    hide yuri_camp
    hide yuri talking4
    show yuri2_camp at p4_3
    show yuri2 fangirl1 at p4_3
    voice audio.yuri_v_surprised1b
    yu "Ooh~ Everybody knows how very strong you are, Mr. Yukimura! But if you’re going into town, you’ll need something to carry these with. "

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_compassion9
    k "Oh don’t worry, Ms. Yuri! We already got the wagon from the shed before we came here. It’s parked outside, ready to carry the posters!"

    hide yuri2_camp
    hide yuri2 fangirl1
    show yuri_camp at p4_3
    show yuri doom1 at p4_3
    voice audio.yuri_v_surprised4a
    yu "D-Did you just say t-the s-shed?! "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_2
    show keitaro2 confused3 at p4_2
    voice audio.keitaro_v_agree4a
    k "Y-Yeah…?"

    show yuri_camp at p5_3
    show yuri doom1 at p5_3
    with move

    voice audio.yuri_v_thinking2
    yu "Y-You guys d-didn’t happen to see a box there, did you?! A conspicuous-looking box maybe?!"

    show keitaro2 thinking1 at p4_2
    voice audio.keitaro_v_thinking2
    k "Umm…"

    show yuri fangirl2 at p5_3
    voice audio.yuri_v_ohdear1
    yu "I mean, it’s not a problem if you looked in there and tried something… I’ve just, well… never seen them actually used… "

    hide yuri_camp
    hide yuri fangirl2
    show yuri2_camp at p5_3
    show yuri2 fangirl7 at p5_3
    voice audio.yuri_v_heavybreathing3
    yu "J-Just imagining it… *heavy breathing*"
    yu "*heavier breathing*"

    show yuri2 fangirl9 at p5_3
    voice audio.yuri_v_kyaa3
    yu "KYAAAAA~!!! " with vpunch

    show yuri2 fangirl11 at p5_3
    voice audio.yuri_v_telldetails2
    yu "Who was in charge?! Was it Yoichi?! I mean it’s only naturalthatyoichiwastheoneinchargebecauseheisverydomindsaihdiuwjfiowqfjkw!!!"

    show yuri2 fangirl2 at p5_3
    voice audio.yuri_v_keitaro7
    yu "WERE YOU A GOOD BOY, KEITARO?!~ " with vpunch

    hide yoichi2_camp
    hide yoichi2 confident3
    show yoichi_camp at p4_1
    show yoichi angry1 at p4_1
    voice audio.yoichi_v_surprised2a
    yi "GAH! Let’s scram, Keitaro! Before this crazy lady attacks us!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi, wait…!"

    hide yoichi_camp
    hide yoichi angry1
    hide keitaro_camp
    hide keitaro talking2
    with moveoutleft

    show felix surprised1 at p4_4
    voice audio.felix_v_oh2
    f "H-Hey, guys! You forgot the posters…!"

    show felix talking2 at p4_4
    voice audio.felix_v_yuri2
    f "Ms. Yuri, I’ll bring them outside!"

    yu "*panic attack*" with vpunch

    show felix sigh1 at p4_4
    voice audio.felix_v_sigh2
    f "E-Err… I’ll be right back…"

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
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro laugh2 at left2
    show yoichi2_camp at right2
    show yoichi2 annoyed1 at right2
    voice audio.keitaro_v_laugh2
    k "Haha. Ms. Yuri almost got us, huh? She instantly had the right idea of what we did when she heard about us going to the shed."

    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… And once she gets started, there’s no stopping her."

    show keitaro_camp at center
    show keitaro laugh2 at center
    show yoichi2_camp at right
    show yoichi2 annoyed1 at right
    with move

    show felix_camp at left
    show felix talking2 at left
    with dissolve

    voice audio.felix_v_greeting1a
    f "G-Guys…!"

    show felix tired1 at left
    voice audio.felix_v_tired1a
    f "*pant* *pant* Y-You left… the posters… inside!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh, right…! Sorry about that, Felix!"

    show felix talking6 at left
    voice audio.felix_v_compassion4b
    f "I-It’s alright… I know why you left… Ms. Yuri’s imagination was running way too wild…"
    f "She really thinks you two did something in the shed! Isn’t that crazy?"

    show keitaro talking1 at center
    show keitaro_sweat1 at center
    voice audio.keitaro_v_agree2
    k "R-Right… Crazy…"

    show felix_camp at center
    show felix talking2 at center
    with move

    show felix_camp at left
    show felix talking2 at left
    with move

    voice audio.felix_v_conjunction1a
    f "A-Anyway, here are the posters~!"

    hide keitaro_sweat1
    show keitaro smile1 at center
    voice audio.keitaro_v_gratitude3a
    k "Thanks, Felix! Let me put those into the wagon."

    show felix talking1 at left
    voice audio.felix_v_thinking2b
    f "By the way, I wanted to ask something, Keitaro…"

    show keitaro talking2 at center
    voice audio.keitaro_v_sure2
    k "Oh, sure thing, Felix! What’s up?"

    show felix shy3 at left
    voice audio.felix_v_conjunction2a
    f "I’m too shy to ask the scoutmasters, but I couldn't help but be curious… What’s the point to all of these activities?"

    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "Oh! It’s to advertise for more recruits and gather funds for the camp! We need to earn enough money to keep it from shutting down, which is why we’re selling cookies and making posters!"

    show felix annoyed2 at left
    voice audio.felix_v_thinking1b
    f "Hmm… I see…"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_annoyed2
    yi "Psh. Sheriff already said that stuff a few days ago. Even I heard that much, Snowball."

    show felix shy6 at left
    voice audio.felix_v_conjunction2c
    f "W-Well… I just want to make sure I understood it correctly… "

    show yoichi2 confused3 at right
    voice audio.yoichi_v_confused1
    yi "Why are you asking just now? The fundraiser’s been going on for two days."

    show felix talking1 at left
    voice audio.felix_v_conjunction2a
    f "W-Well, I’ve been too afraid to ask anyone else… You two are the ones I’m most comfortable with, after all…"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh4
    k "Hehe, I’m surprised you’re not scared of Yoichi~"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at right
    show yoichi angry1 at right
    voice audio.yoichi_v_hey1
    yi "Hey! I’m not scary at all!! "

    show felix talking3 at left
    voice audio.felix_v_agree1d
    f "It’s true that Yoichi can be intimidating, but for some reason, it feels a lot easier to approach him!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp_blush2 at right
    show yoichi2 pout1 at right
    yi "..."

    show felix talking2 at left
    voice audio.felix_v_conjunction2c
    f "Actually, I could have asked Seto too… But he’s been so busy ever since this activity began that I haven’t gotten a chance."
    f "Also… I feel kinda bad that I haven’t been able to help out much so far… I’m not really good at any of the activities…"

    show keitaro angry1 at center
    voice audio.keitaro_v_disagree2
    k "Don’t say that, Felix! I’m sure all the stuff you’re doing for everyone is really helping! "

    show felix worry2 at left
    voice audio.felix_v_unsure3
    f "It actually confuses me why this camp even needs to raise funds in the first place..."
    f "Why not just reinvest the camp’s finances in more profitable stocks? Wouldn’t that help with the situation?"

    show felix confused2 at left
    voice audio.felix_v_conjunction2b
    f "They could also upgrade the facilities to be more luxurious, which I’m sure would attract more recruits!"

    show keitaro worry3 at center
    voice audio.keitaro_v_well2
    k "W-Well… The camp doesn’t really have that kind of money, Felix… That’s why we’re doing this fundraiser in the first place…"

    show felix surprised1 at left
    voice audio.felix_v_surprised3a
    f "What? You mean that the camp really doesn’t have its own stock portfolio? I thought everyone did! You two do, right?"

    show keitaro shy2 at center

    k "No, we don’t, Felix…"

    show felix sigh1 at left
    voice audio.felix_v_thinking2b
    f "Ehh… That’s weird… I’m more confused than ever now…"

    hide yoichi2_camp_blush2
    hide yoichi2 pout1
    show yoichi_camp at right
    show yoichi confused3 at right
    voice audio.yoichi_v_confused1
    yi "What are you confused about?! This camp is broke! It’s that simple! You’re the one using all the big, confusing words!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh4
    k "Hehe, what Yoichi means is that I think you’ve misunderstood the camp’s situation, Felix… It’s not wealthy enough to have anything like stock portfolios and stuff."
    k "That’s why we have to do all these activities! So we can raise funds and promote the camp for next year!"

    show felix worry2 at left
    voice audio.felix_v_oh3
    f "Oh, I just thought the camp was having some financial mismanagement issues…"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh4
    k "Haha, no, Felix."

    show felix talking5 at left
    voice audio.felix_v_iunderstand1
    f "I see… So money is the root of the problem…"

    show yoichi annoyed1 at right
    voice audio.yoichi_v_sarcastic1
    yi "DUH! Which part of fundraising do you not get?!"

    show felix worry1 at left
    voice audio.felix_v_apology2
    f "I’m sorry... I understand everything now. Thanks for clearing that up for me!"

    show felix talking3 at left
    voice audio.felix_v_idea3
    f "I think I may have an idea how to help the camp now…!"
    f "If you guys will excuse me, I’ll go and start with my own contribution!"

    show keitaro talking2 at center
    voice audio.keitaro_v_well1
    k "Are you gonna go back and help Ms. Yuri?"

    show felix thinking1 at left
    voice audio.felix_v_thinking2a
    f "Umm… I think I’ll leave her alone for now… She’s probably still freaking out over her fantasies."

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude1
    k "Okay, Felix! Thanks again for your help!"

    hide felix_camp
    hide felix thinking1
    with dissolve

    show keitaro_camp at left2
    show keitaro excited1 at left2
    show yoichi_camp at right2
    show yoichi annoyed1 at right2
    with move

    voice audio.keitaro_v_agree5a
    k "Alright! Looks like there’s only one thing left for us to get!"

    voice audio.yoichi_v_annoyed5b1
    yi "The cookies from Torch-head, right?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah! Let’s go! He should be in the mess hall! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show yoichi_camp at right2
    show yoichi annoyed2 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Agh… It’s freaking hot in here!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree1
    k "Yeah, I wonder how Sir Aiden and Hiro can stand working in here all day…"

    show keitaro_camp at left
    show keitaro surprised1 at left
    show yoichi_camp at center
    show yoichi surprised1 at center
    with move

    show hiro_apron at right
    show hiro talking2 at right
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey there! I’ve been waiting for you two! What took you guys so long?"

    voice audio.keitaro_v_hiro1
    k "H-Hiro…! What are you wearing?!"

    show yoichi laugh1 at center
    voice audio.yoichi_v_happy1
    yi "Hahaha! Is that you, Buttcheeks Jr.?!"

    show hiro awkward2 at right
    voice audio.hiro_v_conjunction2c
    hi "Well, you guys said it yourself. It’s hot in here! Fewer clothes help me cool off!"
    hi "I totally get why Bro-Aiden is butt-naked all the time now!"

    hide yoichi_camp
    hide yoichi laugh1
    show yoichi2_camp at center
    show yoichi2 playful3 at center
    voice audio.yoichi_v_hah1
    yi "Heh~ Are you sure you’re not just trying to seduce anyone?"

    show hiro angry1 at right
    voice audio.hiro_v_hey2
    hi "HEY! Not at all! Don’t compare me to you, Wolfboy!"
    hi "Geez, Keitaro. You better hang out a little less with this pervert or you’ll catch his primitive sexual instincts!"

    show yoichi2 playful1 at center
    voice audio.yoichi_v_hehe1
    yi "Hehe… Are you sure about that? Earlier today I found out that Keitaro here is the real per-"

    show keitaro talking2 at left
    show keitaro_sweat1 at left
    voice audio.keitaro_v_conjunction1b
    k "A-ANYWAY! We’re here to get the cookies, Hiro! Sir Aiden told us you have them ready for us?"

    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, they’re over there on the counter! There’s about twenty boxes just for your door-to-door sales today! "

    show keitaro talking1 at left
    hide keitaro_sweat1
    voice audio.keitaro_v_agree5a
    k "Right! I’ll go load those into our wagon now! Thanks, Hiro!"

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_keitaro7
    yi "Geez, Keitaro. Why are you such in a rush?"

    show keitaro talking2 at left
    voice audio.keitaro_v_rush2
    k "We still have to go out today, right? Come on, Yoichi!"

    show hiro laugh2 at right
    voice audio.hiro_v_laugh1
    hi "Haha! Good luck selling, you two! Me and Bro-Aiden will get some more cookie boxes for you to bring tomorrow!"

    show keitaro talking1 at left
    voice audio.keitaro_v_goodbye2
    k "T-Thanks again, Hiro! Bye!"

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
    play music time_to_get_some_rest loop

    show yoichi2_camp at left2
    show yoichi2 normal1 at left2
    show keitaro_camp at right2
    show keitaro relief1 at right2
    voice audio.keitaro_v_relief3
    k "Ah… It’s already sunset… I didn’t realize that we spent the whole day doing those tasks Scoutmaster Yoshi left us…"

    show yoichi2 talking3 at left2
    voice audio.yoichi_v_yeah1
    yi "Yeah, me neither…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction1b
    k "A-Anyway…! I don’t think we can go door to door this late, so I guess we’ll have to continue this tomorrow…"

    show yoichi2 thinking1 at left2
    yi "..."

    show keitaro worry1 at right2
    voice audio.keitaro_v_compassion6
    k "Hmm? You okay, Yoichi?"

    show yoichi2 thinking2 at left2
    voice audio.yoichi_v_thinking2
    yi "I’m just wondering why Sheriff and Buttcheeks haven’t come back yet. They’ve been gone all day…"

    show keitaro sad5 at right2
    voice audio.keitaro_v_oh4
    k "Oh, right… You must still be worried about Yuki... "

    show yoichi2_camp at p4_1
    show yoichi2 thinking2 at p4_1
    show keitaro_camp at p4_2
    show keitaro sad5 at p4_2
    with move

    show aiden2_casual at p4_3
    show aiden2 talking1 at p4_3
    show yoshinori_casual at p4_4
    show yoshinori compassion1 at p4_4
    with dissolve

    voice audio.aiden_v_greeting2
    a "Hey, guys! We’re back~ "

    voice audio.yoshinori_v_apology1
    yo "We’re sorry it took us long... The traffic was so crazy in the capital that I had to take a lot of detours…"
    yo "And it looks like we didn’t make it in time for our scheduled door-to-door excursion today either."

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_compassion11
    k "Oh! I-It’s alright, Scoutmaster Yoshi. I’m sure you two are already tired anyways from that trip!"

    hide yoichi2_camp
    hide yoichi2 thinking2
    show yoichi_camp at p4_1
    show yoichi confused3 at p4_1
    voice audio.yoichi_v_hey1
    yi "H-Hey, where’s Yuki? "

    show yoichi_camp at p5_1
    show yoichi confused3 at p5_1
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    show aiden2_casual at p5_4
    show aiden2 talking1 at p5_4
    show yoshinori_casual at p5_5
    show yoshinori compassion1 at p5_5
    with move

    show yuki_normal at p5_3
    show yuki happybark at p5_3
    with dissolve

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_yoichi3
    yo "She’s right here, Yoichi~!"

    voice audio.yuki_v_bark2
    y "*happy bark*"

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show yoichi_camp at p5_2
    show yoichi talking2 at p5_2
    with move

    voice audio.yoichi_v_yuki2a
    yi "Hey there, girl~! I missed you so much!"

    show keitaro amazed1 at p5_1
    voice audio.keitaro_v_amazed1
    k "Wow, Yuki looks much happier now! What happened to her, Scoutmaster Yoshi?"

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_conjunction8e
    yo "Well, the doctor gave us tons of information about Yuki. I couldn’t even follow some of it… It’s a good thing Aiden was there!"
    yo "But there’s one main point to all of this – to make a long story short…"

    show yoshinori excited1 at p5_5
    voice audio.yoshinori_v_laugh1
    yo "Yuki here is pregnant."

    show yoichi excited1 at p5_2
    voice audio.yoichi_v_surprised2
    yi "What?! Pregnant?!"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_agree4a
    yo "That’s right! I was surprised too, Yoichi! But with her being in the woods all day, she must have found a friend, haha."

    show keitaro confused3 at p5_1
    voice audio.keitaro_v_surprised6
    k "Is that why she’s been so hostile lately..?"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction8a
    yo "Well, that’s a factor."

    show aiden2 talking1 at p5_4
    voice audio.aiden_v_thinking3d
    a "Normally, when a dog is pregnant they eat a lot and get very clingy. Yuki was doing the opposite of that, which is why we had to bring her to the vet."
    a "It turns out she’s been very uncomfortable staying in the forest… It’s been putting a lot of stress on her."

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_conjunction3a
    yo "Adding to that, the recent events back at the beach must’ve been causing her mood swings. "
    yo "That’s not to mention how she’s not been seeing Yoichi regularly for nearly a year now…"

    show aiden2 confident3 at p5_4
    voice audio.aiden_v_gottawork1
    a "The vet advised us to give her constant care and pampering, especially while she’s pregnant!"

    show keitaro relief4 at p5_1
    voice audio.keitaro_v_relief2
    k "Whew, thank goodness it’s nothing serious! Right, Yoichi?"

    show yoichi confused1 at p5_2
    voice audio.yoichi_v_yeah2
    yi "Yeah, but if she’s not happy with her environment, how do we fix that?"
    yi "The old man’s only condition to let me keep her was to make sure she’s not inside the camp…"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, I just finished talking to Sir Goro about that a little while ago before we caught up with you two!"
    yo "You’re gonna be thrilled with this, Yoichi, because…"

    show yoshinori grin1 at p5_5
    voice audio.yoshinori_v_excited1
    yo "He’s agreed to let Yuki stay inside Camp Buddy again! "

    show yoichi surprised1 at p5_2
    voice audio.yoichi_v_what3
    yi "W-What?! The old man is seriously alright with that?! "

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_conjunction8a
    yo "Well, it was tough, but I was able to convince him!"

    show aiden2 playful4 at p5_4
    voice audio.aiden_v_scheming2
    a "Hehe, there’s a secret to getting your way with him~ You just have to make him think he doesn’t have a choice!"

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "The one stipulation is that we have to keep an eye on Yuki while she’s at camp! "
    yo "I will do my best to look after her, but I’ll need you two’s help to make sure she stays safe as well."

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_conjunction3a
    yo "You’ll need to make sure she is well taken care of and has everything she needs. She also needs company from everyone, especially you, Yoichi."

    show keitaro amazed1 at p5_1
    voice audio.keitaro_v_impressed2
    k "That’s so awesome! Yuki’s allowed back in the camp! "
    k "All the other campers will get to meet her now! "

    show aiden2 talking3 at p5_4
    voice audio.aiden_v_agree1a
    a "Exactly, Keitaro – we need to make sure she gets introduced to everyone else, so she doesn’t act hostile towards them."
    a "Would you believe Gramps actually thought of that too?! Who knew he could be that nice? "

    show keitaro compassion3 at p5_1
    voice audio.keitaro_v_dontworry2
    k "You didn’t have to worry about anything after all, Yoichi!"

    show yoichi talking3 at p5_2
    voice audio.yoichi_v_yeah1
    yi "Y-Yeah…"

    show aiden2 playful2 at p5_4
    voice audio.aiden_v_conjunction2a
    a "Well~? Is there something you’d like to say to your scoutmaster, Yoichi?"

    show yoichi shy1 at p5_2
    voice audio.yoichi_v_gratitude4
    yi "T-Thanks… I-I guess you’re really not that bad, Sheriff…"

    hide aiden2_casual
    hide aiden2 playful2
    show aiden_casual at p5_4
    show aiden grin1 at p5_4
    voice audio.aiden_v_amazed1
    a "Atta boy! "

    show yoshinori compassion1 at p5_5
    voice audio.yoshinori_v_gratitude2
    yo "I’m really happy to hear those words from you, Yoichi! Thank you very much as well for trusting me again."

    show aiden_casual at p5_5
    show aiden talking2 at p5_5
    show yoshinori_casual at p5_4
    show yoshinori compassion1 at p5_4
    with move

    voice audio.aiden_v_surprised2b
    a "What’s that, Yoichi? You want to give Yoshi a hug~?"

    show yoichi annoyed2 at p5_2
    yi "..."

    show yoichi_camp at p5_4
    show yoichi annoyed2 at p5_4
    with move

    show yoichi_camp at p5_2
    show yoichi annoyed1 at p5_2
    with move

    voice audio.yoichi_v_annoyed2
    yi "There. That’s the most I can give you, Sheriff!"

    show yoshinori compassion1 at p5_4
    voice audio.yoshinori_v_yoichi4
    yo "Y-Yoichi… that’s the first time you’ve ever hugged me! I-I don’t know what to say…"

    show aiden compassion1 at p5_5
    voice audio.aiden_v_compassion1a
    a "There, there, big guy~ Come on, and let’s all get some rest! It’s been a long day!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_agree4a
    yo "Ah, that’s right! Get plenty of rest tonight boys, we have a lot of work to do to catch up on our activity tomorrow!"
    yo "Oh, and before I forget – we’ve moved Yuki's doghouse near the shed! Just tie her up there for tonight once you’re done playing with her for today!"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_yessir1b
    k "Yes, sir! Thank you again!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_yoichi3
    yo "And, Yoichi… I know I don’t need to say this, but please take good care of Yuki! "

    show yoichi talking1 at p5_2
    voice audio.yoichi_v_yeah2
    yi "O-Of course…"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_goodbye2
    yo "See you both tomorrow!"

    hide yoshinori_casual
    hide yoshinori talking1
    hide aiden_casual
    hide aiden compassion1
    with dissolve

    show keitaro_camp at left
    show keitaro excited1 at left
    show yoichi_camp at center
    show yoichi shy1 at center
    show yuki_normal at right
    show yuki normal at right
    with move

    voice audio.keitaro_v_yoichi1
    k "Isn’t this great, Yoichi?! Yuki is perfectly fine!"
    k "And what’s more is… she’s pregnant! I call dibs on one of the puppies!"

    hide yoichi_camp
    hide yoichi shy1
    show yoichi2_camp_blush2 at center
    show yoichi2 shy1 at center
    yi "..."

    hide keitaro_camp
    hide keitaro excited1
    show keitaro2_camp at left
    show keitaro2 worry1 at left
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi…?"

    show yoichi2 shy2 at center
    voice audio.yoichi_v_sad5
    yi "I..."

    show yoichi2 smile1 at center
    yi "I’m gonna be a dad. "

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at left
    show keitaro compassion3 at left
    voice audio.keitaro_v_aww1
    k "Aww~ Yoichi! Yes you are! "

    hide yoichi2_camp_blush2
    hide yoichi2 smile1
    show yoichi_camp at center
    show yoichi talking2 at center
    voice audio.yoichi_v_conjunction1a1
    yi "You were right, Keitaro! I really didn't have anything to worry about after all!"
    yi "Thanks for putting up with me the whole day…"

    show yoichi confident2 at center
    voice audio.yoichi_v_apology5
    yi "I know you were trying to distract me from thinking about Yuki."

    show keitaro talking1 at left
    voice audio.keitaro_v_dontworry1
    k "Don’t worry about it, Yoichi! I just did the same thing you did for me when I was upset!"

    show yoichi smile1 at center
    voice audio.yoichi_v_agree8b1
    yi "R-Right… "

    show yuki normal at right
    voice audio.yuki_v_bark1
    y "*bark*"

    show yoichi talking2 at center
    voice audio.yoichi_v_confused1
    yi "What is it, girl?! You wanna go for a walk? "

    show yuki happybark at right
    voice audio.yuki_v_bark2
    y "*bark* "

    show yoichi smile2 at center
    voice audio.yoichi_v_happy1
    yi "That’s right! It’s been a while since you’ve last seen Camp Buddy!"
    yi "I’m tellin’ you, everything is still as boring as you remember!"

    show yuki happy at right
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yoichi talking2 at center
    voice audio.yoichi_v_agree8d2
    yi "Alright, alright~ I’ll give you a tour again!"
    yi "Come on, Keitaro! Let’s show Yuki around!"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5a
    k "Alright, Yoichi!"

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

    scene bg_campsite_night_lightson with fade
    $ location = location_campsite
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop

    show yoichi_camp at left
    show yoichi talking2 at left
    show yuki_normal at center
    show yuki normal at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.yoichi_v_yuki1a
    yi "There we go! Had fun on your walk, Yuki?"

    voice audio.yuki_v_bark1
    y "*bark*"

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed4
    k "I still can’t believe Yuki is finally allowed here with us at camp! "

    show yoichi talking1 at left
    voice audio.yoichi_v_agree7a
    yi "Yeah, I’m not used to it either. But it looks like Yuki is really loving it so far!"

    show yoichi_camp at p6_4
    show yoichi talking1 at p6_4
    show yuki_normal at p6_5
    show yuki normal at p6_5
    show keitaro_camp at p6_6
    show keitaro amazed1 at p6_6
    with move

    show natsumi_camp at p6_1
    show natsumi normal1 at p6_1
    show hunter_camp at p6_2
    show hunter normal1 at p6_2
    show hiro2_camp at p6_3
    show hiro2 relief1 at p6_3
    with dissolve

    voice audio.hiro_v_ugh2
    hi "Ugh… Thank god! The day is over! I’m so tire—"

    hide hiro2_camp
    hide hiro2 relief1
    show hiro_camp at p6_3
    show hiro surprised3 at p6_3
    voice audio.hiro_v_surprised2a
    hi "WAH! W-Why is your dog here, Yoichi?!"

    show keitaro talking1 at p6_6
    voice audio.keitaro_v_greeting2
    k "Oh hey, guys!"

    show natsumi angry2 at p6_1
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi! Yuki isn’t allowed in the campgrounds, remember? The scoutmasters might scold you if they find out about your—"

    show yoichi angry1 at p6_4
    voice audio.yoichi_v_rage1
    yi "Shut it, Mr. Perfect. "
    yi "I got permission from the old man to let Yuki stay here! "

    show hiro surprised1 at p6_3
    voice audio.hiro_v_panic1
    hi "What?! Didn’t she try to attack Sir Goro at the beach?! There’s no way he’d agree to let her stay!"

    show hunter talking3 at p6_2
    voice audio.hunter_v_well1
    hu "W-Well, maybe Sir Goro is trying to change his attitude after the last few days?"
    hu "He seems so much nicer to everyone at camp now."

    show yoichi playful1 at p6_4
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’m telling you, they made the right choice! This place is gonna be a lot more fun now that she’s around! "

    show natsumi talking2 at p6_1
    voice audio.natsumi_v_laugh2
    n "I guess I was just surprised to see her here… Not that I mind, though!"

    show keitaro laugh1 at p6_6
    voice audio.keitaro_v_laugh2
    k "Haha! Yoichi and I were just saying that, Natsumi!"

    show hunter smile2 at p6_2
    voice audio.hunter_v_conjunction4a2
    hu "Well, I’m sure we’ll all get used to her~"

    show hunter_camp at p6_4
    show hunter smile2 at p6_4
    show yoichi_camp at p6_3
    show yoichi playful1 at p6_3
    show hiro_camp at p6_2
    show hiro surprised1 at p6_2
    show natsumi_camp at p6_1
    show natsumi talking2 at p6_1
    with move

    voice audio.hunter_v_yoichi5
    hu "Can I pet her, Yoichi?"

    show hiro talking1 at p6_2
    voice audio.hiro_v_hunter3
    hi "C-Careful, Hunter! She might bite you!"

    show yuki whimper at p6_5
    voice audio.yuki_v_whimper1
    y "*lovely whimper*"

    show hunter laugh2 at p6_4
    voice audio.hunter_v_laugh2
    hu "Awww~ She’s really friendly!"

    show yoichi talking1 at p6_3
    voice audio.yoichi_v_happy3
    yi "She is! Except to mean people, of course. So… I‘d be careful if I were you, Torch-head."

    show hiro angry1 at p6_2
    voice audio.hiro_v_hey2
    hi "H-Hey! I’m not mean at all! I’ll prove it to you! "

    show hiro_camp at p6_3
    show hiro smile2 at p6_3
    show hiro_sweat1 at p6_3
    show yoichi_camp at p6_2
    show yoichi talking1 at p6_2
    with move

    hi "S-See…? S-She’s not growling at me…"

    show yuki happy at p6_5
    voice audio.yuki_v_bark2
    y "*playful bark*"

    show hiro_camp at p6_2
    show hiro surprised1 at p6_2
    show yoichi_camp at p6_3
    show yoichi talking1 at p6_3
    hide hiro_sweat1
    voice audio.hiro_v_surprised4b
    hi "G-GAH! That startled me…!" with vpunch

    show natsumi laugh1 at p6_1
    voice audio.natsumi_v_laugh1
    n "Hahaha! I think she wants to play with you, Hiro."

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p6_2
    show hiro2 annoyed3 at p6_2
    voice audio.hiro_v_hmph2
    hi "Hnn… This dog is just as wild as Wolfboy…"

    show hunter laugh1 at p6_4
    voice audio.hunter_v_laugh2
    hu "I think I can get used to Yuki being here~ She’s very friendly to me."

    show hiro2 talking1 at p6_2
    voice audio.hiro_v_conjunction2c
    hi "As long as she doesn’t hurt anyone, I guess she’s good to stay."

    show hiro2 tired1 at p6_2
    voice audio.hiro_v_conjunction2
    hi "Anyway, I’m really tired. I’m gonna head back inside. You guys coming?"

    show keitaro talking1 at p6_6
    voice audio.keitaro_v_agree3
    k "A-Ah, right! It’s already getting late. Maybe we should go inside too, Yoichi?"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p6_3
    show yoichi2 annoyed1 at p6_3
    voice audio.yoichi_v_yeah3
    yi "Yeah, sure. I’ll be right in. I’ll just have to put Yuki inside her new dog house."

    show natsumi talking2 at p6_1
    voice audio.natsumi_v_agree5a
    n "Alright, see you soon, Yoichi!"

    hide natsumi_camp
    hide natsumi talking2
    hide hiro2_camp
    hide hiro2 tired1
    hide hunter_camp
    hide hunter laugh1
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show yoichi2_camp at left3
    show yoichi2 annoyed1 at left3
    show yuki_normal at right3
    show yuki happybark at right3
    with move

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at left3
    show yoichi smile2 at left3
    voice audio.yuki_v_bark1
    y "*bark*"

    voice audio.yoichi_v_compassion2c2
    yi "There we go. Safe and sound! Don’t go making trouble without me around, alright?"
    yi "We just got you back here in the camp. I don’t want them kicking you out again."

    show yuki whimper at right3
    voice audio.yuki_v_whimper1
    y "*whimpers*"

    show yoichi talking2 at left3
    voice audio.yoichi_v_goodbye3
    yi "I’ll get back to you first thing in the morning! "
    yi "Don’t miss me too much, got it Yuki?"

    show yuki happy at right3
    voice audio.yuki_v_bark1
    y "*bark*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day24_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
