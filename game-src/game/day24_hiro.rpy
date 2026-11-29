label day24_hiro:
    $ day = timeline_day24
    $ day_num = "Day 24"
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

    voice audio.hiro_v_shush2a
    hi "Shh! Be quiet, you guys! You’re going to spoil the surprise!"

    voice audio.natsumi_v_hiro1
    n "Wake him up, Hiro!"

    voice audio.hiro_v_ugh1
    hi "I’m trying, but Yoichi keeps moving! I’m gonna fall!"

    voice audio.keitaro_v_mnn1b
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
    voice audio.yoichi_v_hah1
    yi "We’ve got a surprise for you, Frogboy!"

    show hunter angry2 at p5_4
    voice audio.hunter_v_yoichi4
    hu "Yoichi...! You weren’t supposed to say that!"

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p5_3
    show yoichi2 angry2 at p5_3
    voice audio.yoichi_v_whatever1
    yi "Who cares?! Torch-head was too slow!"

    show hiro angry3 at p5_2
    voice audio.hiro_v_ugh2
    hi "You’ve ruined it now, Wolfboy! You were only supposed to have one line!"

    show yoichi2 annoyed2 at p5_3
    voice audio.yoichi_v_annoyed1
    yi "Does it really matter who said it?!"

    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh2
    n "Come on, Yoichi… We've been rehearsing all morning!"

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
    voice audio.hiro_v_conjunction2d
    hi "Well, we were really worried about you after you lost your journal…"
    hi "Even though you were trying to hide it, we could all tell that you were still upset about it yesterday…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hiro smile1 at p5_2
    voice audio.hiro_v_sooo1
    hi "So we thought you’d be happy to see this!"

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

    scene bg_campsiteday with fade
    $ location = location_campsite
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
    voice audio.keitaro_v_agree4b
    k "Yeah, but with the journal I can remember it more clearly! Let’s see, what happened next…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! The next day was the day power went out, so we-"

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
    voice audio.taiga_v_greeting2a
    t "Oh come on, you guys… Don’t be such drama queens."

    show eduard talking3 at p4_3
    voice audio.eduard_v_doubt3
    e "Is this real?! Taiga is hanging out with Keitaro?! I’m shooketh!"

    show taiga talking4 at p4_2
    voice audio.taiga_v_conjunction2c
    t "Well, don’t be so surprised! You’re the ones who smacked some sense into me… "
    t "If it wasn't for you guys, I don't think I would've even talked to Keitaro that night..."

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

    show keitaro2_camp at p5_2
    show keitaro2 normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga talking4 at p5_3
    show eduard_camp at p5_4
    show eduard confident2 at p5_4
    show lee_camp at p5_5
    show lee talking2 at p5_5
    with move

    show hiro_camp at p5_1
    show hiro talking1 at p5_1
    with dissolve

    voice audio.hiro_v_keitaro4
    hi "Keitaro! Bro-Aiden’s waiting for us in the mess hall! We gotta go!"

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh4
    k "Ah, right! I forgot we still have to work on the campaign!"

    show taiga grin1 at p5_3
    voice audio.taiga2_v_laugh2a
    t "Don’t mind us, Keitaro! Please go ahead! I’ll just fill in the blanks for these two."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree5a
    k "A-Alright! Let’s hang out more later then!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_goodbye1
    hi "See ya later, Taiga!"

    hide hiro_camp
    hide hiro talking2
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
    e "You're darn right! The last time we saw you, you were so close to murdering those two, and now you're here laughing with Keitaro?! "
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

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro_camp at left
    show keitaro normal2 at left
    show hiro_camp at center
    show hiro talking1 at center
    show aiden_apron at right
    show aiden normal2 at right
    voice audio.hiro_v_aiden1
    hi "B-Bro-Aiden! I’m so sorry we’re late! We just got caught up in some important stuff!"

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at left
    show keitaro2 worry1 at left
    voice audio.keitaro_v_apology2
    k "We’re really sorry, sir!! We’ll work extra hard to make up for it!"

    hide aiden_apron
    hide aiden normal2
    show aiden2_apron at right
    show aiden2 talking2 at right
    voice audio.aiden_v_relief1
    a "There you two are! I’ll admit I was getting a little nervous! I’ve been baking nonstop!"
    a "It’s alright, though! Gramps stopped by and offered to help ‘til you two showed up!"

    show keitaro2_camp at p4_1
    show keitaro2 worry1 at p4_1
    show hiro_camp at p4_2
    show hiro talking1 at p4_2
    show aiden2_apron at p4_3
    show aiden2 talking2 at p4_3
    with move

    show goro2_camp2 at p4_4
    show goro2 talking4 at p4_4
    with dissolve

    voice audio.goro_v_aiden11
    g "This tenth batch of cookies is ready, Aiden."

    show hiro laugh1 at p4_2
    voice audio.hiro_v_laugh1
    hi "P-Pfft…. Hahahaha!"
    hi "I-I’m sorry...!"

    show hiro laugh3 at p4_2
    voice audio.hiro_v_boastful3a
    hi "B-But that apron.... "
    hi "Y-You kinda look like my grandma, Sir Goro!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p4_1
    show keitaro angry1 at p4_1
    voice audio.keitaro_v_hiro5
    k "H-Hiro!!!"

    show goro2 sigh2 at p4_4
    voice audio.goro_v_sigh3
    g "It was the only one Aiden had available, I’ll have you know."

    hide aiden2_apron
    hide aiden2 talking2
    show aiden_apron at p4_3
    show aiden playful4 at p4_3
    voice audio.aiden_v_scheming2
    a "I think it suits you, Gramps!"

    show goro2 talking8 at p4_4
    voice audio.goro_v_calling1
    g "The only reason I had to help out is because you two were tardy, you know!"

    show goro2 annoyed2 at p4_4
    voice audio.goro_v_cocky2
    g "And stop calling me Gramps! I’m not that old."

    show goro2 sigh1 at p4_4
    voice audio.goro_v_sigh3
    g "*sigh* Anyway, since you two are here, I’ll take my leave and go check on the other activities. "

    show keitaro sad2 at p4_1
    voice audio.keitaro_v_agree3
    k "R-Right! We understand, Sir Goro! We’re sorry we were late!"

    show goro2 talking7 at p4_4
    voice audio.goro_v_agree3b
    g "It’s alright. Mistakes happen."

    show goro2 talking5 at p4_4
    voice audio.goro_v_goodbye1c
    g "Now, if you’ll excuse me."

    hide goro2_camp2
    hide goro2 talking5
    with dissolve

    show keitaro_camp at left
    show keitaro relief1 at left
    show hiro_camp at center
    show hiro laugh3 at center
    show aiden_apron at right
    show aiden playful4 at right
    with move

    voice audio.keitaro_v_relief4
    k "Whew… For a second there, I thought Sir Goro would explode because of Hiro…"

    hide aiden_apron
    hide aiden playful4
    show aiden2_apron at right
    show aiden2 laugh2 at right
    voice audio.aiden_v_laugh1
    a "Haha! I gotta hand it to Gramps, though! He’s been much calmer around the camp lately."
    a "His mood has been much better when he stays involved with you scouts!"

    show aiden2 talking1 at right
    voice audio.aiden_v_conjunction1a
    a "Anyway! We’ve baked 10 batches of cookies so far, and Ms. Yuri gave us some boxes to put them in."
    a "These should all be ready for selling, so we should get started with that right away!"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh3
    k "Oh, right! Ms. Yuri’s group was doing posters and brochures… It was really nice of them to paint some of the boxes for us too!"
    k "I’m super excited to sell these! I bet it’ll be lots of fun~"

    show hiro confused3 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, about that, bro – how are we going to sell these? Are we going to go door to door, or are we gonna set up a booth?"

    show aiden2 thinking5 at right
    voice audio.aiden_v_thinking1
    a "Hmm… both have their ups and downs… A door to door operation gets the word out quicker and brings our product to them!"
    a "But then again, a stable booth is easier to manage!"

    show aiden2 talking1 at right
    voice audio.aiden_v_unsure1
    a "I’m not sure which one we should choose, but for right now let’s bring these boxes outside! It’s too hard to think in this cramped kitchen!"
    a "Could you guys help me carry some of them?"

    show hiro talking1 at center
    voice audio.hiro_v_agree3a
    hi "Ah, sure thing!"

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

    show keitaro_camp at left
    show keitaro relief4 at left
    show hiro_camp at center
    show hiro normal1 at center
    show aiden2_apron at right
    show aiden2 normal1 at right
    voice audio.keitaro_v_relief4
    k "Phew… And I thought the mess hall was hot. Compared to the kitchen, it’s like an icebox in there!"

    show aiden2 grin1 at right
    voice audio.aiden_v_scheming1
    a "Now, you know how hot it really gets in here!"

    show hiro laugh2 at center
    voice audio.hiro_v_laugh2
    hi "Hehe, yeah! It’s no wonder you get butt-naked, bro!"

    show keitaro_camp at p4_1
    show keitaro relief4 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show aiden2_apron at p4_3
    show aiden2 normal1 at p4_3
    with move

    show yoshinori_camp at p4_4
    show yoshinori amazed1 at p4_4
    with dissolve

    voice audio.yoshinori_v_amazed3
    yo "Wow! It smells like a bakery in here!"
    yo "Are the cookies ready?"

    show aiden2 talking2 at p4_3
    voice audio.aiden_v_yoshinori1
    a "Oh hey there, Yoshi! Yup! We just finished another batch of cookies!"
    a "We still have a few batches left to make, but we’re just taking a short break before starting on the next ones!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_surprised4a
    yo "Oh, I see! You boys are working really hard! "

    hide aiden2_apron
    hide aiden2 talking2
    show aiden_apron at p4_3
    show aiden confident5 at p4_3
    voice audio.aiden_v_orderup2
    a "Take a look at the finished product, Yoshi! Have a taste while you’re at it too!"

    show cg_fade at truecenter
    show fx_hiro8 at fx_pos with Dissolve(0.25)
    voice audio.yoshinori_v_amazed3
    yo "Wow, these look fantastic! You’ve made so many different shapes!"
    yo "Mmm! They come in different flavors too! I expected no less from our chef!"

    voice audio.aiden_v_scheming2
    a "Aww, Yoshi you flatter us~"

    hide cg_fade
    hide fx_hiro8
    with dissolve

    show keitaro_camp at p5_1
    show keitaro relief4 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show aiden_apron at p5_3
    show aiden confident5 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori amazed1 at p5_4
    with move

    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with dissolve

    voice audio.yoichi_v_hey1
    yi "Hey, gimme some of that!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "Hands off, Wolfboy! These cookies are for sale!"
    hi "If you want one, you gotta buy it!"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_question1c2
    yi "What?! I don’t have any money!"
    yi "And aren’t friends supposed to share food with each other?!"

    show hiro talking3 at p5_2
    voice audio.hiro_v_hmph2
    hi "These aren’t ours, you idiot. They’re for the camp fundraiser!"
    hi "We can’t just give them out for free!"

    show keitaro laugh3 at p5_1
    voice audio.keitaro_v_laugh4
    k "Hehe, here you go, Yoichi! We have some cookies that got messed up while we were baking them. You can just have these!"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "See, at least one of you is a good friend!"

    hide hiro_camp
    hide hiro talking3
    show hiro2_camp at p5_2
    show hiro2 compassion3 at p5_2
    voice audio.hiro_v_aww1e2
    hi "Aww~ You really are a good dog, aren’t you? Eating our scraps like that!"

    show yoichi pout1 at p5_5
    yi "Mmmghf ggfhhhmm fhhgg!!"

    hide hiro2_camp
    hide hiro2 compassion3
    show hiro_camp at p5_2
    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh1
    hi "Hahahah! At least swallow before you try and make a comeback!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_aiden7
    yo "Ah, Aiden! Yoichi and I will be going to town today to spread the news about the camp."
    yo "I stopped by to see if we could get some snacks for the road!"

    show aiden talking1 at p5_3
    voice audio.aiden_v_surprised2a
    a "Oh, right! I already prepared them for you~"

    show aiden talking5 at p5_3
    voice audio.aiden_v_wait1
    a "Let me go and grab them! Be right back!"

    hide aiden_apron
    hide aiden talking5
    with dissolve

    show keitaro_camp at p4_1
    show keitaro laugh3 at p4_1
    show hiro_camp at p4_2
    show hiro laugh2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show yoichi_camp at p4_4
    show yoichi pout1 at p4_4
    with move

    hide hiro_camp
    hide hiro laugh2
    show hiro2_camp at p4_2
    show hiro2 confused1 at p4_2
    voice audio.hiro_v_sooo3
    hi "So, what are you guys gonna do in town?"

    hide yoichi_camp
    hide yoichi pout1
    show yoichi2_camp at p4_4
    show yoichi2 talking4 at p4_4
    voice audio.yoichi_v_conjunction1d
    yi "Sheriff Brokeback here is gonna have me steal people’s money!"

    show yoshinori angry2 at p4_3
    voice audio.yoshinori_v_yoichi1
    yo "Y-Yoichi! We’ve been over this. We’re not robbing people!"
    yo "We’re going to give them some information about the camp, an open invitation and a small envelope they can use to donate to us!"

    show yoshinori sigh2 at p4_3
    voice audio.yoshinori_v_sigh1
    yo "You already know why we’re doing this as well!"

    show yoichi2 angry3 at p4_4
    voice audio.yoichi_v_whatever3
    yi "Ughhh, whatevvverrrrr! It’s still lame!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_2
    show hiro talking4 at p4_2
    voice audio.hiro_v_hmph1
    hi "Don’t listen to him, Scoutmaster Yoshi! He’s just a killjoy!"

    show keitaro_camp at p5_1
    show keitaro laugh3 at p5_1
    show hiro_camp at p5_2
    show hiro talking4 at p5_2
    show yoshinori_camp at p5_4
    show yoshinori sigh2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 angry3 at p5_5
    with move

    show aiden_apron at p5_3
    show aiden talking1 at p5_3
    with dissolve

    voice audio.aiden_v_orderup1
    a "Here you go, Yoshi! I made your favorite! Baked beans and BBQ chips!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_gratitude2
    yo "Ah, thank you, Aiden! You’re the best!"
    yo "Come on, Yoichi! We have what we need, so let’s get going!"

    hide aiden_apron
    hide aiden talking1
    show aiden2_apron at p5_3
    show aiden2 smile2 at p5_3
    voice audio.aiden_v_goodbye2
    a "See ya, guys. Good luck!"

    show hiro talking1 at p5_2
    voice audio.hiro_v_wait1
    hi "W-Wait!"

    show yoshinori confused3 at p5_4
    voice audio.yoshinori_v_surprised4a
    yo "Oh, what is it Hiro?"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_conjunction2c
    hi "Well… I was just thinking…"

    show hiro2 talking2 at p5_2
    voice audio.hiro_v_thinking1
    hi "Since you guys are going door to door anyway, why not sell some cookies while you’re at it?"

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_thinking3a
    hi "That way you’ll have a product to sell! Then Wolfboy won’t be as embarrassed to ask for money."
    hi "B-But only if you think it’s a good idea…"

    hide yoshinori_camp
    hide yoshinori confused3
    show yoshinori2_camp at p5_4
    show yoshinori2 excited1 at p5_4
    voice audio.yoshinori_v_impressed5b
    yo "Oh, that’s a great idea, Hiro! You’re really using your noodle for this fundraiser!"
    yo "But what will you all do while we’re gone? Weren’t you going to sell cookies too? "

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_2
    show hiro talking1 at p5_2
    voice audio.hiro_v_conjunction2a
    hi "Well, I thought we could set up a booth somewhere! Then we could have two places for people to buy!"
    hi "We’ll sell way more cookies that way!"

    show aiden2 talking1 at p5_3
    voice audio.aiden_v_confused1a
    a "Eh? I didn’t think about that! I guess my little junior chef is an entrepreneur as well."

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused1 at p5_2
    voice audio.hiro_v_question1
    hi "An entre- what?"

    show keitaro laugh1 at p5_1
    voice audio.keitaro_v_laugh4
    k "Sir Aiden means you’re a smart businessman, Hiro!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_2
    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh2
    hi "I only said what Natsumi and Hunter were talking about yesterday! Haha!"

    hide aiden2_apron
    hide aiden2 talking1
    show aiden_apron at p5_3
    show aiden grin1 at p5_3
    voice audio.aiden_v_conjunction1b
    a "Either way, it’s a good call! The more people buy our cookies, the more funds we can raise!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p5_4
    show yoshinori talking3 at p5_4
    voice audio.yoshinori_v_compassion2a
    yo "We’ll be happy to help you sell, Aiden! How much should we charge per box?"

    show aiden thinking1 at p5_3
    voice audio.aiden_v_conjunction2a
    a "Well, each cookie should be about two bucks! And you can sell them the whole box for ten bucks if they really like them."

    show yoshinori grin2 at p5_4
    voice audio.yoshinori_v_rush1
    yo "That sounds reasonable to me! Now come on, Yoichi, let’s carry these boxes!"
    yo "We’ve got some sales to make!"

    hide yoshinori_camp
    hide yoshinori grin2
    with dissolve

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, don’t make it sound like it’s fun… It’s not…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    with dissolve

    show keitaro_camp at left
    show keitaro laugh1 at left
    show hiro_camp at center
    show hiro laugh2 at center
    show aiden_apron at right
    show aiden talking2 at right
    with move

    voice audio.aiden_v_worry3d
    a "Looks like they took everything we’ve made so far!"
    a "Oh, well! Guess we’d better get back in the kitchen, boys!"

    show hiro excited2 at center
    voice audio.hiro_v_celebrate1
    hi "Right! I’m all pumped up to make more cookies today! We’ll have ten more boxes done in no time!"

    scene cg black with fade
    k "{i}Sir Aiden, Hiro and I worked all day to finish more batches of cookies!{/i}"
    k "{i}We made even more than yesterday since Scoutmaster Yoshi and Yoichi were helping us sell them.{/i}"
    k "{i}It was tiring, but I also had lots of fun working with my best friend and the camp chef!{/i}"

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

    play sound ovending
    show keitaro_camp at left
    show keitaro normal1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show aiden2_apron at right
    show aiden2 excited1 at right
    voice audio.aiden_v_satisfied2
    a "There we go! Another set all cooked and ready for decorating~"

    show hiro craving1 at center
    voice audio.hiro_v_mmm2
    hi "Mmm~ Smells so good!"

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed4
    k "I can’t believe how fast Sir Aiden finished baking another set! I’m so excited to start decorating the cookies again!"

    show hiro laugh2 at center
    voice audio.hiro_v_laugh2
    hi "It's a good thing Bro-Aiden has been focused on cooking all day! He’s usually busy with a bunch of random chores!"

    show aiden2 surprised2 at right
    voice audio.aiden_v_surprised2b
    a "Oh crap! Now that you mention it, I just remembered that I promised to fix the lock on the window in the scoutmaster’s office!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh4
    k "You spoke too soon, Hiro."

    show aiden2 thinking2 at right
    voice audio.aiden_v_conjunction5c
    a "Don’t tell anyone, but Yoshi was worried someone tried to break into the camp almost a week ago!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at center
    show hiro2 pout1 at center
    voice audio.hiro_v_doubt1
    hi "O-Oh, really? Huh, w-who could have done that…?"

    hide aiden2_apron
    hide aiden2 thinking2
    show aiden_apron at right
    show aiden talking2 at right
    voice audio.aiden_v_conjunction1b
    a "Anyway, I really need to go and get that fixed before Gramps finds out about it..!"

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at center
    show hiro talking2 at center
    voice audio.hiro_v_agree3a
    hi "Go ahead, bro! You can leave the work here to us!"

    show aiden thinking1 at right
    voice audio.aiden_v_doubt1
    a "Really? You sure you two can handle everything while I’m gone?"

    show keitaro excited1 at left
    voice audio.keitaro_v_yessir1b
    k "Yes, sir! We’ll have these cookies frosted and the kitchen cleaned before you get back!"

    show aiden compassion2 at right
    voice audio.aiden_v_touch1a
    a "Aww, you two are lifesavers! I’ll be back as soon as I can, alright?"

    show hiro talking2 at center
    voice audio.hiro_v_response1
    hi "Sure thing, bro! See you soon!"

    hide aiden_apron
    hide aiden compassion2
    with dissolve

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show hiro_camp at right2
    show hiro talking2 at right2
    with move

    voice audio.keitaro_v_agree5a
    k "Alright, Hiro. I guess we should get started with the frosting!"

    show hiro talking1 at right2
    voice audio.hiro_v_surprised1a
    hi "Oh, let me get my apron on first! I don’t wanna get any frosting on my shirt."

    show keitaro grin1 at left2
    voice audio.keitaro_v_sure1
    k "Oh, sure thing Hiro! I’ll start decorating the frog cookies! "

    hide hiro_camp
    hide hiro talking1
    with dissolve

    show keitaro_camp at center
    show keitaro normal1 at center
    with move

    k "*humming*"

    show keitaro_camp at left2
    show keitaro surprised2 at left2
    with move

    show hiro_apron at right2
    show hiro grin1 at right2
    with moveinright

    voice audio.keitaro_v_hiro5
    k "H-Hiro...! "

    voice audio.keitaro_v_surprised3
    k "What are you wearing?! S-Sir Aiden might see you like this…!"

    show hiro grin1 at right2
    voice audio.hiro_v_compassion2
    hi "It’s alright! This is what we normally wear when we’re working hard in the kitchen! He won’t mind!"
    hi "And besides, nobody really comes here at the kitchen during camp hours except for Bro-Aiden."

    show hiro playful1 at right2
    voice audio.hiro_v_sooo2
    hi "So, I wouldn’t really worry about getting seen."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Hahaha! The longer we stay here, the more you start to seem like Sir Aiden…"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh1
    hi "Haha! It’s not just for show, it keeps me nice and cool in here too!"
    hi "What’s that look on your face for? It’s hot in here, isn’t it~?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "What’s that look on your face for? It’s hot in here, isn’t it~?{fast}"
        "But, but, butt...":
            $ working = True
            $ score_hiro += 2
            hide keitaro_camp
            hide keitaro laugh2
            show keitaro_camp_blush1 at left2
            show keitaro awkward1 at left2
            voice audio.keitaro_v_but2
            k "But, but, butt-"

            hide hiro_apron
            hide hiro laugh1
            show hiro2_apron at right2
            show hiro2 playful2 at right2
            voice audio.hiro_v_question5
            hi "Staring at my butt, huh?"

            hide keitaro_camp_blush1
            hide keitaro awkward1
            show keitaro2_camp_blush1 at left2
            show keitaro2 thinking3 at left2
            voice audio.keitaro_v_thinking3
            k "I..! Uhh…"

            hide hiro2_apron
            hide hiro2 playful2
            show hiro_apron at right2
            show hiro laugh1 at right2
            voice audio.hiro_v_laugh2
            hi "Hehe. You’re really distracted, aren’t you, Keitaro?"

            show hiro playful3 at right2
            voice audio.hiro_v_scheming2
            hi "I’ll let you squeeze it if you want~"

            hide keitaro2_camp_blush1
            hide keitaro2 thinking3
            show keitaro_camp_blush2 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_surprised1c
            k "W-Wahhh!!"
        "It just got a lot hotter.":
            $ working = True
            $ score_hiro += 1
            hide keitaro_camp
            hide keitaro laugh2
            show keitaro_camp_blush1 at left2
            show keitaro sigh2 at left2
            voice audio.keitaro_v_relief3
            k "Whew..! It just got a lot hotter!"

            hide hiro_apron
            hide hiro laugh1
            show hiro2_apron at right2
            show hiro2 playful2 at right2
            voice audio.hiro_v_agree1
            hi "I know, right? I wonder why~"

            show keitaro annoyed1 at left2
            voice audio.keitaro_v_hiro7
            k "H-Hiro…! You’re really getting me distracted…!"
        "*drool*":
            $ working = True
            hide keitaro_camp
            hide keitaro laugh2
            show keitaro2_camp_blush1 at left2
            show keitaro2 awkward1 at left2
            k "*drool*"

            hide hiro_apron
            hide hiro laugh1
            show hiro2_apron at right2
            show hiro2 confused1 at right2
            voice audio.hiro_v_keitaro7
            hi "Helloooo??? Keitaro?"

            hide keitaro2_camp_blush1
            hide keitaro2 awkward1
            show keitaro_camp_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah..!"

            hide hiro2_apron
            hide hiro2 confused1
            show hiro_apron at right2
            show hiro playful3 at right2
            voice audio.hiro_v_scheming2
            hi "Hehe~ watcha lookin at~?"

            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah..! N-Nothing!"
        "Hehe, waifu.":
            $ working = True
            $ score_hiro -= 1
            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh4
            k "Hehe, Hiro looks like a housewife…"

            hide hiro_apron
            hide hiro laugh1
            show hiro2_apron at right2
            show hiro2 confused2 at right2
            voice audio.hiro_v_question3
            hi "Ehh? "

            show keitaro talking2 at left2

            k "T-That was a compliment..!"

    hide keitaro_camp
    hide keitaro_camp_blush2
    hide keitaro_camp_blush1
    hide keitaro talking2
    hide keitaro panic1
    hide keitaro annoyed1
    hide keitaro panic2
    show keitaro2_camp at left2
    show keitaro2 shy1 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway!! Why don’t you start with the raccoon cookies? They’re your favor-"

    hide keitaro2_camp
    hide keitaro2 shy1
    show keitaro_camp at left2
    show keitaro angry1 at left2
    show keitaro_frosting1 at left2
    play sound icingsplat2
    voice audio.keitaro_v_annoyed1
    k "H-Hey! What was that for?"

    hide hiro2_apron
    hide hiro2 confused2
    hide hiro2 playful2
    show hiro_apron at right2
    show hiro playful1 at right2
    voice audio.hiro_v_playful1a
    hi "Oh no! Now you’re all dirty! I guess you really have to change your clothes!"

    voice audio.keitaro_v_panic2
    k "You did that on purpose, Hiro!"

    show keitaro_frosting2 at left2
    with dissolve

    show keitaro playful1 at left2
    hide hiro_apron
    hide hiro playful1
    show hiro2_apron at right2
    show hiro2 playful2 at right2
    play sound icingsplat2

    hi "Oops, my hand slipped."

    show keitaro laugh3 at left2
    voice audio.keitaro_v_laugh8
    k "Two can play at that game!"

    hide hiro2_apron
    hide hiro2 playful2
    show hiro_apron at right2
    show hiro panic1 at right2
    show hiro_frosting1 at right2
    play sound icingsplat2
    voice audio.hiro_v_surprised4b
    hi "W-Wah!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Ahaha, you started it!"

    show hiro playful3 at right2
    voice audio.hiro_v_scheming1
    hi "Ha-ha~! You’re so funny, Keitaro~"

    show keitaro panic2 at left2

    k "W-Wait, Hiro! Enough…!"

    show keitaro angry1 at left2
    show keitaro_frosting3 at left2
    voice audio.keitaro_v_hiro4
    play sound icingsplat2
    k "Knock it off, Hiro! We’re gonna make a huge mess!"
    k "Come on! Give me that ba-"

    show keitaro_camp at center
    show keitaro surprised3 at center
    show keitaro_frosting1 at center
    show keitaro_frosting2 at center
    show keitaro_frosting3 at center
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.keitaro_v_surprised1a
    k "W-Wahhh!"

    show hiro panic2 at right2
    voice audio.hiro_v_keitaro1
    hi "W-Watch out, Keitaro!"

    play sound dishes
    scene cg white with dissolve
    scene sx hiro8_1 with dissolve
    play music autumn_racoon_slow loop
    voice audio.hiro_vsxh8_line1
    hi "O-Oww…."

    voice audio.keitaro_vsxh8_line1
    k "A-Ah...! I’m sorry, Hiro! Are you alright?"

    show sx hiro8_2 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line2
    hi "Aww, Keitaro~ You’re such a klutz!"

    show sx hiro8_3 with Dissolve(0.25)
    voice audio.keitaro_vsxh8_line2
    k "Hey! I wouldn’t have slipped if you hadn’t started squirting frosting all over the floor!"

    voice audio.hiro_vsxh8_line3
    hi "Well, good thing I was able to catch you, huh?"

    show sx hiro8_4 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line4
    hi "Hehehe…"

    voice audio.keitaro_vsxh8_line3
    k "W-What are you staring at me like that for…?"

    voice audio.hiro_vsxh8_line5
    hi "I can’t help it, you just look so cute right now~"

    show sx hiro8_5 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line6
    hi "I’m so lucky to get to have fun with you like this!"

    voice audio.keitaro_vsxh8_line4
    k "E-Eh?! H-Hiro you’re embarrassing me!"

    show sx hiro8_6 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line7
    hi "Aww, your face is even cuter when you blush! And besides, I was just telling you how I feel~"

    voice audio.hiro_vsxh8_line8
    hi "You’re like the perfect guy! Responsible, cute and you have the biggest heart!"

    voice audio.keitaro_vsxh8_line5
    k "H-Hiro, stop it…"

    show sx hiro8_7 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line9
    hi "You may be dense sometimes, but it just shows how innocent you are."

    voice audio.hiro_vsxh8_line10
    hi "That makes you really attractive… I can’t help but fall for you even more…"

    show sx hiro8_8 with Dissolve(0.25)
    voice audio.keitaro_vsxh8_line6
    k "Hiro…"

    voice audio.hiro_vsxh8_line11
    hi "How about you, Keitaro…? What do you think about me?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "How about you, Keitaro…? What do you think about me?{fast}"
        "You're so mature now...":
            $ working = True
            voice audio.keitaro_vsxh8_line7a
            k "You’re so mature now… Thank you for always looking out for me…"
        "You're so cute when you're blushing too...":
            $ working = True
            voice audio.keitaro_vsxh8_line7b
            k "You’re so cute when you’re blushing too…"
        "This side of you is really sexy...":
            $ working = True
            $ score_hiro += 1
            voice audio.keitaro_vsxh8_line7c
            k "This side of you is really sexy…"
        "All I know is I'm happy when I'm with you...":
            $ working = True
            $ score_hiro += 2
            show sx hiro8_9 with Dissolve(0.25)
            voice audio.keitaro_vsxh8_line7d
            k "All I know is I’m happy when I’m with you…"
    show sx hiro8_10 with Dissolve(0.25)
    voice audio.keitaro_vsxh8_line8
    k "Mmm…!"
    k "{i}(Hiro's lips were soft and warm, just like before... But somehow this was different.){/i}"

    show sx hiro8_11 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line12
    hi "Mmhh…"
    k "{i}(Neither of us were hesitating - we both knew what we wanted and how we felt.){/i}"
    k "{i}(With our lips locked like this... It just felt so right.){/i}"

    show sx hiro8_12 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line13
    hi "Ahh… I missed the taste of those sweet lips of yours~"

    voice audio.hiro_vsxh8_line14
    hi "You know, Keitaro… I- "

    show sx hiro8_13 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line15
    hi "Mmmf!"
    k "{i}(Hiro's eyes widened with surprise as I kissed him back, this time with more passion.){/i}"

    show sx hiro8_14 with Dissolve(0.25)
    voice audio.keitaro_vsxh8_line9
    k "Haaa…!"
    k "{i}(I could taste the sweetness of the frosting as my tongue caressed the inside of his mouth...){/i}"

    show sx hiro8_15 with Dissolve(0.25)
    voice audio.hiro_vsxh8_line16
    hi "Aaah…"
    k "{i}(It only took Hiro a moment to recover and he was kissing me back, his own tongue vigorously pressed against mine.){/i}"
    k "{i}(My feelings for Hiro started to overwhelm me, and I continued to kiss him even harder, getting lost in the moment...){/i}"

    show sx hiro8_16 with Dissolve(0.25)
    k "{i}(Suddenly, Hiro pulled back, and the two of us began to catch our breath.){/i}"

    voice audio.keitaro_vsxh8_line10
    k "H-Hiro... Why did you stop...?"

    voice audio.hiro_vsxh8_line17
    hi "Keitaro... I want you."

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Keitaro... I want you.{fast}"
        "We'll get caught here.":
            $ working = True
            $ score_hiro -= 1
            voice audio.keitaro_vsxh8_line11a1
            k "As much as I want too... we really need to clean this up..."

            voice audio.hiro_vsxh8_line18a1
            hi "W-What...?"

            voice audio.keitaro_vsxh8_line11a2
            k "Sir Aiden could be back any minute now... I don't want us to get caught..."

            voice audio.hiro_vsxh8_line18a2
            hi "B-But, Keitaro..! We can't just stop in the middle like that..!"

            show sx hiro8_17 with Dissolve(0.25)
            voice audio.hiro_vsxh8_line18a3
            hi "Please...?"
            k "{i}(Hiro's face is too cute when he begs like that... I really can't resist him...){/i}"

            voice audio.keitaro_vsxh8_line11a3
            k "O-Okay, but let's be quick... "
        "We're all messy and sticky.":
            $ working = True
            $ score_hiro -= 1
            voice audio.keitaro_vsxh8_line11b1
            k "We’re all messy and sticky… We should clean up…"

            voice audio.hiro_vsxh8_line18a1
            hi "W-What...?"

            voice audio.keitaro_vsxh8_line11a2
            k "Sir Aiden could be back any minute now... I don't want us to get caught..."

            voice audio.hiro_vsxh8_line18a2
            hi "B-But, Keitaro..! We can't just stop in the middle like that..!"

            show sx hiro8_17 with Dissolve(0.25)
            voice audio.hiro_vsxh8_line18a3
            hi "Please...?"
            k "{i}(Hiro's face is too cute when he begs like that... I really can't resist him...){/i}"

            voice audio.keitaro_vsxh8_line11a3
            k "O-Okay, but let's be quick... "
        "Let's do it.":
            $ working = True
            $ score_hiro += 1
            voice audio.keitaro_vsxh8_line11c1
            k "Let's do it, Hiro."

            show sx hiro8_18 with Dissolve(0.25)
            voice audio.hiro_vsxh8_line18c1
            hi "K-Keitaro...! Y-You're so straightforward today!"

            voice audio.keitaro_vsxh8_line11c2
            k "I-I can't help it... You've turned me on so much."

            voice audio.keitaro_vsxh8_line11c3
            k "Please, Hiro?"

            voice audio.hiro_vsxh8_line18c2
            hi "Okay! You don't have to tell me twice~"
        "I want you too.":
            $ working = True
            $ score_hiro += 2
            voice audio.keitaro_vsxh8_line11d1
            k "I want you too, Hiro."

            voice audio.keitaro_vsxh8_line11d2
            k "Please, let’s do it right now."

            show sx hiro8_18 with Dissolve(0.25)

            hi "I’m ready, Keitaro."

            voice audio.hiro_vsxh8_line18d2
            hi "Do whatever you want with me~"


    $ foreplay_bg = "kitchen"
    $ character = "Hiro"
    $ char1 = "Keitaro"
    $ char2 = "Hiro"
    $ label_afterforeplay = "afterforeplay_day24_hiro"
    $ foreplay_costume_char1 = "apron"
    $ foreplay_costume_char2 = "apron"
    jump foreplay

label afterforeplay_day24_hiro:

    hide screen foreplay_options
    hide screen text_screen
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    if minigame_success == True:
        scene cg black with fade
        k "{i}We kept fondling and teasing each other, our bodies sticky from the frosting spread all over the floor. {/i}"
        k "{i}Before I could stop myself, I had lifted Hiro on top of the counter, serving him up like a plate of dessert…{/i}"

        jump day24_hiro_9
    else:

        jump day24_hiro_aftersx

label day24_hiro_aftersx:
    if minigame_success == True:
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

        show hiro_apron at right2
        show hiro relief3 at right2
        show keitaro_camp at left2
        show keitaro compassion1 at left2
        voice audio.hiro_v_relief4
        hi "Fwaaah~ That was so nice… You’re getting good at this, Keitaro~"

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh4
        k "Ehehe… you look like you really enjoyed yourself!"

        show hiro talking2 at right2
        voice audio.hiro_v_agree2b
        hi "Of course! I’m ready to go again, too! What do you say?"

        show keitaro talking2 at left2
        voice audio.keitaro_v_hiro4
        k "H-Hiro! We can’t! We’ve already made a huge mess…"
    else:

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

        show hiro_apron at right2
        show hiro relief3 at right2
        show keitaro_camp at left2
        show keitaro compassion1 at left2

    show keitaro laugh1 at left2
    k "We’re lucky Sir Aiden didn’t come back while we were doing that!"

    show hiro laugh2 at right2
    voice audio.hiro_v_laugh1
    hi "Haha, you’re right! I guess we’d better clean up!"
    hi "We still have to decorate the cookies too!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! Right! I almost forgot… I hope we didn’t waste all the frosting!"

    hide hiro_apron
    hide hiro laugh2
    show hiro2_apron at right2
    show hiro2 playful2 at right2
    voice audio.hiro_v_scheming1
    hi "Well, I’ll clean myself up a little bit and then start with the frosting. Why don’t you start mopping up the floor and cleaning up the counter, Keitaro?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Sure thing, Hiro! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_kitchen_sunset with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show keitaro2_camp at left2
    show keitaro2 tired1 at left2
    show hiro2_camp at right2
    show hiro2 tired1 at right2
    voice audio.keitaro_v_relief3
    k "Whew… I’m beat!"

    voice audio.hiro_v_relief5
    hi "Me too… But at least we got this place cleaned up before Bro got back."

    hide keitaro2_camp
    hide keitaro2 tired1
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_agree1
    k "Yeah… And the cookies are done too! You worked so fast with that frosting, Hiro!"

    hide hiro2_camp
    hide hiro2 tired1
    show hiro_camp at right2
    show hiro playful2 at right2
    voice audio.hiro_v_agree2e
    hi "Of course! I did get a huge energy boost a while ago!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Ehehe, me too! Though I wonder where Sir Aiden is… It’s odd that he’s been gone all day."

    hide hiro_camp
    hide hiro playful2
    show hiro2_camp at right2
    show hiro2 confused2 at right2
    voice audio.hiro_v_agree4f
    hi "Yeah, that’s true. I wouldn’t think fixing a window would take so long."

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "I guess he had some other chores to do as well? He’s usually really busy, so maybe he went to do them on the way back."

    show hiro2 talking1 at right2
    voice audio.hiro_v_agree3a
    hi "Oh, well. We can just leave the cookies here for the night. They’re all done and ready to sell this week!"
    hi "Let’s go back to our cabin and get a shower! I still feel all sticky from that frosting!"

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
    play music warm_touch loop

    show keitaro_sleep at left2
    show keitaro relief1 at left2
    show hiro_sleep at right2
    show hiro normal1 at right2
    voice audio.keitaro_v_relief5a
    k "Fwaahh… That was such a nice bath… I feel so sleepy now, though."

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "Hehe, you kept nodding off in the shower! I had to keep poking you to wake you up!"
    hi "Besides, we didn't even notice it's already dark out! No wonder you're tired."

    hide keitaro_sleep
    hide keitaro relief1
    show keitaro2_sleep at left2
    show keitaro2 talking3 at left2
    voice audio.keitaro_v_agree4b
    k "Yeah, I’m a little disappointed that we didn’t get to start selling cookies for today, though. "
    k "I thought for sure we’d go and set up a booth today."

    hide hiro_sleep
    hide hiro laugh1
    show hiro2_sleep at right2
    show hiro2 talking1 at right2
    voice audio.hiro_v_conjunction2c
    hi "Oh, well. It can’t be helped – Yoichi and Scoutmaster Yoshi stopped us from doing that."
    hi "I wonder how their door to door excursion went… Hopefully they sold all the cookies."

    show keitaro2_sleep at p5_4
    show keitaro2 talking3 at p5_4
    show hiro2_sleep at p5_5
    show hiro2 talking1 at p5_5
    with move

    show natsumi_sleep at p5_1
    show natsumi normal2 at p5_1
    show hunter_sleep at p5_2
    show hunter smile2 at p5_2
    show yoichi_sleep at p5_3
    show yoichi relief4 at p5_3
    with dissolve

    voice audio.yoichi_v_sigh2
    yi "Oh thank God, I can finally relax… I just wanna pass out!"

    show natsumi smile1 at p5_1
    voice audio.natsumi_v_greeting2
    n "Hello, Keitaro and Hiro! We’re back!"

    hide keitaro2_sleep
    hide keitaro2 talking3
    show keitaro_sleep at p5_4
    show keitaro talking1 at p5_4
    voice audio.keitaro_v_greeting2
    k "Welcome back, everyone! How were your activities?"

    hide natsumi_sleep
    hide natsumi smile1
    show natsumi2_sleep at p5_1
    show natsumi2 tired1 at p5_1
    voice audio.natsumi_v_relief2
    n "I spent the whole day filming for the advertising video with Lee and Seto."
    n "Lee is really picky about what a scene looks like, so we had to do quite a few takes before we got it right…"

    hide natsumi2_sleep
    hide natsumi2 tired1
    show natsumi_sleep at p5_1
    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_laugh1
    n "Luckily everything is done now, and Seto is doing the final edits to upload it tomorrow!"

    show hunter sigh2 at p5_2
    voice audio.hunter_v_sigh1
    hu "Eduard can be just as tough, I’ve realized. Once he finally agreed on a design for the posters, he wanted to inspect every copy I made…"
    hu "If there was even one tiny mistake, he would make me throw it out and start over…"

    hide hunter_sleep
    hide hunter sigh2
    show hunter2_sleep at p5_2
    show hunter2 sad3 at p5_2

    hu "My hand is so numb from all the revisions I had to make…"

    hide yoichi_sleep
    hide yoichi relief4
    show yoichi2_sleep at p5_3
    show yoichi2 angry1 at p5_3
    voice audio.yoichi_v_annoyed1
    yi "Pssh! That’s nothing! Try going around town all day selling cookies and begging for money!"
    yi "We had to deal with so many obnoxious people – this one old lady wouldn’t stop pinching my cheeks!"

    show keitaro compassion1 at p5_4
    voice audio.keitaro_v_aww2
    k "Aww, she probably liked you, Yoichi!"

    show hiro2 confused1 at p5_5
    voice audio.hiro_v_thinking3a
    hi "That reminds me… How did the cookies sell? Do you have any leftover boxes?"

    hide yoichi2_sleep
    hide yoichi2 angry1
    show yoichi_sleep at p5_3
    show yoichi confident3 at p5_3
    voice audio.yoichi_v_hah2
    yi "HA! No way! We ran out of boxes by the first three houses! People were freaking obsessed with them."
    yi "I had to spend all day just looking at them and watching people eat them… It was torture!"

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_oh4
    k "Oh, that’s great to hear! I’m glad everyone liked the cookies."

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_5
    show hiro laugh2 at p5_5
    voice audio.hiro_v_laugh2
    hi "We have tons more made to sell too. Are you and Scoutmaster Yoshi going back out again tomorrow?"

    hide yoichi_sleep
    hide yoichi confident3
    show yoichi2_sleep at p5_3
    show yoichi2 annoyed1 at p5_3
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, probably. Sheriff Brokeback told me to grab some more cookies from you guys for tomorrow…"
    yi "You’d better gimme some more of the rejects tomorrow too, otherwise I might end up eating all the boxes myself!"

    show hiro angry3 at p5_5
    voice audio.hiro_v_hmph2
    hi "No way, Wolfboy! You have to pay us if you’re gonna eat them!"

    show natsumi laugh2 at p5_1
    voice audio.natsumi_v_laugh1
    n "Haha! Hiro is so responsible! And he makes such delicious cookies! He’s like the perfect housewife."

    hide hiro_sleep
    hide hiro angry3
    show hiro2_sleep at p5_5
    show hiro2 compassion3 at p5_5
    voice audio.hiro_v_sad3
    hi "Aww, you guys. Bro-Aiden is the talented one! Keitaro and I just helped him make the cookies after all."

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_disagree2
    k "Don’t say that, Hiro~ The cookies are your recipe. And you did most of the work today!"

    hide hiro2_sleep
    hide hiro2 compassion3
    show hiro_sleep at p5_5
    show hiro talking2 at p5_5
    voice audio.hiro_v_agree4c
    hi "True! But you were a really big help too! You gave me lots of motivation to work, you know~"

    show keitaro shy2 at p5_4
    voice audio.keitaro_v_hiro5
    k "H-Hiro!"

    show yoichi2 angry3 at p5_3
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, I’m too tired for both of your lovey-dovey crap. I’m going to sleep."

    hide yoichi2_sleep
    hide yoichi2 angry3
    with dissolve

    show natsumi_sleep at p4_1
    show natsumi laugh1 at p4_1
    show hunter2_sleep at p4_2
    show hunter2 normal2 at p4_2
    show keitaro_sleep at p4_3
    show keitaro shy2 at p4_3
    show hiro_sleep at p4_4
    show hiro talking2 at p4_4
    with move

    voice audio.natsumi_v_laugh2
    n "Hehe, I guess we should all get ready for bed. We’ll have another busy day tomorrow."

    hide hunter2_sleep
    hide hunter2 normal2
    show hunter_sleep at p4_2
    show hunter sad6 at p4_2
    voice audio.hunter_v_agree1a
    hu "Yeah… I don’t know if I can even hold my toothbrush tonight…"

    show natsumi laugh2 at p4_1
    voice audio.natsumi_v_comeon1
    n "Haha! Come on, Hunter. I’ll help you get ready for bed."

    show hiro talking1 at p4_4
    voice audio.hiro_v_laugh2
    hi "Hehe! Goodnight, guys!"

    hide natsumi_sleep
    hide natsumi laugh2
    hide hunter_sleep
    hide hunter sad6
    with dissolve

    show keitaro_sleep at left2
    show keitaro shy2 at left2
    show hiro_sleep at right2
    show hiro talking1 at right2
    with move

    hide keitaro_sleep
    hide keitaro shy2
    show keitaro2_sleep at left2
    show keitaro2 tired1 at left2
    voice audio.keitaro_v_yawn1c
    k "*yawn* I guess we should get some sleep too, Hiro."

    show hiro talking1 at right2
    voice audio.hiro_v_agree3a
    hi "Ah, you’re right! We might start selling the cookies by tomorrow!"

    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_agree1
    k "Yeah, I’m kinda nervous and excited at the same time. "

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at right2
    show hiro2 talking2 at right2
    voice audio.hiro_v_conjunction5
    hi "Either way, we should get to bed so we can wake up earlier than usual!"

    hide keitaro2_sleep
    hide keitaro2 awkward2
    show keitaro_sleep at left2
    show keitaro grin1 at left2
    voice audio.keitaro_v_greeting6a
    k "Right. Good night, Hiro!"

    show hiro2_sleep at right2
    show hiro2 laugh1 at right2

    hi "Good night, Keitaro~!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day25_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
