label day17_taiga:
    $ day = timeline_day17
    $ location = location_beach
    $ time = timeline_timeday
    scene bg_tent_scoutmaster_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesindoor loop

    show goro_camp at p4_1
    show goro talking3 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show yuri_camp_cap at p4_3
    show yuri normal1 at p4_3
    show aiden_camp at p4_4
    show aiden normal2 at p4_4
    voice audio.goro_v_greeting4
    g "Alright, now that everyone’s here, I want a full report on the trip so far. Yuri, I hope you’re making sure we’re on schedule and following our itinerary well."

    show yuri talking1 at p4_3
    voice audio.yuri_v_response4c
    yu "Yup! All is good and on schedule! It seems like the campers are handling themselves really well, and I don’t foresee any delays! "

    show goro talking3 at p4_1
    voice audio.goro_v_happy1a
    g "Good. Aiden, how about the supplies? Do we have enough for another day before we return to camp?"

    show aiden talking1 at p4_4
    voice audio.aiden_v_agree1a
    a "Yep! I’ve double-checked, and we’ve got plenty of food and water for one more night, and it’s all been packed and prepped!"

    show goro confident2 at p4_1
    voice audio.goro_v_happy2a
    g "Excellent. That just leaves the disassembly of the tents for our next trip. I want you to oversee that, Aiden."

    voice audio.goro_v_yuri6
    g "Yuri, in the meantime, I want you to wake the scouts up and tell them to prepare."

    hide yuri_camp_cap
    hide yuri talking1
    show yuri2_camp_cap at p4_3
    show yuri2 fangirl8 at p4_3
    voice audio.yuri_v_kyaa3
    yu "Kyaa, I’m so excited! It’s been so long since we’ve been ‘there!’"

    show aiden talking2 at p4_4
    voice audio.aiden_v_goro22
    a "Me too! I'm surprised you wanted to go somewhere special like this, Gramps! Are you going soft on us?"

    hide goro_camp
    hide goro confident2
    show goro2_camp at p4_1
    show goro2 talking5 at p4_1
    voice audio.goro_v_calling1
    g "What did I tell you about calling me Gramps?! You both have your assignments, now get to it!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_yessir1b
    a "Hahaha! Yes, sir!"

    hide aiden_camp
    hide aiden talking1
    hide yuri2_camp_cap
    hide yuri2 fangirl8
    with dissolve

    show goro2_camp at left2
    show goro2 talking5 at left2
    show yoshinori_camp at right2
    show yoshinori thinking1 at right2
    with move

    hide goro2_camp
    hide goro2 talking5
    show goro_camp at left2
    show goro talking2 at left2
    voice audio.goro_v_agree3b
    g "Alright, now that’s out of the way, I want to hear the report on your matter, Yoshinori."
    yo "..."

    show goro talking3 at left2
    voice audio.goro_v_yoshinori6
    g "Yoshinori?"

    show yoshinori surprised1 at right2
    voice audio.yoshinori_v_surprised4a
    yo "A-Ah…!"

    show goro confused2 at left2
    voice audio.goro_v_compassion1b
    g "Are you alright? It’s unlike you to be lost in your thoughts."

    show yoshinori surprised2 at right2
    voice audio.yoshinori_v_agree5d
    yo "I-I’m fine, sir!"

    show goro confused1 at left2
    voice audio.goro_v_thinking2a
    g "Hmmm… We have a lot in store today and I'll need you to be in your best shape."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree2b
    yo "Understood, sir!"

    show goro talking2 at left2
    voice audio.goro_v_greeting3
    g "Now let’s go on to your report. Since Yuri is in charge of scheduling and Aiden is on supplies, I need to hear your update about the campers."

    show yoshinori talking5 at right2
    voice audio.yoshinori_v_conjunction8c
    yo "W-Well, everything is in order, sir! I’ll supervise the scouts extra strictly today to make sure nothing unplanned happens."

    show goro talking3 at left2
    voice audio.goro_v_thinking1b
    g "What about Mr. Akatora? I still have concerns about his recent behavior since the sportsfest, and I wanted to know if he’s improved since then. "

    show yoshinori confident1 at right2
    voice audio.yoshinori_v_compassion2a
    yo "Y-You have nothing to worry about, sir! I’ve been personally seeing to his improvements!"
    yo "Even yesterday, I made sure that he and Keitaro engaged in a team-building activity together, which they both succeeded in!"

    show goro confident2 at left2
    voice audio.goro_v_happy2f
    g "Excellent. I’m glad to hear that you’re taking care of the scouts, Yoshinori. I would like you to pay closer attention to him, however, just in case."
    g "I don’t want any incidents on this trip. We are headed to a very special destination in Camp Buddy’s history, after all."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree5b1
    yo "Yes, sir! You can count on me!"

    show goro confident2 at left2
    voice audio.goro_v_happy1b
    g "That’s what I like to hear from you."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction7b
    yo "A-Anyway, I’m really thrilled that you decided to take the campers to that spot, sir!"

    show goro laugh2 at left2
    voice audio.goro_v_laugh1
    g "Haha, well we’ve all made many memories ‘there’. I would like these scouts to have the opportunity to make some of their own."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree1a
    yo "I’m glad to know that you believe the scouts have earned a trip like this! "

    show goro talking2 at left2
    voice audio.goro_v_conjunction4b
    g "It’s not just for the scouts, Yoshinori, it’s for you as well."

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_confused4a
    yo "E-Eh? What do you mean, sir?"

    show goro confident2 at left2
    voice audio.goro_v_impressed3
    g "I’ve been observing the way you interact with them since the sportsfest. You're doing an excellent job of creating engaging activities, and getting the most stubborn campers to participate."

    voice audio.goro_v_conjunction3b
    g "In addition, there have been no behavior incidents since the sportsfest, and I believe I have your efforts to thank for that."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_gratitude3e
    yo "T-Thank you, sir! It’s my duty! I’ll keep doing my best to not let you down!"

    show goro talking3 at left2
    voice audio.goro_v_happy1b
    g "Good. For now, you can assist Aiden and Yuri with the departure preparations, as well as make an announcement to the scouts. I’m counting on you, Yoshinori!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree5b1
    yo "Yes, sir!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound sfxloop_wavesindoor loop

    show yuri_camp_cap at p5_3
    show yuri talking1 at p5_3
    voice audio.yuri_v_greeting1
    yu "Good morning, boys~ It’s time to wake up!"

    show lee_sleep at p5_1
    show lee sigh1 at p5_1
    show eduard_sleep at p5_2
    show eduard sigh3 at p5_2
    show keitaro2_sleep at p5_4
    show keitaro2 tired2 at p5_4
    show taiga2_sleep at p5_5
    show taiga2 angry4 at p5_5
    with dissolve

    voice audio.keitaro_v_mnn1a
    k "Hnnn… Ms. Yuri? "

    show eduard sigh1 at p5_2
    voice audio.eduard_v_thinking1c
    e "Ughh… It’s only like… 7:00 AM…"

    show yuri talking3 at p5_3
    voice audio.yuri_v_conjunction5d2
    yu "Well, we have a special announcement for you boys! Hihihi~"

    show lee normal2 at p5_1
    show taiga2 normal2 at p5_5
    show yuri talking2 at p5_3
    voice audio.yuri_v_rush1
    yu "I need you four to get dressed and assemble right away! Your scoutmasters will be waiting for you!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide yuri_camp_cap
    hide yuri talking2
    with dissolve

    show lee_sleep at p4_1
    show lee normal2 at p4_1
    show eduard_sleep at p4_2
    show eduard sigh1 at p4_2
    show keitaro2_sleep at p4_3
    show keitaro2 confused3 at p4_3
    show taiga2_sleep at p4_4
    show taiga2 normal2 at p4_4
    with move

    voice audio.keitaro_v_surprised6
    k "Huh, another announcement? I wonder what it could be!"
    k "Do you guys think it’ll be another activity?"

    show eduard annoyed2 at p4_2
    voice audio.eduard_v_annoyed5b
    e "Ugh, I hope not! These scoutmasters don’t know the meaning of vacation!"

    show lee talking3 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed! They seem to be filling our trip with various interruptions as best they can."

    hide keitaro2_sleep
    hide keitaro2 confused3
    show keitaro_sleep at p4_3
    show keitaro laugh2 at p4_3
    voice audio.keitaro_v_laugh6
    k "Haha, what do you think, Taiga?"

    show taiga2 thinking4 at p4_4
    t "..."

    show keitaro sad1 at p4_3
    k "{i}(It seems like Taiga’s still a little upset about last night…){/i}"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_conjunction1a
    k "U-Umm… A-Anyway, I guess we should get dressed like Ms. Yuri said!"

    show keitaro confused1 at p4_3
    voice audio.keitaro_v_taiga3
    k "T-Taiga, do you want me to get your uniform out for you?"

    show taiga2 talking2 at p4_4
    voice audio.taiga2_v_disagree1b
    t "Don’t bother, I got it."

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_agree5a
    k "R-Right…!"

    hide taiga2_sleep
    hide taiga2 talking2
    with dissolve

    show lee_sleep at left
    show lee thinking1 at left
    show eduard_sleep at center
    show eduard annoyed1 at center
    show keitaro_sleep at right
    show keitaro normal2 at right
    with move

    voice audio.lee_v_thinking2a
    l "Hmm… Taiga seems to be in distress again. "

    show eduard angry2 at center
    voice audio.eduard_v_keitaro2
    e "What did you do this time, brunette?!"

    show keitaro worry1 at right
    voice audio.keitaro_v_question5
    k "I-I didn’t do anything, I swear…!"

    show eduard annoyed1 at center
    voice audio.eduard_v_suspicious2
    e "Liar. You definitely know something, at least."

    show lee talking2 at left
    voice audio.lee_v_eduard5
    l "Keitaro seems to be telling the truth, Ed. Taiga would usually act hostile if he were angry at Keitaro."
    l "Right now, he just appears to be melancholy. For reasons unknown."

    show eduard sigh2 at center
    voice audio.eduard_v_sigh1
    e "*sigh* I wish he’d just tell us what’s bothering him though… He’s been in a mood way more often lately!"

    hide keitaro_sleep
    hide keitaro worry1
    show keitaro2_sleep at right
    show keitaro2 confused2 at right
    voice audio.keitaro_v_thinking2
    k "I-If you guys want, maybe I can try and talk to him about it…"

    show lee talking3 at left
    voice audio.lee_v_disagree4a1
    l "Don’t even attempt to. One wrong move and we will all be subjected to his wrath."

    show eduard angry4 at center
    voice audio.eduard_v_agree5b
    e "Like, yeah~ Talking about problems was never an option with Taiga."

    show lee talking2 at left
    voice audio.lee_v_agree1c
    l "Indeed. I am not attempting to be a pessimist, but Taiga has always been a closed book."
    l "Alas, if only I dabbled in the field of psychology, I might be able to properly diagnose what is going on in his mind based on his behavior."

    show eduard talking2 at center
    voice audio.eduard_v_conjunction1c
    e "Well, we’re his friends too, you know? He should let us help him some too!"

    show lee talking3 at left
    voice audio.lee_v_thinking2b
    l "Hmmm... It is futile to wish for Taiga to seek our aid. We must maintain an open door for him, however, should the rare opportunity ever arise."

    show keitaro2 thinking1 at right
    k "..."

    show eduard talking1 at center
    voice audio.eduard_v_conjunction1d
    e "Oh well, I guess let’s just get dressed. Who knows, maybe today’s announcement will distract him."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro_camp_camera at p4_1
    show keitaro awkward1 at p4_1
    show eduard_camp at p4_2
    show eduard normal1 at p4_2
    show lee_camp at p4_3
    show lee normal1 at p4_3
    show taiga2_camp at p4_4
    show taiga2 awkward1 at p4_4
    t "..."
    k "..."

    show keitaro_camp_camera at p8_5a
    show keitaro awkward1 at p8_5a
    show eduard_camp at p8_6a
    show eduard normal1 at p8_6a
    show lee_camp at p8_7a
    show lee normal1 at p8_7a
    show taiga2_camp at p8_8a
    show taiga2 awkward1 at p8_8a
    with move

    show hiro_camp at p8_1a
    show hiro normal1 at p8_1a
    show hunter_camp_cap at p8_2a
    show hunter normal1 at p8_2a
    show yoichi2_camp at p8_3a
    show yoichi2 normal2 at p8_3a
    show natsumi_camp at p8_4a
    show natsumi talking1 at p8_4a
    with dissolve

    voice audio.natsumi_v_greeting3a
    n "Good morning, Keitaro!"

    show keitaro talking1 at p8_5a
    voice audio.keitaro_v_guys1d
    k "O-Oh, hey guys…!"

    show natsumi grin1 at p8_4a
    voice audio.natsumi_v_excited1
    n "Ms. Yuri told us there was some kind of announcement! Isn’t that exciting?"

    show yoichi2 annoyed3 at p8_3a
    voice audio.yoichi_v_pain5
    yi "Tch, only if you didn’t want to sleep today. Why the hell does everything have to be so early in the morning? "

    show hiro angry3 at p8_1a
    voice audio.hiro_v_annoyed2
    hi "Oh, quit being a killjoy, Wolfboy! Ms. Yuri sounded super excited, so whatever it is must be something good!"

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p8_3a
    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_unsure2
    yi "Seriously? With that crazy lady involved, I bet it’s something creepy."

    show natsumi confused1 at p8_4a
    voice audio.natsumi_v_keitaro4
    n "Do you have any idea what the announcement’s about, Keitaro?"

    show keitaro worry1 at p8_5a
    voice audio.keitaro_v_denial7c1
    k "O-Oh, not really, no…"

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at p8_2a
    show hunter2 worry2 at p8_2a
    voice audio.hunter_v_worry3
    hu "Hmm? Is everything alright, Keitaro? "

    show keitaro panic1 at p8_5a
    voice audio.keitaro_v_aah2
    k "A-Ah, yeah…! I’m sorry, I’m just a little distracted today…"

    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_annoyed5b2
    yi "Lemme guess, that little twerp did something to you again?"

    show hiro angry1 at p8_1a
    voice audio.hiro_v_panic5
    hi "Wah! What did he do this time, Keitaro?!"

    show keitaro panic2 at p8_5a
    voice audio.keitaro_v_denial1
    k "It’s nothing like that at all, guys!"

    play sound whistle
    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi surprised3 at p8_4a
    voice audio.natsumi_v_surprised4a
    n "A-Ah, that’s Scoutmaster Yoshi! Sorry, everyone, let’s pay attention for a moment!"

    hide hiro_camp
    hide hiro angry1
    hide hunter2_camp_cap
    hide hunter2 worry2
    hide yoichi_camp
    hide yoichi annoyed1
    hide natsumi_camp
    hide natsumi surprised2
    hide keitaro_camp_camera
    hide keitaro panic2
    hide eduard_camp
    hide eduard normal1
    hide lee_camp
    hide lee normal1
    hide taiga2_camp
    hide taiga2 awkward1
    with dissolve

    show yoshinori_camp at center
    show yoshinori talking1 at center
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, campers! Thank you all for getting up and ready so quickly!"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_apology1
    yo "We’re sorry we had to wake you up so early again, but we, your scoutmasters, have prepared yet another special activity today!"
    yo "I know that all of you are thinking this was a vacation, but we assure you that this trip is part of it!"

    show yoshinori grin1 at center
    voice audio.yoshinori_v_agree4a
    yo "That’s right! Our trip has been extended by an extra day, and this time to a very special location!"
    yo "In the past, many scouts of Camp Buddy have visited this place and explored it during their time here, and it holds a special place in all of their hearts, including my own!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_conjunction4a
    yo "The destination is deep in the forest, and once we’ve arrived there, we will camp for the night! As soon as we’re finished with the disassembly of the tents, we’ll head out immediately!"
    yo "I guarantee that none of you will be disappointed, so get excited, campers! Pack your things, and Sir Aiden will be there to assist you if needed!"

    show yoshinori talking3 at center
    voice audio.yoshinori_v_goodbye3d
    yo "Dismissed!"

    hide yoshinori_camp
    hide yoshinori talking3
    with dissolve

    show hiro_camp at p8_1a
    show hiro excited1 at p8_1a
    show hunter_camp_cap at p8_2a
    show hunter normal1 at p8_2a
    show yoichi2_camp at p8_3a
    show yoichi2 normal2 at p8_3a
    show natsumi_camp at p8_4a
    show natsumi talking1 at p8_4a
    show keitaro_camp_camera at p8_5a
    show keitaro normal1 at p8_5a
    show eduard_camp at p8_6a
    show eduard normal1 at p8_6a
    show lee_camp at p8_7a
    show lee normal1 at p8_7a
    show taiga2_camp at p8_8a
    show taiga2 normal2 at p8_8a
    with dissolve

    voice audio.hiro_v_amazed2
    hi "Oh, wow! A secret destination! I wonder what it could be?!"

    show hunter talking2 at p8_2a
    voice audio.hunter_v_conjunction4c3
    hu "Well, Scoutmaster Yoshi said that it’s somewhere that holds a special place in their hearts… Maybe it’s a traditional camping site?"

    show hunter talking4 at p8_2a
    voice audio.hunter_v_natsumi2
    hu "Natsumi, do you know? You’ve been a scout here for years."

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p8_4a
    show natsumi2 talking3 at p8_4a
    voice audio.natsumi_v_conjunction2
    n "I actually have no idea… All the past terms I’ve been here, we’ve never done anything like this."

    show natsumi2 confused2 at p8_4a
    voice audio.natsumi_v_yoichi4
    n "Maybe Yoichi knows? He’s been here longer than me."

    show yoichi2 talking3 at p8_3a
    voice audio.yoichi_v_disagree3
    yi "Don’t ask me. I don’t know what these scoutmasters are talking about. "

    show hiro angry3 at p8_1a
    voice audio.hiro_v_ugh2
    hi "Geez, you’re no help. Have you slept through every trip they’ve taken?!"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p8_3a
    show yoichi annoyed1 at p8_3a
    voice audio.yoichi_v_yoshinori3
    yi "As if any of you are better!"

    show taiga2 normal2 at p8_8a
    t "..."

    hide taiga2_camp
    hide taiga2 normal2
    with dissolve

    show lee surprised1 at p8_7a
    voice audio.lee_v_surprised1c
    l "O-Oh! It seems Taiga has taken the initiative to begin disassembling our tent already!"

    show eduard talking2 at p8_6a
    voice audio.eduard_v_agree2c
    e "Yeah, let’s go. I’m done hearing these dweebs fawn over this trip. We are NOT getting left behind here."

    show keitaro talking1 at p8_5a
    voice audio.keitaro_v_agree5a
    k "A-Ah, sure thing! I can come and help right away!"

    voice audio.keitaro_v_goodbye3
    k "I’ll see you guys later, okay?"

    hide lee_camp
    hide lee surprised1
    hide eduard_camp
    hide eduard talking2
    hide keitaro_camp_camera
    hide keitaro talking1
    with dissolve

    show hiro_camp at p4_1
    show hiro sigh1 at p4_1
    show hunter_camp_cap at p4_2
    show hunter normal1 at p4_2
    show yoichi_camp at p4_3
    show yoichi normal1 at p4_3
    show natsumi2_camp at p4_4
    show natsumi2 normal2 at p4_4
    with move

    voice audio.hiro_v_sigh3a
    hi "*sigh* There he goes again… Keitaro’s really got no time for us now… "

    hide natsumi2_camp
    hide natsumi2 normal2
    show natsumi_camp at p4_4
    show natsumi talking2 at p4_4
    voice audio.natsumi_v_unsure1
    n "Well, Scoutmaster Yoshi did order us to take down the tents… It’s only natural that Keitaro would help disassemble the one he stayed in!"

    show yoichi annoyed4 at p4_3
    voice audio.yoichi_v_agree2
    yi "Yeah, whatever you have to tell yourself, Mr. Perfect. We all know that redhead has him on a tight leash."

    show hunter thinking2 at p4_2
    voice audio.hunter_v_thinking4
    hu "Taiga was pretty quiet today, though… He didn’t get angry when we were chatting with Keitaro."
    hu "Maybe he won’t mind if Keitaro walks to this place with us?"

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_nyeh1a2
    yi "Save it, Twinkerbell. I already know what he’s gonna say: “TrUsT Me GuYS, hE’s different nOw BlAh~ NyEhH~” "

    hide hiro_camp
    hide hiro sigh1
    show hiro2_camp at p4_1
    show hiro2 tired1 at p4_1
    voice audio.hiro_v_agree4d
    hi "Yeah, I can totally see Keitaro saying that… Minus Wolfboy’s annoying voice..."

    show natsumi sad2 at p4_4
    voice audio.natsumi_v_guys1b2
    n "Y-You guys might get mad at me for saying this, but I actually think Keitaro’s plan is working now… "

    voice audio.natsumi_v_conjunction2
    n "When I reported to Scoutmaster Yoshi for my badge activity yesterday, he mentioned that Keitaro and Taiga earned their badges together!"

    show hunter talking1 at p4_2
    voice audio.hunter_v_agree4c2
    hu "Oh yeah... Maybe Keitaro’s really making progress with Taiga this time?"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_unsure1
    yi "And you two seriously took Sheriff Brokeback’s word for it? For all we know, he just made that up to save face."

    hide hiro2_camp
    hide hiro2 tired1
    show hiro_camp at p4_1
    show hiro annoyed3 at p4_1
    voice audio.hiro_v_hmph2
    hi "Even if that’s true, I still can’t forgive Taiga for how crappy he’s been treating Keitaro since camp started!"
    hi "I swear, sooner or later Keitaro is gonna get hurt if we don’t separate them! "

    hide hunter_camp_cap
    hide hunter talking4
    show hunter2_camp_cap at p4_2
    show hunter2 worry2 at p4_2
    voice audio.hunter_v_unsure5
    hu "Hiro… Yoichi… Don’t you think maybe we’re overreacting about this…? "

    show hunter2 talking1 at p4_2
    voice audio.hunter_v_confident2
    hu "Keitaro seemed fine the last couple days… And I’m sure he’d ask us for help if Taiga was doing something bad…"
    hu "And besides, we already did our part by letting Scoutmaster Yoshi know… That seemed to work yesterday since Keitaro and Taiga were able to accomplish something together."

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_agree3a
    n "That’s right! Scoutmaster Yoshi has everything under control!"

    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh2
    n "Haha, you guys should think positively like Hunter! "

    show yoichi talking3 at p4_3
    voice audio.yoichi_v_agree6a
    yi "Fine, but don’t say I didn’t warn you when this blows up."

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_conjunction1
    n "Anyway, let’s take down our tent and get packed up! We have an exciting adventure coming up~!"

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_encourage1
    n "Yoichi, Hiro, I’ll leave the tent to you two! Hunter and I will take care of our bags!"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_hey1
    yi "Hey, why are you giving us the hard job?!"

    show natsumi playful1 at p4_4
    voice audio.natsumi_v_unsure2
    n "Well, you’re the strongest of us right? I thought you’d be able to handle the toughest work!"

    show yoichi angry5 at p4_3
    voice audio.yoichi_v_annoyed5a2
    yi "Hmph, that’s true. I guess I’ll show you sissies how it’s done!"

    show yoichi talking1 at p4_3
    voice audio.yoichi_v_rush4e
    yi "Come on, Torch-head, we don’t have all day. "

    show yoichi_camp at p4_2
    show yoichi talking1 at p4_2
    show hunter2_camp_cap at p4_3
    show hunter2 surprised1 at p4_3
    with move

    show hiro talking1 at p4_1
    voice audio.hiro_v_hey2
    hi "H-Hey! Don’t pull my scarf so hard like that!"

    hide hiro_camp
    hide hiro talking1
    hide yoichi_camp
    hide yoichi talking1
    with moveoutleft

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show taiga2_camp at p5_1
    show taiga2 normal2 at p5_1
    show keitaro_camp_camera at p5_3
    show keitaro normal2 at p5_3
    show lee_camp at p5_4
    show lee normal2 at p5_4
    show eduard_camp at p5_5
    show eduard annoyed1 at p5_5
    voice audio.eduard_v_annoyed5a
    e "Ugh… Can you believe we have to pack all our stuff just when we’re getting comfy in this paradise?"

    show lee talking3 at p5_4
    voice audio.lee_v_agree1a
    l "Indeed! I had another set of experiments I wished to perform here at the beach today, but I suppose those will all have to be cancelled!"

    show eduard talking1 at p5_5
    voice audio.eduard_v_taiga7
    e "Ah, Taiga! We’ll bring our bags to the gathering area, okay?"

    show lee talking1 at p5_4
    voice audio.lee_v_request2
    l "Please await our return so that we may assist you in the dismantling of the tent!"

    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard talking1
    with dissolve

    show taiga2_camp at left
    show taiga2 thinking4 at left
    show keitaro_camp_camera at right
    show keitaro confused1 at right
    with move

    t "..."
    k "{i}(Looks like Eduard and Lee took care of our stuff.){/i}"
    k "{i}(Now Taiga’s over there taking down the tent all by himself…){/i}"
    k "{i}(I know Eduard and Lee told me not to bother him… but…){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(I know Eduard and Lee told me not to bother him… but…){/i}{fast}"
        "Take down the tent with Taiga.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show keitaro_camp_camera at left2
            show keitaro confused1 at left2
            with move

            hide keitaro_camp_camera
            hide keitaro confused1
            show keitaro2_camp_camera at left2
            show keitaro2 normal1 at left2

            hide taiga2_camp
            hide taiga2 thinking4
            show taiga3_camp at left
            show taiga confused1 at left
            voice audio.taiga2_v_confused1c
            t "What are you doing?"

            hide keitaro2_camp_camera
            hide keitaro2 normal1
            show keitaro_camp_camera at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! I just figured we’d finish faster if we took this down together."

            show taiga awkward1 at left
            t "..."

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "The scoutmasters sure don’t know when to give us a break with these activities, huh?"

            show taiga talking2 at left
            voice audio.taiga_v_agree5b
            t "Yeah."

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "Well, don’t worry! I’m sure today’s activity won’t be so bad!"
        "Offer to help Taiga.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro_camp_camera at left2
            show keitaro confused1 at left2
            with move

            hide keitaro_camp_camera
            hide keitaro confused1
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_taiga3
            k "Want me to help you take the tent down, Taiga?"

            hide taiga2_camp
            hide taiga2 thinking4
            show taiga3_camp at left
            show taiga angry1 at left
            voice audio.taiga_v_annoyed3b
            t "Hmph. Thought you were just gonna stand around and watch."

            show keitaro2 laugh2 at left2
            voice audio.keitaro_v_laugh6
            k "Ahehehe…"

            show taiga confused1 at left
            voice audio.taiga2_v_confused1c
            t "What’s so funny?"

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_well2
            k "W-Well, it’s kinda silly that the scoutmasters are making us do all these activities on a vacation, right?"
        "Help Eduard and Lee with the bags.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            show keitaro_camp_camera at p6_6
            show keitaro normal2 at p6_6
            with move

            hide taiga2_camp
            hide taiga2 thinking4
            show taiga_camp at left
            show taiga talking1 at left
            voice audio.taiga2_v_hey1g
            t "Hey. Where do you think you’re going?"

            show keitaro panic2 at p6_6
            voice audio.keitaro_v_aah2
            k "A-Ah…! I was gonna help Eduard and Lee carry the bags…!"

            show taiga annoyed2 at left
            voice audio.taiga_v_idiot15
            t "Didn't you see me taking down this tent by myself over here, you idiot?!?"

            hide keitaro_camp_camera
            hide keitaro panic2
            show keitaro2_camp_camera at p6_6
            show keitaro2 worry1 at p6_6
            voice audio.keitaro_v_apology2
            k "S-Sorry…! Let me help you!"

            show keitaro2_camp_camera at left2
            show keitaro2 thinking1 at left2
            with move

            k "..."

            show keitaro2 worry1 at left2
            k "*gulp*"

            hide taiga_camp
            hide taiga annoyed2
            show taiga2_camp at left
            show taiga2 annoyed2 at left
            voice audio.taiga_v_annoyed2b
            t "Tch… Why is that scoutmaster making us do all this for some dumb place?"

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_unsure3
            k "M-Maybe that place won’t be so bad..."
        "Ask if Taiga's alright.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot -= 1
            show keitaro_camp_camera at left2
            show keitaro confused1 at left2
            with move

            hide keitaro_camp_camera
            hide keitaro confused1
            show keitaro2_camp_camera at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_taiga3
            k "Umm… Taiga?"

            hide taiga2_camp
            hide taiga2 thinking4
            show taiga3_camp at left
            show taiga annoyed4 at left
            voice audio.taiga2_v_confused1a
            t "What?"

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_compassion6
            k "A-Are you alright? You seemed upset when we woke up…"

            show taiga annoyed2 at left
            voice audio.taiga_v_meh2
            t "You know what I’m pissed about, so why are you asking?"

            show keitaro2 worry2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah… W-Well, I just wanted to let you know that I’m a little worried."

            show keitaro2 worry3 at left2
            voice audio.keitaro_v_sad3
            k "We were having a great time yesterday and I hope that one small thing from last night won’t ruin your day…"

            hide taiga3_camp
            hide taiga annoyed2
            show taiga2_camp at left
            show taiga2 annoyed4 at left
            voice audio.taiga_v_annoyed2b
            t "Tch. You’re not helping."

            show keitaro2 sigh2 at left2
            voice audio.keitaro_v_sigh1
            k "A-Aah…"

    hide taiga2_camp
    hide taiga2 annoyed4
    hide taiga2 annoyed2
    show taiga3_camp at left
    show taiga annoyed1 at left
    voice audio.taiga_v_annoyed3a
    t "Hmph. I bet this extra trip is just one of Yoshinori’s plans to do something stupid again…"
    t "I mean who cares about some secret spot that only they can relate to?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_taiga6
    k "This whole thing seems to have bothered you a lot..."

    show taiga annoyed4 at left
    voice audio.taiga_v_unwell1
    t "I just get pissed whenever that stupid scoutmaster brings up shit from the past. He knows better than to do that around me."
    t "And I hate how he keeps trying to put his nose in other people’s business."

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_well2
    k "W-Well… He is our counselor after all… Maybe he’s just doing his job."

    show taiga annoyed2 at left
    voice audio.taiga_v_unimpressed1a
    t "Then he’s bad at it. He should know when to shut up. "

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_unsure2
    k "M-Maybe if you explained what happened yesterday to me, I’ll be able to help you out some?"

    hide taiga3_camp
    hide taiga annoyed2
    show taiga3_camp at left
    show taiga annoyed4 at left
    voice audio.taiga2_v_annoyed1d
    t "Ugh, this is why I didn’t wanna talk about it. I don’t need you prying about shit you don’t need to know too!"

    show taiga angry2 at left
    voice audio.taiga2_v_swear1b
    t "I swear, you’re just a carbon copy of that stupid Yoshinori!"
    t "Enough talking, let’s just take this fucking tent down."

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_agree5c
    k "R-Right… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}After everyone finished packing their bags and taking their tents down, we began hiking immediately.{/i}"
    k "{i}Scoutmaster Yoshi said it was a short hike, but still refused to tell us where we were going.{/i}"
    k "{i}Everyone was excited, but Eduard, Lee, and I couldn’t help but worry about Taiga…{/i}"
    play sound trekking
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
    play music spring_bunny loop
    play bgsound sfxloop_forest1 loop

    show taiga2_camp at center
    show taiga2 shy5 at center
    with dissolve

    t "..."

    hide taiga2_camp
    hide taiga2 shy5
    with moveoutleft

    show eduard_camp at left
    show eduard angry2 at left
    show lee_camp at center
    show lee angry1 at center
    show keitaro2_camp_camera at right
    show keitaro2 worry2 at right
    with dissolve

    voice audio.eduard_v_keitaro2
    e "You really did it this time, brunette! Taiga wouldn't stay mad for this long if you hadn't done something!"

    show lee talking2 at center
    voice audio.lee_v_agree1a
    l "Indeed… He was fairly neutral when we left him alone with you, and now he’s in a worse mood than before!"

    show keitaro2 sad2 at right
    voice audio.keitaro_v_guys1c
    k "I-I really didn’t do anything guys…"

    show eduard confused3 at left
    voice audio.eduard_v_thinking1c
    e "Hmm… Well I can’t think of anyone else who can piss him off like that."

    show eduard annoyed1 at left
    voice audio.eduard_v_suspicious4
    e "Unless there’s something you’re not telling us."

    show keitaro2 worry1 at right
    voice audio.keitaro_v_well2
    k "W-Well… I did talk to him a while ago…"

    show lee angry2 at center
    voice audio.lee_v_insult2a
    l "Imbecile! We precisely told you not to! Ugh… You have catalyzed a spiral of turmoil for the rest of this day!"

    show keitaro2 worry2 at right
    voice audio.keitaro_v_conjunction2c
    k "I-I’m pretty sure he’s not mad at any of us though…! I think it was something Scoutmaster Yoshi said that made Taiga upset…"

    show eduard surprised1 at left
    voice audio.eduard_v_surprised1c
    e "*gasp* Spill the tea! What did that scoutmaster say?!"

    show keitaro2 worry3 at right
    voice audio.keitaro_v_aah2
    k "I-I don’t know… I don’t really want to talk about this behind Taiga’s back…"

    show eduard annoyed1 at left
    voice audio.eduard_v_agree3b
    e "Ugh, fine! And I thought we were becoming hashtag besties!"

    show keitaro2 talking2 at right
    voice audio.keitaro_v_doubt2
    k "Err… Really?"

    show lee thinking2 at center
    voice audio.lee_v_thinking1
    l "Hmm… Based on the clues Keitaro provided, and with the knowledge I have of Taiga - I have deducted, by process of elimination, the most probable thing that scoutmaster said to anger Taiga! "

    show eduard surprised1 at left
    voice audio.eduard_v_doubt1
    e "W-What? Really?! Look at you, being useful! Tell us what you’ve deduced, genius!"

    show lee confident1 at center
    voice audio.lee_v_idea2
    l "The scoutmaster must’ve brought up the discontinued bacon cheeseburger and fries that Taiga loved so much in the mess hall!"

    show eduard angry2 at left
    voice audio.eduard_v_omg1
    e "OMG, Lee! What the hell, I thought you were being serious?! Why would Taiga be mad about that all day?!"

    show lee talking2 at center
    voice audio.lee_v_conjunction2c
    l "Well, I don’t see you coming up with any hypotheses!"

    show eduard confused3 at left
    voice audio.eduard_v_rush5e
    e "Come on, Keitaro, I thought you were our friend! Maybe we can help Taiga out too! "

    show keitaro2 worry1 at right
    voice audio.keitaro_v_unsure4a
    k "Y-You guys really think we’re friends now…?"

    show eduard talking2 at left
    voice audio.eduard_v_sarcastic1
    e "As if we have any other choice. Everybody else here literally hates us. "
    e "And besides, Lee and I have talked about it, and we guess you’re not as bad as we thought."

    show eduard laugh1 at left
    voice audio.eduard_v_laugh2
    e "Plus, you always compliment me. So, hey, I’ll take that any day!"

    show lee talking1 at center
    voice audio.lee_v_agree2b
    l "I agree, people usually do not have the patience to listen to my narratives, but I’ve never seen you doze off or become bored with my theories and calculations. "

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at right
    show keitaro compassion3 at right
    voice audio.keitaro_v_aww1
    k "Aww… I’m really glad that I am able to get along with you guys!"

    show eduard talking1 at left
    voice audio.eduard_v_rush5b
    e "Okay, now spill the tea! Why is Taiga so moody today? "

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_well2
    k "W-Well… okay, but please don’t tell Taiga about this…"

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at right
    show keitaro talking2 at right
    voice audio.keitaro_v_conjunction2c
    k "Scoutmaster Yoshi reminded Taiga about a guy named Kieran yesterday…"

    show eduard annoyed1 at left
    voice audio.eduard_v_oh1c
    e "Oh… Him…"

    show keitaro confused1 at right
    voice audio.keitaro_v_surprised6
    k "D-Do you guys know anything about him?"

    show eduard confused1 at left
    voice audio.eduard_v_conjunction1b
    e "Well… Kinda yes and a no…"

    hide keitaro_camp_camera
    hide keitaro confused1
    show keitaro2_camp_camera at right
    show keitaro2 confused1 at right
    voice audio.keitaro_v_confused2
    k "W-What do you mean?"

    show eduard talking2 at left
    voice audio.eduard_v_conjunction3a
    e "He was our roommate last year. We stayed in the same cabin… Him, Taiga, Lee and I…"
    e "But other than that, we never had the chance to get close to him."

    show lee talking3 at center
    voice audio.lee_v_conjunction3a3
    l "We do know that Taiga and he were close comrades, at least at the beginning of the term. They appeared to drift apart later, however."

    show keitaro2 thinking1 at right
    k "{i}(That seems like the same thing Yoichi and Natsumi told me two days ago…){/i}"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at right
    show keitaro confused1 at right
    voice audio.keitaro_v_thinking5a
    k "If Kieran was Taiga’s friend, do you guys know why he didn’t come back this year?"

    show lee talking2 at center
    voice audio.lee_v_conjunction2c
    l "I assume that he was one of the ‘pedestrian’ campers, and he left along with the flow of other campers after that disaster last year."

    show eduard sigh1 at left
    voice audio.eduard_v_sigh1
    e "All I know is that Taiga hates it whenever we try to talk about him. Last year was pretty traumatizing for everyone."

    show lee talking1 at center
    voice audio.lee_v_agree2b
    l "Couldn’t agree more. As long as we don’t bring it up to him, we’ll be fine."

    show eduard talking2 at left
    voice audio.eduard_v_agree3a
    e "Then let’s change the topic before Taiga finds out we’re talking about this."

    show keitaro talking2 at right
    voice audio.keitaro_v_agree5e
    k "A-Alright!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}It felt nice to chat casually with Eduard and Lee like that… I think they really are starting to trust me! {/i}"
    k "{i}They aren't anywhere near as mean as they acted at the start of camp... I felt like I was getting to know them even more as we hiked and talked.{/i}"
    k "{i}But Taiga was marching ahead of us, still in a bad mood from before… I wish he would come and hang out with us too…{/i}"
    $ renpy.pause (2.0, hard=True)
    play bgsound sfxloop_river
    k "{i}Eventually, our march led us to a field with a river we'd never seen before, and as we followed it, we became even more curious of where we were going.{/i}"
    k "{i}When we finally did arrive, we were all left speechless.{/i}"
    scene cg black with fade
    play sound trekking
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_waterfall_base_day with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop
    play bgsound2 sfxloop_waterfallbase loop

    $ renpy.pause (1.0, hard=True)

    show lee_camp at p8_1a
    show lee normal1 at p8_1a
    show eduard_camp at p8_2a
    show eduard normal1 at p8_2a
    show hunter_camp_cap at p8_3a
    show hunter excited1 at p8_3a
    show natsumi_camp at p8_4a
    show natsumi amazed1 at p8_4a
    show yoichi_camp at p8_5a
    show yoichi surprised1 at p8_5a
    show hiro_camp at p8_6a
    show hiro amazed1 at p8_6a
    show keitaro_camp_camera at p8_7a
    show keitaro amazed2 at p8_7a
    show taiga3_camp at p8_8a
    show taiga normal2 at p8_8a
    with dissolve

    voice audio.keitaro_v_amazed1
    k "Wowwww! This place is incredible!! I have to take a photo!"

    play sound camerashot
    show eduard laugh1 at p8_2a
    voice audio.eduard_v_celebrate10a
    e "Yasss~! Another perfect spot to have a photoshoot~!" with flash

    voice audio.eduard_v_laugh2
    e "Looks like I can add ‘Nymph Goddess’ to my model portfolio~"

    voice audio.hunter_v_amazed3
    hu "I-I’ve never seen a real waterfall before!! I had no idea there was one so close to the camp!"

    voice audio.natsumi_v_excited1
    n "There’s even a huge pond at the bottom of it! I hope we’re permitted to swim there! It’ll be nice to take a break from salt water!"

    show yoichi annoyed2 at p8_5a
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, aren’t all of you tired of water already?"

    show hiro angry3 at p8_6a
    voice audio.hiro_v_shush1
    hi "Shut up, Wolfboy. You’re not invited anyway."

    show hiro excited2 at p8_6a
    voice audio.hiro_v_happy1
    hi "It looks really fun to me! I bet the water falling on top of you feels like a massage!"

    show hunter talking1 at p8_3a
    voice audio.hunter_v_hiro1
    hu "I don’t think that’s safe, Hiro… Maybe we should just enjoy the view and have a picnic by the pond!"

    show yoichi annoyed1 at p8_5a
    voice audio.yoichi_v_lame3
    yi "Ugh, is that seriously what you think is fun? Try a cannonball from the top of the falls instead!"

    show yoichi laugh1 at p8_5a
    voice audio.yoichi_v_happy3
    yi "Now THAT’s fun!"

    show hiro angry1 at p8_6a
    voice audio.hiro_v_disagree1
    hi "That high up? Ugh, no way!"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p8_6a
    show hiro2 confused2 at p8_6a
    voice audio.hiro_v_thinking3d
    hi "And weren’t you just saying how you were tired of water, Wolfboy?"

    show natsumi talking3 at p8_4a
    voice audio.natsumi_v_compassion7c
    n "Now, now, let’s not get carried away, you two! We’ll have to be careful around those rocks! I’m sure they’re slippery, and we could hurt ourselves!"
    n "And I don’t think the scoutmasters would allow something like that in the first place."

    show yoichi annoyed1 at p8_5a
    voice audio.yoichi_v_bored1a
    yi "You always gotta take the fun out of everything, Mr. Perfect."

    show lee tired1 at p8_1a
    voice audio.lee_v_hmph1a2
    l "Hmph, you cretins are all looking at this the wrong way! There are bound to be hundreds of delightful specimens to observe around the basin of the falls!"
    l "Ranging from freshwater species to at least twenty different varieties of moss down there, all waiting to be sampled and processed!"

    show keitaro smile1 at p8_7a
    k "{i}(Looks like everyone’s getting along fine…){/i}"
    k "{i}(I wonder if Taiga is still…){/i}"

    show taiga normal2 at p8_8a
    t "..."

    show keitaro surprised1 at p8_7a
    k "{i}(Oh! He seems to be looking calmly at the waterfall….){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Oh! He seems to be looking calmly at the waterfall….){/i}{fast}"
        "Good to see you're in a better mood.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot += 1
            show keitaro talking1 at p8_7a
            voice audio.keitaro_v_taiga2
            k "It’s good to see you’re in a better mood now, Taiga!"

            show taiga angry1 at p8_8a
            voice audio.taiga_v_annoyed2b
            t "Tch… I don’t need you pointing out stupid shit like that."

            show keitaro panic1 at p8_7a
            voice audio.keitaro_v_aah2
            k "A-Ah, I’m sorry, I wasn’t trying to do anything like that…"

            show taiga sigh2 at p8_8a
            voice audio.taiga_v_sigh1
            t "Forget it… You’re just making it worse…"
        "Wanna go swim there later?":
            $ working = True
            $ score_taigatop += 1
            show keitaro talking1 at p8_7a
            voice audio.keitaro_v_taiga3
            k "Wanna go and swim there later?"

            show taiga talking2 at p8_8a
            voice audio.taiga2_v_agree3c
            t "Yeah, that’d be nice."

            show keitaro smile1 at p8_7a
            k "{i}(He seems like he’s in a little bit of a better mood… That’s a relief…){/i}"
        "The hike was worth it, wasn't it?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro talking1 at p8_7a
            voice audio.keitaro_v_taiga3
            k "The hike was worth it, huh Taiga?"

            show taiga talking2 at p8_8a
            voice audio.taiga2_v_agree3c
            t "Yeah. I guess you were right… This place doesn’t look too bad."

            show keitaro smile1 at p8_7a
            k "{i}(He seems like he’s in a little bit of a better mood… That’s a relief…){/i}"

            show keitaro playful1 at p8_7a
            voice audio.keitaro_v_thinking3
            k "It’ll be more fun if you try to smile though~"

            hide taiga3_camp
            hide taiga talking2
            show taiga2_camp at p8_8a
            show taiga2 shy3 at p8_8a
            voice audio.taiga2_v_annoyed1c
            t "*facepalm* If this is your way of starting a conversation, it’s really not doing it for me."

            hide keitaro_camp_camera
            hide keitaro playful1
            show keitaro2_camp_camera at p8_7a
            show keitaro2 awkward2 at p8_7a
            voice audio.keitaro_v_apology1
            k "Ehehe, sorry I’m too lame for you."

            hide taiga2_camp
            hide taiga2 shy3
            show taiga3_camp_blush1 at p8_8a
            show taiga annoyed4 at p8_8a
            voice audio.taiga_v_dumbass9
            t "You’re such a dumbass."
        "It's really beautiful, huh Taiga?":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro talking1 at p8_7a
            voice audio.keitaro_v_taiga3
            k "It’s really beautiful, huh Taiga?"

            show taiga talking2 at p8_8a
            voice audio.taiga_v_agree5a
            t "…It’s loud, but I guess it’s pretty."

            show keitaro smile1 at p8_7a
            k "{i}(He seems like he’s in a little bit of a better mood… That’s a relief…){/i}"

            show keitaro smile2 at p8_7a
            voice audio.keitaro_v_laugh4
            k "Hehe, yeah… It kind of reminds me of you, actually."

            show taiga confused1 at p8_8a
            voice audio.taiga2_v_confused1a
            t "Are you trying to say I’m loud? "

            hide keitaro_camp_camera
            hide keitaro smile2
            show keitaro2_camp_camera at p8_7a
            show keitaro2 compassion3 at p8_7a
            voice audio.keitaro_v_aah2
            k "A-Ah, no, not at all! I-I was just saying that it’s big and powerful, b-but it’s also peaceful and relaxing to look at~! "

            hide taiga3_camp
            hide taiga confused1
            show taiga2_camp at p8_8a
            show taiga2 shy3 at p8_8a
            voice audio.taiga2_v_annoyed1c
            t "*facepalm* If this is your way of starting a conversation, it’s really not doing it for me."

            show keitaro2 awkward2 at p8_7a
            voice audio.keitaro_v_apology1
            k "Ehehe, sorry I’m too lame for you."

            hide taiga2_camp
            hide taiga2 shy3
            show taiga3_camp_blush1 at p8_8a
            show taiga annoyed4 at p8_8a
            voice audio.taiga_v_dumbass9
            t "You’re such a dumbass."

    play sound whistle
    hide keitaro2_camp_camera
    hide keitaro2 awkward2
    show keitaro_camp_camera at p8_7a
    show keitaro surprised3 at p8_7a
    k "...!"

    hide keitaro_camp_camera
    hide keitaro surprised3
    hide taiga3_camp_blush1
    hide taiga annoyed4
    hide taiga3_camp
    hide taiga sigh2
    hide taiga talking2
    hide eduard_camp
    hide lee_camp
    hide lee tired1
    hide eduard laugh1
    hide yoichi annoyed1
    hide natsumi talking3
    hide natsumi_camp
    hide yoichi_camp
    hide hiro2 confused2
    hide hunter talking1
    hide hunter_camp_cap
    hide hiro2_camp
    with dissolve

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    show goro2_camp at p4_3
    show goro2 normal2 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_campers1c
    yo "Alright, campers! We’ve arrived at our destination, the Buddy Falls! "
    yo "This place has been a traditional camping spot for everyone at Camp Buddy since it was discovered, and we’re glad to be taking you all here!"

    show aiden laugh1 at p4_1
    voice audio.aiden_v_amazed1
    a "Hehe, it still takes my breath away every time I see it!"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_conjunction4a
    yo "It’s said that many buddies who have spent time here end up forming bonds for life, and that they never forget the experiences they share here! "

    show yuri talking1 at p4_4
    voice audio.yuri_v_surprised2b
    yu "Ohh~ I hope that you all will be able to make those kinds of fond, boyish memories!"

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_conjunction5a
    yo "And as promised, this is an extension of our vacation, so we’ll be camping out here overnight! You can all swim in the pond below, or just enjoy the scenery!"

    voice audio.yoshinori_v_goro9b
    yo "Now, I believe Sir Goro would like to explain a few rules."

    hide goro2_camp
    hide goro2 normal2
    show goro_camp at p4_3
    show goro talking2 at p4_3
    voice audio.goro_v_ignored1
    g "*ahem* I want to ensure that all of you understand that this place, while beautiful, can be dangerous. "
    g "There are many hazards here, including dangerous rocks and the falls itself. I don’t want anyone getting injured."

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_3
    show goro2 confused1 at p4_3
    voice audio.goro_v_thinking2a
    g "You all must obey all the signs and fences, as they were put up for a reason. If I suspect that any of you are breaking the rules, we'll pack up and return home immediately, for everyone’s safety."

    show goro2 talking4 at p4_3
    voice audio.goro_v_encourage2
    g "You have all proven to be excellent scouts over the past weeks that I’ve been observing you, so I expect the same behavior here. That is all."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you, sir! Once we’re unpacked and the tents are set up, we can all begin to have fun! Let’s do our best to get set up quickly, campers!"

    hide aiden_camp
    hide aiden laugh1
    hide yuri_camp_cap
    hide yuri talking1
    hide yoshinori_camp
    hide yoshinori talking1
    hide goro2_camp
    hide goro2 talking4
    with dissolve

    show keitaro2_camp_camera at left2
    show keitaro2 worry2 at left2
    show taiga2_camp at right2
    show taiga2 annoyed4 at right2
    with dissolve

    voice audio.taiga_v_annoyed4a
    t "Tch…"
    k "{i}(Taiga seems to still get annoyed whenever he sees Scoutmaster Yoshi…){/i}"

    show keitaro2_camp_camera at p8_7a
    show keitaro2 worry2 at p8_7a
    show taiga2_camp at p8_8a
    show taiga2 annoyed4 at p8_8a
    with move

    show lee_camp at p8_1a
    show lee normal1 at p8_1a
    show eduard_camp at p8_2a
    show eduard normal1 at p8_2a
    show hunter_camp_cap at p8_3a
    show hunter smile1 at p8_3a
    show natsumi_camp at p8_4a
    show natsumi normal1 at p8_4a
    show yoichi_camp at p8_5a
    show yoichi normal1 at p8_5a
    show hiro_camp at p8_6a
    show hiro amazed1 at p8_6a
    with dissolve

    voice audio.hiro_v_amazed4
    hi "Oh wow! Did you guys hear that? We’re allowed to swim in the pond!"

    show yoichi talking2 at p8_5a
    voice audio.yoichi_v_agree8a
    yi "Alright, I’m jumping off the top. Who’s coming with me?"

    show natsumi angry2 at p8_4a
    voice audio.natsumi_v_yoichi7
    n "Not even a minute in and you’re already planning to break the rules, Yoichi! Haven’t you been listening?"

    show yoichi talking1 at p8_5a
    voice audio.yoichi_v_rush4b
    yi "Ugh, come on, Mr. Perfect! Can’t you let me do something cool for once?!"

    show natsumi talking2 at p8_4a
    voice audio.natsumi_v_unsure1
    n "Well, the fact that we’re reliving a moment our scoutmasters have been through when they were just scouts is already cool!"

    show hunter thinking2 at p8_3a
    voice audio.hunter_v_thinking3
    hu "Do you guys think the stuff they said about this place ‘strengthening bonds’ is true? "

    show yoichi playful3 at p8_5a
    voice audio.yoichi_v_hah1
    yi "Hah! Don’t tell me you believed any of that, Twinkerbell?! That’s just—"

    hide taiga2_camp
    hide taiga2 annoyed4
    show taiga3_camp at p8_8a
    show taiga annoyed4 at p8_8a
    voice audio.taiga2_v_annoyed1d
    t "That’s just some stupid thing that he made up so that everyone would participate."

    show yoichi confused1 at p8_5a
    voice audio.yoichi_v_confused1
    yi "Wow, you took the words right out of my mouth. I thought you weren't in the mood to chat, since you’re so pissed off over there."

    hide taiga3_camp
    hide taiga annoyed4
    show taiga2_camp at p8_8a
    show taiga2 thinking2 at p8_8a
    t "..."

    show yoichi talking2 at p8_5a
    voice audio.yoichi_v_lame1
    yi "What? No comebacks? That’s new."

    show natsumi angry2 at p8_4a
    voice audio.natsumi_v_yoichi7
    n "Y-Yoichi! Stop provoking Taiga…!"

    show hiro confused1 at p8_6a
    voice audio.hiro_v_conjunction2a
    hi "Well… Even Keitaro’s chatting with him and ignoring all of us."

    hide keitaro2_camp_camera
    hide keitaro2 worry2
    show keitaro_camp_camera at p8_7a
    show keitaro surprised1 at p8_7a
    voice audio.keitaro_v_surprised6
    k "A-Ack…! I didn’t mean to! I promise I was listening though!"

    show eduard talking2 at p8_2a
    voice audio.eduard_v_conjunction3a
    e "Wait, I’m actually curious now. Going back to the blonde’s question, do you guys think that the legends about these falls are true?"

    show natsumi talking2 at p8_4a
    voice audio.natsumi_v_unsure1
    n "I don’t know, but I honestly think that could be a true story! "
    n "The scoutmasters did say they made special memories here, so maybe it’s how they have so many lasting friendships with each other?"

    show yoichi annoyed5 at p8_5a
    voice audio.yoichi_v_unsure1
    yi "*facepalm* I can’t believe we’re still talking about this."

    show hunter talking2 at p8_3a
    voice audio.hunter_v_conjunction4b1
    hu "Well… I did read a camp history book that Ms. Yuri let me borrow called “The Waters of Everlasting Bonds.”"

    voice audio.hunter_v_conjunction2a
    hu "It said that there’s an enchanted spring seated deep within a forest…"
    hu "…And that two unlikely friends went into the waters bare in both mind and body during a full moon, and they developed a special bond that lasted forever…"

    show taiga2 thinking2 at p8_8a
    t "..."

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at p8_7a
    show keitaro2 thinking1 at p8_7a
    k "..."

    show yoichi annoyed1 at p8_5a
    voice audio.yoichi_v_unimpressed3
    yi "Do you realize… just how stupid all of that sounded?!"

    show hiro confused1 at p8_6a
    voice audio.hiro_v_question1
    hi "And they went there naked too? That sounds an awful lot like one of Ms. Yuri’s fanfics."

    show lee talking3 at p8_1a
    voice audio.lee_v_impossible1
    l "I, too, cannot comprehend how we are entertaining this topic. It’s nothing but folklore to enforce a narrative befitting of their intended message. "
    l "It’s obvious that their claim of 'miracle' is nothing more but a metaphor for their nostalgia of this place. "

    show yoichi playful3 at p8_5a
    voice audio.yoichi_v_rush4d
    yi "Come on, Torch-head, let’s ditch Four-eyes while he’s still in the middle of his nonsense."

    show hiro talking1 at p8_6a
    voice audio.hiro_v_wait1
    hi "W-Wait, where are we going?"

    show yoichi playful1 at p8_5a
    voice audio.yoichi_v_rush3
    yi "Let’s go and see who can make a bigger cannonball before Mr. Perfect can stop us!"

    hide yoichi_camp
    hide yoichi playful1
    hide hiro_camp
    hide hiro talking1
    with dissolve

    show natsumi angry2 at p8_4a
    voice audio.natsumi_v_yoichi7
    n "Yoichi! Where are you taking Hiro?! We were supposed to set up our tents first!"

    show hunter talking4 at p8_3a
    voice audio.hunter_v_compassion1b
    hu "Don’t worry, Natsumi. I can help. Keitaro taught me how to assemble tents. "

    show natsumi compassion1 at p8_4a
    voice audio.natsumi_v_aww1
    n "Aww, that’s really helpful of you, Hunter~ "

    show natsumi talking1 at p8_4a
    voice audio.natsumi_v_idea1
    n "Tell you what, once we finish setting up, I’ll ask Scoutmaster Yoshi to help you find the perfect scenery for your drawing! I’m sure he knows the best view around here!"

    show hunter talking4 at p8_3a
    voice audio.hunter_v_gratitude2
    hu "T-Thanks, that would be nice…"

    show natsumi talking2 at p8_4a
    voice audio.natsumi_v_agree5a
    n "Alright then, we’ll be going ahead, everyone! See you later, Keitaro! …And friends!"

    hide natsumi_camp
    hide natsumi talking2
    hide hunter_camp_cap
    hide hunter talking4
    with dissolve

    show lee_camp at p4_1
    show lee talking3 at p4_1
    show eduard_camp at p4_2
    show eduard annoyed1 at p4_2
    show keitaro2_camp_camera at p4_3
    show keitaro2 awkward1 at p4_3
    show taiga2_camp at p4_4
    show taiga2 thinking2 at p4_4
    with move

    voice audio.lee_v_conjunction3a1
    l "…And as much as I indulge into the genre of fantasy, I do not apply it to real situations! Thus, a body of water claimed to have social benefits is absolutely preposterous from a scientific perspective-"

    show eduard annoyed2 at p4_2
    voice audio.eduard_v_lee7
    e "You can stop your monologue now, Lee. They’re gone."

    show lee surprised1 at p4_1
    voice audio.lee_v_surprised1c
    l "*gasp* How insulting! I choose to partake in an intellectual discussion with those morons and they abandon me!"

    show eduard relief1 at p4_2
    voice audio.eduard_v_thinking2a
    e "Even I wasn’t listening. No one’s listening."

    hide taiga2_camp
    hide taiga2 thinking2
    show taiga3_camp at p4_4
    show taiga talking1 at p4_4
    voice audio.taiga2_v_rush2c
    t "Let’s just go unpack our stuff."

    hide taiga3_camp
    hide taiga talking1
    with dissolve

    show lee talking1 at p4_1
    voice audio.lee_v_agree3b1
    l "O-Of course…!"

    show eduard talking1 at p4_2
    voice audio.eduard_v_taiga6
    e "We’re coming, Taiga!"

    hide eduard_camp
    hide eduard talking1
    hide lee_camp
    hide lee talking1
    with dissolve

    show keitaro2_camp_camera at center
    show keitaro2 confused1 at center
    with move

    k "{i}(That was unexpected… Taiga just tried to join in on the conversation with everyone.){/i}"
    k "{i}(I guess he’s trying to shake off the bad mood from earlier?){/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    play sound trekking
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound bagdrop
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_base_day_tent with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop
    play bgsound birds loop
    play bgsound2 sfxloop_waterfallbase loop

    show keitaro_camp_camera at p4_1
    show keitaro relief1 at p4_1
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show eduard_camp at p4_3
    show eduard normal2 at p4_3
    show lee_camp at p4_4
    show lee normal2 at p4_4
    voice audio.keitaro_v_relief4
    k "Whew… All set up!"

    show eduard angry2 at p4_3
    voice audio.eduard_v_annoyed5b
    e "Can you believe how much of a hassle this is?! We had to take this tent down and assemble it again in just one morning?!"

    show lee talking2 at p4_4
    voice audio.lee_v_agree1a
    l "Indeed. Their claims of a vacation have been inaccurate thus far. It is more closely related to a grueling workout!"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_unsure2
    k "Maybe you guys can take a dip to freshen up!"

    show eduard talking1 at p4_3
    voice audio.eduard_v_omg1
    e "OMG. That’s a fabulous idea! I’ve been DYING for a freshwater detox after those days at the beach!"
    e "Even my sweat is already salty."

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction3d1
    l "Well, sweat is commonly salty by default. Even though sweat is mostly made up of water, there are small amounts of other chemical compounds that—"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_lee4
    e "NOT interested, Lee. But you’re welcome to join me, either way~"

    show lee talking2 at p4_4
    voice audio.lee_v_compassion2a
    l "Ah! Indubitably! I do want to examine the hundreds of snails and slugs found at the base of the waterfall!"
    l "And not only that, fresh water is home to tons of different algae, worms, and amphibians!"

    show lee talking1 at p4_4
    voice audio.lee_v_rush1
    l "Let’s not waste any more time, Eduard! We shall indulge ourselves in this abundant spring of knowledge!"

    show eduard surprised3 at p4_3
    voice audio.eduard_v_surprised2e
    e "W-Wait, what?! S-Snails? Slugs? Worms???!!!"

    show lee_camp at p4_3
    show lee normal1 at p4_3
    with move

    show eduard_camp at p5_4
    show eduard worry1 at p5_4
    show lee_camp at p5_5
    show lee normal1 at p5_5
    with move

    voice audio.eduard_v_disagree3
    e "W-Wait! I changed my mind! I wanna go back to the beach!!!!!"

    hide eduard_camp
    hide eduard worry1
    hide lee_camp
    hide lee normal1
    with moveoutright

    show keitaro_camp_camera at left2
    show keitaro laugh1 at left2
    show taiga3_camp at right2
    show taiga normal1 at right2
    with move

    voice audio.keitaro_v_laugh6
    k "Haha, Eduard and Lee sure are fun people to be around. I get why you’re friends with them."

    show taiga talking5 at right2
    voice audio.taiga2_v_agree3c
    t "Yeah, they're annoying sometimes, but they make things interesting."

    show taiga confused2 at right2
    voice audio.taiga2_v_thinking2a
    t "What about you? Don’t you have something to do?"
    t "I bet those friends of yours invited you to something else again."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2b
    k "A-Ahh, actually they didn’t. I think they already know by now that I’ll choose to hang out with you."

    hide taiga3_camp
    hide taiga confused2
    show taiga2_camp at right2
    show taiga2 shy1 at right2
    voice audio.taiga_v_dumbass9
    t "S-Shut up, you dumbass. As if I care who you hang out with."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, they’re probably busy with their own stuff anyway. I’m fine staying here with you, though!"
    k "I know you hate crowds. Do you wanna go somewhere relaxing?"

    show keitaro laugh1 at left2

    k "Some of the campers are heading up to higher ground to see the view. Maybe it’s worth checking out too?"

    hide taiga2_camp
    hide taiga2 shy1
    show taiga3_camp at right2
    show taiga talking2 at right2
    voice audio.taiga_v_conjunction2c
    t "Well—"

    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga surprised2 at p4_2
    with move

    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_greeting3c
    yo "Hello, boys!"

    show taiga annoyed1 at p4_2
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting4a
    k "Oh, hello Scoutmaster Yoshi and Hunter! "

    show yoshinori laugh1 at p4_3
    voice audio.yoshinori_v_laugh1
    yo "Haha, I couldn't help but overhear you two talking—are you interested in hiking up the falls?"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ah, well—"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction8b
    yo "I was going to take Hunter up there with me. If you guys are interested, you can come along."

    show hunter talking4 at p4_4
    voice audio.hunter_v_agree4c1
    hu "Scoutmaster Yoshi says the view up there is perfect for my drawing! I can’t wait!"
    hu "I thought you might want to come too, Keitaro! Maybe you can take a picture there as well?"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! That sounds nice! I haven’t used my camera much this trip after all!"

    show yoshinori smile1 at p4_3
    voice audio.yoshinori_v_agree6c
    yo "It’s settled then! I’ll take you both up there!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_taiga2
    yo "Taiga, you should come along too!"

    show taiga talking2 at p4_2
    voice audio.taiga2_v_disagree2a
    t "No thanks, I’m not interested."

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_worry1a
    yo "Are you sure? You really can’t miss out on opportunities like this! You're the first ones in the new generation of campers to come here, so you don't want to miss this once-in-a-lifetime chance!"
    yo "Who knows? Maybe you’ll get to experience the life-changing event and strengthen your bond with your friends~! "

    show taiga angry6 at p4_2
    voice audio.taiga_v_angry3a
    t "Grrr…"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_yoshinori3
    k "U-Umm, Scoutmaster Yoshi? I think you and Hunter can go ahead! I’ll stay here with Taiga!"

    show taiga panic1 at p4_2
    voice audio.taiga_v_keitaro1g
    t "H-Hey, Keitaro…!"

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_compassion4a
    yo "That’s such a shame though, it would be such a great addition to your photo collection!"

    show taiga angry1 at p4_2
    voice audio.taiga_v_annoyed2b
    t "Tch…! "

    show taiga talking1 at p4_2
    voice audio.taiga_v_agree3a
    t "Fine. I’ll come along too."

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at p4_1
    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_taiga6
    k "Y-You don’t have to, Taiga…!"

    show taiga annoyed4 at p4_2
    voice audio.taiga_v_dummy5a
    t "I don’t want you blaming me for missing out on some good pic later ‘cause we stayed down here."

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at p4_1
    show keitaro compassion1 at p4_1
    voice audio.keitaro_v_aww1
    k "Aww, Taiga..."

    show yoshinori grin1 at p4_3
    voice audio.yoshinori_v_confident1
    yo "Excellent! Come along then, scouts! We’ve got a little bit of a climb ahead of us!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Scoutmaster Yoshi guided us to the top of the falls, making sure we were careful to avoid any slick areas or sharp rocks…{/i}"
    k "{i}While we were hiking, I noticed he was trying his best to get on Taiga’s good side… {/i}"
    k "{i}Taiga, on the other hand, is obviously angry at him still… I think Scoutmaster Yoshi’s persistence is making things worse between them…{/i}"
    scene cg black with fade
    play sound trekking
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound trekking
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_top_day with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound birds loop
    play bgsound2 sfxloop_waterfalltop loop

    show taiga3_camp at p4_1
    show taiga normal1 at p4_1
    show keitaro_camp_camera at p4_2
    show keitaro amazed1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show hunter_camp_cap at p4_4
    show hunter amazed1 at p4_4
    voice audio.yoshinori_v_agree6c
    yo "And here we are! The top of the falls!"

    show hunter amazed2 at p4_4
    voice audio.hunter_v_amazed3
    hu "W-Wow…! It’s so beautiful!!"

    show keitaro excited1 at p4_2
    voice audio.keitaro_v_agree4c
    k "Yeah! I have to snap a pic!"

    show keitaro amazed1 at p4_2
    voice audio.keitaro_v_impressed2
    play sound camerashot
    k "Wahhh… It’s so cool!" with flash

    show yoshinori laugh1 at p4_3
    voice audio.yoshinori_v_agree2a
    yo "It definitely is! You can see far off into the distance!"
    yo "As you can see, there’s the mountains far to the north of here!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction3a
    yo "Next to it is the large flat greenery where we had our first camping trip this term!"
    yo "There's even a river that snakes through it! Isn't that amazing?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree2
    k "It really is, sir! I wish the others could see it too!"

    show hunter talking4 at p4_4
    voice audio.hunter_v_laugh1
    hu "Wow, I’m so glad I hiked up here! I wouldn’t want to miss this view!"

    show yoshinori laugh1 at p4_3
    voice audio.yoshinori_v_laugh1
    yo "Haha, I knew you boys would love it! This view hasn’t changed a bit over the years!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "As a matter of fact, something very special happened to me here a long time ago, when I was a scout just like you guys!"
    yo "Looking at how beautiful it is, it makes you start to think that maybe that rumor about magical properties is true, huh?"

    show yoshinori sigh2 at p4_3
    voice audio.yoshinori_v_sigh2
    yo "Ah… I wish we had brought last year’s batch here too… Maybe things would’ve turned out differently…"

    hide taiga3_camp
    hide taiga normal1
    show taiga2_camp at p4_1
    show taiga2 angry1 at p4_1
    t "..."

    show hunter thinking2 at p4_4
    voice audio.hunter_v_thinking4
    hu "A-Ah, if you’ll excuse me, sir, I’ll find a spot where I can draw…! "

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_agree2b
    yo "Certainly, Hunter! Just make sure to stay within the railings!"

    show hunter talking1 at p4_4
    voice audio.hunter_v_yessir1c
    hu "Yes, sir! I will!"

    hide hunter_camp_cap
    hide hunter talking1
    with dissolve

    show taiga2_camp at left
    show taiga2 angry7 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show yoshinori_camp at right
    show yoshinori normal1 at right
    with move

    t "..."

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at center
    show keitaro2 worry2 at center
    k "..."

    show yoshinori talking1 at right
    voice audio.yoshinori_v_idea3a
    yo "Ah! I just had the most wonderful idea!"

    show yoshinori_camp at right2
    show yoshinori talking2 at right2
    with move

    voice audio.yoshinori_v_keitaro1
    yo "Keitaro, may I borrow your camera for a second?"

    hide keitaro2_camp_camera
    hide keitaro2 worry2
    show keitaro_camp_camera at center
    show keitaro talking2 at center
    voice audio.keitaro_v_sure1
    k "S-Sure, Scoutmaster Yoshi…"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro_camp at center
    show keitaro normal2 at center
    with dissolve

    show yoshinori_camp at left
    show yoshinori talking1 at left
    show taiga2_camp at right4
    show taiga2 angry1 at right4
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    with move

    voice audio.yoshinori_v_agree6e
    yo "Alright! How about I take a picture of you two with the view in the background?"
    yo "Our goal here is to make the greatest memory after all, right?"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_keitaro2
    yo "Keitaro! You don't mind letting Taiga keep one of your pictures, right? He can always have it as a reminder of this special moment!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking2
    k "Umm, sir…"

    hide taiga2_camp
    hide taiga2 angry1
    show taiga3_camp at right4
    show taiga talking2 at right4
    voice audio.taiga2_v_disagree2a
    t "No thanks. I don’t want a stupid picture."

    show yoshinori talking3 at left
    voice audio.yoshinori_v_confused4c2
    yo "Come on, isn’t that the hip thing nowadays? What do you call that? A selfie?"
    yo "Since you two have been getting along so well, it’ll be a nice souvenir of this breathtaking view!"

    hide taiga3_camp
    hide taiga talking2
    show taiga_camp at right4
    show taiga angry2 at right4
    show yoshinori surprised1 at left
    voice audio.taiga_v_worry1c
    t "I just said I don’t want to! Can’t you just leave me alone?!"
    t "Quit trying to force something here! If I wanted to take a picture, then I would! I don’t need your help!"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_yoshinori4
    k "S-Scoutmaster Yoshi, i-it’s okay…. I don’t think Taiga needs to-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoshinori angry2 at left
    voice audio.yoshinori_v_taiga5
    yo "Taiga! That’s not how a scout should act! I’m just trying to help you open up to those around you more!"
    yo "We both know you had a rough start this term, especially with Keitaro. It's about time we fixed that!"

    show taiga angry2 at right4
    voice audio.taiga_v_angry2a
    t "Why the hell are you treating me like I’m some kind of monster?!"

    hide yoshinori_camp
    hide yoshinori angry2
    show yoshinori2_camp at left
    show yoshinori2 angry2 at left
    voice audio.yoshinori_v_angry1
    yo "Can't you hear yourself right now? You've been so full of spite recently, Taiga! Maybe if you try and see what I’m doing for you, everything will be much better."

    voice audio.taiga_v_surprised1b
    t "Better?! Sticking your nose in other people's shit is only making things worse, just like back then!"

    show yoshinori2 sad2 at left
    voice audio.yoshinori_v_scared1
    yo "If you just give me a chance to help you move on from your past, we can make things work-"

    show yoshinori2_camp at center
    show yoshinori2 sad2 at center
    with move

    hide yoshinori2_camp
    hide yoshinori2 sad2
    show yoshinori_camp at left
    show yoshinori surprised1 at left
    show taiga_camp at center
    show taiga angry2 at center
    show keitaro2_camp at right
    show keitaro2 worry1 at right
    with vpunch

    play music where_am_i loop
    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right
    show keitaro surprised1 at right
    voice audio.taiga_vst6_line1
    t "Get your fucking hands off me!!!"

    voice audio.yoshinori_vst6_line1
    yo "Ngh!!!"

    show keitaro panic1 at right
    voice audio.keitaro_vst6_line1
    k "M-My camera…!!"

    show yoshinori surprised2 at left
    yo "...!"

    show taiga annoyed2 at center
    voice audio.taiga_vst6_line2
    t "A-Are you fucking kidding me?! Look what just happened!"

    show yoshinori sad2 at left
    voice audio.yoshinori_vst6_line2
    yo "I-I apologize, Keitaro, I-"

    show taiga angry2 at center
    voice audio.taiga_vst6_line3
    t "This is all your fault! You’ve been so fucking persistent the whole goddamn trip!"

    show yoshinori angry4 at left
    voice audio.yoshinori_vst6_line3
    yo "Watch your mouth, Taiga! I'm only doing all these things for your sake!"

    voice audio.yoshinori_vst6_line4
    yo "You have no reason to be so hostile towards me when I've shown you nothing but patience and understanding!"

    show taiga annoyed2 at center
    voice audio.taiga_vst6_line4
    t "You seriously think you've been patient and understanding with me?! You keep trying to force me to change!"

    voice audio.taiga_vst6_line5
    t "Just admit it already! You just think I'm gonna screw up again like last year!"

    voice audio.taiga_vst6_line6
    t "I don't know why you even let me come back here in the first place!"

    hide yoshinori_camp
    hide yoshinori angry5
    show yoshinori2_camp at left
    show yoshinori2 angry5 at left
    voice audio.yoshinori_vst6_line5
    yo "Taiga, you know I did that to give you another chance to make things right! I'm doing everything I can to make sure that happens!"

    show taiga angry2 at center
    voice audio.taiga_vst6_line7
    t "I'm the one who fucked up, so let me figure out how to fix it by myself!"

    hide yoshinori2_camp
    hide yoshinori2 angry5
    show yoshinori_camp at left
    show yoshinori angry2 at left
    voice audio.yoshinori_vst6_line6
    yo "Your stubborn attitude has gone too far! If you're going to keep pushing me away, then I don't know what to do with you anymore!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at right
    show keitaro2 worry1 at right
    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at center
    show taiga panic2 at center
    voice audio.taiga_v_pain3
    t "Hngh…! "

    hide taiga3_camp
    hide taiga panic2
    with moveoutright

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    with move

    yo "..."

    show keitaro2 sad1 at right2
    k "..."

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_apology1
    yo "I apologize about your camera, Keitaro. Aiden and I will make sure to retrieve it for you right away."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_but2
    k "B-But sir, what about Taiga…?"

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_compassion2a
    yo "Please don’t worry about him. I’ll handle him later…"

    voice audio.yoshinori_v_hunter1
    yo "Hunter! I’m sorry to cut your work short, but we need to go back to the campsite for now…!"

    show yoshinori_camp at left
    show yoshinori serious1 at left
    show keitaro2_camp at center
    show keitaro2 worry1 at center
    with move

    show hunter_camp_cap at right
    show hunter talking1 at right
    with dissolve

    voice audio.hunter_v_yessir1c
    hu "A-Ah, yes, sir…!"

    show yoshinori talking5 at left
    voice audio.yoshinori_v_rush3
    yo "Now please follow me, you two."

    hide yoshinori_camp
    hide yoshinori talking5
    with dissolve

    show keitaro2_camp at left2
    show keitaro2 sad1 at left2
    show hunter_camp_cap at right2
    show hunter talking1 at right2
    with move

    hide hunter_camp_cap
    hide hunter talking1
    show hunter2_camp_cap at right2
    show hunter2 sad2 at right2
    voice audio.hunter_v_apology6a3
    hu "I’m sorry about what happened, Keitaro… I kind of overheard everything…."

    show keitaro2 sigh1 at left2
    voice audio.keitaro_v_sigh5
    k "*sigh* Let’s just follow Scoutmaster Yoshi back to the campsite..."

    show hunter2 sad3 at right2
    voice audio.hunter_v_doubt3
    hu "Why don’t you stay with us for now… at least until both Scoutmaster Yoshi and Taiga calm down…?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_agree5c
    k "Alright…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Everything happened so fast... I knew Taiga has been annoyed with Scoutmaster Yoshi since last night, but I didn't expect things to turn out this bad..{/i}"
    k "{i}As Hunter and I hiked back down, I couldn’t help but worry about what Taiga was feeling right now…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_tent_sunset with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny_slow loop
    play bgsound night loop

    show natsumi2_camp at p5_1
    show natsumi2 sad1 at p5_1
    show hunter2_camp_cap at p5_2
    show hunter2 normal1 at p5_2
    show keitaro2_camp at p5_3
    show keitaro2 sad1 at p5_3
    show hiro_camp at p5_4
    show hiro angry1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.hiro_v_panic5
    hi "And Scoutmaster Yoshi just let him get away with it?! How did he not punish him for that?!"

    show yoichi talking1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "He’s lucky I wasn’t there, or I would have thrown him right over the falls!"

    show natsumi2 confused3 at p5_1
    voice audio.natsumi_v_question1
    n "Are you not upset with him at all, Keitaro?"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_disagree3c
    k "N-Not at all, really… Don't get me wrong, I'm upset about my camera, but I'm more worried about Taiga..."
    k "He and Scoutmaster Yoshi must've had a lot of tension in the past for them to argue like that...."

    show yoichi talking3 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Well, either way, that little brat’s done for now. Once the old geezer hears about this, he’ll be kicked out of camp for sure."

    show hiro angry2 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph! Serves him right! That’s what he gets for being so mean all the time!"

    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_hiro11
    k "H-Hiro… I know this is hard to believe, but he really hasn’t been mean to me the last few days..."
    k "Even today, he was chatting with me normally, and agreed to come to the top of the falls with me. "

    show hunter2 talking1 at p5_2
    voice audio.hunter_v_agree1a
    hu "That’s true… I was surprised he decided to come with us. And the whole way up, he never said a mean word to Keitaro…"

    hide natsumi2_camp
    hide natsumi2 confused3
    show natsumi_camp at p5_1
    show natsumi sad2 at p5_1
    voice audio.natsumi_v_unsure1c
    n "W-Well, let’s try not to dwell too much on Taiga right now… There’s nothing we can do about it, after all… "

    show natsumi thinking1 at p5_1
    voice audio.natsumi_v_thinking2a
    n "What about your camera though, Keitaro? Do you think it’ll be alright?"

    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_conjunction2c
    k "It didn’t seem like it fell too far, and it didn’t break into pieces so it might be okay… But the water from the falls has definitely soaked it by now…"

    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_unsure1b
    n "Well, you mentioned that the scoutmasters would be going to retrieve it, right? I’m sure they can recover it. Sir Aiden will be able to fix anything that’s broken too!"

    show keitaro2 sad2 at p5_3
    voice audio.keitaro_v_agree4d
    k "Y-Yeah..."

    show hiro talking1 at p5_4
    voice audio.hiro_v_hungry1
    hi "Hey, you know what always cheers me up? Food! Why don’t we go and get you something to eat, Keitaro?"

    show hunter2 smile1 at p5_2
    voice audio.hunter_v_agree1a
    hu "That’s right! We skipped lunch to hike today, so you must be starving!"

    show keitaro2 talking2 at p5_3
    voice audio.keitaro_v_agree5b
    k "Alright, everyone…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_scoutmaster_sunset with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound night loop

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show aiden_camp at right2
    show aiden worry1 at right2
    voice audio.aiden_v_amazed3
    a "Wow, I can’t believe that Taiga really blew up at you like that… I knew the dude was hotheaded, but not that much…"

    show yoshinori sigh1 at left2
    voice audio.yoshinori_v_sigh1
    yo "Yeah… And I was trying to be a good scoutmaster, taking extra care of him…"
    yo "I thought it was my duty to help him recover after that whole incident…"

    show aiden_camp at center
    show aiden sad5 at center
    with move

    a "*pats Yoshinori on the shoulder*"

    show aiden sad3 at center
    voice audio.aiden_v_agree5c
    a "Yeah, I understand, Yoshi… You were just trying to keep a close eye on him. "
    a "I know you didn’t mean to make him angry like that or whatever…"

    show yoshinori confused2 at left2
    voice audio.yoshinori_v_thinking1
    yo "I just don’t get it though, Aiden… Why is he being this stubborn? Doesn’t he realize that I was just trying to help?"

    show aiden sad1 at center
    voice audio.aiden_v_conjunction2a
    a "Well... You might have come off a little strong..."

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_doubt1c
    yo "Really...? I thought I was being appropriate.... If that won't work, then I don't know how else to deal with Taiga...."

    show aiden thinking1 at center
    voice audio.aiden_v_thinking2
    a "Don't you think it's about time you tell Gramps about this? I mean... maybe he'll know what to do."

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_conjunction8d
    yo "Actually, I was hoping you could keep this between us..."

    hide aiden_camp
    hide aiden tired2
    show aiden2_camp at center
    show aiden2 worry1 at center
    voice audio.aiden_v_doubt2
    a "Are you sure that's a good idea? You know Gramps doesn't like secrets..."

    show yoshinori talking6 at left2
    voice audio.yoshinori_v_compassion2a
    yo "Just trust me for now, Aiden... I'll make sure I deal with all of this properly."

    hide aiden2_camp
    hide aiden2 worry1
    show aiden_camp at center
    show aiden talking2 at center
    voice audio.aiden_v_agree3f
    a "Sure, Yoshi. You know I've always got your back. But you should think about this when we get back to camp. "

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_scared1
    yo "I will, I promise. But for now, we need to retrieve Keitaro's camera before it gets dark…"

    show aiden talking1 at center
    voice audio.aiden_v_agree7a
    a "Oh, sure! I'll grab the stuff we need!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_top_sunset with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 sfxloop_waterfalltop loop

    show taiga3_camp at center
    show taiga annoyed4 at center
    voice audio.taiga_v_annoyed2b
    t "Tch… I can’t believe I have to do this…"

    show taiga angry3 at center
    voice audio.taiga_v_angry3a
    t "Grr… This is so stupid, if it weren’t for Yoshinori none of this would have happened…"
    t "He really went too far this time…"

    show taiga annoyed2 at center
    voice audio.taiga_v_unwell1
    t "What is he even trying to do anyway?! I was getting along with Keitaro just fine without his help…"
    t "And he keeps fucking comparing everything to last year… He’s gotta be doing that on purpose!"

    show taiga angry3 at center
    voice audio.taiga_v_angry3c2
    t "Grrr…"

    show taiga sigh2 at center
    voice audio.taiga_v_sigh2
    t "Fuck this… I better get this over with…"

    show taiga3_camp at left
    show taiga surprised1 at left
    with move

    voice audio.taiga2_v_surprised3b
    t "There it is… "

    hide taiga3_camp
    hide taiga surprised1
    with dissolve

    voice audio.taiga2_v_panic1b
    t "It’s too steep…"

    voice audio.taiga_v_pain3
    t "…Kkh!"

    play sound fallingrocks
    voice audio.taiga_v_rage1
    t "S-Shit…! " with vpunch

    voice audio.taiga2_v_relief2a
    t "That was close…"

    voice audio.taiga_v_surprised4a
    t "Grrrhh…!"

    voice audio.taiga_v_surprised4b
    t "J-Just a little bit further… I can almost reach it…"

    show yoshinori_camp at p5_4
    show yoshinori talking2 at p5_4
    show aiden2_camp at p5_5
    show aiden2 normal1 at p5_5
    with dissolve

    voice audio.yoshinori_v_agree6a
    yo "Alright, Aiden. It should be just below that sign."

    voice audio.taiga_v_surprised5c
    t "!!!"

    show aiden2 panic1 at p5_5
    voice audio.aiden_v_sigh3
    a "Sheesh… Looks dangerous."

    show yoshinori talking3 at p5_4
    voice audio.yoshinori_v_worry2a
    yo "Don’t worry, I’ll set up the ropes over here and-"

    show yoshinori_camp at p5_2
    show yoshinori panic1 at p5_2
    with move

    $ renpy.pause (0.5, hard=True)
    voice audio.yoshinori_v_taiga5
    yo "TAIGA?!" with vpunch

    voice audio.taiga_v_rage2
    t "Fuck…!"

    show yoshinori surprised1 at p5_2
    voice audio.yoshinori_v_surprised1b
    yo "What on earth are you doing down there?!"

    hide aiden2_camp
    hide aiden2 talking2
    show aiden_camp at p5_5
    show aiden talking2 at p5_5
    voice audio.aiden_v_compassion3c
    a "Hang on, buddy! We’ll come and get you!"

    show aiden_camp at p5_3
    show aiden worry1 at p5_3
    with move

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at p5_2
    show yoshinori2 talking2 at p5_2
    voice audio.yoshinori_v_taiga5
    yo "Taiga, we’re coming down! Stay where you are!"

    voice audio.taiga_v_denial2a
    t "I-I’m fine! I don’t need your-"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p5_2
    show yoshinori angry2 at p5_2
    voice audio.yoshinori_v_angry2
    yo "ENOUGH! No back-talking! Aiden is coming to get you, and you WILL stay where you are!" with vpunch

    show aiden talking2 at p5_3
    voice audio.aiden_v_confident1
    a "Hold still, Taiga… I’ll be right there…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound fallingrocks
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_top_sunset with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop
    play bgsound2 sfxloop_waterfalltop loop

    show taiga2_camp2 at left
    show taiga2 angry1 at left
    show yoshinori_camp at center
    show yoshinori angry2 at center
    show aiden_camp at right
    show aiden worry1 at right
    voice audio.yoshinori_v_taiga1
    yo "What were you thinking, Taiga?!"
    t "..."

    hide yoshinori_camp
    hide yoshinori angry2
    show yoshinori2_camp at center
    show yoshinori2 angry4 at center
    voice audio.yoshinori_v_rage1
    yo "We made these rules for a reason!! Not only should you not be up here, but you went past the fence without anyone to watch you! "
    yo "You don’t even have any proper safety gear! You could have fallen and gotten injured, or even killed!"

    voice audio.aiden_v_yoshinori2
    a "Yoshi… He was carrying this when I grabbed him…"

    hide yoshinori2_camp
    hide yoshinori2 angry4
    show yoshinori_camp at center
    show yoshinori confused3 at center
    voice audio.yoshinori_v_confused4a
    yo "This is… Keitaro’s camera?"

    show taiga2 annoyed1 at left
    t "..."

    show yoshinori sigh1 at center
    voice audio.yoshinori_v_sigh2
    yo "*sigh* You know you could’ve asked us to help you get it, if that’s what you were trying to do."

    show yoshinori sad1 at center
    yo "I still can’t believe you carelessly put yourself in danger, without regarding anyone else!"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_request1
    yo "If Sir Goro were to find out about this, you’d be expelled right away, regardless of your intentions!"

    show taiga2 annoyed4 at left
    t "..."

    voice audio.yoshinori_v_conjunction8a
    yo "Well? Do you have anything to say for yourself?!"

    show taiga2 annoyed2 at left
    voice audio.taiga_v_youdontunderstand1
    t "I was just trying to help... Not that you'd understand anyway…"

    show yoshinori surprised2 at center
    yo "..."

    show taiga2 annoyed4 at left
    voice audio.taiga_v_agree3b
    t "I get it. I won't do anything else."

    hide taiga2_camp2
    hide taiga2 annoyed4
    with dissolve

    show yoshinori sad2 at center
    voice audio.yoshinori_v_taiga3
    yo "Taiga…"

    show aiden worry1 at right
    voice audio.aiden_v_yoshinori2
    a "Come on, Yoshi… We should go too… "

    show yoshinori sigh2 at center
    yo "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_waterfall_base_night_tent with fade
    $ location = location_waterfall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 sfxloop_waterfallbase loop
    play music summer_beetle_slow loop

    show felix_camp at p7_1d
    show felix normal1 at p7_1d
    show seto_camp at p7_2d
    show seto normal1 at p7_2d
    show yoichi_camp at p7_3d
    show yoichi laugh1 at p7_3d
    show natsumi_camp at p7_4d
    show natsumi annoyed1 at p7_4d
    show hunter2_camp_cap at p7_5d
    show hunter2 normal1 at p7_5d
    show hiro_camp at p7_6d
    show hiro normal1 at p7_6d
    show keitaro2_camp at p7_7d
    show keitaro2 sad1 at p7_7d
    voice audio.yoichi_v_happy3
    yi "Hahaha! Y'all should’ve seen the look on Mr. Perfect’s face when he got out of the pond without his pants!"

    show natsumi angry2 at p7_4d
    voice audio.natsumi_v_annoyed4a
    n "H-Hey! That was a very immature prank, Yoichi! "

    show yoichi playful3 at p7_3d
    voice audio.yoichi_v_omg1
    yi "I can’t get over how stupidly long your dick is! For a second, I thought you had a third leg. Bwahahaha!!"

    show natsumi angry1 at p7_4d
    voice audio.natsumi_v_yoichi7
    n "This is a very inappropriate topic for a sausage dinner!"

    show yoichi laugh5 at p7_3d
    voice audio.yoichi_v_happy4
    yi "Well, I’m talking about sausages alright. A foot-long one! Bwahahaha!!"

    show felix thinking1 at p7_1d
    voice audio.felix_v_thinking1b
    f "Why does it sound like you’re complimenting Natsumi rather than making fun of him…?"

    show seto talking3 at p7_2d
    voice audio.seto_v_agree3c
    s "I get Yoichi though! I’ve been in the changing room with Natsumi before we went for a swim and oh boy, it really caught me off guard too!"

    show natsumi surprised2 at p7_4d
    voice audio.natsumi_v_seto7
    n "N-Not you too, Seto!"

    show hunter2 shy2 at p7_5d
    voice audio.hunter_v_mnn1c1
    hu "I’m getting secondhand embarrassment from this topic…"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p7_6d
    show hiro2 talking1 at p7_6d
    voice audio.hiro_v_keitaro9
    hi "Hey, Keitaro… You haven’t touched your food at all…"
    hi "Is Wolfboy being noisy bothering you? I can shut him up if you want."

    show keitaro2 worry1 at p7_7d
    voice audio.keitaro_v_denial7a
    k "N-No, Hiro, it’s fine…! I just don’t have an appetite right now…"

    show hiro2 sigh1 at p7_6d
    voice audio.hiro_v_sigh3a
    hi "*sigh* You’re still thinking about Taiga, aren’t you?"

    show keitaro2 worry3 at p7_7d
    voice audio.keitaro_v_apology2
    k "Yeah… I’m sorry I couldn’t help it."

    show hiro2 sad4 at p7_6d
    voice audio.hiro_v_sad3
    hi "Aww… "

    show keitaro2 sigh1 at p7_7d
    voice audio.keitaro_v_thinking1
    k "I’ll be right back, okay? I just need some fresh air…"

    hide keitaro2_camp
    hide keitaro2 sigh1
    with dissolve

    show hunter2 talking1 at p7_5d
    voice audio.hunter_v_hiro3
    hu "Hmm? Where’s Keitaro going, Hiro?"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at p7_6d
    show hiro panic2 at p7_6d
    voice audio.hiro_v_surprised4b
    hi "A-Ah! H-He’s just going to the toilet…! He’ll be right back!"

    hide hiro_camp
    hide hiro panic2
    hide hunter2_camp_cap
    hide hunter2 talking1
    hide yoichi_camp
    hide yoichi laugh5
    hide felix_camp
    hide felix thinking1
    hide natsumi_camp
    hide natsumi surprised2
    hide seto_camp
    hide seto talking3
    with dissolve

    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    with dissolve

    voice audio.keitaro_v_sigh4
    k "*sigh* Even after all of my friends tried to cheer me up, I’m still worried about Taiga…"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_unsure1
    k "Maybe I should go back to our tent and try to talk to him… He might be feeling bad about my camera…"

    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    with move

    show aiden_camp at right2
    show aiden talking2 at right2
    with dissolve

    voice audio.aiden_v_surprised2a
    a "Oh, there you are, Keitaro!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_aiden6
    k "S-Sir Aiden! And is that… my camera?"

    show aiden talking2 at right2
    voice audio.aiden_v_agree1a
    a "Yep! Though it’s not working now… I think the water might have broken it."

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_v_sad1
    k "O-Oh, I see… That’s too bad…"

    show aiden talking1 at right2
    voice audio.aiden_v_confident2
    a "Don’t worry, though! I’m pretty sure I can fix it when we get back to camp, where I keep my tools for gadgets like these…."

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_gratitude3a
    k "I-I see… thank you for getting it back, sir… I really appreciate it."

    show aiden talking2 at right2
    voice audio.aiden_v_conjunction5a
    a "Well… You should be thanking Taiga. He’s the one who got your camera."

    show keitaro confused3 at left2
    voice audio.keitaro_v_question4
    k "W-What? Taiga?!"

    show aiden sad1 at right2
    voice audio.aiden_v_thinking3a
    a "Yeah… the craziest thing happened… We actually wanted to get it before it got dark, but when we got up there, we were surprised to find Taiga already trying to retrieve it!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised7
    k "E-Eh?! He was?!"

    show aiden talking2 at right2
    voice audio.aiden_v_agree5e
    a "Yeah, the little dude sure is brave… He climbed down the side of the falls by himself without a rope to grab it."
    a "Thankfully we were able to get him back up safely, but Yoshi scolded him pretty badly for it… He didn’t seem to take it well, either…"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_worry2b
    k "Oh no… "

    show aiden sad1 at right2
    voice audio.aiden_v_conjunction2a
    a "Things got pretty heated again between them too…"
    a "Yoshi’s pretty bummed out now too… I think all this Taiga stuff has him down…"

    show aiden sigh2 at right2
    voice audio.aiden_v_sigh1
    a "*sigh* Anyway, I need to get back to Yoshi and calm him down more after that… "
    a "In the meantime, maybe you should go and do the same for Taiga… I’m sure he could use a buddy right about now."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_agree5c
    k "R-Right! I’ll go see him right away! Thank you again, Sir Aiden!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_cave_night with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 sfxloop_waterfallcave loop

    show taiga2_camp2 at center
    show taiga2 sad1 at center
    t "..."

    $ renpy.pause (3.0, hard=True)

    show taiga2_camp2 at right
    show taiga2 sad1 at right
    with move

    show keitaro_camp at left
    show keitaro talking2 at left
    with dissolve

    voice audio.keitaro_v_taiga1
    k "T-Taiga…! There you are..!"

    hide taiga2_camp2
    hide taiga2 sad1
    show taiga3_camp2 at right
    show taiga awkward4 at right
    t "...!"

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show taiga3_camp2 at right2
    show taiga awkward4 at right2
    with move

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 tired2 at left2
    voice audio.keitaro_v_pant1a
    k "*huff* *huff* I’m glad I found you…"

    show taiga confused1 at right2
    voice audio.taiga_v_confused1a
    t "H-How did you find me here?!"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "You weren’t in our tent so I started asking around… A camper told me he saw you heading over here…"

    hide taiga3_camp2
    hide taiga confused1
    show taiga2_camp2 at right2
    show taiga2 sigh1 at right2
    voice audio.taiga_v_sigh1
    t "…You shouldn’t be here. You’ll get in trouble if you stick with me."

    $ shuffle_menu()
    $ working = False
    menu:
        t "…You shouldn’t be here. You’ll get in trouble if you stick with me.{fast}"
        "We should go back to camp...":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop -= 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_rush3c
            k "We should go back to camp…"

            show taiga2 annoyed1 at right2
            voice audio.taiga2_v_disagree2c
            t "I’m staying here. You go ahead."

            show keitaro2 sad2 at left2
            voice audio.keitaro_v_oh2
            k "O-Oh…"
        "Don't you want company?":
            $ working = True
            $ score_taigabot -= 1
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_taiga6
            k "D-Don’t you want company?"

            show taiga2 annoyed1 at right2
            voice audio.taiga_v_annoyed2b
            t "I don’t care either way."

            show keitaro2 sad2 at left2
            voice audio.keitaro_v_oh2
            k "O-Oh…"
        "I don't care if I get in trouble...":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_compassion11
            k "I don’t care if I get in trouble…!"

            show taiga2 annoyed4 at right2
            voice audio.taiga_v_idiot10
            t "…I knew you’d say that. You’re really stupid…"
        "I'm not leaving you alone.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_denial7c2
            k "I-I’m not leaving you alone...!"

            show taiga2 annoyed4 at right2
            voice audio.taiga_v_idiot10
            t "…I knew you’d say that. You’re really stupid…"

    show taiga2 sad1 at right2
    t "..."

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left2
    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "T-This is a really pretty spot, huh…? I didn’t know there was a cave behind this waterfall…"

    hide taiga2_camp2
    hide taiga2 sad1
    show taiga3_camp2 at right2
    show taiga talking2 at right2
    voice audio.taiga_v_agree5a
    t "Yeah… Eduard and Lee found it while looking around today…"

    hide keitaro_camp
    hide keitaro smile2
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking2
    k "I hope you don’t mind if I sit here…"

    scene cg taiga5_1 with fade
    play music red_tiger_slow loop
    play bgsound2 sfxloop_waterfallcave loop
    t "..."

    voice audio.keitaro_vst7_line1
    k "Umm, Taiga… I wanted to thank you…"

    show cg taiga5_2 with Dissolve(0.25)
    voice audio.taiga_vst7_line1
    t "F-For what..?"

    voice audio.keitaro_vst7_line2
    k "My camera… I was able to get it back… Sir Aiden told me how you went and got it for me…"
    t "...!"

    show cg taiga5_3 with Dissolve(0.25)
    voice audio.taiga_vst7_line2
    t "I-It was the least I could do…."

    voice audio.taiga_vst7_line3
    t "S-Sorry it got broken… I know how special that camera is to you."

    voice audio.keitaro_vst7_line3
    k "D-Don’t worry… Sir Aiden told me he could fix it."

    voice audio.taiga_vst7_line4
    t "It was my fault in the first place… If I hadn’t caused a scene a while ago…"

    show cg taiga5_4 with Dissolve(0.25)
    voice audio.keitaro_vst7_line4
    k "I don’t think it’s completely your fault though… "

    voice audio.keitaro_vst7_line5
    k "Scoutmaster Yoshi has been testing your patience since we got to the beach…"

    voice audio.taiga_vst7_line5
    t "So you noticed that, huh…?"

    show cg taiga5_5 with Dissolve(0.25)
    voice audio.keitaro_vst7_line6
    k "Y-Yeah… Whenever he tries to mention anything from last year, you get upset…"
    t "..."
    k "{i}(Taiga still doesn't seem to want to open up... I need to see if I can help him get past this!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Taiga still doesn't seem to want to open up... I need to see if I can help him get past this!){/i}{fast}"
        "Why are you angry at Scoutmaster Yoshi?":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop -= 1
            show cg taiga5_6a with Dissolve(0.25)
            voice audio.keitaro_vst7_line7a
            k "Taiga… Why are you always so angry at Scoutmaster Yoshi?"

            voice audio.taiga_vst7_line6a
            t "Seriously? It’s not even about him!"

            voice audio.keitaro_vst7_line8a
            k "B-But then, what is-"

            voice audio.taiga_vst7_line7a
            t "Come on, you have to know it’s about what happened last year!"

            voice audio.taiga_vst7_line8ab
            t "Everyone’s already told you how horrible I was."

            voice audio.keitaro_vst7_line9ab
            k "B-But I don’t think that’s the whole story! "

            voice audio.keitaro_vst7_line10ab
            k "I’m sure you had your reasons that they didn’t understand…"
        "Tell me what makes you so upset.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -= 1
            show cg taiga5_6a with Dissolve(0.25)
            voice audio.keitaro_vst7_line7b
            k "Why does the past make you so upset, Taiga?"

            voice audio.taiga_vst7_line6b
            t "Tch, don’t you know that already? "

            voice audio.taiga_vst7_line8ab
            t "Everyone’s already told you how horrible I was."

            voice audio.keitaro_vst7_line9ab
            k "B-But I don’t think that’s the whole story! "

            voice audio.keitaro_vst7_line10ab
            k "I’m sure you had your reasons that they didn’t understand…"
        "I want to know what you really feel.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            show cg taiga5_6b with Dissolve(0.25)
            voice audio.keitaro_vst7_line7c
            k "I just want to know how you really felt about what happened back then..."

            voice audio.keitaro_vst7_line8c
            k "For you to be hurt this badly, I can't imagine how horrible everything was for you.."

            voice audio.taiga_vst7_line8cd
            t "I'm sure they've already told you that everything was my fault and that I was some kind of monster."

            voice audio.keitaro_vst7_line9cd
            k "T-That’s not true, Taiga… None of them said anything like that…"

            voice audio.keitaro_vst7_line10cd
            k "I’ve always known there’s more to the story… And I know I haven’t heard your side, so I’m sure that you can explain everything…"
        "I want to know your side of the story.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show cg taiga5_6b with Dissolve(0.25)
            voice audio.keitaro_vst7_line7d
            k "Well, I don’t really know much about what happened then… I only know what everyone else has told me…"

            voice audio.taiga_vst7_line8cd
            t "I'm sure they've already told you that everything was my fault and that I was some kind of monster."

            voice audio.keitaro_vst7_line9cd
            k "T-That’s not true, Taiga… None of them said anything like that…"

            voice audio.keitaro_vst7_line10cd
            k "I’ve always known there’s more to the story… And I know I haven’t heard your side, so I’m sure that you can explain everything…"

    show cg taiga5_7 with Dissolve(0.25)
    voice audio.keitaro_vst7_line11
    k "And no matter what anyone tells me... it wouldn't change the way I see you!"

    show cg taiga5_8 with Dissolve(0.25)
    t "..."

    voice audio.keitaro_vst7_line12
    k "Taiga… I need to know…"

    voice audio.taiga_vst7_line9
    t "*sigh*"

    show cg taiga5_9 with Dissolve(0.25)
    voice audio.taiga_vst7_line10
    t "Y-You're right... It's about time I tell you everything..."

    $ renpy.pause (2.0, hard=True)
    show cg taiga5_10 with Dissolve(0.25)
    voice audio.taiga_vst7_line11
    t "W-When I first joined Camp Buddy last year… I was so happy… "

    voice audio.taiga_vs25_line18r
    t "I met a lot of new people… I learned a lot of cool things, and I got to have fun with everyone…"

    show cg taiga5_11 with Dissolve(0.25)
    voice audio.taiga_vs25_line19r
    t "But then… everything just… fell apart…"

    voice audio.taiga_vst7_line12
    t "All thanks to that stupid sportsfest…"

    show cg taiga5_12 with Dissolve(0.25)
    voice audio.taiga_vs25_line20r
    t "I was blamed for something I didn’t do… "

    voice audio.taiga_vs25_line21r
    t "I had to defend myself and the friends who tried to protect me, but then everyone saw it so differently…"

    voice audio.taiga_vs25_line22r
    t "I didn’t want to hurt anyone… Everyone was so convinced I was the bad guy… And everyone hated me…"

    show cg taiga5_13 with Dissolve(0.25)
    voice audio.taiga_vs25_line23r
    t "That’s why I tried so hard to prove to everyone I wasn’t like that…"

    voice audio.taiga_vs25_line24r
    t "But… all my efforts weren’t enough… It just got worse every day…!"

    show cg taiga5_14 with Dissolve(0.25)
    voice audio.taiga_vst7_line13
    t "When I was about to give up… Yoshinori and the friends I had left raised me up… That’s when I realized that I wanted to be here more than anything else…"

    voice audio.taiga_vs25_line26r
    t "I begged Yoshinori to let me join again this year, hoping things would turn out differently for me this time. "

    voice audio.taiga_vst7_line14
    t "That’s why I don’t get why he always brings it back up… He knows how it makes me feel…"

    voice audio.keitaro_vst7_line13
    k "Taiga…"

    show cg taiga5_15 with Dissolve(0.25)
    voice audio.taiga_vst7_line15
    t "I… I feel like I owe you an explanation too, Keitaro…"

    voice audio.keitaro_vst7_line14
    k "W-What for…?"

    voice audio.taiga_vst7_line16
    t "The reason I hated you so much when you joined camp… "

    voice audio.taiga_vst7_line17
    t "I came back here to try and redeem myself… And to see you winning over everyone here at camp… it made me so bitter…"

    show cg taiga5_16 with Dissolve(0.25)
    voice audio.keitaro_vst7_line15
    k "I-I didn’t know… I’m really sorry."

    voice audio.taiga_vst7_line18
    t "You have nothing to apologize for— it was my own insecurity that pushed me to do those mean things to you."

    voice audio.taiga_vst7_line19
    t "I wanted to get rid of you so bad that I forgot why I wanted to come back here in the first place."

    show cg taiga5_17 with Dissolve(0.25)
    voice audio.taiga_vst7_line20
    t "But it seems like nobody, not even Yoshinori, has any faith in me anymore…"

    voice audio.taiga_vst7_line21
    t "It’s as if I had no chance of ever redeeming myself… And that bringing me back here was a mistake…"

    voice audio.taiga_vst7_line22
    t "Instead of trying to understand me, he kept trying to force me to change… And now he’s probably given up on me…"

    show cg taiga5_18 with Dissolve(0.25)
    voice audio.taiga_vst7_line23
    t "Everyone’s given up on me…"

    show cg taiga5_19 with Dissolve(0.25)
    voice audio.keitaro_vst7_line16
    k "I haven’t."
    t "...!"

    show cg taiga5_20 with Dissolve(0.25)
    voice audio.keitaro_vst7_line17
    k "I never lost faith in you, Taiga. That’s why I’m here with you now."

    voice audio.keitaro_vst7_line18
    k "I know I’ve said this before but… I know you have good inside of you!"

    voice audio.keitaro_vst7_line19
    k "…And you can’t deny how much you’ve changed for the better since we’ve been together!"

    voice audio.keitaro_vst7_line20
    k "Whatever happened in the past, I'll always believe in you, Taiga..."

    voice audio.keitaro_vst7_line21
    k "I want you to know that I'll stay by your side and prove to everyone how far you've come!"

    show cg taiga5_21 with Dissolve(0.25)
    t "..."

    show cg taiga5_22 with Dissolve(0.25)
    voice audio.taiga_vst7_line24
    t "I… I was wrong about you this whole time…"

    voice audio.taiga_vst7_line25
    t "I just wanted everyone to accept me like they did before I screwed up... And you did that the moment you met me."

    voice audio.taiga_vst7_line26
    t "Even now, you still accept me for who I am, after everything I've done to you…"

    show cg taiga5_23 with Dissolve(0.25)
    voice audio.taiga_vst7_line27
    t "Kkh… I'm so stupid...!"

    voice audio.taiga_vst7_line28
    t "I can’t believe I treated you so badly for things you had nothing to do with!"

    show cg taiga5_24 with Dissolve(0.25)
    voice audio.keitaro_vst7_line22
    k "I already forgave you for everything, Taiga..."

    voice audio.keitaro_vst7_line23
    k "And I don’t blame you for anything either… I probably would’ve done the same if I went through the same thing you did…"

    voice audio.keitaro_vst7_line24
    k "You’ve already gone through so much… You don’t need to be so hard on yourself!"

    voice audio.taiga_vst7_line29
    t "Keitaro…"

    show cg taiga5_25 with Dissolve(0.25)
    voice audio.keitaro_vst7_line25
    k "Please don’t take this the wrong way but... I’m kinda glad my camera fell earlier…"

    voice audio.taiga_vst7_line30
    t "W-What…? Why?"

    voice audio.keitaro_vst7_line26
    k "Well… If it didn’t happen, I wouldn’t know you'd go so far for me…"

    voice audio.keitaro_vst7_line27
    k "…And I wouldn’t be sitting here talking with you… "

    show cg taiga5_26 with Dissolve(0.25)
    voice audio.keitaro_vst7_line28
    k "You don’t know how happy I am to be here with you and get this chance to know you better..."

    voice audio.taiga_vst7_line31
    t "I-I guess I could say the same…"
    $ renpy.pause (2.0, hard=True)

    show cg taiga5_27 with Dissolve(0.25)
    voice audio.keitaro_vst7_line29
    k "You know what, Taiga? I just thought of something…!"

    voice audio.keitaro_vst7_line30
    k "Remember that story about this place making people closer? Maybe it was true after all!"

    show cg taiga5_28 with Dissolve(0.25)
    voice audio.taiga_vst7_line32
    t "Heh… Don't be stupid, you know they just made that up!"

    voice audio.keitaro_vst7_line31
    k "But isn't it kinda crazy that there's a hot spring here? Who knows, it might be magical too! Haha!"

    voice audio.taiga_vst7_line33
    t "I knew you were dumb, but not that dumb! Hehe…"

    show cg taiga5_29 with Dissolve(0.25)
    voice audio.taiga_vst7_line34
    t "You always know what to say to cheer things up, you dummy…"

    voice audio.keitaro_vst7_line32
    k "Well, I was trying to make you smile…! It suits you much better."

    show cg taiga5_30 with Dissolve(0.25)
    voice audio.taiga_vst7_line35
    t "Well, it worked. I’ll give you that."

    show cg taiga5_31 with Dissolve(0.25)
    k "{i}(Taiga seems relaxed and peaceful now... It seems like I finally was able to get through to him...){/i}"
    k "{i}(Being by his side like this, I can't help but want this moment to last forever...){/i}"

    show cg taiga5_32 with Dissolve(0.25)
    voice audio.taiga_vst7_line36
    t "*exhales* It’s starting to get a little chilly in here, huh…?"

    show cg taiga5_33 with Dissolve(0.25)
    voice audio.keitaro_vst7_line33
    k "Here, Taiga… Hold my hand…"
    t "...!"

    show cg taiga5_34 with Dissolve(0.25)
    k "{i}(Suddenly, I could feel Taiga’s hand trembling under my palm…){/i}"

    voice audio.keitaro_vst7_line34
    k "Y-You’re shaking, Taiga… Are you really that cold? "

    voice audio.taiga_vst7_line37
    t "N-No…"

    voice audio.taiga_vst7_line38
    t "I… I’m just nervous…"

    show cg taiga5_35 with Dissolve(0.25)
    voice audio.keitaro_vst7_line35
    k "N-Nervous? About what…?"

    voice audio.taiga_vst7_line39
    t "I-I don’t know how to explain it… "

    voice audio.taiga_vst7_line40
    t "And I’m not sure if this is right…"

    voice audio.taiga_vst7_line41
    t "I don’t even know when I started feeling this way…"

    show cg taiga5_36 with Dissolve(0.25)
    voice audio.taiga_vst7_line42
    t "But there’s one thing I know for sure, Keitaro..."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show cg taiga5_37 with Dissolve(0.25)
    k "{i}(Suddenly, there was total silence… He looked me in the eyes, not saying a single word.){/i}"
    k "{i}(I could feel his heartbeat racing fast from his hands… It’s as if he’s holding something in his chest and it’s about to burst...){/i}"

    scene cg black with fade
    if score_taigabot > score_taigatop:
        jump day17_taiga_4a
    elif score_taigatop > score_taigabot:
        jump day17_taiga_4b
    else:
        $ choicet = renpy.random.randint(1,2)
        if choicet == 1:
            jump day17_taiga_4a
        elif choicet == 2:
            jump day17_taiga_4b

label day17_taiga_aftersx:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_waterfall_cave_night with fade
    $ location = location_waterfall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 sfxloop_waterfallcave loop

    show keitaro_camp at left3
    show keitaro smile1 at left3
    show taiga3_camp at right3
    show taiga compassion2 at right3
    voice audio.taiga2_v_keitaro2b
    t "T-Thanks… Keitaro… "
    t "…For staying by my side."

    show keitaro compassion1 at left3
    voice audio.keitaro_v_taiga7
    k "Taiga…"

    show taiga compassion3 at right3
    voice audio.taiga2_v_conjunction3c
    t "It honestly feels like a huge weight has been lifted off my chest…"

    hide taiga3_camp
    hide taiga compassion3
    show taiga2_camp at right3
    show taiga2 sigh1 at right3
    voice audio.taiga_v_sigh3
    t "I’ve never talked about my feelings and the past with someone like that before…"
    t "And it was you of all people… I can’t help but feel stupid that I missed out from the start."

    show taiga2 worry1 at right3
    voice audio.taiga2_v_sad3c
    t "You kept looking past the ugly side of me… I’m sure no one else would be able to see me like you did…"

    show keitaro compassion3 at left3
    voice audio.keitaro_v_taiga6
    k "Don’t think like that, Taiga. If you can get over your feelings towards me, then I’m sure everyone else can do the same for you! "
    k "I bet they’ll all give you a second chance, if you ask for it!"

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at right3
    show taiga sad3 at right3
    voice audio.taiga2_v_disagree2c
    t "You’re way too optimistic… I don’t think everyone will be able to forgive me easily."

    show taiga talking1 at right3
    voice audio.taiga_v_conjunction4a2
    t "I honestly don’t know how you believe that they’ll even hear me out… especially after everything I did… "

    show keitaro compassion1 at left3
    voice audio.keitaro_v_well2
    k "Well… After everything I found out about you today, it just proves that I was right about you from the start - you’re a nice guy after all!"

    hide taiga3_camp
    hide taiga talking1
    show taiga3_camp_blush1 at right3
    show taiga surprised1 at right3
    voice audio.taiga_v_surprised4c
    t "G-Gah…! "

    show keitaro talking1 at left3
    voice audio.keitaro_v_encourage1
    k "And no matter what, you know I’ll always have your back, Taiga!"

    show taiga shy1 at right3
    voice audio.taiga_v_i3
    t "Hngh…! I-I get it, I get it… You don’t have to keep saying all that cheesy stuff."

    show keitaro laugh1 at left3
    voice audio.keitaro_v_laugh6
    k "Hahaha!"

    hide taiga3_camp_blush1
    hide taiga shy1
    show taiga2_camp at right3
    show taiga2 compassion3 at right3
    voice audio.taiga_v_sigh3
    t "*sigh* How do you have so much energy tonight? You should be passing out by now."

    show keitaro talking2 at left3
    voice audio.keitaro_v_oh3
    k "Oh yeah…! We should probably go back to the campsite before someone thinks we’re missing!"

    hide taiga2_camp
    hide taiga2 compassion3
    show taiga3_camp at right3
    show taiga talking4 at right3
    voice audio.taiga_v_agree2a
    t "Alright."

    show keitaro talking1 at left3
    voice audio.keitaro_v_rush2
    k "Let’s go, Taiga!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show taiga compassion2 at right3
    voice audio.taiga2_v_keitaro2a
    t "Thank you again, Keitaro…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day18_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
