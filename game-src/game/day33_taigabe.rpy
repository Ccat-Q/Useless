label day33_taigabe:
    $ day = timeline_day33
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show taiga2_sleep at center
    show taiga2 sad1 at center
    t "..."

    show taiga2_sleep at right2
    show taiga2 sad1 at right2
    with move

    show keitaro2_sleep at left2
    show keitaro2 worry1 at left2
    with move

    show taiga2 worry1 at right2
    voice audio.taiga2_v_keitaro2b
    t "O-Oh… Keitaro."

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_compassion6
    k "T-Taiga…? Are you feeling any better…?"

    show taiga2 talking2 at right2
    voice audio.taiga2_v_agree3d
    t "A little bit, yeah…"
    t "I guess I overreacted to you yesterday…"

    show taiga2 worry1 at right2
    voice audio.taiga2_v_apology1b
    t "I’m sorry if I said anything rash…"

    show keitaro2 sad6 at left2
    voice audio.keitaro_v_compassion7
    k "I understand, Taiga… I’ve broken your trust, after all…"
    k "So, I’m sorry too…"

    show taiga2 worry2 at right2
    t "..."

    show taiga2 talking2 at right2
    voice audio.taiga2_v_conjunction2b
    t "I think it’s best we just forget about it and act like it never happened."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_unsure4a
    k "A-Are you sure about that, Taiga…?"

    show taiga2 worry1 at right2
    voice audio.taiga2_v_agree3e
    t "Yeah… I think that would be best for both of us."

    show keitaro2 thinking2 at left2
    k "..."

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_agree5c
    k "I-If that would make you feel better… I’ll do it."

    hide taiga2_sleep
    hide taiga2 worry1
    show taiga3_sleep at right2
    show taiga talking2 at right2
    voice audio.taiga2_v_gratitude1a2
    t "Thanks, Keitaro… "
    t "Today is our last day here at camp after all… I don’t want our summer to end on a bad note…"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_agree4d
    k "You’re right…"

    show keitaro2_sleep at p4_1
    show keitaro2 normal2 at p4_1
    show taiga3_sleep at p4_2
    show taiga normal1 at p4_2
    with move

    show eduard_camp at p4_3
    show eduard talking3 at p4_3
    show lee_camp at p4_4
    show lee normal2 at p4_4
    with dissolve

    voice audio.eduard_v_question2
    e "Hey, guys…!"

    show taiga talking2 at p4_2
    voice audio.taiga2_v_greeting1c
    t "Oh, hey there, Eduard."

    show lee talking2 at p4_4
    voice audio.lee_v_rush1
    l "Scoutmaster Yoshinori has requested that everyone assemble in the mess hall – he has a special announcement for us, apparently!"

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_agree5a
    k "Alright, we’ll get ready and go…!"

    show eduard talking2 at p4_3
    voice audio.eduard_v_agree3b
    e "Okay! We’ll go let Seto and Felix know too! See you guys at the mess hall!"

    hide eduard_camp
    hide eduard talking2
    hide lee_camp
    hide lee talking2
    with dissolve

    show keitaro_sleep at left2
    show keitaro normal2 at left2
    show taiga3_sleep at right2
    show taiga talking3 at right2
    with move

    voice audio.taiga2_v_conjunction3c
    t "Well… I guess that’s our cue."
    t "Looks like the scoutmasters have something planned out for us."

    show taiga talking2 at right2
    t "I guess… that’s at least something to look forward to today."
    t "Come on, let’s get dressed up."

    show keitaro talking2 at left2
    voice audio.keitaro_v_okay1
    k "O-Okay...!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Even though Taiga said he was okay… everything feels… a little sad…{/i}"
    k "{i}Maybe it’s because Taiga never really said that he forgives me… {/i}"
    k "{i}And… it’s too bad he’s trying to forget about everything again…{/i}"
    k "{i}I guess… this is the best I could ask for with Taiga… I should be happy that he’s doing what he can to be alright… {/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_messhall_party3_day with fade
    play music greatest_memories_mymremix loop
    play bgsound messhall loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden2_camp at p4_4
    show aiden2 normal1 at p4_4

    voice audio.yoshinori_v_goodmorning1c2
    yo "Good morning, everyone!"
    yo "As you all know, today is the last day of the summer camp! That also means that we don't really know if we'll see each other again next year."

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "We have never really held any farewell events like this in the past, but things have changed now."
    yo "We scoutmasters wanted to say something to all of you, our precious scouts."

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_goro1
    yo "Sir, if you will?"

    show goro talking7 at p4_2
    voice audio.goro_v_agree3a
    g "Right! Ehem…"

    show goro talking8 at p4_2
    voice audio.goro_v_conjunction4a
    g "This year has been one of the most special terms for us!"

    show goro talking1 at p4_2

    g "I honestly expected this year’s batch to be the last as I was certain that Camp Buddy would be closing down for good."
    g "But you all proved me wrong."

    show goro talking2 at p4_2
    voice audio.goro_v_gratitude4
    g "We have been through ups and downs, and I wanted to thank all of you for believing that this place is worth fighting for!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking3 at p4_2
    voice audio.goro_v_amazed1c
    g "Everyone’s resolve and cooperation are what made things turn around for the better!"

    show goro2 laugh1 at p4_2
    voice audio.goro_v_laugh1
    g "So as a means of showing our gratitude, we’ve prepared a final activity for all of you!"

    show goro2 talking8 at p4_2
    voice audio.goro_v_yuri1
    g "Yuri, dear?"

    show yuri talking2 at p4_1
    voice audio.yuri_v_agree1b
    yu "Ah, yes! Scouts, I’m pleased to announce we will be having a little farewell party! Just like the one we had to welcome you all here!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_atyourservice1
    a "The food has already been prepared, and we made sure to include all your favorite meals for you to enjoy on this last day!"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_giggle2
    yu "We hope that this little event will mean as much to everyone as it means to us, your scoutmasters!"

    show yoshinori talking1 at p4_3
    voice audio.Yoshinori_v_conjunction1a
    yo "It's unfortunate to know we'll all be parting ways tomorrow with no guarantee that we'll see each other again..."

    voice audio.yoshinori_v_whatmatters1
    yo "But what truly matters most is that we create the greatest memories we can possibly make here and now!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_3
    show yoshinori2 excited1 at p4_3
    voice audio.yoshinori_v_campers1a
    yo "So, campers! Please enjoy your final day here at Camp Buddy!"

    hide yuri_camp
    hide yuri talking2
    hide goro2_camp
    hide goro2 talking8
    hide yoshinori2_camp
    hide yoshinori2 exicted1
    hide aiden2_camp
    hide aiden2 talking1
    with dissolve

    show felix_camp at p10_1a
    show felix normal1 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto laugh1 at p10_2a
    show lee_camp at p10_3a
    show lee normal1 at p10_3a
    show eduard_camp at p10_4a
    show eduard normal1 at p10_4a
    show taiga2_camp at p10_5a
    show taiga2 sad1 at p10_5a
    show keitaro_camp_camera at p10_6a
    show keitaro normal2 at p10_6a
    show yoichi_camp at p10_7a
    show yoichi normal1 at p10_7a
    show hiro_camp at p10_8a
    show hiro normal1 at p10_8a
    show hunter_camp at p10_9a
    show hunter normal1 at p10_9a
    show natsumi_camp at p10_10a
    show natsumi normal1 at p10_10a
    with dissolve

    voice audio.seto_v_laugh1a
    s "Haha! Pretty cool they prepared something like this for us on our last day, huh? "

    show eduard talking3 at p10_4a
    voice audio.eduard_v_conjunction1c
    e "I was hoping they had something fancier for us, though~ Like a stage play! That would be soooooo lovely~"

    show lee thinking2 at p10_3a
    voice audio.lee_v_conjunction3b4
    l "I prefer engaging in something more educational like a science fair or a research symposium!"

    show felix talking2 at p10_1a
    voice audio.felix_v_relief2c
    f "Ah… It sure is nice to be gathered like this with everyone."

    show natsumi sigh1 at p10_10a
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hunter confused1 at p10_9a
    voice audio.hunter_v_natsumi2
    hu "What's with the sigh, Natsumi?"

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p10_10a
    show natsumi2 sad1 at p10_10a
    voice audio.natsumi_v_sigh2
    n "Ah… I was just thinking… I’m really going to miss all of this."

    show natsumi2 compassion2 at p10_10a
    voice audio.natsumi_v_thinking3a
    n "I can’t believe this is the last time we’re all going out together. "
    n "To be honest, this has been the only camp term that I didn’t want to end."

    show yoichi talking1 at p10_7a
    voice audio.yoichi_v_agree9a1
    yi "Yeah, I have to admit, it’ll be way more boring without you guys around."

    show keitaro talking2 at p10_6a
    voice audio.keitaro_v_oh4
    k "Oh, that reminds me. What are you guys going to do after the camp?"

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at p10_9a
    show hunter2 talking2 at p10_9a
    voice audio.hunter_v_unsure2
    hu "I’ll probably fly back to my country with my parents and continue my studies."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p10_8a
    show hiro2 confused3 at p10_8a
    voice audio.hiro_v_surprised1a
    hi "Will you be able to come back next year, though?"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p10_9a
    show hunter compassion2 at p10_9a
    voice audio.hunter_v_unsure3
    hu "I hope I can. It will depend on if my parents are going to work here again next summer or not."

    show hunter smile2 at p10_9a
    hu "I’m really going to miss all the fun I had here at Camp Buddy. It’s pretty quiet back at home, and I don’t really have friends there."
    hu "So, I’ll do everything I can to convince them to let me come back."

    show keitaro confused1 at p10_6a
    voice audio.keitaro_v_natsumi6
    k "How about you, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 compassion2
    show natsumi_camp at p10_10a
    show natsumi talking1 at p10_10a
    voice audio.natsumi_v_unsure1d
    n "I’ll probably just go back to my studies like usual. "
    n "Unlike Hunter, I live pretty close to this area so I can always pass by Camp Buddy whenever I’m heading to school."

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p10_8a
    show hiro talking2 at p10_8a
    voice audio.hiro_v_surprised1a
    hi "Oh, good for you, Natsumi!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p10_10a
    show natsumi2 sad2 at p10_10a
    voice audio.natsumi_v_conjunction4
    n "I’ll definitely miss all of you though… I’ve never gotten close to anyone like this before."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p10_10a
    show natsumi talking1 at p10_10a
    voice audio.natsumi_v_but3
    n "But I won't be lonely since my big brother will be there to hang out with me."
    n "At least I’ll have him while you guys aren’t around."

    show keitaro talking2 at p10_6a
    voice audio.keitaro_v_yoichi9
    k "How about you, Yoichi?"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p10_7a
    show yoichi2 talking3 at p10_7a
    voice audio.yoichi_v_conjunction1a1
    yi "Well, I’ll be stuck here by myself without all of you guys around. I don’t have anywhere else to go, after all."
    yi "Not that it’s a bad thing. I get to have free food here."
    yi "Plus, Sheriff Brokeback could always use some help with all the stuff for next year's batch."

    show hiro surprised1 at p10_8a
    voice audio.hiro_v_panic1
    hi "What?! You mean you live here at Camp Buddy?! How come you never told us that?!"

    show yoichi2 talking3 at p10_7a
    voice audio.yoichi_v_compassion1a2
    yi "Now you know. It’s no big deal."

    show natsumi confused1 at p10_10a
    voice audio.natsumi_v_keitaro2
    n "How about you, Keitaro?"

    show keitaro thinking2 at p10_6a
    voice audio.keitaro_v_thinking2
    k "Nothing special – I’ll just be going back to school too!"

    show natsumi compassion1 at p10_10a
    voice audio.natsumi_v_iguess
    n "Well, I guess most of us are just gonna do the same thing."

    show hiro talking1 at p10_8a
    voice audio.hiro_v_ignored3
    hi "Same with me! I’ll be back at school, but I’ll probably swing by and hang out with Keitaro some, since he lives pretty close by!"

    show natsumi talking1 at p10_10a
    voice audio.natsumi_v_surprised1
    n "Oh, that’s cool! You guys should invite us to come over too when you hang out!"

    show hunter talking4 at p10_9a
    voice audio.hunter_v_conjunction4b1
    hu "If that’s the case, I should try to convince my parents to stay here longer so I can join you guys."
    hu "I bet it would be fun to spend time together outside of camp too!"

    show keitaro confused1 at p10_6a
    voice audio.keitaro_v_thinking2
    k "What about you, Eduard and Lee?"

    show eduard talking2 at p10_4a
    voice audio.eduard_v_conjunction1c
    e "If you’re going to ask me personally, I wanna pursue my dream and try to join a modeling agency~!"
    e "I wanna be proud of who I am and I don’t care what anybody else thinks!"

    show eduard laugh5 at p10_4a
    voice audio.eduard_v_celebrate10c
    e "Soooo…. Yeahhh… Wish me luck~"

    show lee talking2 at p10_3a
    voice audio.lee_v_thinking2a
    l "As for me, I noticed that I’ve been focusing on my mental strength the past few years. "
    l "I realized that my physical well-being is just as important! So I’m planning to get myself into shape!"

    show lee talking1 at p10_3a
    voice audio.lee_v_taigaisthebest1
    l "I’ll definitely try to build my body to be big and strong just like Taiga!"
    l "With my genius prowess, I’m sure I’ll be able to create a fitness program that fits my capacity!"

    show keitaro surprised1 at p10_6a
    voice audio.keitaro_v_amazed2
    k "Wow! That’s really interesting, you guys! I hope it all goes well!"

    show eduard talking1 at p10_4a
    voice audio.eduard_v_gratitude4b
    e "Thanks~"

    hide hunter_camp
    hide hunter talking4
    show hunter2_camp at p10_9a
    show hunter2 talking2 at p10_9a
    voice audio.hunter_v_conjunction1b1
    hu "B-By the way, I know this is a bit off topic, but all this talk about after-camp plans made me wonder... "
    hu "What happened to Kieran?"

    show hiro confused1 at p10_8a
    voice audio.hiro_v_agree4d
    hi "Oh yeah... He just kinda left without saying goodbye, didn't he? Did something happen?"

    show taiga2 sad1 at p10_5a
    t "..."

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at p10_6a
    show keitaro2 thinking1 at p10_6a
    voice audio.keitaro_v_well2
    k "A-Ah, well, he just figured since the fundraiser was over, his volunteering time was up."

    show hiro pout1 at p10_8a
    voice audio.hiro_v_hmph1
    hi "Yeah, but he could have at least said goodbye! Leaving like that is too sudden!"

    show yoichi2 confused3 at p10_7a
    voice audio.yoichi_v_agree7a
    yi "Psh, yeah. Just look what it did to Dynamite over there. He looks like he’s gonna shit his pants! "

    show taiga2 worry2 at p10_5a
    t "...!"

    show natsumi talking3 at p10_10a
    voice audio.natsumi_v_compassion7b
    n "Now, now, you two, leave Taiga alone. I'm sure Kieran had a good reason to leave so quickly. "

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p10_6a
    show keitaro worry3 at p10_6a
    voice audio.keitaro_v_dontworry1
    k "Y-Yeah...! Really, don't worry about it, guys... Kieran was only here to help us with the fundraiser after all!"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p10_7a
    show yoichi talking1 at p10_7a
    voice audio.yoichi_v_conjunction1d
    yi "Welp, good enough for me. That's enough time wasted talking, so let's get partying!"
    yi "Come on, Torch-head! I’m gonna kick your ass at some arm wrestling!"

    show hiro worry1 at p10_8a
    voice audio.hiro_v_wait2c1
    hi "W-Wait, I was gonna get some food-"

    show yoichi_camp at p10_8
    show yoichi annoyed3 at p10_8
    with move

    voice audio.yoichi_v_annoyed5a2
    yi "Too late!"

    show hiro surprised1 at p10_8a
    voice audio.hiro_v_surprised4b
    hi "Gah!"

    hide hiro_camp
    hide hiro surprised1
    hide yoichi_camp
    hide yoichi annoyed3
    with moveoutleft

    show felix_camp at p8_1a
    show felix normal1 at p8_1a
    show seto_camp at p8_2a
    show seto_headphone1 at p8_2a
    show seto normal1 at p8_2a
    show lee_camp at p8_3a
    show lee normal1 at p8_3a
    show eduard_camp at p8_4a
    show eduard normal1 at p8_4a
    show taiga2_camp at p8_5a
    show taiga2 sad1 at p8_5a
    show keitaro_camp_camera at p8_6a
    show keitaro normal2 at p8_6a
    show hunter2_camp at p8_7a
    show hunter2 laugh1 at p8_7a
    show natsumi_camp at p8_8a
    show natsumi normal1 at p8_8a
    with move

    hide hunter2_camp
    hide hunter2 laugh1
    show hunter_camp at p8_7a
    show hunter laugh1 at p8_7a
    voice audio.hunter_v_laugh4
    hu "Hehe, those two really couldn’t sit still for long."

    show seto talking3 at p8_2a
    voice audio.seto_v_agree3b
    s "Yeah, but who’s even surprised at this point?"

    show natsumi talking1 at p8_8a
    voice audio.natsumi_v_conjunction2
    n "Some games did sound fun though! Do you guys want to go and try a board game?"

    show hunter worry1 at p8_7a
    voice audio.hunter_v_unsure5
    hu "I’m not really good at games, but sure I’ll try…!"

    show felix talking3 at p8_1a
    voice audio.felix_v_agree7a
    f "I-If that’s the case, I’ll tag along too…!"

    show natsumi amazed1 at p8_8a
    voice audio.natsumi_v_agree5a
    n "Alright, let’s go!"

    hide natsumi_camp
    hide natsumi amazed1
    hide hunter_camp
    hide hunter worry1
    hide felix_camp
    hide felix talking3
    hide seto_camp
    hide seto_headphone1
    hide seto talking3
    with dissolve

    show lee_camp at p4_1
    show lee normal1 at p4_1
    show eduard_camp at p4_2
    show eduard normal1 at p4_2
    show taiga2_camp at p4_3
    show taiga2 worry2 at p4_3
    show keitaro_camp_camera at p4_4
    show keitaro normal2 at p4_4
    with move

    t "..."

    show eduard annoyed1 at p4_2
    voice audio.eduard_v_conjunction1c
    e "Well, that whole group thing didn’t last long."

    show lee talking3 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed, but I suppose everyone desires to make the most of their last hours."
    l "Perhaps we should engage in activities as well? What do you say, Taiga?"

    show taiga2 sad3 at p4_3
    voice audio.taiga2_v_goodbye2c
    t "…You guys go ahead. I’m gonna get a little fresh air."

    hide taiga2_camp
    hide taiga2 sad3
    with dissolve

    show lee_camp at left
    show lee sad1 at left
    show eduard_camp at center
    show eduard sad1 at center
    show keitaro_camp_camera at right
    show keitaro worry1 at right
    with move

    hide keitaro_camp_camera
    hide keitaro worry1
    show keitaro2_camp_camera at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    show eduard sigh2 at center
    voice audio.eduard_v_sigh2
    e "*sigh* Looks like he’s still upset from yesterday, huh?"

    show lee sad2 at left
    voice audio.lee_v_sad3a1
    l "That is most unfortunate… I truly wished to engage in cheerful camaraderie with Taiga on this last day."

    show eduard worry1 at center
    voice audio.eduard_v_agree2a
    e "Yeah, but like, what can you do? I know we won’t be able to help him this time…"

    show lee sad3 at left
    voice audio.lee_v_agree1a
    l "True. If even Keitaro could not assist him, then only Taiga himself can fix this…"

    show eduard sad2 at center
    voice audio.eduard_v_keitaro6
    e "Want to come get some food with us, Keitaro? You don’t have to be miserable too."

    show keitaro2 worry2 at right
    voice audio.keitaro_v_denial7a
    k "N-No thanks, guys… You can get some! I’ll just stay here for a while."

    show lee sad2 at left
    voice audio.lee_v_agree3a2
    l "Alright. We will be nearby if you change your mind."

    show keitaro2 sad5 at right
    voice audio.keitaro_v_gratitude3b
    k "Thanks, guys…"

    hide lee_camp
    hide lee sad2
    hide eduard_camp
    hide eduard sad2
    with dissolve

    show keitaro2_camp_camera at center
    show keitaro2 sad1 at center
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* Are things really going to end between us like this, Taiga?"

    show keitaro2 sad1 at center
    k "..."

    hide keitaro2_camp_camera
    hide keitaro2 sad1
    show keitaro_camp_camera at center
    show keitaro angry1 at center
    voice audio.keitaro_v_disagree1
    k "No, I can’t let that happen...!"
    k "Things might not have turned out like I hoped, but maybe we can still part ways on good terms...!"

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
    play music red_tiger_slow loop

    show taiga2_camp at center
    show taiga2 sad1 at center
    $ renpy.pause (1.0, hard=True)

    show taiga2_camp at right2
    show taiga2 sad1 at right2
    with move

    show keitaro_camp_camera at left2
    show keitaro talking2 at left2
    with dissolve

    voice audio.keitaro_v_taiga10
    k "Taiga…!"

    hide taiga2_camp
    hide taiga2 sad1
    show taiga3_camp at right2
    show taiga surprised1 at right2
    voice audio.taiga2_v_keitaro5a
    t "Oh, Keitaro...! Why did you follow me?"
    t "I’m fine out here…"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at left2
    show keitaro2 sad4 at left2
    voice audio.keitaro_v_well2
    k "I-I just wanted to talk with you one last time, at least before the term ends…"

    show taiga sigh2 at right2
    voice audio.taiga2_v_compassion2c
    t "If you’re going to apologize again, you don’t have to."
    t "I forgive you, Keitaro…"

    hide keitaro2_camp_camera
    hide keitaro2 sad4
    show keitaro_camp_camera at left2
    show keitaro surprised1 at left2
    k "...!"

    hide taiga3_camp
    hide taiga sigh2
    show taiga2_camp at right2
    show taiga2 sigh2 at right2
    voice audio.taiga_v_sigh1
    t "But... I still need time to sort out everything…"
    t "Thinking about everything we shared here at camp, and then realizing the feelings I kept buried for so long… It’s really something I need to reflect on…"

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_but2
    k "I-I understand Taiga, but…"
    k "I don’t want things to end like this… I can’t leave camp knowing that I left you in this state."

    show taiga2 worry1 at right2
    voice audio.taiga2_v_conjunction1c
    t "What I’m feeling now is honestly not your fault, Keitaro…"
    t "But… you’re right."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_surprised6
    k "Huh?"

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at right2
    show taiga sigh3 at right2
    voice audio.taiga_v_sigh1
    t "It’s not fair for me to be sulking here like it’s the end of the world…"
    t "There are plenty of good times we had with everyone here at camp, and now’s the time to celebrate that…!"

    show taiga sad4 at right2
    voice audio.taiga2_v_apology1a
    t "I’m sorry again for not figuring myself out sooner… "

    show taiga compassion1 at right2
    t "Either way, I really had an amazing time with you this summer, Keitaro!"

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    show taiga laugh3 at right2
    voice audio.taiga2_v_rush1c
    t "Let’s go back inside and do our best to have fun tonight!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Taiga walked with me back to the mess hall and started to enjoy the party with everyone.{/i}"
    k "{i}I'm glad he was able to forgive me for the mistakes I made... And him setting his thoughts aside to spend a fun night with everyone was all I could have asked for.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_sunset_to_night()

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories loop

    show felix_camp at p10_1a
    show felix normal1 at p10_1a
    show seto_camp at p10_2a
    show seto_headphone1 at p10_2a
    show seto talking3 at p10_2a
    show natsumi_camp at p10_3a
    show natsumi normal1 at p10_3a
    show hunter_camp at p10_4a
    show hunter normal1 at p10_4a
    show hiro_camp at p10_5a
    show hiro tired3 at p10_5a
    show yoichi_camp at p10_6a
    show yoichi normal1 at p10_6a
    show keitaro_camp_camera at p10_7a
    show keitaro normal2 at p10_7a
    show taiga3_camp at p10_8a
    show taiga normal1 at p10_8a
    show eduard_camp at p10_9a
    show eduard normal2 at p10_9a
    show lee_camp at p10_10a
    show lee normal1 at p10_10a
    voice audio.hiro_v_relief4
    hi "Fwaah… I’m so full…"

    show hunter compassion2 at p10_4a
    voice audio.hunter_v_agree4d1
    hu "Me too… I can’t believe we ran out of marshmallows…"

    show natsumi laugh1 at p10_3a
    voice audio.natsumi_v_laugh2
    n "Haha! That’s because Yoichi here ate around five bags of them!"

    show yoichi annoyed6 at p10_6a
    voice audio.yoichi_v_annoyed1
    yi "Psh! Says the guy who kept serving me and everyone food!"

    show keitaro compassion3 at p10_7a
    voice audio.keitaro_v_aww1
    k "Isn’t this exactly like our first outdoor camping trip together?"

    show hiro laugh1 at p10_5a
    voice audio.hiro_v_agree1
    hi "Haha! Yeah, you’re right! Except this time Keitaro was taking photos like crazy!"

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at p10_7a
    show keitaro2 talking2 at p10_7a
    voice audio.keitaro_v_agree2
    k "My camera batteries are almost empty and I have just one roll of film left from all the pictures I took tonight!"

    show taiga grin3 at p10_8a
    voice audio.taiga2_v_laugh2a
    t "You’re gonna need another journal for all those new pictures then, Keitaro!"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at p10_7a
    show keitaro laugh1 at p10_7a
    voice audio.keitaro_v_laugh1
    k "Haha! You’re right, Taiga! It was just so fun getting to hang out with you guys."

    show seto talking3 at p10_2a
    voice audio.seto_v_laugh2a
    s "Hehe~ It was pretty good while it lasted, huh?"

    show felix laugh2 at p10_1a
    voice audio.felix_v_laugh2c
    f "I have no regrets about joining this camp."

    show keitaro sigh2 at p10_7a
    voice audio.keitaro_v_sigh5
    k "*sigh* I can’t believe this really is our last night together at Camp Buddy…"

    show seto talking1 at p10_2a
    voice audio.seto_v_conjunction3a
    s "I know this sounds corny, but I can say for sure this was the best summer I’ve ever had."

    show felix talking4 at p10_1a
    voice audio.felix_v_laugh1b
    f "If it weren’t for this place, I wouldn’t have met all of you…"

    show lee talking3 at p10_10a
    voice audio.lee_v_agree2a
    l "Precisely! I have never experienced such companionship until today!"

    show eduard compassion3 at p10_9a
    voice audio.eduard_v_celebrate5a
    e "Only in here have I felt accepted for everything that I am."

    show taiga smile2 at p10_8a
    voice audio.taiga2_v_agree3a
    t "Even if things started out really bumpy, it all turned out better than I could ever have hoped for."

    show natsumi compassion2 at p10_3a
    voice audio.natsumi_v_everyone1b
    n "This is where I really belong… A place where everyone appreciates and cares for each other…"

    show hunter smile1 at p10_4a
    voice audio.hunter_v_gratitude1
    hu "I can’t help but be grateful for all the friends I’ve made here."

    hide yoichi_camp
    hide yoichi annoyed6
    show yoichi2_camp at p10_6a
    show yoichi2 compassion5 at p10_6a
    voice audio.yoichi_v_sigh3
    yi "So, this is what it feels like to have a real family…"

    show hiro compassion2 at p10_5a
    voice audio.hiro_v_agree4e
    hi "We’ve gone through so much together. And it all made us grow for the better."

    show keitaro compassion3 at p10_7a
    voice audio.keitaro_v_guys1c
    k "Everyone…"

    hide felix_camp
    hide felix talking4
    hide seto_camp
    hide seto_headphone1
    hide seto talking1
    hide natsumi_camp
    hide natsumi compassion2
    hide hunter_camp
    hide hunter smile1
    hide keitaro_camp_camera
    hide keitaro compassion3
    hide hiro_camp
    hide hiro compassion2
    hide yoichi2_camp
    hide yoichi2 compassion5
    hide lee_camp
    hide lee talking3
    hide taiga3_camp
    hide taiga smile2
    hide eduard_camp
    hide eduard compassion3
    with dissolve

    show aiden2_camp at p4_1
    show aiden2 normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show goro_camp at p4_3
    show goro normal2 at p4_3
    show yuri_camp at p4_4
    show yuri compassion2 at p4_4
    with dissolve

    voice audio.yuri_v_sad2a
    yu "Aww… Look at our boys. They’re really going to miss each other. It’s so sweet…"

    show yuri grin1 at p4_4
    voice audio.yuri_v_giggle2
    yu "I’m in tears over the bond that everyone has created here at the camp!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_counsel1b
    yu "But let’s all remember the third buddy law!"

    show yuri talking4 at p4_4
    voice audio.yuri_v_buddylaw3
    yu "A buddy always shows a bright smile on his face~"

    show yoshinori talking3 at p4_2
    voice audio.yoshinori_v_suspicious2
    yo "I know this night has passed by quicker than we all thought."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_but1
    yo "But we saw that all of you were making the most out of this day, talking to each other, having fun together as a big family."

    show yoshinori sigh2 at p4_2
    voice audio.yoshinori_v_sigh1
    yo "I can’t help but feel a little sad too, knowing that it’s not certain that all of us will meet one another in the near future."

    show yoshinori compassion2 at p4_2
    voice audio.yoshinori_v_conjunction5a
    yo "But then, I feel happy thanks to all the time we’ve all spent together here and I’m excited for what lies ahead for each of us, and for Camp Buddy."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_happy4b2
    yo "So, let’s celebrate this moment with all we’ve got!"

    scene cg black with fade
    k "{i}I’ve come a long way since I joined Camp Buddy…{/i}"
    k "{i}Remembering all of the events that happened during my stay here… it all feels just like yesterday.{/i}"
    k "{i}Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…{/i}"
    k "{i}It’s amazing what can happen in such a short period of time.{/i}"
    k "{i}I used to feel afraid when I think that I might forget all of these things in the future…{/i}"
    k "{i}But this place has made me realize that what’s truly important is to enjoy the moment to the fullest with the people around me.{/i}"
    k "{i}Even without all those pictures I’ve taken, I don’t think I’ll ever forget everything that has happened.{/i}"
    k "{i}Especially the ones that I spent with Taiga...{/i}"
    k "{i}But even though things ended between us this way…{/i}"
    k "{i}I know that all of the memories I’ve shared with Taiga and everyone else at Camp Buddy will always be in my heart!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ after_credits = "day62_taigabe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
