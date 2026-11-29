label day23_hunter:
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

    voice audio.hiro_v_hey4
    hi "Guys, I can’t see… Is he awake yet?"

    voice audio.hunter_v_doubt2
    hu "Umm… Maybe we shouldn’t be so loud. We don’t wanna spoil the surprise. "

    voice audio.yoichi_v_rush1
    yi "Just wake him up already, Twinkerbell!"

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
    yi "Who cares?! You were too slow, Twinkerbell!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "You’ve ruined it now, Wolfboy! You were only supposed to have one line!"

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p5_3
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
    voice audio.hiro_v_surprised1a
    hi "Oh, right! Go on and tell him, Hunter!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_conjunction4b1
    hu "Well, we were really worried about you after you lost your journal…"
    hu "Even though you were trying to hide it yesterday, we could all tell that you were still upset about it…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hunter smile1 at p5_4
    voice audio.hunter_v_soo1a3
    hu "So, we all thought you’d be happy to see this!"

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
    voice audio.keitaro_v_agree4a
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

    show keitaro2_camp at p5_2
    show keitaro2 normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga talking4 at p5_3
    show eduard_camp at p5_4
    show eduard confident2 at p5_4
    show lee_camp at p5_5
    show lee talking2 at p5_5
    with move

    show hunter_camp_cap at p5_1
    show hunter talking1 at p5_1
    with dissolve

    voice audio.hunter_v_keitaro1
    hu "Keitaro! Ms. Yuri wants us to go to the office for the activity! Are you ready to go?"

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

    hide hunter_camp_cap
    hide hunter talking1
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

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show goro_camp at p4_1
    show goro normal1 at p4_1
    show yuri_camp at p4_2
    show yuri normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro talking1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter normal2 at p4_4
    voice audio.keitaro_v_greeting5a
    k "Good morning, Ms. Yuri! "

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "O-Oh, and good morning to you as well, Sir Goro!"

    show yuri talking1 at p4_2
    voice audio.yuri_v_greeting1
    yu "Hello, boys! Is everything alright? I just happened to notice you two are moving a little later than usual this morning."

    show hunter worry1 at p4_4
    voice audio.hunter_v_yuri5
    hu "Oh. We’re sorry, Ms. Yuri… We just had something to take care of earlier."

    show keitaro panic2 at p4_3
    voice audio.keitaro_v_aah2
    k "A-Ah, yes! But we’re ready to work now!"

    show yuri laugh2 at p4_2
    voice audio.yuri_v_giggle2
    yu "Haha, it’s alright~ You boys must have been tired from yesterday."

    show yuri talking3 at p4_2
    voice audio.yuri_v_conjunction2
    yu "Anyway, I showed my dad and Yoshi the sketches you two drew…"
    yu "And we’ve all chosen one of your drafts for Camp Buddy’s official poster! "

    show yuri talking1 at p4_2
    voice audio.yuri_v_conjunction6c1
    yu "I’ve already transferred that particular sketch digitally. Pretty soon, it’ll be all ready for printing!"

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_1
    show goro2 talking3 at p4_1
    voice audio.goro_v_compliment1
    g "Yuri here spent all night fixing this poster up. But I have to say, you both did a great job as well."
    g "I never thought we could have a poster so well made by one of Camp Buddy’s very own scouts. I’m sure this will draw many new campers, just like we need! "

    show goro2 grin2 at p4_1
    voice audio.goro_v_encourage1
    g "Great work, Mr. Springfield and Mr. Nagame."

    show hunter smile1 at p4_4
    voice audio.hunter_v_yessir1b
    hu "It’s our pleasure, sir! "

    show yuri talking5 at p4_2
    voice audio.yuri_v_conjunction2
    yu "By the way, my father would also like to request something else from you two."

    show goro2 surprised2 at p4_1
    voice audio.goro_v_surprised5
    g "Ah, right…!"

    show goro2 shy3 at p4_1
    voice audio.goro_v_conjunction4c
    g "Well, if it’s not too much trouble… I was wondering if you two could make a hand-drawn version of this poster for me. "
    g "Something like an 'original copy' of it, at least. I would definitely love to see it hanging in this office along with all the camp’s other mementos."

    show yuri thinking1 at p4_2
    voice audio.yuri_v_thinking1
    yu "And since my dad also wants it poster-sized but digitally untouched, he was also hoping you boys could make it on the proper canvas."

    show goro2 talking4 at p4_1
    voice audio.goro_v_conjunction1d
    g "I know it may be a bit imposing of me to ask for this… but I can at least cover your printing task while you two are busy with my request."

    show goro2 talking5 at p4_1
    voice audio.goro_v_hunter1d
    g "What do you say, Hunter? Do you think you’re up for this job?"

    show hunter surprised1 at p4_4
    voice audio.hunter_v_surprised1
    hu "Oh! It would be such an honor to see my work hanging in the office, Sir Goro! "

    hide hunter_camp_cap
    hide hunter surprised1
    show hunter2_camp_cap at p4_4
    show hunter2 thinking1 at p4_4
    voice audio.hunter_v_suspicious2
    hu "Although… I don’t think I have any poster paint to make it… I didn’t bring any with me."

    show yuri talking1 at p4_2
    voice audio.yuri_v_surprised1b
    yu "Oh, that’s not a problem, Hunter! I have some leftover paint somewhere in the supply closet!"
    yu "I’ll need a bit of time to look for it, though~ Last time I checked, it was buried pretty far into the rest of the storage. "

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yuri4
    k "I can help you look for it, Ms. Yuri! "

    show yuri talking1 at p4_2
    voice audio.yuri_v_agree3b3
    yu "Wonderful~! Hunter dear, while you wait for us, you can go back to your cabin and start the layout and initial sketch on your canvas!"

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at p4_4
    show hunter smile1 at p4_4
    voice audio.hunter_v_agree2b
    hu "Ah, yes, Ms. Yuri…! That’ll make things faster! "
    hu "Are you sure it’s okay with you guys, though? I can also help look for the paint. "

    show keitaro grin1 at p4_3
    voice audio.keitaro_v_compassion10
    k "It’s alright, Hunter! You can just start preparing at the cabin like Ms. Yuri said, and I’ll catch up with you as soon as I can with the paint! "

    show hunter smile2 at p4_4
    voice audio.hunter_v_agree2a
    hu "Okay, Keitaro. See you soon!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_shed_day with fade
    $ location = location_shed
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro2_camp at left2
    show keitaro2 normal1 at left2
    show yuri_camp at right2
    show yuri talking1 at right2
    voice audio.yuri_v_hereyougo2
    yu "There we go! That’s all the colors – do you think this will be enough?"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… I’m not really sure, Ms. Yuri."
    k "But I know someone as talented as Hunter will be able to do great work with these for sure~! "

    show yuri compassion1 at right2
    voice audio.yuri_v_compassion1a
    yu "Aww, you two really are the cutest~ Did something special happen today?"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left2
    show keitaro compassion1 at left2
    voice audio.keitaro_v_well1
    k "Well, Hunter and everyone else did do something really nice for me this morning, so I feel really happy!"

    show yuri talking3 at right2
    voice audio.yuri_v_thinking1
    yu "And I’ve heard from Hunter that you and Mr. Akatora are finally getting along too! "

    hide keitaro_camp
    hide keitaro compassion1
    show keitaro2_camp at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "Ah... well… about that…"

    show yuri smile2 at right2
    voice audio.yuri_v_giggle2
    yu "Hihi~! No need to explain the details, Mr. Nagame! I’m just glad to know that things between you two have gotten better after all that’s happened!"
    yu "To be honest, I’ve been quite concerned about Mr. Akatora since my father dealt with him… but it seems I had nothing to worry about in the end!"

    show yuri talking3 at right2
    voice audio.yuri_v_conjunction5a
    yu "If Mr. Springfield was able to help you two put your differences aside, I guess I'll have to thank him later!"

    show keitaro2 talking1 at left2
    voice audio.keitaro_v_well1
    k "W-Well, it wasn't just Hunter... Everyone worked hard to make sure I was happy. "
    k "Taiga’s changed so much too. I know none of it would have been possible if it weren’t for him either. "

    show keitaro2 smile1 at left2
    voice audio.keitaro_v_laugh4
    k "I really appreciate everything that Hunter’s been doing for me... He's really been looking out for me every time I needed the help... "
    k "When I was upset after what happened at the beach, and when I was sad yesterday, he did everything he could to make me feel better..."

    hide keitaro2_camp
    hide keitaro2 smile1
    show keitaro_camp at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_conjunction2a
    k "And even today, he worked with everyone just to make sure I didn’t have anything to be sad about anymore."

    show yuri surprised1 at right2
    voice audio.yuri_v_surprised1b
    yu "Oh~ So it sounds like Mr. Springfield has really been taking care of you! That's a bit of a twist, isn't it? "

    hide keitaro_camp
    hide keitaro laugh1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised7
    k "E-Eh? What do you mean, Ms. Yuri?"

    show yuri talking3 at right2
    voice audio.yuri_v_thinking1
    yu "Think about it, dear! When you first came to the camp, Hunter didn't interact with anyone, and you had to talk him out of his shell. "
    yu "I could tell that, for the first few weeks, you were taking care of him and helping him whenever you could. But now it seems like he's doing the same for you! "

    show yuri talking2 at right2
    voice audio.yuri_v_conjunction5d1
    yu "Two weeks ago, who would have guessed that you two would be looking out for each other this much~? "

    show keitaro2 worry2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah..."

    show yuri smile2 at right2
    voice audio.yuri_v_giggle1
    yu "It really does sound like you’ve been appreciating Hunter more and more lately! But you shouldn't let that go unheard~"
    yu "You know he's been taking care of you, so why not spoil him a little in return? "

    show keitaro2 thinking1 at left2
    k "{i}(Ms. Yuri does have a point... Maybe I should do something for Hunter...){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Ms. Yuri does have a point... Maybe I should do something for Hunter...){fast}{/i}"
        "Something he can laugh at!":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I know! I’ll do something to make him smile! "

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "I bet I can come up with a really good joke to tell him!"

            show yuri tired2 at right2
            yu "*facepalm*"

            show yuri talking2 at right2
            voice audio.yuri_v_keitaro6
            yu "Keitaro, come on. You can’t seriously think a joke is an appropriate gift for a lover, do you?"

            hide keitaro_camp
            hide keitaro smile2
            show keitaro2_camp at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh?! Lover?!"
        "Something he can enjoy!":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I know! I’ll do something fun with him! "

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "I can partner up with him for our next activity!"

            show yuri tired2 at right2
            yu "*facepalm*"

            show yuri talking2 at right2
            voice audio.yuri_v_keitaro6
            yu "Keitaro, come on. You can’t seriously think a camp activity is an appropriate gift for a lover, do you?"

            hide keitaro_camp
            hide keitaro smile2
            show keitaro2_camp at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh?! Lover?!"
        "Something sexy!":
            $ working = True
            $ score_hunter += 1
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro grin1 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I know! I’ll do something sexy for him!"

            hide yuri_camp
            hide yuri smile2
            show yuri2_camp at right2
            show yuri2 fangirl14 at right2
            voice audio.yuri_v_kyaa2
            yu "KYAHHH! YES!! YES!!!"

            hide keitaro_camp
            hide keitaro grin1
            show keitaro2_camp at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_denial4
            k "N-No, I meant-"

            show yuri2 fangirl2 at right2
            voice audio.yuri_v_disagree4a4
            yu "No! Don’t take it back! It’s only natural for lovers to do something sexy for the other from time to time!!"

            show keitaro2 worry2 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh?! Lovers?!"
        "Something romantic!":
            $ working = True
            $ score_hunter += 2
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I know! I’ll do something romantic for him!"
            k "Though, I’m not really sure how to be romantic in the first place…"

            hide yuri_camp
            hide yuri smile2
            show yuri2_camp at right2
            show yuri2 fangirl14 at right2
            voice audio.yuri_v_kyaa2
            yu "KYAHHH! That’s what I wanted to hear, Mr. Nagame!"
            yu "You just leave it to your dear scoutmaster!"

            show yuri2 fangirl13 at right2
            voice audio.yuri_v_giggle2
            yu "I’ve read through thousands of romantic scenarios that would leave the sweetest taste in your mouth."
            yu "Soon, you’ll be impressing and seducing your lover in ways you couldn’t even imagine! "

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh?! Lovers?!"

    hide yuri2_camp
    hide yuri2 fangirl13
    hide yuri2 fangirl2
    show yuri_camp at right2
    show yuri talking1 at right2
    voice audio.yuri_v_agree1a
    yu "That’s right! You and Mr. Springfield are obviously the cutest couple in the camp! And the best part is, this time it’s real!"
    yu "Seeing your pairing come to life is so different from the ones in my head! The way you and dear, sweet Hunter interact is just so… KYAHHH!"

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_doubt1
    k "Y-You really think Hunter and I are like… a couple?"

    hide yuri_camp
    hide yuri talking1
    show yuri2_camp at right2
    show yuri2 fangirl4 at right2
    voice audio.yuri_v_toocute1
    yu "OF COURSE! Haven’t you been listening to me?! The way you talk to each other, the way you look at each other, it’s so obvious!!" with vpunch
    yu "Now, let’s talk about that surprise! You’re going to have to do your best to please him in ways only lovers can!"

    show yuri2 fangirl5 at right2
    voice audio.yuri_v_heavybreathing3
    yu "Which fantasy do you prefer? Bondage? Do you guys use toys? Maybe you guys like candlewax?!"
    yu "I’ve got hundreds of scenarios for you to try!!"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "U-Umm… I can think of something on my own..!"

    show yuri2 fangirl2 at right2
    voice audio.yuri_v_takenaway5
    yu "NO! You can’t just leave me hanging like this! Tell me what you’re planning!"

    show yuri2 jizz3 at right2
    voice audio.yuri_v_telldetails1
    yu "Give me all the juicy details!"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_apology2
    k "I’m sorry, Ms. Yuri! But I’ve gotta go – Hunter’s probably waiting on me."
    k "T-Thanks again for the paint!"

    hide keitaro2_camp
    hide keitaro2 worry1
    with dissolve

    show yuri2 fangirl2 at right2
    voice audio.yuri_v_takenaway5
    yu "Noooooo! I won’t forget about this, Keitaro! I still want my answer!!!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}As usual, Ms. Yuri was being… well, Ms. Yuri. Though I’d guessed I was pretty used to it by now. {/i}"
    k "{i}She did mention something that made me think… Were Hunter and I really that much like lovers?{/i}"
    k "{i}I know we both said we liked each other… and I can admit, I might have been feeling something more…{/i}"
    k "{i}I can’t think about that right now – I have to focus on helping Hunter!{/i}"
    k "{i}Maybe I should do something nice for him like Ms. Yuri said…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show hunter_camp_cap at right2
    show hunter normal1 at right2
    voice audio.keitaro_v_hunter2
    k "Hey, Hunter! I got the paint!"

    show hunter smile1 at right2
    voice audio.hunter_v_greeting1
    hu "Welcome back, Keitaro! And wow! So many different colors!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Hehe, we weren’t sure which ones you’d need, so I thought I should just bring them all…"

    show hunter worry1 at right2
    voice audio.hunter_v_apology6a6
    hu "A-Ah, I’m really sorry, Keitaro!"
    hu "I should’ve told you which colors I needed so you wouldn’t have had to carry them all! "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, it’s not that bad, really~ I kinda needed the exercise in the first place."

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, how are things coming along here?"

    show hunter talking1 at right2
    voice audio.hunter_v_surprised2
    hu "Oh, I’ve actually just finished inking the sketch while you were getting the supplies."

    show keitaro confused1 at left2
    voice audio.keitaro_v_question3
    k "Oh? Inking?"

    show hunter thinking2 at right2
    voice audio.hunter_v_conjunction2c
    hu "Ah, it’s the process right after sketching where I finalize all the drawn lines. I usually use a special pen for it."
    hu "And once the inking is done, all that’s left are the colors!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, so that means we’re actually going to start painting today, Hunter? "

    show hunter talking2 at right2
    voice audio.hunter_v_conjunction4a2
    hu "Well, if you want you can go ahead and start painting some of the parts I’ve finished. "

    show keitaro confused3 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? Are you sure, Hunter? I don’t wanna ruin your progress. "

    show hunter smile1 at right2
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Keitaro. I’ll guide you as we go along!"
    hu "The colors will be mostly uniform, I think. So, it won’t be too difficult."

    show hunter thinking2 at right2
    voice audio.hunter_v_thinking1
    hu "Just think of this like a page in a coloring book!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Ah! Okay! So, where should I start…?"

    show hunter_camp_cap at right3
    show hunter talking2 at right3
    with move

    voice audio.hunter_v_keitaro2
    hu "Try right down here… You can start putting some of this green onto the trees!"

    show keitaro normal1 at left2
    voice audio.keitaro_v_thinking2
    k "Okay... Umm... Let's see..."

    show hunter smile1 at right3
    voice audio.hunter_v_amazed2
    hu "You’re doing great! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_gratitude3a
    k "Thanks, Hunter!"

    show hunter laugh2 at right3
    voice audio.hunter_v_laugh1
    hu "Haha, painting feels relaxing, doesn’t it, Keitaro? "

    show keitaro smile2 at left2
    voice audio.keitaro_v_agree4b
    k "Ah, haha, yeah. I guess it does, Hunter."

    show hunter smile2 at right3
    voice audio.hunter_v_laugh2
    hu "You know, I always feel the same way when I'm around you. This is just like when we were watching the stars in the fields or that time when we were chilling at the beach."

    show keitaro surprised1 at left2
    show keitaro_sweat1 at left2
    k "{i}(The fields...? The beach...?){/i}"
    k "{i}(Is he talking about what we did in those places…?){/i}"

    show hunter talking2 at right3
    voice audio.hunter_v_keitaro2
    hu "Keitaro? Are you okay? You suddenly spaced out..."

    show keitaro awkward1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! I'm fine! Sorry..."
    k "W-What did you mean by that time we were chilling at the beach, anyway Hunter?"

    show hunter surprised2 at right3
    voice audio.hunter_v_surprised2
    hu "Oh, I was talking about the hammock! It was a really great time, wasn’t it?"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_isee1
    k "I-I see..."

    hide keitaro_camp
    hide keitaro thinking2
    hide keitaro_sweat1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    show keitaro_sweat2 at left2
    k "{i}(So he was thinking about when we did ‘it’ back then!){/i}"
    k "{i}(It's been so long since we last did it too... I can’t help but think about when we can do it again…){/i}"

    show keitaro2 thinking3 at left2
    k "{i}(Well, Ms. Yuri did tell me that it’s only normal to think of doing something like this for Hunter, considering how close we are to each other.){/i}"

    show hunter talking1 at right3
    voice audio.hunter_v_conjunction1b1
    hu "Anyway, Keitaro! I’ll be guiding you on shading and adding highlights to the base colors! That’ll really make them pop!"

    show keitaro2 playful1 at left2
    k "{i}(Ahh… Hunter’s so close… He smells so nice…){/i}"

    show hunter smile2 at right3
    voice audio.hunter_v_thinking1
    hu "Slowly stroke it this way, and…"

    k "{i}(And he’s guiding my hand with his!){/i}"
    hide keitaro2_camp
    hide keitaro2 thinking1
    hide keitaro_sweat2
    show keitaro2_camp_blush1 at left2
    show keitaro2 worry2 at left2
    k "{i}(Ah…! I can’t concentrate...!){/i}"

    hide keitaro2_camp_blush1
    hide keitaro2 worry2
    show keitaro_camp at left2
    show keitaro panic1 at left2
    show hunter_camp_cap at right2
    show hunter surprised1 at right2
    show hunter_paint1 at right2

    voice audio.keitaro_v_surprised1b
    k "G-Gah! " with vpunch


    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_apology2
    k "I-I’m really sorry! L-Let me get that for you!"

    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    with move

    show keitaro2_camp at left2
    show keitaro2 worry1 at left2
    with move

    show hunter smile1 at right2
    voice audio.hunter_v_compassion1b
    hu "It’s okay, Keitaro—"

    show hunter shy2 at right2
    hu "..."

    show keitaro_paint4 at left2
    show keitaro_paint5 at left2
    with dissolve
    hu "And now you have paint on your hands too…"

    show keitaro_paint6 at left2
    with dissolve

    show keitaro2 worry2 at left2
    voice audio.keitaro_v_surprised6
    k "I-I do…? "

    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "Now, you have it on your face, Keitaro!"

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_surprised1d
    k "W-Wah…?"

    show hunter laugh2 at right2
    voice audio.hunter_v_laugh2
    hu "Haha, is something the matter with you today, Keitaro? You seem so flustered."

    show keitaro2 laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Hehe… sorry about that."

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh1
    hu "Don’t worry, haha. I get like that all the time too! "

    show keitaro2 smile1 at left2
    voice audio.keitaro_v_laugh4
    k "I’ve made such a mess, though."

    show hunter smile1 at right2
    voice audio.hunter_v_compassion1b
    hu "It’s alright! It’s water-based paint, anyway. Water will wash it off really easily."

    show hunter laugh2 at right2
    voice audio.hunter_v_keitaro2
    hu "H-Here! To make you feel better, I’ll put some on my face too~! "

    show hunter_paint2 at right2
    with dissolve

    show hunter laugh1 at right2
    voice audio.hunter_v_laugh2
    hu "See? Now, we match~ "

    hide keitaro2_camp
    hide keitaro2 smile1
    hide keitaro_paint4
    hide keitaro_paint5
    hide keitaro_paint6
    show keitaro_camp at left2
    show keitaro angry1 at left2
    show keitaro_paint1 at left2
    show keitaro_paint2 at left2
    show keitaro_paint3 at left2
    voice audio.keitaro_v_hey1
    k "Hey, no fair! Yours is a little smaller compared to mine!"


    show keitaro_camp at left3
    show keitaro angry1 at left3
    show keitaro_paint1 at left3
    show keitaro_paint2 at left3
    show keitaro_paint3 at left3
    show hunter_camp_cap at right3
    show hunter compassion5 at right3
    show hunter_paint1 at right3
    show hunter_paint2 at right3
    show hunter_paint3 at right3
    with move

    voice audio.hunter_v_surprised3e
    hu "W-Wah! K-Keitaro, that tickles!"

    show keitaro talking2 at left3
    voice audio.keitaro_v_oh3
    k "Oh, I didn’t know you were ticklish, Hunter!"

    hide keitaro_camp
    hide keitaro talking2
    hide keitaro_paint1
    hide keitaro_paint2
    hide keitaro paint3
    show keitaro_camp_blush1 at left3
    show keitaro normal1 at left3
    show keitaro_paint1 at left3
    show keitaro_paint2 at left3
    show keitaro_paint3 at left3
    k "{i}(Oh my god. Hunter is so cute whenever he’s giggling like this…! It makes me want to—){/i}"

    hide keitaro_camp_blush1
    hide keitaro normal1
    hide keitaro_paint1
    hide keitaro_paint2
    hide keitaro paint3
    show keitaro_camp at left3
    show keitaro laugh1 at left3
    show keitaro_paint1 at left3
    show keitaro_paint2 at left3
    show keitaro_paint3 at left3
    voice audio.keitaro_v_laugh2
    k "Haha! Take this, Hunter!"

    show keitaro_camp at right3
    show keitaro laugh1 at right3
    show keitaro_paint1 at right3
    show keitaro_paint2 at right3
    show keitaro_paint3 at right3
    with move

    show keitaro_camp at left3
    show keitaro laugh1 at left3
    show keitaro_paint1 at left3
    show keitaro_paint2 at left3
    show keitaro_paint3 at left3
    with move

    show hunter laugh3 at right3
    voice audio.hunter_v_laugh3
    hu "Hahaha! K-Keitaro! S-Stop! "
    hu "I-I can't b-breathe! Hahaha! "

    show keitaro playful1 at left3
    voice audio.keitaro_v_scheming1b
    k "Hehe, you can't win here, Hunter! I've got--"

    show keitaro_camp at left2
    show keitaro panic2 at left2
    show keitaro_paint1 at left2
    show keitaro_paint2 at left2
    show keitaro_paint3 at left2
    voice audio.keitaro_v_surprised1d
    k "Wah!" with vpunch

    show hunter laugh1 at right3
    voice audio.hunter_v_laugh1
    hu "Hehe, yep! You're not the only one with a brush!"
    hu "Let me see if you're ticklish too!"

    show keitaro_camp at left3
    show keitaro grin1 at left3
    show keitaro_paint1 at left3
    show keitaro_paint2 at left3
    show keitaro_paint3 at left3
    with move

    voice audio.keitaro_v_disagree1
    k "Oh no, you don't! I'm the one in charge here!"

    show keitaro playful1 at left3
    k "{i}(This is the perfect chance…!){/i}"

    show hunter talking1 at right3
    voice audio.hunter_v_wait2
    hu "H-Hey, Keitaro…! W-Wait—"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound fallingbody
    scene cg black with vpunch
    k "{i}I playfully pinned Hunter's body to the cabin floor, slightly opening his shirt and shorts.{/i}"
    k "{i}If I didn’t take this chance, who knows how long I would have to wait to do something 'fun' again with Hunter?{/i}"

    scene sx hunter8_1 with dissolve
    play music opposites_attract loop
    voice audio.hunter_vsxu8_line1
    hu "Wah! K-Keitaro, why did you strip me?"

    voice audio.keitaro_vsxu8_line1
    k "It’s alright, Hunter. Just relax~!"

    voice audio.keitaro_vsxu8_line2
    k "You know, it has been a while since we last did ‘it’ together…"

    voice audio.keitaro_vsxu8_line3
    k "And because you’ve been teaching me so much about art the past few days, I want to show you what I’ve learned!"

    voice audio.hunter_vsxu8_line2
    hu "W-What do you mean, Keitaro…?"

    voice audio.keitaro_vsxu8_line4
    k "Hehe, you’ll see, Hunter~ I have a special treat for you!"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Hehe, you’ll see, Hunter~ I have a special treat for you!{fast}"
        "Footsies!":
            $ working = True
            show sx hunter8a_1 with Dissolve(0.25)
            voice audio.keitaro_vsxu8_line4a1
            k "Maybe I should start down here with your feet~"

            show sx hunter8a_2 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a1
            hu "Hahaha, Keitaro! That tickles!"

            voice audio.keitaro_vsxu8_line4a2
            k "Hehe, and I’m just getting started~!"

            show sx hunter8a_3 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a2
            hu "Wahahaha…!! S-Stop- hahaha!!"

            voice audio.keitaro_vsxu8_line4a3
            k "Hehe, but why? I’m not finished with my art yet~!"

            voice audio.hunter_vsxu8_line2a3
            hu "Haha! If you keep doing that I’ll-"

            show sx hunter8a_4 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a4
            hu "Haaa… Keitaro…"

            voice audio.keitaro_vsxu8_line4a4
            k "Oh~ Something’s bulging down here already?"

            voice audio.hunter_vsxu8_line2a5
            hu "Ahh… I didn’t know, Keitaro… I swear…"

            voice audio.keitaro_vsxu8_line4a5
            k "Well, I did~ I knew you liked being tickled, Hunter~!"

            voice audio.keitaro_vsxu8_line4a6
            k "I can keep going if you want~"

            voice audio.hunter_vsxu8_line2a6
            hu "A-Ah… O-Okay, I guess…?"

            show sx hunter8a_5 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a7
            hu "Khh-hehehe…!!"
        "Time for some erotic art!":
            $ working = True
            voice audio.keitaro_vsxu8_line4b1
            k "Oh, I think I should start with this little bulge right here~"

            show sx hunter8b_1 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2b1
            hu "A-Ah… K-Keitaro! That tickles-"

            voice audio.keitaro_vsxu8_line4a2
            k "Hehe, and I’m just getting started~!"

            show sx hunter8b_2 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2b2
            hu "*gasp* Ahhh… Ahhh…."
            k "{i}(Just from the sound of his voice, I could tell that Hunter was getting really turned on from having me play with his crotch like this…){/i}"

            show sx hunter8b_3 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a4
            hu "Haaa… Keitaro…"

            voice audio.keitaro_vsxu8_line4b2
            k "Hehe, it seems like I’m doing a really good job ‘painting’ so far~"

            voice audio.keitaro_vsxu8_line4b3
            k "Do you want me to keep going, Hunter~?"

            voice audio.hunter_vsxu8_line3b3
            hu "Y-Yes… Please, Keitaro…"

            show sx hunter8b_4 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line3b4
            hu "A-Ahhh…"
        "Get ready for body paint!":
            $ working = True
            voice audio.keitaro_vsxu8_line4c1
            k "I guess I should start my art right here in the middle then!"

            show sx hunter8c_1 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a1
            hu "Hahaha, Keitaro! That tickles!"

            voice audio.keitaro_vsxu8_line4a2
            k "Hehe, and I’m just getting started~!"

            show sx hunter8c_2 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a2
            hu "Wahahaha…!! S-Stop- hahaha!!"

            voice audio.keitaro_vsxu8_line4a3
            k "Hehe, but why? I’m not finished with my art yet~!"

            voice audio.hunter_vsxu8_line2a3
            hu "Haha! If you keep doing that I’ll-"

            show sx hunter8c_3 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a4
            hu "Haaa… Keitaro…"

            voice audio.keitaro_vsxu8_line4a4
            k "Oh~ Something’s bulging down here already?"

            voice audio.hunter_vsxu8_line2a5
            hu "Ahh… I didn’t know, Keitaro… I swear…"

            voice audio.keitaro_vsxu8_line4a5
            k "Well, I did~ I knew you liked being tickled, Hunter~!"

            voice audio.keitaro_vsxu8_line4a6
            k "I can keep going if you want~"

            voice audio.hunter_vsxu8_line2a6
            hu "A-Ah… O-Okay, I guess…?"

            show sx hunter8c_4 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a7
            hu "Khh-hehehe…!!"
        "Take a dip on the nips!":
            $ working = True
            voice audio.keitaro_vsxu8_line4d1
            k "How about I start on this spot up here…?"

            show sx hunter8d_1 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2b1
            hu "A-Ah… K-Keitaro! That tickles-"

            voice audio.keitaro_vsxu8_line4a2
            k "Hehe, and I’m just getting started~!"

            show sx hunter8d_2 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2b2
            hu "*gasp* Ahhh… Ahhh…."
            k "{i}(Just from the sound of his voice, I could tell that Hunter was getting really turned on from having me play with his nipple like this…){/i}"

            show sx hunter8d_3 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line2a4
            hu "Haaa… Keitaro…"

            voice audio.keitaro_vsxu8_line4b2
            k "Hehe, it seems like I’m doing a really good job ‘painting’ so far~"

            voice audio.keitaro_vsxu8_line4b3
            k "Do you want me to keep going, Hunter~?"

            voice audio.hunter_vsxu8_line3b3
            hu "Y-Yes… Please, Keitaro…"

            show sx hunter8d_4 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line3b4
            hu "A-Ahhh…"

    k "{i}(Wow… This is really different… I never expected Hunter to like it this much!){/i}"
    k "{i}(The way his body is reacting is something I’ve never seen before. Who knew Hunter had a thing for this?){/i}"
    k "{i}(His boner keeps twitching in his underwear too…. Maybe I should-){/i}"

    show sx hunter8e_1 with Dissolve(0.25)
    k "{i}(I pulled down Hunter’s underwear a little only to see his erection pop out. His dick was so cute yet hard and twitching at the same time…){/i}"
    voice audio.keitaro_vsxu8_line5a
    k "Hehe… Let’s see how the brush feels over here, Hunter~"

    show sx hunter8e_2 with Dissolve(0.25)
    voice audio.hunter_vsxu8_line3
    hu "Haaahh... Ahhh…"
    k "{i}(His dick was reacting to even the slightest stroke I made onto his shaft.){/i}"
    k "{i}(Teasing Hunter like this, I couldn’t help but get turned on myself.){/i}"

    show sx hunter8e_3 with Dissolve(0.25)
    voice audio.hunter_vsxu8_line4
    hu "Haaa… Keitaro… P-Please…"
    k "{i}(Hunter’s moans started to sound more desperate… At this point, he wanted me to-){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Hunter’s moans started to sound more desperate… At this point, he wanted me to-){/i}{fast}"
        "Go back to tickling.":
            $ working = True
            $ score_hunter -= 1
            show sx hunter8e_4 with Dissolve(0.25)
            voice audio.keitaro_vsxu8_line5a1
            k "Not yet, Hunter! I’m not done playing with you~"

            voice audio.hunter_vsxu8_line4a1
            hu "K-Keitaro, what are you gonna-"

            show sx hunter8e_5 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4a2
            hu "Wahahaha!! K-Keitaro! Hahaha!!"

            show sx hunter8e_6 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4a3
            hu "Hahaha! S-Stop, K-Keitaro…! Haha, I can’t-"

            voice audio.keitaro_vsxu8_line5a2
            k "W-Whoops! Did I go too far?"

            show sx hunter8e_7 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4a4
            hu "Y-Yeah, kinda… It was too much…"

            voice audio.keitaro_vsxu8_line5a3
            k "Aww… Your dick got soft too…"

            voice audio.hunter_vsxu8_line4a5
            hu "S-Sorry, Keitaro… I guess I’m just a little too ticklish…"

            voice audio.keitaro_vsxu8_line5a4
            k "It’s alright, Hunter~ Don’t worry about it!"

            voice audio.keitaro_vsxu8_line5a5
            k "We’ll get you cleaned up and then get back to work!"

            jump day23_aftersxhunter
        "Keep playing.":
            $ working = True
            $ score_hunter += 1
            voice audio.keitaro_vsxu8_line5b1
            k "You want me to keep playing, right? Let me brush you a little more~"

            show sx hunter8e_8 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4b1
            hu "W-Wahh… K-Keitaro…"
            k "{i}(Hunter’s dick is starting to leak… He must be close!){/i}"

            voice audio.keitaro_vsxu8_line5b2
            k "Don’t hold back, Hunter~ I wanna see you cum!"

            show sx hunter8e_9 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4b2
            hu "A-Ahhh..!"

            voice audio.keitaro_vsxu8_line5b3
            k "Whoa, there’s so much~!"

            show sx hunter8e_10 with Dissolve(0.25)
            voice audio.keitaro_vsxu8_line5b4
            k "Hehe… Looks like my painting turned out great, huh?"

            voice audio.hunter_vsxu8_line4b3
            hu "Haa… Haa…"

            voice audio.keitaro_vsxu8_line5b5
            k "Aww, you’re still a bit out of it~"

            voice audio.keitaro_vsxu8_line5b6
            k "Come on. I’ll help you get cleaned up~"

            jump day23_aftersxhunter
        "Give him the D.":
            $ working = True
            $ score_hunter += 2
            voice audio.keitaro_vsxu8_line5c1
            k "I know something you might find more fun than this brush, Hunter~"

            show sx hunter8e_11 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4c1
            hu "Hehe, I-I think I know where you’re going with this, Keitaro~"
            k "{i}(I think all that teasing is really making Hunter play along and talk naughty like this… I don’t think I can hold back anymore…!){/i}"

            voice audio.keitaro_vsxu8_line5c2
            k "Why don’t we take our play time up a notch, Hunter?"

            voice audio.hunter_vsxu8_line4c2
            hu "I’d love that, Keitaro…"
        "Paint the room white.":
            $ working = True
            $ score_hunter += 2
            voice audio.keitaro_vsxu8_line5d1
            k "Let’s paint the room white, Hunter~"

            show sx hunter8e_11 with Dissolve(0.25)
            voice audio.hunter_vsxu8_line4c1
            hu "Hehe, I-I think I know where you’re going with this, Keitaro~"
            k "{i}(I think all that teasing is really making Hunter play along and talk naughty like this… I don’t think I can hold back anymore…!){/i}"

            voice audio.keitaro_vsxu8_line5c2
            k "Why don’t we take our play time up a notch, Hunter?"

            voice audio.hunter_vsxu8_line4c2
            hu "I’d love that, Keitaro…"

    scene cg black with fade
    k "{i}Stripping Hunter of his clothes, I began to touch him all over, making him shiver and moan.{/i}"
    k "{i}I could feel his hands groping me all over as well. We were getting even more turned on than before…{/i}"


    $ foreplay_bg = "cabin"
    $ character = "Hunter"
    $ char1 = "Keitaro"
    $ char2 = "Hunter"
    $ label_afterforeplay = "afterforeplay_day23_hunter"
    $ foreplay_costume_char1 = "paint"
    $ foreplay_costume_char2 = "paint"
    jump foreplay

    label afterforeplay_day23_hunter:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

        if minigame_success == True:
            scene cg black with fade
            k "{i}I couldn’t take it anymore. Grabbing Hunter by the legs, I gently pulled him until his bare butt was just underneath my dick…{/i}"
            scene cg black with fade
            jump day23_hunter_9
        else:

            jump day23_aftersxhunter

    label day23_aftersxhunter:

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (1.0, hard=True)

        scene bg_cabin_day with fade
        $ location = location_cabin
        show screen location
        show screen timeline
        show screen quick_menu
        play music warm_touch loop
        play bgsound birds loop

        show keitaro_camp at left2
        show keitaro normal1 at left2
        show hunter_camp_cap at right2
        show keitaro_paint1 at left2
        show keitaro_paint2 at left2
        show keitaro_paint3 at left2
        show hunter_paint1 at right2
        show hunter_paint2 at right2
        show hunter_paint3 at right2
        show hunter laugh1 at right2
        voice audio.hunter_v_laugh1
        hu "I didn’t think we could make this much mess…"

        show keitaro compassion3 at left2
        voice audio.keitaro_v_agree4d
        k "Yeah… There's paint all over the floor… "

        show hunter smile2 at right2
        voice audio.hunter_v_laugh2
        hu "Luckily, we can just wash it all off with a sponge and some soap."
        hu "We should finish up the poster as soon as we get everything cleaned up too… "

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh1
        k "Haha, I can’t believe we actually ended up painting on each other instead of the canvas. "

        show hunter talking2 at right2
        voice audio.hunter_v_keitaro2
        hu "But just one more thing, Keitaro…"

        show hunter_camp_cap at left3
        show hunter_paint1 at left3
        show hunter_paint2 at left3
        show hunter_paint3 at left3
        show hunter smile1 at left3
        with move

        hu "*kisses Keitaro's cheek*"

        show hunter_camp_cap at right2
        show hunter_paint1 at right2
        show hunter_paint2 at right2
        show hunter_paint3 at right2
        show hunter smile2 at right2
        with move

        hide hunter_camp_cap
        hide hunter_paint1
        hide hunter_paint2
        hide hunter_paint3
        hide hunter smile1
        show hunter_camp_cap_blush1 at right2
        show hunter_paint1 at right2
        show hunter_paint2 at right2
        show hunter_paint3 at right2
        show hunter smile2 at right2
        hide keitaro_camp
        hide keitaro_paint1
        hide keitaro_paint2
        hide keitaro_paint3
        hide keitaro laugh1
        show keitaro_camp_blush1 at left2
        show keitaro_paint1 at left2
        show keitaro_paint2 at left2
        show keitaro_paint3 at left2
        show keitaro compassion1 at left2
        voice audio.hunter_v_laugh2
        hu "Thanks for making my whole day so fun!"

        show keitaro compassion3 at left2
        voice audio.keitaro_v_hunter3c
        k "I had a ton of fun too, Hunter…! I feel embarrassed making you do that with me so suddenly, though."

        show hunter compassion3 at right2
        voice audio.hunter_v_compassion1b
        hu "Don’t worry, Keitaro… I really liked it."
        hu "I’m just so comfortable being around you now. I wouldn’t mind doing anything as long as it’s with you…"

        show keitaro compassion3 at left2
        voice audio.keitaro_v_aww1
        k "Aww, Hunter! I feel so lucky that you’re as into everything we do as I am!"

        show hunter smile2 at right2
        voice audio.hunter_v_laugh2
        hu "Hehe…"

        show keitaro talking1 at left2
        voice audio.keitaro_v_rush1
        k "Now, come on. Let’s get this all tidied up, and then I’ll scrub you clean!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}I couldn’t believe Hunter and I just did that to each other. I never expected him to play along like that.{/i}"
        k "{i}After our long bath, Hunter and I finished the poster and headed straight to the office to show our work to the scoutmasters.{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ time_transition_day_to_sunset()

        scene bg_office_sunset with fade
        $ location = location_office
        show screen location
        show screen timeline
        show screen quick_menu
        play music fireside loop

        show yuri_camp at p4_1
        show yuri normal1 at p4_1
        show goro_camp at p4_2
        show goro normal1 at p4_2
        show hunter_camp_cap at p4_3
        show hunter normal1 at p4_3
        show keitaro_camp at p4_4
        show keitaro talking1 at p4_4
        voice audio.keitaro_v_goro2
        k "Sir Goro! Ms. Yuri! We’re done with the poster!"

        hide goro_camp
        hide goro normal1
        show goro2_camp at p4_2
        show goro2 talking6 at p4_2
        voice audio.goro_v_impressed2c
        g "Impressive, I didn't expect it to be finished so quickly!"

        show yuri talking1 at p4_1
        voice audio.yuri_v_conjunction6c1
        yu "Me too! We’re not even done printing yet."

        show hunter smile2 at p4_3
        voice audio.hunter_v_laugh2
        hu "Here! Please take a look at it!"

        show cg_fade at truecenter
        show fx_hunter8 at fx_pos with Dissolve(0.25)

        voice audio.goro_v_impressed1b
        g "Oh my, this is outstanding, indeed! I love the way your colors blend in with the way you've inked the lines, Hunter! "

        voice audio.yuri_v_surprised2a
        yu "Oh, wow! It really did turn out beautifully!!"

        voice audio.goro_v_laugh4
        g "This must definitely be framed as a staple of Camp Buddy’s image! "
        g "You really outdid yourself this time, Mr. Springfield! This painting is an honest work after your own brilliant heart~"
        g "The first ever poster for Camp Buddy made by a Camp Buddy scout!"

        voice audio.hunter_v_conjunction4b1
        hu "Keitaro helped me out a lot! Especially with the painting! He’s a really fast learner!"

        voice audio.keitaro_v_laugh1
        k "Haha! Honestly, I think Hunter really is just a good teacher!"

        voice audio.goro_v_compliment1
        g "Good job, you two! I’ll make sure to put your names right under this masterpiece’s frame! "

        hide cg_fade
        hide fx_hunter8
        with dissolve

        show yuri talking2 at p4_1
        voice audio.yuri_v_goro2
        yu "Oh, speaking of talent, Dad~! Isn't there something we want to tell our aspiring artist?"

        show hunter confused2 at p4_3
        hu "...?"

        show yuri relief2 at p4_1
        voice audio.yuri_v_hunter5a
        yu "You see, I’ve spoken to my dad about our little talk yesterday, Hunter!"

        show hunter surprised1 at p4_3
        voice audio.hunter_v_surprised1
        hu "O-Oh, Ms. Yuri! Don’t tell me you’re talking about the… "

        show goro2 talking2 at p4_2
        voice audio.goro_v_conjunction4b
        g "There’s nothing to be embarrassed about. I understand what you’re going through."
        g "And, as your scoutmasters, we’re here to provide guidance and help you out as much as we can! "

        show goro2 confident2 at p4_2
        g "That’s why we’ve prepared something that will give your passion the boost it needs. "

        show goro2_camp at center
        show goro2 talking3 at center
        with move

        voice audio.goro_v_hunter1d
        g "Mr. Springfield, I would like you to have this…"

        hide hunter_camp_cap
        hide hunter surprised1
        show hunter2_camp_cap at p4_3
        show hunter2 surprised1 at p4_3
        voice audio.hunter_v_surprised1
        hu "T-This is…"

        show goro2_camp at p4_2
        show goro2 confident6 at p4_2
        with move

        voice audio.goro_v_agree6
        g "A printed application form for the art school I enrolled Yuri in years before."

        show hunter2 compassion3 at p4_3
        voice audio.hunter_v_goro1c1
        hu "S-Sir Goro… H-How…?"

        show goro2 talking6 at p4_2
        voice audio.goro_v_surprised1
        g "Oh, it was fairly easy, really… The main reason I enrolled my daughter in that art establishment was because I had connections with the director of the school."
        g "Yuri told me about your dilemma, and I told myself I would help you achieve your dream."

        show goro2 talking3 at p4_2
        voice audio.goro_v_conjunction4b
        g "So, I gave my old friend a call - showed him the brochure and sketch of the poster you created…"
        g "And he said you’re more than qualified to enroll!"

        show goro2 talking6 at p4_2
        voice audio.goro_v_conjunction3c
        g "Luckily, there are still a few slots available. All you have to do is to fill up this application form, and you’re one step away from becoming an official student of the arts!"

        show hunter2 worry2 at p4_3
        voice audio.hunter_v_amazed3
        hu "I-I don’t know what to say…"

        show keitaro amazed2 at p4_4
        voice audio.keitaro_v_amazed2
        k "Wow! Hunter, this is awesome news! You’re already one step closer to your dreams!"

        show yuri laugh2 at p4_1
        voice audio.yuri_v_giggle2
        yu "This is exactly how I pictured Hunter would react!"

        show goro2 talking5 at p4_2
        voice audio.goro_v_conjunction1a
        g "Of course, this is all without considering what your parents’ opinions are regarding this matter. "
        g "I think it’s best that we convince your parents that you are indeed meant to enter this kind of institution. "

        show goro2 talking2 at p4_2
        voice audio.goro_v_conjunction2a
        g "However, there’s no one else here who will be able do that except for you."

        show hunter2 thinking1 at p4_3
        voice audio.hunter_v_doubt2
        hu "Umm…"

        show goro2 talking2 at p4_2
        voice audio.goro_v_conjunction4c
        g "I’m not pressuring you to fill this up immediately, of course. Please take the time to persuade your parents first."
        g "The telephone is always available for family matters, alright?"

        show hunter2 compassion3 at p4_3
        voice audio.hunter_v_goro1e2
        hu "S-Sir Goro…"

        hide hunter2_camp_cap
        hide hunter2 compassion3
        show hunter_camp_cap at p4_3
        show hunter laugh1 at p4_3
        voice audio.hunter_v_gratitude2
        hu "T-Thank you so much!"

        show goro2 laugh1 at p4_2
        voice audio.goro_v_laugh2
        g "Like I said, I know talent when I see it, Mr. Springfield! And anyone can see your passion for art is inspiring as well."

        show hunter_camp_cap at right2
        show hunter excited1 at right2
        with move

        voice audio.hunter_v_keitaro1
        hu "Keitaro! I’m so excited! I’m really going to an art school! Ohh! This is so exciting!" with vpunch

        show keitaro laugh1 at p4_4
        voice audio.keitaro_v_laugh1
        k "Haha, calm down, Hunter! You have to get your parents’ consent first…"
        k "But with how much you’ve improved here, I’m sure they’ll agree!"

        show hunter excited1 at right2
        voice audio.hunter_v_surprised1
        hu "Oh! I think they really will…! "

        show hunter_camp_cap at p4_3
        show hunter compassion5 at p4_3
        with move

        voice audio.hunter_v_gratitude4
        hu "Thank you very much again, Sir Goro! This is one of the greatest things anyone has ever done for me!"

        show goro2 normal4 at p4_2
        voice audio.goro_v_thinking2a
        g "It’s the least I could do after you created such a beautiful piece for me."

        show hunter surprised2 at p4_3
        voice audio.hunter_v_surprised2
        hu "Oh, right! Please let me help out with the printing too! "

        show goro2 laugh2 at p4_2
        voice audio.goro_v_laugh2
        g "Hehe! Still determined to assist us, I see! That’s the motivation I look for in my scouts! "

        show yuri smile2 at p4_1
        voice audio.yuri_v_giggle2
        yu "Aww~ You made Hunter really happy, Dad! I’m starting to see the old super-responsible scoutmaster in you again! "

        show goro2 talking3 at p4_2
        voice audio.goro_v_yuri2
        g "Save the compliments for later, Yuri! For now, let’s get back to work."

        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        scene cg black with fade
        k "{i}I was really proud to hear Hunter open up more to Ms. Yuri about his situation.{/i}"
        $ renpy.pause (1.0, hard=True)
        k "{i}After we finished printing the posters, Hunter couldn’t stop thanking Ms. Yuri and Mr. Goro for what they did.{/i}"
        k "{i}By the end of the day, the scoutmasters were exhausted from all the work and asked us to take the rest of the day off…{/i}"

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
        play music time_to_get_some_rest loop

        show hunter_sleep at p5_1
        show hunter normal1 at p5_1
        show keitaro_sleep at p5_2
        show keitaro normal1 at p5_2
        show natsumi_camp at p5_3
        show natsumi talking1 at p5_3
        show yoichi_camp at p5_4
        show yoichi normal2 at p5_4
        show hiro_camp at p5_5
        show hiro normal1 at p5_5
        voice audio.natsumi_v_greeting1
        n "Hello, everyone! We’re back from our activities!"

        show keitaro talking2 at p5_2
        voice audio.keitaro_v_oh3
        k "Oh hi, guys! "

        show hunter talking1 at p5_1
        voice audio.hunter_v_greeting1
        hu "Welcome back!"

        show natsumi relief5 at p5_3
        voice audio.natsumi_v_relief2
        n "We just got back from our campaign activities. Today was quite a long day, wasn’t it?"

        hide hiro_camp
        hide hiro normal1
        show hiro2_camp at p5_5
        show hiro2 talking2 at p5_5
        voice audio.hiro_v_agree1
        hi "You bet! Yesterday was nothing compared to what Bro-Aiden and I had to go through in the kitchen today!"

        hide yoichi_camp
        hide yoichi normal2
        show yoichi2_camp at p5_4
        show yoichi2 playful1 at p5_4
        voice audio.yoichi_v_hah1
        yi "Heh. Look at these two just chilling over here. Bet they had it easy."

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_agree3a
        n "Oh yeah! You two seem to be in quite a good mood. Anything interesting happen today?"

        show keitaro talking1 at p5_2
        voice audio.keitaro_v_agree2
        k "Oh, yes! Hunter, do you want to tell them about it?"

        show yoichi2 playful3 at p5_4
        voice audio.yoichi_v_question1c3
        yi "What? We already know you two are getting married! Tell us something we don’t know. "

        show keitaro panic2 at p5_2
        voice audio.keitaro_v_denial7c2
        k "W-What?! N-No! It’s nothing like that, Yoichi!"

        show hunter laugh1 at p5_1
        voice audio.hunter_v_conjunction2c
        hu "I’m going to an art school!"

        hide hiro2_camp
        hide hiro2 talking2
        show hiro_camp at p5_5
        show hiro talking1 at p5_5
        voice audio.hiro_v_doubt2
        hi "Whoa! The real deal?!"

        show hunter talking4 at p5_1
        voice audio.hunter_v_agree5c2
        hu "Yes! Sir Goro even gave me this application form for it! "
        hu "Luckily, he also happens to know the director of the school who told him I was more than qualified to enroll when he saw some of my pieces."

        hide yoichi2_camp
        hide yoichi2 playful3
        show yoichi_camp at p5_4
        show yoichi surprised1 at p5_4
        voice audio.yoichi_v_what3
        yi "What?! That old man is actually helping someone out here at camp?!"

        show keitaro thinking2 at p5_2
        voice audio.keitaro_v_thinking1
        k "I believe it was Sir Goro's way of returning the favor after Hunter painted the official Camp Buddy poster he requested."

        hide natsumi_camp
        hide natsumi talking1
        show natsumi2_camp at p5_3
        show natsumi2 talking4 at p5_3
        voice audio.natsumi_v_surprised1
        n "Oh! So, that was your work?! I was really surprised to see that new framed piece in the office!"
        n "Good for you, Hunter! You’re already on the path of your dreams!"

        show hunter compassion2 at p5_1
        voice audio.hunter_v_gratitude2
        hu "Ah, thank you, Natsumi! But Keitaro actually really helped a lot in making that piece! "

        hide natsumi2_camp
        hide natsumi2 talking4
        show natsumi_camp at p5_3
        show natsumi laugh1 at p5_3
        voice audio.natsumi_v_laugh3
        n "Haha! Even more amazing, then! "
        n "Gosh. I sure wish I knew what I want to do once I finish school! "

        show natsumi amazed1 at p5_3
        voice audio.natsumi_v_encourage1
        n "It’s so responsible of you to already be planning ahead for the career you want. With your talent, I'm sure you’ll be very successful!"

        hide yoichi_camp
        hide yoichi surprised1
        show yoichi2_camp at p5_4
        show yoichi2 talking2 at p5_4
        voice audio.yoichi_v_conjunction1a1
        yi "Well, all that school stuff sounds lame to me, but I gotta admit, Twinkerbell does have serious skill with pretty colors and whatnot."
        yi "I can barely tell the difference between your art and an actual picture sometimes!"

        hide yoichi2_camp
        hide yoichi2 talking2
        show yoichi_camp at p5_4
        show yoichi playful1 at p5_4
        voice audio.yoichi_v_hah1
        yi "So, I guess I’m happy for you… even if what you want is kinda lame!"

        show hiro laugh1 at p5_5
        voice audio.hiro_v_laugh2
        hi "Don’t listen to Wolfboy, Hunter! He’s just too much of a wild animal to know what art even means."
        hi "I know I don’t have talent like that either, but I think it’s awesome that you do!"

        hide hiro_camp
        hide hiro laugh1
        show hiro2_camp at p5_5
        show hiro2 awkward1 at p5_5
        voice audio.hiro_v_laugh3a
        hi "The last time I tried to draw, all I could really do were stick figures, hehe."

        hide hunter_sleep
        hide hunter talking1
        show hunter2_sleep at p5_1
        show hunter2 compassion2 at p5_1
        voice audio.hunter_v_gratitude1
        hu "T-Thank you guys, really…"

        show hunter2 smile2 at p5_1
        voice audio.hunter_v_laugh2
        hu "If it weren’t for all of you, I wouldn’t be confident enough to have gotten this far."

        show yoichi angry4 at p5_4
        voice audio.yoichi_v_grr2
        yi "BAH! Enough of the mushy crap! We’re all in a good mood except for me now, right?"

        show yoichi angry1 at p5_4
        voice audio.yoichi_v_rush4d
        yi "Come on. Ask me how crappy my day is!"

        hide keitaro_sleep
        hide keitaro thinking2
        show keitaro2_sleep at p5_2
        show keitaro2 laugh2 at p5_2
        voice audio.keitaro_v_laugh1
        k "Haha, how was your day, Yoichi…?"

        show yoichi angry2 at p5_4
        voice audio.yoichi_v_apology3
        yi "Hmph! It was a nightmare having to drag that wagon around town with Sheriff all freakin' day."

        hide hunter2_sleep
        hide hunter2 smile2
        show hunter_sleep at p5_1
        show hunter talking1 at p5_1
        voice audio.hunter_v_surprised1
        hu "Oh, that’s right! You actually went out today, didn’t you Yoichi?"

        show yoichi annoyed2 at p5_4
        voice audio.yoichi_v_annoyed2
        yi "And stupid Torch-head here made me bring his stupid cookies with me and sell them like some girl scout too!"

        show hiro2 confused1 at p5_5
        voice audio.hiro_v_conjunction2c
        hi "Well, you did a pretty great job, Wolfboy! You sold those cookies as fast as we baked them!"

        show yoichi angry2 at p5_4
        voice audio.yoichi_v_apology2
        yi "Hmph. Don’t expect me to pull that crap off again for you anytime soon!"

        show natsumi laugh1 at p5_3
        voice audio.natsumi_v_laugh2
        n "Haha, you really know how to make the room feel a lot more lively, Yoichi!"

        show yoichi angry1 at p5_4
        voice audio.yoichi_v_question1c2
        yi "WHAT?! You’re all supposed to feel bad! What the hell are you talking about!?"

        show hunter laugh1 at p5_1
        voice audio.hunter_v_laugh1
        hu "Haha!"

        show natsumi talking1 at p5_3
        voice audio.natsumi_v_conjunction1
        n "Anyway, guys! I think we should all go to rest. Tomorrow’s gonna be an even busier day, after all!"

        hide keitaro2_sleep
        hide keitaro2 laugh2
        show keitaro_sleep at p5_2
        show keitaro talking1 at p5_2
        voice audio.keitaro_v_greeting6c3
        k "Yeah, that’s right! Goodnight, everyone!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day24_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
