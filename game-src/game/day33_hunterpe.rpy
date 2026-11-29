label day33_hunterpe:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_camp at p4_1
    show keitaro2 sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 normal2 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.natsumi_v_sigh2
    n "There we go… that should be all of Hunter’s stuff."

    show hiro2 sad1 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Hunter’s really leaving us early, huh…?"

    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_conjunction1a1
    yi "Well, you’re all leaving here in a couple days anyway, aren’t you?"

    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_agree4a
    hi "Yeah, I know. It's just sad that one of us have to leave like this…"
    hi "And I don’t think Hunter will be coming back next summer either…"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 sigh2 at p4_2
    voice audio.natsumi_v_unwell2
    n "*sigh* Just thinking about it makes me really sad… "

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_guys1c
    k "D-Don’t feel so bad, guys… I know we can all still have fun outside of the camp after all."

    show natsumi2 sad2 at p4_2
    voice audio.natsumi_v_agree8b
    n "Y-Yeah, I guess you’re right…"

    show hiro2 confused1 at p4_3
    voice audio.hiro_v_keitaro11
    hi "You know, Keitaro, I’m kinda surprised. You’re taking this a little better than we expected…"

    show yoichi2 talking4 at p4_4
    voice audio.yoichi_v_agree7a
    yi "Must be something to do with him and Twinkerbell going missing again last night."

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p4_2
    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree3a
    n "Oh, that’s right! I suppose you and Hunter had a talk after he found out about his parents’ decision, Keitaro?"

    show keitaro2 thinking1 at p4_1
    voice audio.keitaro_v_agree4d
    k "Yeah… "

    show keitaro2 talking3 at p4_1
    k "I basically told Hunter to try and understand why things were like this right now. And he seemed to take it alright…"

    show keitaro2 compassion1 at p4_1
    voice audio.keitaro_v_but1
    k "But I think we can still help him a bit more this morning."
    k "If we’re here for him, like usual, then we can still give him one last memory before he leaves Camp Buddy. "

    show keitaro2_camp at p5_2
    show keitaro2 normal1 at p5_2
    show natsumi_camp at p5_3
    show natsumi normal2 at p5_3
    show hiro2_camp at p5_4
    show hiro2 normal2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show hunter_casual at p5_1
    show hunter smile1 at p5_1
    with dissolve

    voice audio.hunter_v_greeting1
    hu "I’m back, guys!"

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_hunter1
    k "Oh, Hunter! Were you able to say goodbye to everyone?"

    show hunter talking1 at p5_1
    voice audio.hunter_v_agree4c
    hu "Yeah… I went to the office to give all my thanks to Sir Goro and Scoutmaster Yoshi."

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_apology2
    yi "Bet Sheriff just gave you another speech, huh?"

    show hunter laugh1 at p5_1
    voice audio.hunter_v_laugh1
    hu "Haha, he actually did! And Sir Goro also gave me a book on drawing as a farewell gift."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww, Sir Goro really has changed so much because of you, Hunter."

    show hunter compassion3 at p5_1
    voice audio.hunter_v_agree4d2
    hu "Yeah, I never knew I’d ever be that close to him, actually…"

    show hunter thinking2 at p5_1
    voice audio.hunter_v_thinking1
    hu "Also, I went to the mess hall and saw Seto, Felix, and Sir Aiden there!"

    show hunter talking3 at p5_1
    hu "They were really shocked by the news. I’m not sure if they even knew I was leaving early."

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_unsure1b
    n "Well, don’t worry, Hunter. I managed to get everyone’s numbers and contact details so you can get in touch with us anytime!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you so much, Natsumi!"

    show hunter talking1 at p5_1
    voice audio.hunter_v_surprised1
    hu "Oh, and I didn’t forget to say goodbye to Taiga’s group either! "
    hu "Taiga was so sad, he actually hugged me just because I was leaving. "

    show hiro2 talking1 at p5_4
    voice audio.hiro_v_amazed2
    hi "Whoa. I guess Taiga’s really come a long way from his old self, huh… "

    show hunter laugh2 at p5_1
    voice audio.hunter_v_laugh2
    hu "I just wanna thank you guys again for helping me pack my stuff."

    show hunter compassion1 at p5_1
    voice audio.hunter_v_sad1
    hu "I’m… really gonna miss you guys."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww… I’m not really the type who’s good at goodbyes… You’re gonna make me cry, Hunter!"

    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Jeez, get a grip! Twinkerbell’s not dying or anything!"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_4
    show hiro talking2 at p5_4
    voice audio.hiro_v_agree2b
    hi "Yeah, besides we can still try and get together outside the camp after the summer!"

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_but3
    n "I know… but I can’t help but get a little emotional at least!"

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_thinking3a
    n "After seeing Hunter grow so much as my friend here in camp, I’m just gonna miss him so much!"

    show hunter compassion3 at p5_1
    voice audio.hunter_v_laugh2
    hu "I’m… I’m really happy I was able to meet and spend time with you guys…"
    hu "You’ve all done so much for me as friends I never thought I’d have. So, please don’t feel too sad."

    show hunter smile1 at p5_1
    voice audio.hunter_v_compassion3a2
    hu "You guys are the one who taught me to be stronger, after all. "

    play sound whistle
    show hunter surprised1 at p5_1
    voice audio.hunter_v_surprised2
    hu "Ah, the scoutmaster’s whistle…! My parents must be here."
    hu "Oh… I’m gonna miss you guys so much…"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you so much for all the good times, guys. And all the lessons you’ve taught me here in camp. "
    hu "I’ll never forget any of them!"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_hunter6a
    n "Goodbye, Hunter!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_hunter3
    hi "Don’t forget to call us, alright? You’ve got all our numbers!"

    show hunter smile2 at p5_1
    voice audio.hunter_v_agree2a
    hu "Don’t worry, guys! I definitely will!"

    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "And don’t let your parents cut us off, alright? It’s bad enough they’re taking you out of this dump so soon! "

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_hunter1
    k "Hey, Hunter! Let me help you with your bags!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Ah, thank you, Keitaro!"

    hide hunter_casual
    hide hunter smile1
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show natsumi_camp at left
    show natsumi normal2 at left
    show hiro_camp at center
    show hiro normal2 at center
    show yoichi2_camp at right
    show yoichi2 normal2 at right
    with move

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at left
    show natsumi2 relief3 at left
    n "..."

    show yoichi2 angry1 at right
    voice audio.yoichi_v_confused1
    yi "What the hell are you crying for now, Mr. Perfect?!"

    show natsumi2 compassion1 at left
    voice audio.natsumi_v_i1
    n "N-No… I’m just… so sad and so happy for Hunter at the same time."

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at center
    show hiro2 sad2 at center
    voice audio.hiro_v_agree4a
    hi "Oh I totally get you, Natsumi."
    hi "It was really weird to see Hunter leaving with a smile on his face like that…"

    show natsumi2 talking2 at left
    voice audio.natsumi_v_unsure1a
    n "Well, I guess Hunter has just grown enough not to focus on his sadness. He probably just wants to make the most out of things right now. "

    show yoichi2 thinking1 at right
    voice audio.yoichi_v_thinking1
    yi "And obviously Frogboy had something to do with it. "

    show natsumi2 talking2 at left
    voice audio.natsumi_v_agree3a
    n "No doubt!"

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
    play music fireside loop

    show archer_casual at left
    show archer normal1 at left
    show heather_casual at center
    show heather normal1 at center
    show yuri_camp_cap at right
    show yuri talking2 at right
    voice audio.yuri_v_thinking2
    yu "Hunter should be on his way here. Please wait for a moment."

    show archer talking1 at left
    voice audio.archer_v_response1a
    ar "Of course. "

    show yuri worry2 at right
    voice audio.yuri_v_apology3
    yu "If I may… I just want to apologize for any inconvenience that our faculty or scouts may have caused about this matter."
    yu "It wasn’t our intention to meddle or interfere with what you had planned for your son."

    show heather talking2 at center
    voice audio.heather_v_compassion1a
    he "It’s alright, Ms. Nomoru. I know you were all only just doing your jobs."

    show archer talking2 at left
    voice audio.archer_v_thinking1a
    ar "It’s just, we’re just not sure it’s in our best interests to let Hunter stay somewhere that decides on such unconventional things for his future."
    ar "I’m sure you understand."

    show yuri talking2 at right
    voice audio.yuri_v_agree2a
    yu "I certainly do… "

    show heather sad2 at center
    voice audio.heather_v_worry1a
    he "I just hope Hunter doesn’t hold any hard feelings against us…"

    show archer thinking2 at left
    voice audio.archer_v_forthebest1
    ar "We just had to do what needed to be done. This is all for the best."

    show archer_casual at p6_1
    show archer normal1 at p6_1
    show heather_casual at p6_2
    show heather normal1 at p6_2
    show yuri_camp_cap at p6_3
    show yuri normal1 at p6_3
    with move

    show hunter_casual at p6_5
    show hunter normal1 at p6_5
    show keitaro_camp at p6_6
    show keitaro talking1 at p6_6
    with dissolve

    voice audio.keitaro_v_yuri4
    k "Hunter’s ready, Ms. Yuri...!"

    show yuri_camp_cap at p6_4
    show yuri talking1 at p6_4
    with move

    voice audio.yuri_v_hunter5b
    yu "Are you all set and ready to go, Hunter?"

    show hunter smile1 at p6_5
    voice audio.hunter_v_agree5a
    hu "Yes I am, Ms. Yuri! I’ve already said my goodbyes to everyone! "

    show yuri compassion1 at p6_4
    voice audio.yuri_v_goodbye1
    yu "Except for me. Goodbye, Hunter… I really do hope this isn’t the last time we see each other…"

    show hunter compassion3 at p6_5
    voice audio.hunter_v_compassion1b
    hu "It’s alright, Ms. Yuri! We’ll see each other again someday, I’m sure…! "

    show hunter laugh2 at p6_5
    voice audio.hunter_v_laugh2
    hu "Just remember the third Buddy Law: “A buddy always shows a bright smile on his face!” "
    hu "I know it means there’s always a bright side to everything."

    show yuri surprised1 at p6_4
    voice audio.yuri_v_surprised1a
    yu "Oh my~! I’m so proud of how mature you’ve become, Hunter!"

    show hunter talking1 at p6_5
    voice audio.hunter_v_gratitude2
    hu "I owe it all to everyone I met here. I was actually able to express myself thanks to you guys! "

    show archer thinking3 at p6_1
    show heather thinking2 at p6_2
    ar "..."
    he "..."

    show hunter compassion3 at p6_5
    voice audio.hunter_v_keitaro2
    hu "And Keitaro? I think I’ll miss you the most… "

    show hunter talking2 at p6_5
    hu "You’re the reason I became the person I always wanted to be. So… thank you. "

    show keitaro sad2 at p6_6
    voice audio.keitaro_v_hunter5
    k "Don’t say it like that, Hunter… It’s not like this is the last time we’ll see each other… "

    show hunter compassion1 at p6_5
    voice audio.hunter_v_conjunction4b1
    hu "I know, Keitaro. I guess I just wanted to tell you before I left…"

    show hunter talking2 at p6_5
    voice audio.hunter_v_goodbye2
    hu "Goodbye, Keitaro."

    show keitaro compassion1 at p6_6
    voice audio.keitaro_v_goodbye1
    k "Goodbye, Hunter! I’ll miss you so much!"

    show hunter_casual at p6_3
    show hunter normal1 at p6_3
    show yuri_camp_cap at p6_5
    show yuri sad1 at p6_5
    with move

    show archer thinking3 at p6_1
    show heather thinking2 at p6_2
    he "..."
    ar "..."

    show hunter talking2 at p6_3
    voice audio.hunter_v_mom7
    hu "We can go now, Mom and Dad."

    hide archer_casual
    hide archer thinking3
    hide heather_casual
    hide heather thinking2
    hide hunter_casual
    hide hunter talking2
    with dissolve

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
    play music greatest_memories_sad loop

    show archer_casual at left
    show archer sad2 at left
    show heather_casual at center
    show heather sad1 at center
    show hunter_casual at right
    show hunter normal1 at right
    voice audio.archer_vsu12_line1
    ar "We hope you understand that we’re only doing this for your future, son."

    show hunter thinking2 at right
    voice audio.hunter_vsu12_line1
    hu "Yes… I understand…"

    show heather sad4 at center
    voice audio.heather_vsu12_line1
    he "We’re really sorry that we had to do this… but your father and I just knew that if—"

    hide hunter_casual
    hide hunter normal1
    show hunter2_casual at right
    show hunter2 talking2 at right
    voice audio.hunter_vsu12_line2
    hu "Mom, Dad, please… You don’t have to explain."

    voice audio.hunter_vsu12_line3
    hu "I know that all this time, you two have always just been looking out for me."

    show hunter2 worry2 at right
    voice audio.hunter_vsu12_line4
    hu "You two just want what’s best for my life… and if you guys really think that taking me from Camp Buddy will help me set me straight on the path that you’ve planned out…"

    show hunter2 talking3 at right
    voice audio.hunter_vsu12_line5
    hu "I will respect that."

    show heather sad2 at center
    voice audio.heather_vsu12_line2
    he "Hunter…"

    show archer talking4 at left
    voice audio.archer_vsu12_line2
    ar "We’ve never heard you say anything like this before… "

    show hunter2 compassion2 at right
    voice audio.hunter_vsu12_line6
    hu "W-Well, I’ve learned how to express myself a little better, Mom and Dad…"

    show archer sad1 at left
    show heather sad3 at center
    ar "..."
    he "..."

    show hunter2 talking2 at right
    voice audio.hunter_vsu12_line7
    hu "Ever since I was little, you guys were always busy with your work… but now I understand it was all because you were trying to build my future."

    hide hunter2_casual
    hide hunter2 talking2
    show hunter_casual at right
    show hunter compassion1 at right
    voice audio.hunter_vsu12_line8
    hu "All of those times you spent away from me, I slowly figured out what my passion is."
    voice audio.hunter_vsu12_line9
    hu "Spending most of my time indoors, reading books and wondering to myself what the outside is really like... that’s what really got me into drawing."

    show archer worry2 at left
    voice audio.archer_vsu12_line3
    ar "I’m sorry, son… but I just don’t see it… We can’t."

    show archer worry3 at left
    voice audio.archer_vsu12_line4
    ar "You’ve got to understand that pursuing that kind of career is a gamble! D-Don’t you want the path we’ve already built for you?"
    voice audio.archer_vsu12_line5
    ar "Y-You won’t have to work so hard or spend time worrying about your finances anymore!"

    show heather worry2 at center
    voice audio.heather_vsu12_line3
    he "We just want a career path where you’ll feel safe, dear…"

    show hunter angry1 at right
    voice audio.hunter_vsu12_line10
    hu "But I want to learn that for myself, Mom and Dad! "

    show archer panic2 at left
    show heather surprised3 at center
    ar "...!"
    he "...!"

    show hunter talking2 at right
    voice audio.hunter_vsu12_line11
    hu "The reason I’m choosing to follow what you guys had planned for me is because I respect all your hard work… "

    show hunter talking3 at right
    voice audio.hunter_vsu12_line12
    hu "Even if it means I won’t be happy…"

    show heather worry2 at center
    voice audio.heather_vsu12_line4
    he "But dear, we want nothing but your happiness… It’s why we set up so much of your future for you… "

    show heather confused2 at center
    voice audio.heather_vsu12_line5
    he "Aren’t you happy with that…?"

    show hunter compassion1 at right
    voice audio.hunter_vsu12_line13
    hu "I understand that art isn’t the path you’ve worked so hard for me to take… "

    show hunter talking1 at right
    voice audio.hunter_vsu12_line14
    hu "But as much as I know I’m the next person in line to take up our family’s business… I’m really not sure I’d be the best person for it after all…"

    show hunter talking2 at right
    voice audio.hunter_vsu12_line15
    hu "I know where you guys are coming from… and I want to show just how much I respect you both."

    show hunter sad6 at right
    voice audio.hunter_vsu12_line16
    hu "But… I just don’t want you guys to be disappointed by how unhappy I’ll become if I give up on who I am."

    show archer sad5 at left
    voice audio.archer_vsu12_line6
    ar "Hunter…"

    show hunter talking2 at right
    voice audio.hunter_vsu12_line17
    hu "When I first got to Camp Buddy, I barely talked to anyone…"

    show hunter talking3 at right
    voice audio.hunter_vsu12_line18
    hu "I didn’t know how to make friends because I grew up spending all of my time indoors…"

    show hunter compassion1 at right
    voice audio.hunter_vsu12_line19
    hu "But someone reached out to me… and taught me how to express myself to everyone. "

    show hunter talking1 at right
    voice audio.hunter_vsu12_line20
    hu "I actually grew some confidence. I… was happy and… loved... "

    show hunter talking2 at right
    voice audio.hunter_vsu12_line21
    hu "I learned that I didn’t want everything to be served to me on a silver platter… because that would mean missing out on so much of what I could experience in life… "

    show archer sad4 at left
    show heather sad7 at center
    ar "..."
    he "..."

    show archer sad6 at left
    voice audio.archer_vsu12_line7
    ar "We never knew…"

    show heather sad9 at center
    voice audio.heather_vsu12_line6
    he "D-Do you think we’re bad parents, Hunter…? "

    show hunter worry2 at right
    voice audio.hunter_vsu12_line22
    hu "Mom, Dad… I never said that… But this is about me too… "

    show hunter talking2 at right
    voice audio.hunter_vsu12_line23
    hu "And I just wanted you guys to hear my feelings as well…"

    show hunter talking3 at right
    voice audio.hunter_vsu12_line24
    hu "I won’t force anything anymore. I will follow what you guys think is best for me. "

    show hunter thinking2 at right
    voice audio.hunter_vsu12_line25
    hu "I think… I just needed to say what I thought was best for myself…"

    show heather sad3 at center
    show archer sad1 at left
    ar "..."
    he "..."

    show heather compassion1 at center
    he "*looks at Archer*"

    show archer smile1 at left
    ar "*nods his head*"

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

    show natsumi_camp at p5_3
    show natsumi sad1 at p5_3
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show yuri_camp_cap at p5_4
    show yuri sad1 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 sad3 at p5_5
    k "..."

    show yuri worry2 at p5_4
    voice audio.yuri_v_counsel2a
    yu "Aww, Keitaro… Cheer up…"

    show keitaro2 sad2 at p5_5
    voice audio.keitaro_v_apology2
    k "I’m sorry, everyone… I’m just going to miss him so much. "

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_keitaro5
    n "We understand, Keitaro… I know I can’t help but feel sad he’s gone too…"

    show hiro2 sigh3 at p5_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* It’s too bad Hunter didn’t even get to finish this camp term with us."

    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh… Come on! Don’t you dorks start crying again! Or I’m seriously gonna get pissed. "

    show keitaro2 sad1 at p5_5
    k "..."

    play music fireside_fast loop
    voice audio.hunter_v_greeting2
    hu "G-Guys!!!"

    show natsumi_camp at p6_3
    show natsumi surprised1 at p6_3
    show hiro2_camp at p6_2
    show hiro2 surprised1 at p6_2
    show yoichi2_camp at p6_1
    show yoichi2 worry1 at p6_1
    show yuri_camp_cap at p6_4
    show yuri surprised1 at p6_4
    show keitaro2_camp at p6_5
    show keitaro2 thinking1 at p6_5
    with move

    show hunter_casual at p6_6
    show hunter laugh1 at p6_6
    with dissolve

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p6_5
    show keitaro surprised2 at p6_5
    voice audio.keitaro_v_panic2
    k "H-Hunter?! W-Wha… What are you doing back here?!"

    voice audio.yuri_v_surprised1a
    yu "Oh, dear. Did you forget something?"

    show hunter smile1 at p6_6
    voice audio.hunter_v_disagree2
    hu "N-No, I didn’t forget anything!"

    show hunter laugh1 at p6_6
    voice audio.hunter_v_laugh3
    hu "I’m not leaving camp anymore! "

    show keitaro panic1 at p6_5
    voice audio.keitaro_v_question4
    k "W-What?!"

    show yuri surprised2 at p6_4
    voice audio.yuri_v_surprised2b
    yu "Oh, my… now this is a surprise!"
    yu "What happened, Hunter?"

    show natsumi_camp at p8_3a
    show natsumi surprised1 at p8_3a
    show hiro2_camp at p8_2a
    show hiro2 surprised1 at p8_2a
    show yoichi2_camp at p8_1a
    show yoichi2 normal1 at p8_1a
    show yuri_camp_cap at p8_4a
    show yuri surprised1 at p8_4a
    show keitaro_camp at p8_5a
    show keitaro panic1 at p8_5a
    show hunter_casual at p8_6a
    show hunter laugh1 at p8_6a
    with move

    show heather_casual at p8_7a
    show heather talking3 at p8_7a
    show archer_casual at p8_8a
    show archer normal1 at p8_8a
    with dissolve

    voice audio.heather_v_laugh1a
    he "We’ve change our minds. "

    voice audio.heather_v_conjunction1a
    he "We’ve decided to let Hunter stay and finish the term."

    show heather talking1 at p8_7a
    he "My husband and I realized how much this camp means to Hunter, his friends, his confidence… "

    show heather compassion4 at p8_7a
    voice audio.heather_v_compassion2a
    he "We understand that his happiness really did come from here… in Camp Buddy. "

    show archer talking3 at p8_8a
    voice audio.archer_v_proud1a
    ar "I’m so proud of how strong a person our son has grown up to be. Even after just a short time here in Camp Buddy. "

    show archer talking2 at p8_8a
    voice audio.archer_v_apology1a
    ar "We apologize for all the confusion and distress. We ended up misjudging all the good, nourishing people around Hunter out of panic."
    ar "We thought we were doing the right thing… but Hunter proved us wrong."

    show archer talking4 at p8_8a
    voice audio.archer_v_conjunction1a
    ar "The truth is, and as unfortunate as it sounds… you all know our son better than we do… "

    show heather worry2 at p8_7a
    voice audio.heather_v_apology1a
    he "None of you were influencing him or meddling with us… you were only trying to support Hunter’s happiness. "
    he "And Hunter… we’re so sorry for how blind and neglectful your father and I have been all these years. "

    show archer sigh1 at p8_8a
    voice audio.archer_v_sigh1a
    ar "We almost lost sight of the very thing we were working so hard for… "

    show cg_fade at truecenter
    show fx_hunter9 at fx_pos with dissolve

    voice audio.archer_vsu13_line1
    ar "Thank you for reminding us that you’ve got your own path to follow, Hunter."

    voice audio.archer_vsu13_line2
    ar "We want you to know that we love you… and hope nothing but the best for you."

    voice audio.heather_vsu13_line1
    he "We’re also sorry… for trying to take you from the one place that’s built you up so much. "

    voice audio.heather_vsu13_line2
    he "You really have grown up and… we’re proud to see you stand so tall like this now. "

    voice audio.hunter_vsu13_line1
    hu "Mom… Dad…"

    scene cg black with fade
    k "{i}We weren’t expecting to hear such words to come from Hunter then… {/i}"
    k "{i}It was almost a miracle that Hunter was able to convince his parents to stay in Camp Buddy.{/i}"
    k "{i}It probably took all his courage to change their minds with honesty like that. I was so proud of Hunter… {/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_sunset_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show hunter_casual at p5_3
    show hunter smile1 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_hunter6d
    yi "Damn, Twinkerbell. You sure know how to fake an exit! "

    show hiro talking2 at p5_4
    voice audio.hiro_v_agree4c
    hi "Yeah, I can’t believe you’re actually still here eating with us, Hunter! "
    hi "I was so sure that we were gonna have to spend the rest of the term without you!"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh. I seriously thought I’m gonna have to deal with Mr. Waterworks until camp was over! He’s been sobbing like you died or something!"

    show natsumi angry1 at p5_1
    voice audio.natsumi_v_annoyed4a
    n "H-Hey…! It’s just my way of dealing with Hunter leaving us so soon."

    show hunter worry1 at p5_3
    voice audio.hunter_v_apology6c4
    hu "O-Oh… I’m so sorry I made you guys feel that sad…"

    show hunter compassion3 at p5_3
    hu "But seeing you guys care for me so much is really sweet! I’m glad to be back!"

    show keitaro smile2 at p5_2
    voice audio.keitaro_v_laugh4
    k "I’m so happy everything turned out well! I really didn’t know there was any way for your parents to change their minds."

    show hunter compassion2 at p5_3
    voice audio.hunter_v_conjunction4b1
    hu "I thought so too, but… I really have you to thank for it all, Keitaro…"
    hu "The advice you gave me last night… That’s the reason I suddenly understood why my parents did what they did…"

    show hunter smile1 at p5_3
    voice audio.hunter_v_conjunction2c
    hu "I just needed to tell them my side of the story too…"
    hu "Things do get easier once we learn to speak up and to listen. "

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree3
    k "That’s true. It’s the reason why we all got so close to you here at camp."
    k "I’m just glad you’re back to spend the last few days of this camp term with us."

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "By the way, Hunter… did your parents tell you if they changed their mind about art school yet?"

    show hunter talking2 at p5_3
    voice audio.hunter_v_conjunction4b1
    hu "Well, I’ve been wanting to ask about it before they left but… I guess I just didn’t want to push my luck…"
    hu "They were already kind enough to let me stay despite everything…"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p5_4
    show hiro2 talking3 at p5_4
    voice audio.hiro_v_conjunction2a
    hi "Well, maybe they will think about it. I mean, they pretty much know what you want now, right?"

    show natsumi smile1 at p5_1
    voice audio.natsumi_v_laugh4d
    n "I sure hope they will!"

    show hunter talking3 at p5_3
    voice audio.hunter_v_conjunction4b2
    hu "At first, I was only following them because they were my parents."

    show hunter shy1 at p5_3
    hu "But now, I’m following them because I understand them a lot better now!"

    show keitaro laugh1 at p5_2
    voice audio.keitaro_v_laugh2
    k "Haha, now that sounds like the Hunter I know!"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh, let’s not get mushy again, got it? Twinkerbell’s back, and we’re all happy about it. The end. "

    show natsumi_camp at p10_1
    show natsumi normal1 at p10_1
    show keitaro_camp at p10_2
    show keitaro normal1 at p10_2
    show hiro2_camp at p10_4
    show hiro2 normal1 at p10_4
    show yoichi2_camp at p10_5
    show yoichi2 annoyed1 at p10_5
    show hunter_casual at p10_3
    show hunter smile1 at p10_3
    with move

    show seto_camp at p10_6
    show seto normal1 at p10_6
    show felix_camp at p10_7
    show felix thinking1 at p10_7
    show eduard_camp at p10_8
    show eduard normal1 at p10_8
    show taiga3_camp at p10_9
    show taiga normal1 at p10_9
    show lee_camp at p10_10
    show lee normal1 at p10_10
    with dissolve

    voice audio.felix_v_thinking1b
    f "I thought we were gonna go to the scoutmaster’s office? Why are we at the mess hall…?"

    show eduard annoyed3 at p10_8
    voice audio.eduard_v_annoyed5a
    e "Ugh, I told you! I’m just gonna get me some cucumbers for my facial mud mask later! "

    show lee talking2 at p10_10
    voice audio.lee_v_conjunction2b
    l "In addition, the scoutmasters were preoccupied with some unforeseen circumstance from a while ago, Felix. We may just return later. "

    show seto talking5 at p10_6
    voice audio.seto_v_thinking1b
    s "Why don’t we just get something to eat while we’re—"

    show seto surprised3 at p10_6
    show felix surprised3 at p10_7
    show eduard surprised3 at p10_8
    show taiga surprised1 at p10_9
    show lee normal2 at p10_10
    voice audio.taiga2_v_surprised2a
    t "Oh!" with vpunch

    show natsumi_camp at p10_1a
    show natsumi normal1 at p10_1a
    show keitaro_camp at p10_2a
    show keitaro normal1 at p10_2a
    show hiro2_camp at p10_4a
    show hiro2 normal1 at p10_4a
    show yoichi2_camp at p10_5a
    show yoichi2 annoyed1 at p10_5a
    show seto_camp at p10_6a
    show seto surprised3 at p10_6a
    show felix_camp at p10_7a
    show felix surprised3 at p10_7a
    show eduard_camp at p10_8a
    show eduard surprised3 at p10_8a
    show taiga3_camp at p10_9a
    show taiga surprised2 at p10_9a
    show lee_camp at p10_10a
    show lee normal2 at p10_10a
    show hunter_casual at p10_3a
    show hunter smile1 at p10_3a
    with move

    hide taiga3_camp
    hide taiga talking6
    show taiga_camp at p10_9a
    show taiga surprised2 at p10_9a
    voice audio.taiga_v_hunter3
    t "Hunter! W-What are you doing here?! I thought you left!"

    hide hunter_casual
    hide hunter smile1
    show hunter2_casual at p10_3a
    show hunter2 compassion1 at p10_3a
    voice audio.hunter_v_err1b
    hu "A-Ah… Well…"

    show keitaro smile2 at p10_2a
    voice audio.keitaro_v_laugh1
    k "His parents decided on letting him finish the camp term, Taiga!"

    show seto talking2 at p10_6a
    voice audio.seto_v_taiga7
    s "Sheesh, Taiga! Don’t just scream like that out of nowhere! "

    show eduard confused2 at p10_8a
    voice audio.eduard_v_agree2b
    e "You can say that again! My weave was damn near snatched…!"

    hide taiga_camp
    hide taiga surprised2
    show taiga3_camp at p10_9a
    show taiga surprised3 at p10_9a
    voice audio.taiga2_v_swear1c
    t "But it is serious, guys! I was sure Hunter was already gone!"

    show lee talking1 at p10_10a
    voice audio.lee_v_conjunction2b
    l "Oh, but it indeed appears that our silent friend has never left the premises. This turn of events was certainly unprecedented!"

    show eduard laugh1 at p10_8a
    voice audio.eduard_v_laugh2
    e "Guess who’s back in the house!~ It’s Hunter~ Welcome back, blondie!"

    hide hunter2_casual
    hide hunter2 compassion1
    show hunter_casual at p10_3a
    show hunter smile1 at p10_3a
    voice audio.hunter_v_gratitude2
    hu "T-Thanks, guys! I’m really happy that I don’t have to leave…"
    hu "And to think, I had to leave just after I started getting close with all of you guys…"

    show felix relief2 at p10_7a
    voice audio.felix_v_relief1b
    f "Whew, I’m glad you’re back, Hunter… I thought for sure I was going to lose such a close friend like you…"

    show seto laugh2 at p10_6a
    voice audio.seto_v_laugh1b
    s "Haha, Felix was really sad when he found out you were leaving. He seriously thought that he was gonna be the odd one out. "

    show yoichi2 annoyed1 at p10_5a
    voice audio.yoichi_v_rush4c
    yi "Oh, come on! Every freakin’ one of you is a weirdo."

    show hiro2 confused1 at p10_4a
    voice audio.hiro_v_conjunction2
    hi "What are you guys up to, anyway? I heard you were all heading to the scoutmaster’s office?"

    show taiga talking4 at p10_9a
    voice audio.taiga2_v_surprised1c
    t "Oh, Felix here just wanted some company on the way to the scoutmaster’s office. I think he wanted to make a phone call or something…"

    show felix talking3 at p10_7a
    voice audio.felix_v_conjunction2a
    f "Ahh, well… I kinda wanted to invite my dad over for personal reasons."

    show yoichi2 angry4 at p10_5a
    voice audio.yoichi_v_annoyed2
    yi "Geez, what is this, “Bring Your Parents to Camp” Week?"

    show felix laugh1 at p10_7a
    voice audio.felix_v_laugh1b
    f "Haha, it’s nothing like you’re thinking, Yoichi. I just thought of something that might help out the camp and all…"
    f "But, it’s really not that serious. And I’m still not sure about the details until I talk to my dad."

    show natsumi confused1 at p10_1a
    voice audio.natsumi_v_thinking3d
    n "But why did you guys head here to mess hall then?"

    show seto talking1 at p10_6a
    voice audio.seto_v_conjunction3c
    s "Well, Eduard needed a pickle or something for who knows why."

    show eduard angry2 at p10_8a
    voice audio.eduard_v_annoyed5a
    e "It’s a cucumber! Ugh! You guys just don’t know the importance of keeping those dark circles around your eyes at bay!"

    show lee talking2 at p10_10a
    voice audio.lee_v_conjunction2a
    l "Technically, Eduard, pickles could be cucumbers too. But just to clear out any confusion, the pickle itself is more aptly named after its process of preservation in a jar with--"

    show eduard relief4 at p10_8a
    voice audio.eduard_v_unimpressed2
    e "What-ever! Look, we didn’t want to interrupt the scoutmasters, alright? They were off chatting about something important or whatever."

    show taiga talking4 at p10_9a
    voice audio.taiga2_v_idea1a
    t "Hey, guys. I just had an idea… "
    t "Why don't we have a meal together since we're all here now?"

    show keitaro amazed1 at p10_2a
    voice audio.keitaro_v_sure1
    k "Sure, Taiga! That sounds awesome!"

    scene cg black with fade
    k "{i}Having a meal to share with Hunter and everyone without anything else to worry about… This was exactly what Camp Buddy was supposed to feel like!{/i}"
    k "{i}I never thought we’d all be talking and laughing at the same table like this!{/i}"
    k "{i}We could all finally breathe easy and enjoy the rest of the term knowing Hunter was still with us!{/i}"
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (1.0, hard=True)
    k "{i}Once we were all done with dinner, we headed back to our cabins. {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music fireside loop

    show hunter_sleep at left2
    show hunter relief4 at left2
    show keitaro2_sleep at right2
    show keitaro2 normal1 at right2
    voice audio.hunter_v_relief4a2
    hu "Fwah~ It’s so nice to be back! I thought I’d never be able to lie down on this bed again…"

    show keitaro2 smile1 at right2
    voice audio.keitaro_v_laugh4
    k "So much happened today it feels like we’ve been up forever, huh?"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "And speaking of, I should really update my journal! I haven’t really written in it much because of everything that’s happened recently."

    show hunter surprised1 at left2
    voice audio.hunter_v_surprised1
    hu "Oh, that sounds like a great idea, Keitaro! "

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_hunter2
    k "You wanna scribble on the pages, Hunter? Just like old times? "

    show hunter smile1 at left2
    voice audio.hunter_v_agree2b
    hu "I’d love to, Keitaro! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade

    scene cg hunter8_29 with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music fireside loop

    voice audio.hunter_v_keitaro2
    hu "It’s been a while since I last drew in your journal, Keitaro. "

    show cg hunter8_30 with Dissolve(0.25)
    voice audio.keitaro_v_well1
    k "Well, it’s actually Taiga’s journal, to be fair. You guys made this together with him, after all."

    show cg hunter8_31 with Dissolve(0.25)
    voice audio.hunter_v_agree4b1
    hu "Oh, yeah! I still can’t believe everything finally worked out in the end."

    show cg hunter8_32 with Dissolve(0.25)
    voice audio.keitaro_v_hunter1
    k "You know, Hunter… I was really nervous when I saw your parents again at the camp entrance…"
    k "It really did feel like it was the last time we were gonna see each other. "

    show cg hunter8_33 with Dissolve(0.25)
    voice audio.hunter_v_laugh1
    hu "Haha, me too, but… "
    hu "We are gonna be apart soon enough… It is almost the end of the term after all."

    voice audio.hunter_v_conjunction4b1
    hu "In the end, I guess it didn’t matter too much whether I left with my parents or not."

    show cg hunter8_34 with Dissolve(0.25)
    voice audio.keitaro_v_surprised6
    k "D-Don’t say that! Of course it matters! "
    k "If your parents left thinking we were all still bad influences on you… you’d never be able to come back!"

    show cg hunter8_35 with Dissolve(0.25)
    voice audio.hunter_v_laugh2
    hu "That’s a good point, Keitaro~ I guess it does!"
    hu "I really like the way you think, Keitaro."

    show cg hunter8_36 with Dissolve(0.25)
    voice audio.keitaro_v_relief4
    k "Man, time really flies, doesn’t it, Hunter? "

    show cg hunter8_37 with Dissolve(0.25)
    voice audio.hunter_v_agree4c
    hu "Well, yeah, Keitaro. I mean, we did have a lot of fun… "

    show cg hunter8_38 with Dissolve(0.25)
    voice audio.hunter_v_thinking1
    hu "Think you’ll come back next term, Keitaro?"

    show cg hunter8_39 with Dissolve(0.25)
    voice audio.keitaro_v_agree2
    k "Definitely! How about you, Hunter?"

    show cg hunter8_40 with Dissolve(0.25)
    voice audio.hunter_v_conjunction4b1
    hu "Well… I think my chances are pretty good. Especially now that I was able to convince my parents about Camp Buddy…"
    hu "But personally, I’d love to come back and be with you again!"

    show cg hunter8_41 with Dissolve(0.25)
    voice audio.keitaro_v_laugh7
    k "I’m really glad you could stay and finish the term! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day34_hunterpe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
