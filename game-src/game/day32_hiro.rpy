label day32_hiro:
    $ day = timeline_day32
    $ day_num = "Day 32"
    $ time = timeline_timeday
    $ location = location_campsite
    scene bg_campsiteday with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_casual at left
    show keitaro normal1 at left
    show hiro_casual2 at center
    show hiro normal1 at center
    show yoshinori_casual at right
    show yoshinori talking2 at right
    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, boys! Are you both ready to go?"

    show keitaro talking1 at left
    voice audio.keitaro_v_yessir1a
    k "Yep! We’re all set, sir!"

    show hiro compassion3 at center
    voice audio.hiro_v_gratitude1
    hi "Thank you again for bringing us to see my mom on such short notice, Scoutmaster Yoshi."
    hi "You don’t know how much this means to me…"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_response1
    yo "It’s no problem, Hiro! I’m just doing my job as your scoutmaster, after all!"
    yo "Let’s get going – it’s gonna be a long ride!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    play sound busengine
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg hiro8_1 with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_cardriving loop
    play music autumn_racoon_slow loop

    voice audio.keitaro_vsh11_line1
    k "Oh, this is so exciting! It’s been so long since I’ve seen your mom, Hiro!"

    voice audio.keitaro_vsh11_line2
    k "She’ll be surprised by how much I’ve grown since I last saw her!"

    show cg hiro8_2 with Dissolve(0.25)
    hi "…"

    voice audio.keitaro_vsh11_line3
    k "Hiro…? Are you alright?"

    show cg hiro8_3 with Dissolve(0.25)
    voice audio.hiro_vsh11_line1
    hi "Oh! R-Right, I’m sure she’ll be really surprised! It’s been such a long time."

    voice audio.keitaro_vsh11_line4
    k "You’re still worried about her, aren’t you?"

    voice audio.hiro_vsh11_line2
    hi "A-Ah..! Actually I was thinking about something else right now…"

    show cg hiro8_4 with Dissolve(0.25)
    voice audio.hiro_vsh11_line3
    hi "I was just remembering the time when you used to come over to my place so often…"

    voice audio.hiro_vsh11_line4
    hi "With you, me, and my mom around, everything was just so much fun."

    voice audio.keitaro_vsh11_line5
    k "O-Oh..! Yeah, they really were."

    show cg hiro8_5 with Dissolve(0.25)
    hi "..."

    show cg hiro8_6 with Dissolve(0.25)
    voice audio.hiro_vsh11_line5
    hi "I wonder what will happen to us after this summer vacation… Will we ever be able to have fun days like this together again?"

    show cg hiro8_7 with Dissolve(0.25)
    voice audio.keitaro_vsh11_line6
    k "Of course, Hiro! What makes you think we wouldn’t?"

    show cg hiro8_8 with Dissolve(0.25)
    voice audio.hiro_vsh11_line6
    hi "Well… We weren’t really seeing each other as often before we enrolled at Camp Buddy."

    voice audio.hiro_vsh11_line7
    hi "The same thing might just happen again… With you busy with school and everything, you won’t have time to see me. And I’d be so lonely without you around…"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "The same thing might just happen again… With you busy with school and everything, you won’t have time to see me. And I’d be so lonely without you around…{fast}"
        "School will be really busy again.":
            $ working = True
            $ score_hiro -= 2
            voice audio.keitaro_vsh11_line7a1
            k "Well… school will keep me busy again, I’m sure…"

            show cg hiro8_9 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7a2
            k "But I’ll do my best to keep in contact!"

            voice audio.keitaro_vsh11_line7a3
            k "And this time I know we’ll be together again during the summer, right?"

            voice audio.hiro_vsh11_line8a1
            hi "Right, Keitaro… Whatever you say…"
        "Don't worry about the future.":
            $ working = True
            $ score_hiro += 1
            show cg hiro8_10 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7b1
            k "All I know is that I’m with you right now…"

            show cg hiro8_11 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7b2
            k "So let’s not worry too much about the future, Hiro…"

            voice audio.hiro_vsh11_line8b1
            hi "You’re right, Keitaro… I guess I’m just thinking too much."

            voice audio.keitaro_vsh11_line7b3
            k "Yeah! We’re together now, and that’s all that matters!"
        "I won't leave you, no matter what.":
            $ working = True
            $ score_hiro += 2
            show cg hiro8_10 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7c1
            k "I won’t leave you like that ever again, Hiro."

            voice audio.keitaro_vsh11_line7c2
            k "You and I are gonna be together just like old times!"

            voice audio.hiro_vsh11_line8c1
            hi "R-Really, Keitaro…? You mean it?"

            show cg hiro8_12 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7c3
            k "Of course! I want to spend all my time with you as much as I can!"

            voice audio.keitaro_vsh11_line7c4
            k "I’ve missed being together with you like this, you know~"

            voice audio.hiro_vsh11_line8c2
            hi "T-Thanks, Keitaro… I’m sorry for doubting you."
        "Remember the promise I made to you?":
            $ working = True
            $ score_hiro += 2
            show cg hiro8_10 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7d1
            k "Did you forget the promise I made to you?"

            voice audio.keitaro_vsh11_line7c1
            k "I won’t leave you like that ever again, Hiro."

            voice audio.keitaro_vsh11_line7c2
            k "You and I are gonna be together just like old times!"

            voice audio.hiro_vsh11_line8c1
            hi "R-Really, Keitaro…? You mean it?"

            show cg hiro8_12 with Dissolve(0.25)
            voice audio.keitaro_vsh11_line7c3
            k "Of course! I want to spend all my time with you as much as I can!"

            voice audio.keitaro_vsh11_line7c4
            k "I’ve missed being together with you like this, you know~"

            voice audio.hiro_vsh11_line8c2
            hi "T-Thanks, Keitaro… I’m sorry for doubting you."
    scene cg black with fade
    k "{i}Hiro must have been really affected when I was so busy with school..{/i}"
    k "{i}But why is Hiro still so afraid of me leaving him…?{/i}"
    k "{i}I can’t shake the feeling that there’s something else going on in Hiro’s mind…{/i}"
    k "{i}It makes me think about what Taiga said the other day…{/i}"
    k "{i}I guess I never really did ask Hiro why he invited me to Camp Buddy so suddenly.{/i}"

    show cg hiro8_13 with fade
    voice audio.yoshinori_v_agree6c
    yo "We made it, you two! We’re at the hospital!"

    voice audio.keitaro_v_surprised7
    k "E-Eh? Already?! We must’ve fallen asleep!"

    show cg hiro8_14 with Dissolve(0.25)
    voice audio.hiro_v_snore1b2
    hi "ZZzz….ZZz…"

    voice audio.keitaro_v_hiro1
    k "Hiro, wake up! We’re here!"

    show cg hiro8_15 with Dissolve(0.25)
    voice audio.hiro_v_doubt5
    hi "W-What?! Really?!"

    show cg hiro8_16 with Dissolve(0.25)
    voice audio.yoshinori_v_agree4a
    yo "Yes! I actually already went inside and talked to the receptionist."
    yo "It looks like Hiro’s mother is on the 3rd floor in room 69. The nurses will take you both up there when you get inside!"

    show cg hiro8_17 with Dissolve(0.25)
    voice audio.keitaro_v_thinking5a
    k "What about you, sir? Aren’t you coming with us?"

    show cg hiro8_16 with Dissolve(0.25)
    voice audio.yoshinori_v_thinking1
    yo "Oh, no, I don’t want to get in the way of your visit! Besides, Yuri had a few errands she wanted me to run while I was getting the documents I needed."

    voice audio.yoshinori_v_but1
    yo "Apparently, there are a few new books she wants me to pick up for her… they’re under the “Hardcore Yaoi” category in the stores…"
    yo "I’m not sure what that means, so I’ll just have to go and ask around till I find what she was looking for!"

    show cg hiro8_17 with Dissolve(0.25)
    voice audio.keitaro_v_agree5a
    k "Oh, alright, Scoutmaster Yoshi… But how will we get in contact with you…?"

    voice audio.yoshinori_v_surprised4a
    yo "Right! I almost forgot – here, I went ahead and grabbed Hiro’s cell phone from the office for the day."
    yo "You boys can give me a call once you’re done, or if something happens and you need me!"

    show cg hiro8_18 with Dissolve(0.25)
    voice audio.hiro_v_gratitude2
    hi "Thanks, Scoutmaster Yoshi! Come on Keitaro, I’m so excited to see my mom!"

    voice audio.keitaro_v_goodbye1
    k "R-Right! Bye, Scoutmaster Yoshi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_hospital_day with fade
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    play sound doorknock
    show hina_hospital at center
    show hina sick normal1 at center
    mys "Excuse me, Mrs. Akiba? You have a visitor!"

    voice audio.hina_v_confused1b2
    show hina sick talking1 at center
    hm "A visitor? I thought Himiko had already left for the day…?"

    show hina_hospital at left2
    show hina sick surprised1 at left2
    with move

    show hiro_casual2 at right2
    show hiro talking2 at right2
    with dissolve

    voice audio.hiro_v_mom2
    hi "Hi, Mom!"

    voice audio.hina_v_hiro2
    hm "H-Hiro?!"

    show hiro laugh1 at right2
    voice audio.hiro_v_laugh2
    hi "Hehe, you surprised to see me? And look who I brought with me!"

    show hina_hospital at left
    show hina sick surprised2 at left
    show hiro_casual2 at center
    show hiro laugh1 at center
    with move

    show keitaro_casual at right
    show keitaro talking1 at right
    with dissolve

    voice audio.keitaro_v_greeting1
    k "Hi, Mrs. Akiba!"

    voice audio.hina_v_keitaro4a
    hm "K-Keitaro! Oh, dear! What a pleasant surprise!"

    show hina sick sigh1 at left
    voice audio.hina_v_amazed1c2
    hm "I had no idea you were coming by! Let alone with Keitaro! I- *cough*"

    hide hiro_casual2
    hide hiro laugh1
    show hiro2_casual2 at center
    show hiro2 talking1 at center
    voice audio.hiro_v_thinking3a
    hi "Take it easy, Mom! Don’t get up. It’s alright~"

    show hina sick talking1 at left
    voice audio.hina_v_surprised1a3
    hm "You really are going to give me a heart attack! How on earth did you two get here? A-And how did you know I was here in the city..?"

    show hiro2 talking2 at center
    voice audio.hiro_v_conjunction2a
    hi "Well… Aunt Himiko sent me a letter and told me you'd been moved."

    show hina sick sigh3 at left
    voice audio.hina_v_sigh1c2
    hm "*sigh* I told her not to tell you just yet… She must’ve fetched you and brought you here, is that right?"

    hide hiro2_casual2
    hide hiro2 talking2
    show hiro_casual2 at center
    show hiro grin2 at center
    voice audio.hiro_v_conjunction2d
    hi "Actually, Scoutmaster Yoshi offered to drive us here when he heard the news…!"

    show hina sick talking2 at left
    voice audio.hina_v_surprised1b1
    hm "Oh, that’s wonderful! Is he here with you? I want to thank him for bringing you to see me!"

    show keitaro normal1 at right
    show hiro talking2 at center
    voice audio.hiro_v_disagree2
    hi "Not right now! He had some errands to run!"
    hi "But he said he’ll be back after a while to come and pick us up! I’m sure you’ll get to see him then."

    voice audio.hina_v_surprised1b2
    hm "Oh, I see! I’ll be sure to thank him before you both leave."
    hm "Anyway, Keitaro! How have you been? It’s been such a long time!"

    show hina sick compassion2 at left
    voice audio.hina_v_compassion4a3
    hm "I’ve really missed you so much!"
    hm "Hiro is always going on and on about you, all the time!"

    show keitaro laugh2 at right
    voice audio.keitaro_v_laugh4
    k "I’m doing really well, Mrs. Akiba! We’ve been having tons of fun together at Camp Buddy!"
    k "Oh, and that reminds me! We brought you some cookies! Hiro made them with me and one of the scoutmasters!"

    show hiro laugh1 at center
    voice audio.hiro_v_laugh1
    hi "And guess what, we used your recipe too, Mom! We even sold them around town for a fundraiser, and they were a huge hit!"

    show hina sick amazed2 at left
    voice audio.hina_v_amazed1a1
    hm "They’re adorable! I love the little raccoons~ Those always were your favorite, Hiro."
    hm "You must have added lots of the secret ingredient, didn’t you, Hiro?"

    show hiro confident2 at center
    voice audio.hiro_v_agree4c
    hi "Of course, Mom! I’ve got lots of it in the camp, especially with Keitaro around~"

    show hina sick compassion2 at left
    voice audio.hina_v_compassion4a1
    hm "Aww, aren’t you two just precious? It’s such a shame I’ve been trapped in here! I would love to come and visit you at the camp!"

    show keitaro laugh1 at right
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Mrs. Akiba! I’m sure you’ll get to come and visit the camp once you’ve recovered!"
    k "And besides, after this term in Camp Buddy, I also promised Hiro that I’d stop by your place more often! Just like the good old days!"

    show hina sick surprised1 at left
    voice audio.hina_v_worry1a1
    hm "Oh my…"

    hide hiro_casual2
    hide hiro confident2
    show hiro2_casual2 at center
    show hiro2 sad3 at center
    hi "..."

    hide keitaro_casual
    hide keitaro laugh1
    show keitaro2_casual at right
    show keitaro2 confused2 at right
    voice audio.keitaro_v_compassion6
    k "I-Is everything alright…? Did I say something wrong…?"

    show hina sick worry1 at left
    voice audio.hina_v_disagree1c2
    hm "N-No, not at all, dear! I just remembered that I need to take my medicine soon!"
    hm "Keitaro, would you be a dear and ask the nurses to prepare it for me?"

    hide keitaro2_casual
    hide keitaro2 confused2
    show keitaro_casual at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "O-Oh! Sure thing, Mrs. Akiba! Do you want to come, Hiro?"

    show hiro2 compassion1 at center
    voice audio.hiro_v_compassion2
    hi "It’s alright, Keitaro. I’ll stay here for a minute with Mom."

    show keitaro talking1 at right
    voice audio.keitaro_v_agree5a
    k "O-Oh, Um… Alright! "

    hide keitaro_casual
    hide keitaro talking1
    with dissolve

    show hina_hospital at left2
    show hina sick sigh1 at left2
    show hiro2_casual2 at right2
    show hiro2 sad1 at right2
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    play music greatest_memories loop

    voice audio.hina_vsh12_line1
    hm "*sigh* Hiro, dear…"

    show hina sick talking1 at left2
    voice audio.hina_vsh12_line2
    hm "Why didn’t you tell him that we won’t be going back to our old house…?"

    show hiro2 sad4 at right2
    voice audio.hiro_vsh12_line1
    hi "W-Well… I couldn’t bring myself to tell him yet…"

    show hina sick worry1 at left2
    voice audio.hina_vsh12_line3
    hm "You told me that you wanted to go with Keitaro this summer to say goodbye to him, didn’t you? You knew that we would be moving away, after all. "

    show hiro2 awkward1 at right2
    voice audio.hiro_vsh12_line2
    hi "I know, I know! But… ever since summer camp started, we’ve been having so much fun together… There were some difficult times, but we got through it all together!"

    show hiro2 sad1 at right2
    voice audio.hiro_vsh12_line3
    hi "I think… I… fell for him all over again…"
    voice audio.hiro_vsh12_line4
    hi "And now, I don’t have the heart to tell him that we’ll be moving away after this summer… I’m sure it’ll break his heart when he finds out…"

    show hina sick sigh1 at left2
    voice audio.hina_vsh12_line4
    hm "*sigh* You’re still the same as ever…"

    show hina sick talking1 at left2
    voice audio.hina_vsh12_line5
    hm "Hiro… You’re making things more difficult for yourself… You’ve always hid things from him, ever since you two met."

    show hina sick worry1 at left2
    voice audio.hina_vsh12_line6
    hm "And now you’re scared that you’re running out of time."

    voice audio.hina_vsh12_line7
    hm "You two have been friends for as long as I can remember… Don’t you think it’s about time you stopped hiding things from him? "

    show hina sick sad1 at left2
    voice audio.hina_vsh12_line8
    hm "Keitaro deserves to know the truth…"

    show hiro2 sad3 at right2
    hi "..."

    show hiro2 sigh1 at right2
    voice audio.hiro_vsh12_line5
    hi "*sigh* You’re right, Mom…"

    show hina sick smile1 at left2
    voice audio.hina_vsh12_line9
    hm "Although… I expected this to happen…"

    hide hiro2_casual2
    hide hiro2 sigh1
    show hiro_casual2 at right2
    show hiro surprised1 at right2
    voice audio.hiro_vsh12_line6
    hi "Y-You did…?"

    show hina sick laugh1 at left2
    voice audio.hina_vsh12_line10
    hm "I am your mother. Of course, I would know everything about you, my dear."

    hide hiro_casual2
    hide hiro surprised1
    show hiro2_casual2 at right2
    show hiro2 confused1 at right2
    voice audio.hiro_vsh12_line7
    hi "T-Then why didn’t you stop me from going before?"

    show hina sick compassion2 at left2
    voice audio.hina_vsh12_line11
    hm "All I wanted was to see you happy, Hiro. I’m willing to try and overcome my sickness in exchange for that sweet smile of yours."

    show hina sick sad1 at left2
    voice audio.hina_vsh12_line12
    hm "When I saw how sad you were after you were separated from Keitaro because of me, I just knew that I had to let you go to Camp Buddy with him..."

    voice audio.hina_vsh12_line13
    hm "And now that I'm putting you in the same situation again... It makes me think that I’m not doing a good job as your mother..."

    show hina sick sigh1 at left2
    voice audio.hina_vsh12_line14
    hm "I’m sorry I couldn’t give you more time… I did try my best to recover… "

    show hiro2 worry1 at right2
    voice audio.hiro_vsh12_line8
    hi "Don’t say that, Mom... It's not your fault at all... "

    show hiro2 sad1 at right2
    voice audio.hiro_vsh12_line9
    hi "I should be the one who understands your situation the most... It's really selfish of me to ask you for more time... knowing about your condition."

    show hina sick surprised1 at left2
    voice audio.hina_vsh12_line15
    hm "Ah! What am I doing? I don't see you for a whole month and the first thing I do is lecture you and make you feel sorry for me!"

    show hiro2 compassion1 at right2
    voice audio.hiro_vsh12_line10
    hi "I don’t mind at all, Mom... I've actually missed your lectures... "

    show hina sick confused1 at left2
    voice audio.hina_vsh12_line16
    hm "What's holding you back from telling him, anyway? "

    show hiro2 awkward1 at right2
    voice audio.hiro_vsh12_line11
    hi "I... I'm just scared that he might get upset with me... "

    show hina sick talking1 at left2
    voice audio.hina_vsh12_line17
    hm "But Keitaro is such a sweet boy... I’m sure he won’t be upset with you, especially after everything you two have been through together."

    show hiro2 sigh1 at right2
    voice audio.hiro_vsh12_line12
    hi "*sigh* In the end, you’re right, Mom... I should've just told him instead of hiding it..."

    show hina sick talking1 at left2
    voice audio.hina_vsh12_line18
    hm "There’s no use fretting over that, Hiro… We both know why you couldn’t bring yourself to tell what you feel for him."

    show hina sick talking2 at left2
    voice audio.hina_vsh12_line19
    hm "But cheer up, dear! There’s still time!"

    show hiro2 smile1 at right2
    voice audio.hiro_vsh12_line13
    hi "Alright, Mom… I promise I’ll come up with a way to tell him."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_hospital_day with fade
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show hina_hospital at left
    show hina sick normal1 at left
    show hiro_casual2 at center
    show hiro normal1 at center
    show keitaro2_casual at right
    show keitaro2 shy1 at right
    voice audio.keitaro_v_apology2
    k "S-Sorry, that took so long! The nurses were teasing me…"

    show hina sick compassion3 at left
    voice audio.hina_v_keitaro4a
    hm "Don’t worry, Keitaro! Hiro and I were just having a little chit chat."
    hm "And don’t mind them, they’re just bored! The hospital can be quiet during days like this, so they like to mess with visitors."

    show hina sick talking2 at left
    voice audio.hina_v_conjunction1c1
    hm "But enough about this dull place! Tell me what you’ve been up to these last few months, Keitaro!"
    hm "How has camp been so far? Hiro hasn’t told me anything about what you’ve done this summer!"

    hide keitaro2_casual
    hide keitaro2 shy1
    show keitaro_casual at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh4
    k "Oh, it’s been really fun!"

    show hiro talking2 at center
    voice audio.hiro_v_agree4c
    hi "Yeah! We have tons of stories to tell you from camp, Mom!"

    show keitaro grin1 at right
    voice audio.keitaro_v_thinking5a
    k "Why don’t we start with the first day, Hiro?"

    show hiro excited1 at center
    voice audio.hiro_v_surprised1b
    hi "Oh yeah! You were so late, so Mom had already left by the time you got there…"

    scene cg black with fade
    k "{i}We spent the rest of the afternoon chatting with Mrs. Akiba about what had happened since camp started.{/i}"
    k "{i}How we met our friends, and all the ups and downs that we’ve been through these past few weeks!{/i}"
    k "{i}Hiro was really eager to tell Mrs. Akiba about our adventures at Camp Buddy... It was really sweet to be able to spend time with them like a family!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_hospital_sunset with fade
    $ location = location_hospital
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show hina_hospital at left
    show hina sick normal1 at left
    show hiro_casual2 at center
    show hiro talking2 at center
    show keitaro_casual at right
    show keitaro laugh2 at right
    voice audio.hiro_v_thinking3a
    hi "And then we snuck out late at night and broke into the scoutmaster’s office!"

    show hina sick laugh1 at left
    voice audio.hina_v_surprised1c1
    hm "Oh, my! You’ve been a little troublemaker, haven’t you, Hiro?"

    show hiro annoyed4 at center
    voice audio.hiro_v_hey2
    hi "Hey! We were just trying to clear Keitaro’s name!"

    show hina sick laugh2 at left
    voice audio.hina_v_laugh2a2
    hm "Haha! I know, I know. In any case, it sounds like you’ve made some great new friends since coming to camp!"
    hm "It seems like quite a lot has happened since I dropped you off there!"

    show hiro talking2 at center
    voice audio.hiro_v_agree4c
    hi "Yeah! And we’re just getting started! You won’t believe what happened when Sir Goro found out who really took that picture!"

    show hina sick sigh1 at left
    voice audio.hina_v_sick1a
    hm "*cough* *cough*" with vpunch

    show hiro panic1 at center
    voice audio.hiro_v_surprised4b
    hi "A-Ah..! Mom..!"

    show hina sick tired1 at left
    voice audio.hina_v_sick3a
    hm "I-I’m fine..! *cough* *cough*"

    show keitaro worry3 at right
    voice audio.keitaro_v_worry2c
    k "I-I’ll go call the nurse…!"

    show hina sick talking3 at left
    voice audio.hina_v_disagree1b2
    hm "N-No need, Keitaro… I’m fine, really!"

    hide hiro_casual2
    hide hiro panic1
    show hiro2_casual2 at center
    show hiro2 worry1 at center
    voice audio.hiro_v_thinking3a
    hi "M-Maybe you shouldn’t have forced yourself to chat so much with us…"

    show hina sick compassion2 at left
    voice audio.hina_v_sigh1c2
    hm "D-Don’t worry about me, dear. I’m really okay…"

    show hiro2 talking3 at center
    voice audio.hiro_v_conjunction2a
    hi "Well… The fact that you were moved here to the city earlier than we both expected is enough proof that you’re not… "

    show hina sick sad1 at left
    voice audio.hina_v_hiro7c
    hm "Hiro, dear… Don’t say that… "

    show hina_hospital at p4_1
    show hina sick normal1 at p4_1
    show hiro2_casual2 at p4_2
    show hiro2 talking3 at p4_2
    show keitaro_casual at p4_3
    show keitaro worry3 at p4_3
    with move

    show yoshinori_casual at p4_4
    show yoshinori talking1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goodeve1b
    yo "Good evening, Mrs. Akiba."

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi, you’re back!"

    show hina sick talking2 at p4_1
    voice audio.hina_v_yoshinori1c
    hm "Oh, Mr. Yoshinori Nagira! It’s a pleasure to finally meet you!"
    hm "The boys have told me a lot of great things about you and the camp. Thank you for taking good care of them."

    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_response2
    yo "Ah, it’s my pleasure! But I would like to give my deepest gratitude to your son as well!"
    yo "He and Keitaro have contributed a lot to the camp!"


    show hina sick laugh1 at p4_1
    voice audio.hina_v_laugh2a1
    hm "Haha, these two are quite the team! No obstacle is too hard when they’re together."


    show hina sick sigh1 at p4_1
    voice audio.hina_v_sick3b
    hm "Which is why— *cough* *cough*"

    show yoshinori serious1 at p4_4
    voice audio.yoshinori_v_compassion3a
    yo "O-Oh, Mrs. Akiba? Are you alright?"

    voice audio.hina_v_thinking1a1
    hm "Ahh… I’m fine… I’m very sorry if I’m making you all worry…"

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "Please don’t force yourself, ma’am! Your health is our utmost priority!"
    yo "How about we let Mrs. Akiba take her rest now? You two must’ve drained her with all your stories!"

    show yoshinori talking5 at p4_4
    voice audio.yoshinori_v_conjunction3a
    yo "And it’s almost sundown too… We’ll be on the road until evening at this rate."

    show hina sick talking2 at p4_1
    voice audio.hina_v_surprised1b1
    hm "Ah, yes! It’s about time that you all go back to camp. You guys still have a long way to go after all."

    show hiro2 confused1 at p4_2
    voice audio.hiro_v_but1a
    hi "B-But… I’m not done with my stories…"

    show keitaro compassion3 at p4_3
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Hiro! You can always tell your mom about everything next week when you see her! At least now you know that she’s doing alright! "

    show hiro2 sad2 at p4_2
    voice audio.hiro_v_sad2
    hi "Aww… I guess you’re right, Keitaro."
    hi "But Mom! You got to promise you’ll be a lot better, alright?!"

    show hina sick talking2 at p4_1
    voice audio.hina_v_agree1c2
    hm "Yes, dear… I will keep doing my best."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree6c
    yo "Alright then! We will be taking our leave now, Mrs. Akiba!"
    yo "On behalf of the scoutmasters and the scouts of Camp Buddy, I express our sincere wishes for your speedy recovery!"

    show hina sick smile1 at p4_1
    voice audio.hina_v_gratitude1b3
    hm "Thank you again."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree6c
    yo "Alright. Let’s get moving, boys!"

    hide yoshinori_casual
    hide yoshinori talking1
    hide hiro2_casual2
    hide hiro2 sad2
    with dissolve

    show hina_hospital at left2
    show hina sick talking1 at left2
    show keitaro_casual at right2
    show keitaro compassion3 at right2
    with move

    voice audio.hina_v_keitaro1c
    hm "Keitaro, wait..!"

    hide keitaro_casual
    hide keitaro compassion3
    show keitaro2_casual at right2
    show keitaro2 confused2 at right2
    voice audio.keitaro_v_question1
    k "Yes, Mrs. Akiba?"

    show hina sick compassion2 at left2
    voice audio.hina_v_gratitude1c1
    hm "I want to thank you too for always making my son happy."

    show hina sick relief3 at left2
    voice audio.hina_v_laugh1a1
    hm "It seems that he’s learned plenty of good things after just a month of staying at Camp Buddy."
    hm "I believe I owe most of it to you. You’re the reason why he’s grown up to be such a fine young man."

    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_thinking1
    k "I-I don’t know what to say, Mrs. Akiba…"

    show hina sick compassion2 at left2
    voice audio.hina_v_honey4c
    hm "Let’s not be too formal here. You can just call me Mom too, dear! "

    show keitaro2 shy1 at right2
    voice audio.keitaro_v_aah2
    k "A-Ahh…"

    show hiro2_casual2 at p5_5
    show hiro2 angry1 at p5_5
    with dissolve

    voice audio.hiro_v_hey2
    hi "Hey! What’s the holdup? The nurses are starting to flirt with Scoutmaster Yoshi out there!"

    hide keitaro2_casual
    hide keitaro2 shy1
    show keitaro_casual at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_agree3
    k "R-Right! Thank you again for having us…! I hope that you get well soon!"

    scene cg black with fade
    k "{i}It was really great to get to see Mrs. Akiba! It’s been so long since I’ve seen her.{/i}"
    k "{i}She seemed so happy I visited her with Hiro… I really will have to try and make the time to visit her more often after the summer camp!{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}It was well after dark when we finally arrived back at camp.{/i}"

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

    show keitaro2_casual at left2
    show keitaro2 tired1 at left2
    show hiro2_casual2 at right2
    show hiro2 tired3 at right2
    voice audio.hiro_v_relief6b
    hi "Whew! That was such a long ride!"

    voice audio.keitaro_v_agree4b
    k "Yeah, I'm so exhausted..."

    show keitaro2_casual at p4_1
    show keitaro2 tired1 at p4_1
    show hiro2_casual2 at p4_2
    show hiro2 tired3 at p4_2
    with move

    show hunter_camp at p4_3
    show hunter normal2 at p4_3
    show natsumi_camp at p4_4
    show natsumi talking1 at p4_4
    with dissolve

    voice audio.natsumi_v_greeting2
    n "Oh. Welcome back, you two! I didn't expect you both to be back tonight!"

    show hunter talking2 at p4_3
    voice audio.hunter_v_thinking2
    hu "We heard from Sir Aiden about your mom, Hiro. Is she feeling better?"

    show hiro2 talking3 at p4_2
    voice audio.hiro_v_conjunction2a
    hi "Well... She looked like she was doing well when we visited her... So I guess my aunt was right about not worrying."

    hide keitaro2_casual
    hide keitaro2 tired1
    show keitaro_casual at p4_1
    show keitaro laugh2 at p4_1
    voice audio.keitaro_v_laugh4
    k "And your mom was really happy to see us too! I'm glad we went!"

    show natsumi compassion2 at p4_4
    voice audio.natsumi_v_aww1
    n "Aww, that's really nice!"

    hide hiro2_casual2
    hide hiro2 talking3
    show hiro_casual2 at p4_2
    show hiro talking2 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah, it was! What about you guys? What did you do today?"

    show natsumi talking4 at p4_4
    voice audio.natsumi_v_conjunction2
    n "Actually, I just did chores all day long. Camp Buddy is really boring without you two around."

    show hunter talking3 at p4_3
    voice audio.hunter_v_scheming1
    hu "I helped Sir Aiden with the laundry after you two left, and then I finished a book I was reading. It was a quiet day."

    hide hiro_casual2
    hide hiro talking2
    show hiro2_casual2 at p4_2
    show hiro2 confused3 at p4_2
    voice audio.hiro_v_question4
    hi "What about Wolfboy? I haven't seen him since we got back!"

    show keitaro_casual at p5_2
    show keitaro laugh2 at p5_2
    show hiro2_casual2 at p5_3
    show hiro2 confused3 at p5_3
    show hunter_camp at p5_4
    show hunter talking3 at p5_4
    show natsumi_camp at p5_5
    show natsumi talking4 at p5_5
    with move

    show yoichi_camp at p5_1
    show yoichi playful1 at p5_1
    with dissolve

    voice audio.yoichi_v_what2
    yi "What? Did ya miss me, Torch-head? "

    show natsumi angry2 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi! What's that smell? You stink! Just what on earth have you been doing?!"

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p5_1
    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_annoyed2
    yi "None of your business, Mr. Perfect! So, did you two bring us something good from the capital?"

    hide hiro2_casual2
    hide hiro2 confused3
    show hiro_casual2 at p5_3
    show hiro angry1 at p5_3
    voice audio.hiro_v_disagree1
    hi "No way, Wolfboy! We went to see my mom, not to shop for you!"

    show yoichi2 angry3 at p5_1
    voice audio.yoichi_v_lame2
    yi "That's lame! I saw Sheriff Brokeback carrying bags in, and I thought you might've brought something cool back!"

    show natsumi angry4 at p5_5
    voice audio.natsumi_v_yoichi2
    n "Yoichi, you're getting mud everywhere! I just cleaned these floors!"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p5_1
    show yoichi annoyed4 at p5_1
    voice audio.yoichi_v_agree6a
    yi "Fine! Fine! I'm gonna take a bath just so you can quit your yapping, Mr. Perfect! "

    hide yoichi_camp
    hide yoichi annoyed4
    with dissolve

    show keitaro_casual at p4_1
    show keitaro normal1 at p4_1
    show hiro_casual2 at p4_2
    show hiro angry1 at p4_2
    show hunter_camp at p4_3
    show hunter normal2 at p4_3
    show natsumi_camp at p4_4
    show natsumi sigh1 at p4_4
    with move

    voice audio.natsumi_v_sigh3
    n "*sigh* I guess I'll go and mop up this mud."
    n "Why don't you two go ahead and sleep? I'm sure you're both tired from that long drive!"

    hide hiro_casual2
    hide hiro angry1
    show hiro2_casual2 at p4_2
    show hiro2 talking3 at p4_2
    voice audio.hiro_v_agree4c
    hi "Yeah, I'm actually pretty exhausted... I guess an early bed time is fine!"

    hide hunter_camp
    hide hunter normal2
    show hunter2_camp at p4_3
    show hunter2 worry2 at p4_3
    voice audio.hunter_v_doubt3
    hu "Umm, Hiro? If you ever need to talk to us, just remember your friends are always here for you, okay?"

    show hiro2 shy2 at p4_2
    voice audio.hiro_v_question2
    hi "A-Ah..! What’s with the sudden tone, Hunter? Haha! I’m really fine!"

    show hunter2 talking3 at p4_3
    voice audio.hunter_v_conjunction4d1
    hu "Well… We all know what you’re going through with your mom is really tough…"

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_agree3a
    n "That’s true. I can’t imagine how I would feel if I were in your place... So don’t hesitate to approach us whenever you’re feeling down, alright?"

    show keitaro_casual at p5_2
    show keitaro normal1 at p5_2
    show hiro2_casual2 at p5_3
    show hiro2 shy2 at p5_3
    show hunter2_camp at p5_4
    show hunter2 talking3 at p5_4
    show natsumi_camp at p5_5
    show natsumi talking2 at p5_5
    with move

    show yoichi_camp at p5_1
    show yoichi talking2 at p5_1
    with dissolve

    voice audio.yoichi_v_hah1
    yi "Meh. Torch-head’s gonna be fine. And I’m sure his mom will too."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p5_4
    show hunter laugh2 at p5_4
    voice audio.hunter_v_laugh2
    hu "Haha. You really came back just to comfort Hiro too?"

    show yoichi talking1 at p5_1
    voice audio.yoichi_v_question1c2
    yi "What?! No! I just forgot to get my towel!"

    show natsumi compassion4 at p5_5
    voice audio.natsumi_v_aww1
    n "Aww, you don’t have to lie about it, Yoichi~ I’m sure you’re just as worried as us."

    show hiro2 compassion2 at p5_3
    voice audio.hiro_v_gratitude2
    hi "T-Thank you… You guys are really awesome!"

    show keitaro laugh2 at p5_2
    voice audio.keitaro_v_laugh4
    k "It’s what friends do for each other after all."

    show yoichi annoyed1 at p5_1
    voice audio.yoichi_v_annoyed5a2
    yi "UGH! Would you all stop this cheesy cringe-fest already?!"

    scene cg black with fade
    k "{i}All of our friends were so worried about Hiro... I'm glad that he means so much to everyone!{/i}"
    k "{i}Hiro really seemed to relax after we got back to Camp too... Maybe today was all he needed to get back to his usual, cheery self!{/i}"
    k "{i}I really hope we can make the most out of our last few days here at Camp Buddy!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
