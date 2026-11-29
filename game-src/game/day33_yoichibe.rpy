label day33_yoichibe:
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

    show keitaro2_sleep at center
    show keitaro2 tired3 at center
    voice audio.keitaro_v_mnn1a
    k "Hnn…"

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    with move

    show natsumi_sleep at right2
    show natsumi talking1 at right2
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro…!"

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting2
    k "Oh hi, Natsumi… Where’s Yoichi?"

    show natsumi thinking2 at right2
    voice audio.natsumi_v_thinking1
    n "Ah… He got up just a few minutes ago. He’s in the bathroom now…"

    show keitaro talking3 at left2
    voice audio.keitaro_v_isee1
    k "I see…"

    show natsumi confused2 at right2
    voice audio.natsumi_v_thinking1
    n "W-What happened between you two yesterday, Keitaro…? You never really filled us in last night…"

    show keitaro_sleep at p4_1
    show keitaro talking3 at p4_1
    show natsumi_sleep at p4_2
    show natsumi confused2 at p4_2
    with move

    show hiro_sleep at p4_3
    show hiro confused1 at p4_3
    show hunter_sleep at p4_4
    show hunter worry1 at p4_4
    with dissolve

    voice audio.hiro_v_hey2
    hi "H-Hey! We wanna know too! What happened?"


    hu "You two were really quiet when you came back last night… Is everything alright?"

    hide keitaro_sleep
    hide keitaro talking3
    show keitaro2_sleep at p4_1
    show keitaro2 panic1 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ahh... well… Yoichi was—"

    show keitaro2_sleep at p5_1
    show keitaro2 awkward1 at p5_1
    show natsumi_sleep at p5_2
    show natsumi awkward1 at p5_2
    show hiro_sleep at p5_3
    show hiro awkward2 at p5_3
    show hunter_sleep at p5_4
    show hunter normal1 at p5_4
    with move

    show yoichi2_sleep at p5_5
    show yoichi2 sad1 at p5_5
    with dissolve

    yi "..."

    show keitaro2_sleep at p6_2
    show keitaro2 awkward1 at p6_2
    show natsumi_sleep at p6_3
    show natsumi awkward1 at p6_3
    show hiro_sleep at p6_4
    show hiro awkward2 at p6_4
    show hunter_sleep at p6_5
    show hunter normal1 at p6_5
    show yoichi2_sleep at p6_6
    show yoichi2 sad1 at p6_6
    with move

    show yoshinori_camp at p6_1
    show yoshinori talking2 at p6_1
    with dissolve

    voice audio.yoshinori_v_goodmorning1b
    yo "Wake up, scouts! It’s time for-"

    show yoshinori amazed1 at p6_1
    voice audio.yoshinori_v_surprised1b
    yo "Whoa! You’re all up already!"

    show natsumi talking1 at p6_3
    voice audio.natsumi_v_greeting3b
    n "O-Oh! Good morning, Scoutmaster Yoshi! Are we going to have an activity today?"

    show yoshinori talking3 at p6_1
    voice audio.yoshinori_v_conjunction8a
    yo "W-Well, not exactly an activity. More like a farewell party for everyone since this is our last day."

    show hiro grin1 at p6_4
    voice audio.hiro_v_amazed3
    hi "Oh, BOY! So that means there’s food? Count me in! "

    show hunter smile1 at p6_5
    voice audio.hunter_v_amazed3
    hu "A party does sound fun… It’ll be nice to spend time with everyone before we leave!"

    show natsumi talking2 at p6_3
    voice audio.natsumi_v_thinking1
    n "Come to think of it, we've never had farewell parties during any of the previous terms. So, I’m really excited for this too!"

    show hiro_sleep at p6_5
    show hiro excited2 at p6_5
    show hunter_sleep at p6_4
    show hunter smile1 at p6_4
    with move

    voice audio.hiro_v_hey2
    hi "Hey, Wolfboy! Aren’t you excited for the party?"

    show hiro grin1 at p6_5
    voice audio.hiro_v_boastful3b
    hi "We can play some games! I’ll even arm-wrestle with you!"

    show yoichi2 thinking2 at p6_6
    yi "..."

    show natsumi talking1 at p6_3
    voice audio.natsumi_v_rush3
    n "W-Why don’t we all go get dressed? I’m sure we can see what activities we all want to do once we get to the party!"

    show hunter talking1 at p6_4
    voice audio.hunter_v_agree1c
    hu "R-Right…! That’s a good idea, Natsumi."

    show hiro confident3 at p6_5
    voice audio.hiro_v_rush3
    hi "Come on, Wolfboy! Let’s go!"

    hide hiro_sleep
    hide hiro confident3
    hide hunter_sleep
    hide hunter talking1
    hide natsumi_sleep
    hide natsumi talking1
    hide yoichi2_sleep
    hide yoichi2 thinking2
    with dissolve

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show keitaro2_sleep at right2
    show keitaro2 awkward1 at right2
    with move

    hide keitaro2_sleep
    hide keitaro2 awkward1
    show keitaro_sleep at right2
    show keitaro worry3 at right2
    voice audio.keitaro_v_yoshinori4
    k "S-Scoutmaster Yoshi… Is it really alright to throw a party today…? I mean, Yoichi is still grieving, isn’t he…?"

    show yoshinori talking4 at left2
    voice audio.yoshinori_v_conjunction8a
    yo "Well… I was against it at first too, but Sir Goro gave me an order. Yoichi isn’t the only camper here after all…"
    yo "The others deserve a celebration for all of their hard work this term too."

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking1
    yo "If you’d like, you and Yoichi can skip the party – I’m not sure the loud noise and celebration will be good for him today."

    show keitaro sad5 at right2
    voice audio.keitaro_v_agree5a
    k "O-Oh… Alright, Scoutmaster Yoshi…"

    show yoshinori sad4 at left2

    yo "I’m really sorry to have to ask this of you on your last day… "

    show keitaro worry1 at right2
    voice audio.keitaro_v_compassion9
    k "I-It’s alright, Scoutmaster Yoshi. I understand. It must be hard for you to do this as well."

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_gratitude2
    yo "Thank you, Keitaro. I’m glad you understand. I’ll see you at the mess hall."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound clotheschanging
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi2_camp at p5_1
    show yoichi2 sad1 at p5_1
    show hiro_camp at p5_2
    show hiro excited2 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal2 at p5_4
    show keitaro_camp at p5_5
    show keitaro normal2 at p5_5
    voice audio.hiro_v_excited1
    hi "Oh, boy! That’s definitely Bro-Aiden’s cooking I’m smelling in here today~ "

    show natsumi laugh2 at p5_3
    voice audio.natsumi_v_laugh1
    n "Haha, you’re still as energetic as always, Hiro~"

    show hiro_camp at left1
    show hiro talking2 at left1
    with move

    voice audio.hiro_v_yoichi1
    hi "Hey, Wolfboy! Wanna arm-wrestle? It’s our last chance before I leave tomorrow!"
    hi "I’ve been practicing, and I know I can beat-"

    show yoichi2 sad2 at p5_1
    voice audio.yoichi_v_disagree2
    yi "No, thanks."

    show hiro confused1 at left1
    voice audio.hiro_v_doubt1
    hi "R-Really? But you love to play games! This is a party, remember?"

    show yoichi2 sad3 at p5_1
    yi "..."

    hide yoichi2_camp
    hide yoichi2 sad3
    with dissolve

    show hiro_camp at p4_1
    show hiro sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking2 at p4_2
    show hunter_camp at p4_3
    show hunter sad1 at p4_3
    show keitaro_camp at p4_4
    show keitaro sad1 at p4_4
    with move

    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi! "

    show hunter talking2 at p4_3
    voice audio.hunter_v_thinking2
    hu "S-Should we go after him, Natsumi…? "

    show natsumi thinking3 at p4_2
    voice audio.natsumi_v_unsure1
    n "W-Well, I guess we should, just in case… We’ll be right back, guys."

    hide natsumi_camp
    hide natsumi thinking3
    hide hunter_camp
    hide hunter talking2
    with dissolve

    show hiro_camp at left2
    show hiro sad1 at left2
    show keitaro_camp at right2
    show keitaro sad1 at right2
    with move

    hide hiro_camp
    hide hiro sad1
    show hiro2_camp at left2
    show hiro2 sigh1 at left2
    voice audio.hiro_v_sigh3b
    hi "*sigh* I guess he’s still upset from what happened yesterday, huh? "

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at right2
    show keitaro2 sad2 at right2
    voice audio.keitaro_v_agree4d
    k "I know… I tried my best to cheer him up, but I guess it wasn’t enough…"

    show hiro2 worry1 at left2
    voice audio.hiro_v_compassion2
    hi "It’s not your fault, Keitaro. You did your best to help him out, but maybe he just needs time...."
    hi "I’m sure he’ll get back up from this – this is Yoichi we’re talking about after all."

    show keitaro2 sad1 at right2
    k "..."

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at left2
    show hiro talking1 at left2
    voice audio.hiro_v_hey1
    hi "H-Hey, don’t look so sad! It’s our last day, and I brought you here to Camp Buddy to have fun, remember?"
    hi "Why don’t we go and play some games? It’ll help get your mind off of everything!"

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_hiro7
    k "I’m not sure I’m in the mood to play, Hiro…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at left2
    show hiro2 sad4 at left2
    voice audio.hiro_v_sad2
    hi "Aww… I’m sorry, Keitaro… I wish there was something I could do… "

    show keitaro2 sad5 at right2
    voice audio.keitaro_v_denial4
    k "N-No, Hiro… I’m the one who should be sorry… I can’t help but be upset after everything that’s happened…"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at left2
    show hiro confused2 at left2

    hi "Why don’t we go and try to talk to Yoichi again? Maybe it’ll perk the both of you up!"

    show hiro talking1 at left2
    hi "I’ll come with you, and we’ll all hang out together!"

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_agree5b
    k "A-Alright… "

    show hiro talking2 at left2
    voice audio.hiro_v_rush3
    hi "Great! Let’s go catch up with him, then!"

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

    show natsumi_camp at p4_1
    show natsumi sad1 at p4_1
    show hunter_camp at p4_2
    show hunter sad1 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 normal2 at p4_3
    show hiro_camp at p4_4
    show hiro talking1 at p4_4
    voice audio.hiro_v_greeting1
    hi "Hey, guys! Where’s Yoichi…?"

    show natsumi sad5 at p4_1
    voice audio.natsumi_v_apology1
    n "W-We lost him… He turned a corner, and suddenly, he was gone…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p4_4
    show hiro2 sigh2 at p4_4
    voice audio.hiro_v_sigh3b
    hi "Man, he must really want to be left alone, huh?"
    hi "Well, I’m sure we can find him! Why don’t we split up and- "

    show keitaro2 compassion2 at p4_3
    voice audio.keitaro_v_compassion9
    k "N-No, Hiro, it’s okay.... Let’s just leave Yoichi alone, alright?"
    k "I’m sure he needs some time to think for himself like you guys said…"

    show hiro2 sad2 at p4_4
    voice audio.hiro_v_keitaro11
    hi "A-Are you sure, Keitaro? "

    show hunter talking2 at p4_2
    voice audio.hunter_v_agree4c1
    hu "Yeah, Keitaro… What about you? Will you be alright?"

    show keitaro2 compassion3 at p4_3
    voice audio.keitaro_v_dontworry1
    k "Oh, don’t worry about me, guys…! I know we can’t just force Yoichi to talk if he doesn’t want to."

    show hiro2 sad4 at p4_4
    voice audio.hiro_v_keitaro11
    hi "Keitaro…"

    show natsumi_camp at p9_1
    show natsumi sad5 at p9_1
    show hunter_camp at p9_2
    show hunter talking2 at p9_2
    show keitaro2_camp at p9_3
    show keitaro2 compassion3 at p9_3
    show hiro2_camp at p9_4
    show hiro2 sad4 at p9_4
    with move

    show eduard_camp at p9_5
    show eduard normal1 at p9_5
    show taiga2_camp at p9_6
    show taiga2 talking5 at p9_6
    show lee_camp at p9_7
    show lee normal1 at p9_7
    show felix_camp at p9_8
    show felix normal1 at p9_8
    show seto_camp at p9_9
    show seto normal1 at p9_9
    with dissolve

    voice audio.taiga2_v_greeting2b
    t "Hey, guys! Sorry we’re late! We just finished getting ready for today’s party."

    show natsumi talking1 at p9_1
    voice audio.natsumi_v_greeting2
    n "Oh, hello everyone! The party hasn’t started yet. You haven’t missed anything!"

    show felix confused2 at p9_8
    voice audio.felix_v_thinking1a
    f "Umm… I can’t help but notice that Yoichi is gone… Where is he?"

    show taiga2 sad6 at p9_6
    voice audio.taiga2_v_sad2a
    t "Oh, yeah. We heard what happened… How is he doing?"

    show felix worry2 at p9_8

    f "We’ve been really worried about him too… His dog meant the world to him, after all…"

    show hiro2 sad2 at p9_4
    voice audio.hiro_v_conjunction2a
    hi "W-Well, guys… Yoichi is still pretty upset right now… He doesn’t want to talk to anyone about it either…"

    show eduard confused1 at p9_5
    voice audio.eduard_v_confused4a
    e "Even Keitaro…?"

    show lee talking3 at p9_7
    voice audio.lee_v_thinking2a
    l "I do not think there is much we can do. I’m certain that he asked to be left alone for a valid reason."

    show taiga2 talking2 at p9_6
    voice audio.taiga2_v_agree3b
    t "That’s right. Let’s leave him be for now. I’m sure Yoichi will get back to his old self if we just give him some time and space. "

    show seto thinking3 at p9_9
    voice audio.seto_v_conjunction3c
    s "Well, we don’t have that much time either. It is our last day here at camp."

    show seto sad3 at p9_9
    voice audio.seto_v_sigh1
    s "As much as I don’t wanna be that guy, we have to try and enjoy this last day together. We have no choice but to trust Yoichi to deal with this alone if that’s what he wants."

    show taiga2 sad3 at p9_6
    show eduard sad3 at p9_5
    show lee sad1 at p9_7
    show felix sad1 at p9_8
    show seto sad1 at p9_9
    all "..."

    show eduard worry1 at p9_5
    voice audio.eduard_v_conjunction1c
    e "Well, this is like, totally depressing. Aren’t you guys normally all sunshine and rainbows?"

    show hunter talking2 at p9_2

    hu "Seto and Eduard have a point, guys. We’re not going to be happy if we just sit around quietly all day. "

    show natsumi thinking3 at p9_1
    voice audio.natsumi_v_thinking1
    n "I guess that is the only thing we can do for now…"

    show taiga2 talking3 at p9_6
    voice audio.taiga2_v_agree3a
    t "Yeah! Let’s celebrate together! I wanna end the term having fun with all my new friends!"

    show hiro2 talking1 at p9_4
    voice audio.hiro_v_rush3
    hi "Yeah! Come on. I’m sure Bro-Aiden’s cooked up something good!"

    scene cg black with fade

    k "{i}I know everyone was trying to be positive, but I just couldn’t help but worry about Yoichi… {/i}"
    k "{i}I guess they were looking at what really matters the most… We all hung out with each other… and we all tried to smile even when times were tough…{/i}"
    k "{i}If only I could have made Yoichi feel like he was a part of this warm family…{/i}"
    k "{i}I’m really sorry, Yoichi…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_party3_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro2_camp at p4_2
    show goro2 talking3 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori sad1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    voice audio.goro_v_greeting5
    play sound dingding
    g "Greetings, scouts!"
    g "It’s a pleasure to see you all gathered here like this… I know we don’t usually throw parties, but this term was truly exceptional! "

    show goro2 talking8 at p4_2
    voice audio.goro_v_thinking1a
    g "I know that today passed by quicker than we all thought, but we should be grateful for all the time we did get to spend together."
    g "I have to thank everyone here for helping to get Camp Buddy back on its feet!"

    show goro2 worry2 at p4_2
    voice audio.goro_v_sigh2
    g "I am saddened to know that I may not see all of you again next year, but I’m so glad to have met and learned from each and every one of you!"

    show goro2 talking2 at p4_2
    voice audio.goro_v_rush2b
    g "Now please, help yourselves to this delicious feast Scoutmaster Aiden has prepared for you!"

    show aiden talking1 at p4_4

    a "Yeah, grab however much you want, everyone! I’ve made plenty just for today!"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at p4_2
    show goro talking1 at p4_2
    voice audio.goro_v_thinking1b
    g "Now, let me have a taste of your cooking too."

    show aiden relief5 at p4_4
    voice audio.aiden_v_scheming2
    a "Oho~ Right this way, sir!"

    hide goro_camp
    hide goro talking1
    hide aiden_camp
    hide aiden relief5
    with dissolve

    show yoshinori sad2 at p4_3
    yo "..."

    show yuri_camp at p4_2
    show yuri confused2 at p4_2
    with move

    voice audio.yuri_v_yoshinori5
    yu "Yoshi…? You alright…? I was expecting you to say something in front of the campers."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at p4_3
    show yoshinori2 surprised1 at p4_3
    voice audio.yoshinori_v_panic2a
    yo "A-Ah… I-It’s nothing…"

    show yuri thinking1 at p4_2
    voice audio.yuri_v_thinking2
    yu "You’re worried about Yoichi, aren’t you…?"

    show yuri talking3 at p4_2
    voice audio.yuri_v_conjunction5d2
    yu "Your face says it all."

    show yoshinori2 talking6 at p4_3
    voice audio.yoshinori_v_conjunction8d
    yo "W-Well... It just feels wrong to be celebrating like this, after what happened yesterday…"

    show yoshinori2 worry1 at p4_3
    voice audio.yoshinori_v_sigh1
    yo "I mean, look at this place… Yoichi isn’t even here…"

    show yuri talking5 at p4_2
    voice audio.yuri_v_conjunction5d1
    yu "W-Well… I know it’s sad… but… we’re doing this for the other campers. Let’s just let it go for now… For the sake of the rest of Camp Buddy…"

    show yuri compassion1 at p4_2
    voice audio.yuri_v_counsel3b
    yu "We can talk to Yoichi later when the party is over, alright…?"

    show yoshinori2 talking6 at p4_3
    voice audio.yoshinori_v_agree6b
    yo "*sigh* Alright, Yuri…"

    hide yoshinori2_camp
    hide yoshinori2 talking6
    hide yuri_camp
    hide yuri compassion1
    with dissolve

    show seto_camp at p9_1
    show seto sad1 at p9_1
    show felix_camp at p9_2
    show felix sad1 at p9_2
    show natsumi_camp at p9_3
    show natsumi sad1 at p9_3
    show hunter_camp at p9_4
    show hunter sad1 at p9_4
    show keitaro_camp at p9_5
    show keitaro sad1 at p9_5
    show hiro_camp at p9_6
    show hiro sad1 at p9_6
    show taiga2_camp at p9_7
    show taiga2 sad1 at p9_7
    show eduard_camp at p9_8
    show eduard sad1 at p9_8
    show lee_camp at p9_9
    show lee sad1 at p9_9
    with dissolve

    all "..."

    show seto talking4 at p9_1
    voice audio.seto_v_thinking2b
    s "We seriously can’t just stand here, staring blankly at the party on our last day."

    show seto talking2 at p9_1
    voice audio.seto_v_felix1
    s "Come on, Felix! I think some of the campers are playing games over there. Let’s join them!"

    show felix talking1 at p9_2

    f "O-Okay…"

    hide seto_camp
    hide seto talking2
    hide felix_camp
    hide felix talking1
    with dissolve

    show eduard laugh1 at p9_8
    voice audio.eduard_v_impressed2
    e "Oh~ I think I want to try that fabulously fruity-looking tart! Want to come with me, Lee?"

    show lee talking1 at p9_9
    voice audio.lee_v_agree3c2
    l "I do not mind! I’m getting pretty hungry, anyway. How about you, Taiga?"

    show taiga2 talking4 at p9_7
    voice audio.taiga2_v_thinking1f
    t "You guys go ahead, I’ll catch up!"

    show eduard talking1 at p9_8
    voice audio.eduard_v_goodbye1b
    e "Bye-eee~"

    hide eduard_camp
    hide eduard talking1
    hide lee_camp
    hide lee talking1
    with dissolve

    show taiga2 sad2 at p9_7
    voice audio.taiga2_v_hey1c
    t "I know you guys are still worried about Yoichi… But we have to do our best and try to have fun today…"
    t "I really hope you guys can enjoy your last day here with us, even with everything that’s going on…"

    hide taiga2_camp
    hide taiga2 sad2
    with dissolve

    show natsumi_camp at p4_1
    show natsumi sad1 at p4_1
    show hunter_camp at p4_2
    show hunter sad1 at p4_2
    show keitaro_camp at p4_3
    show keitaro sad1 at p4_3
    show hiro_camp at p4_4
    show hiro sad1 at p4_4
    with move

    all "..."

    show hiro angry1 at p4_4
    voice audio.hiro_v_rush4
    hi "Come on, guys!!! We can’t stay like this forever! Are we really gonna let the camp term end like this?"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_unsure2
    n "W-Well, it just seems like none of us can help thinking about Yoichi…"

    show hiro laugh1 at p4_4
    voice audio.hiro_v_laugh2
    hi "I know what will get our minds off of it – food! Come on. We can’t let the great food Bro-Aiden made go to waste!"

    show natsumi talking1 at p4_1
    voice audio.natsumi_v_thinking1
    n "I guess Hiro is right. Maybe we’re just feeling hungry!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_keitaro2
    hu "D-Do you want something to eat too, Keitaro? It might make you feel better…"

    hide keitaro_camp
    hide keitaro sad1
    show keitaro2_camp at p4_3
    show keitaro2 worry3 at p4_3
    voice audio.keitaro_v_well2
    k "A-Ah, well…"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_4
    show hiro2 confident3 at p4_4
    voice audio.hiro_v_scheming1
    hi "Here, I’ll get your dinner for you, Keitaro! Just stay here and relax! What do you want?"

    show keitaro2 compassion3 at p4_3
    voice audio.keitaro_v_gratitude3c
    k "A-Ah, thanks, Hiro… I’ll just have whatever you get too…"

    hide hiro2_camp
    hide hiro2 confident3
    show hiro_camp at p4_4
    show hiro talking1 at p4_4
    voice audio.hiro_v_agree3d
    hi "Alright, I’ll be right back! Don’t go anywhere~"
    hi "Come on, guys~ Let’s get some food! "

    hide hiro_camp
    hide hiro talking1
    hide hunter_camp
    hide hunter talking2
    hide natsumi_camp
    hide natsumi talking1
    with dissolve

    show keitaro2_camp at center
    show keitaro2 sad1 at center
    with move

    k "..."

    show keitaro2_camp at left2
    show keitaro2 sad1 at left2
    with move

    show aiden2_camp at right2
    show aiden2 talking1 at right2
    with dissolve

    voice audio.aiden_v_greeting2
    a "Hey there, buddy~!"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, S-Sir Aiden! "

    show aiden2 thinking2 at right2
    voice audio.aiden_v_thinking2
    a "I couldn’t help but notice you sulking over here. You okay?"

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_oh4
    k "Oh… I’m sorry, Sir Aiden… I’m just really worried about Yoichi…"

    show aiden2 thinking3 at right2
    voice audio.aiden_v_thinking1
    a "To be quite honest, I am too… He hasn’t even come by to see the puppies yet, you know."

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh yeah, the puppies! How are they doing, sir? "

    show aiden2 confident5 at right2
    voice audio.aiden_v_scheming2
    a "Happy and being well taken care of! No need to worry about them!"
    a "I just hope that Yoichi will come around and see them soon too… They’re what Yuki left him, after all…"

    show aiden2 talking3 at right2
    voice audio.aiden_v_thinking2
    a "But I just have to be patient like you! We both know that Yoichi can get through this!"

    show keitaro worry1 at left2
    voice audio.keitaro_v_well2
    k "As much as I want to help him… I just don’t know how…"

    show aiden2 thinking2 at right2
    voice audio.aiden_v_conjunction2a
    a "Have you tried talking to him, though? He seems to listen to you more than anyone else."

    show keitaro worry2 at left2
    voice audio.keitaro_v_thinking4a
    k "I’ve been trying ever since yesterday, Sir Aiden… But he just keeps pushing himself away from everyone…"

    show aiden2 sigh1 at right2
    voice audio.aiden_v_sigh1
    a "*sigh* I figured…"
    a "Well… I know he told you that he wants to be alone right now, but…"

    show aiden2 thinking3 at right2
    voice audio.aiden_v_thinking2
    a "If we leave him like he is now, he may not be able to pull himself back up, you know?"

    hide keitaro_camp
    hide keitaro worry2
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised6
    k "W-What do you mean, Sir Aiden…?"

    show aiden2 confused4 at right2
    voice audio.aiden_v_conjunction2a
    a "Well, from watching the two of you, I can tell that Yoichi sees you as someone special…. "
    a "If you can’t slap some sense into him, then nobody can!"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_thinking4c
    k "S-So you think that I should still go after him, Sir Aiden…?"

    hide aiden2_camp
    hide aiden2 confused4
    show aiden_camp at right2
    show aiden talking4 at right2
    voice audio.aiden_v_conjunction2b
    a "Well, it’s easier said than done, but I believe in you two!"
    a "I just don’t want you two to end your summer this way, knowing that you won’t be seeing each other starting tomorrow…"

    show aiden talking2 at right2
    voice audio.aiden_v_unsure1
    a "At least try to get some closure with him maybe?"

    show keitaro2 sad1 at left2
    k "..."

    voice audio.goro_v_aiden1
    g "Aiden! We seem to have run out of refreshments over here – could you fetch more from the kitchen?"

    show aiden talking2 at right2

    a "Woops! Sure thing, Gramps! Be right there!"
    a "Looks like I gotta run, Keitaro – but try and cheer up, alright? It’s your last day after all!"

    show aiden talking1 at right2
    voice audio.aiden_v_goodbye1
    a "See ya!"

    show keitaro2 thinking1 at left2
    k "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}I knew my friends told me to try and shake it off, but after talking to Sir Aiden, I realized what I really wanted to do…{/i}"
    k "{i}I promised Yoichi that I’d be there for him no matter what…{/i}"
    k "{i}I’m not going to leave you alone, Yoichi… Not today…{/i}"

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

    scene bg_forest_yukigrave_night with fade
    $ location = location_forest
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music winter_wolf_slow loop
    play bgsound night loop

    show yoichi2_camp at center
    show yoichi2 sad3 at center
    yi "..."

    voice audio.keitaro_v_yoichi7
    k "Y-Yoichi!"

    hide yoichi2_camp
    hide yoichi2 sad3
    show yoichi_camp at center
    show yoichi surprised1 at center
    yi "...?"

    show yoichi_camp at left2
    show yoichi surprised1 at left2
    with move

    show keitaro_camp at right2
    show keitaro sigh1 at right2
    voice audio.keitaro_v_relief3
    k "I finally found you, Yoichi… "

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at left2
    show yoichi2 sad1 at left2
    voice audio.yoichi_v_keitaro1
    yi "K-Keitaro… I already told you, I just want to be alone-"

    show keitaro angry1 at right2
    voice audio.keitaro_v_hmph1
    k "I can’t just let you sit here and drown in your thoughts, Yoichi!"

    show keitaro confused3 at right2
    voice audio.keitaro_v_rush3c
    k "I promised I’d be here for you no matter what, didn’t I?"
    k "Everyone is so worried about you… You haven’t eaten or talked to anyone all day long…"

    show keitaro sad2 at right2
    voice audio.keitaro_v_sigh2
    k "It really hurts seeing you like this…"

    show yoichi2 sad3 at left2
    yi "..."

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_well2
    k "I know asking you to move on isn’t easy, but… I’m really worried… I don’t want to leave this place with you suffering like this…"

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_apology2
    k "I’m so sorry for what happened to Yuki… Believe me. I’m just as sad that she’s gone…"
    k "But please… promise me… that you’ll be okay… "

    show yoichi2 worry2 at left2
    voice audio.yoichi_v_keitaro13
    yi "I’m sorry, Keitaro… But I just can’t imagine life without Yuki right now… I never thought that I’d lose her like this…"

    show yoichi2 sad5 at left2
    voice audio.yoichi_v_sigh2
    yi "I know I’m ruining what time we have left together, and it sucks… but I just can’t help the way I feel…"

    show keitaro2 compassion3 at right2
    voice audio.keitaro_v_compassion7
    k "I…"
    k "I understand…"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "Can you at least let me stay here with you tonight…?"

    show yoichi2 sad4 at left2
    yi "..."

    show yoichi2_camp at left3
    show yoichi2 sad3 at left3
    show keitaro2_camp at right3
    show keitaro2 sad3 at right3
    with move

    yi "*cries*"

    voice audio.yoichi_v_apology7d2
    yi "I’m so sorry, Keitaro… I can’t do it… I can’t move on just yet…"

    show keitaro2 sad2 at right3
    voice audio.keitaro_v_yoichi5
    k "Yoichi…"

    scene cg black with fade
    k "{i}Yoichi and I sat together as he continued to cry without saying a word…{/i}"
    k "{i}I’m sure neither of us wanted our summer to end this way… But at least he let me stay beside him on our last night together…{/i}"
    k "{i}Maybe things were meant to be like this… Maybe there really was nothing I could do to help him recover…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Once again… I’m sorry, Yoichi…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ after_credits = "day341_yoichibe"
    jump credits
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
