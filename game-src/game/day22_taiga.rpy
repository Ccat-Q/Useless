label day22_taiga:
    $ day = timeline_day22
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show eduard_camp at left2
    show eduard surprised2 at left2
    show lee_camp at right2
    show lee worry1 at right2
    voice audio.eduard_v_taiga5
    e "Taiga!!!"

    show lee angry3 at right2
    voice audio.lee_v_eduard14
    l "E-Ed, I don’t think it’s a good idea to tell him first thing in the morning!"

    show eduard confused2 at left2
    voice audio.eduard_v_confused4a
    e "Would you rather it catch him off guard?! "

    show eduard talking4 at left2
    voice audio.eduard_v_taiga6
    e "TAIGA, WAKE UP! THIS IS IMPORTANT!!!" with vpunch

    show eduard_camp at center
    show eduard talking4 at center
    show lee_camp at right
    show lee angry3 at right
    with move

    show taiga2_sleep at left
    show taiga2 annoyed4 at left
    with dissolve

    voice audio.taiga2_v_annoyed1b
    t "Ugh… Eduard… Why are you yelling so early? "

    show eduard surprised1 at center
    voice audio.eduard_v_celebrate4
    e "I HAVE SCALDING HOT TEA!!"

    show taiga2 talking1 at left
    voice audio.taiga_v_confused2a
    t "What is it now…? I swear if this is about another celebrity couple breaking up…"

    show eduard worry2 at center
    voice audio.eduard_v_scared1
    e "N-No, that’s not it!"

    show taiga2_sleep at p4_2
    show taiga2 talking1 at p4_2
    show eduard_camp at p4_3
    show eduard worry2 at p4_3
    show lee_camp at p4_4
    show lee angry3 at p4_4
    with move

    show keitaro2_sleep at p4_1
    show keitaro2 tired3 at p4_1
    with dissolve

    voice audio.keitaro_v_mnn1a
    k "Nnn… What’s going on?"

    hide taiga2_sleep
    hide taiga2 talking1
    show taiga3_sleep at p4_2
    show taiga talking2 at p4_2
    voice audio.taiga2_v_unsure1a
    t "Eduard’s having a panic attack for some reason."

    show eduard shy2 at p4_3
    voice audio.eduard_v_conjunction1a
    e "I-It’s not like that…! Something’s going on outside that… well…"

    show lee talking2 at p4_4
    voice audio.lee_v_thinking3a1
    l "…L-Let’s just say it’s a very peculiar turn of events."

    show eduard thinking1 at p4_3
    voice audio.eduard_v_agree5a
    e "Y-Yeah, what he said."

    hide taiga3_sleep
    hide taiga talking2
    show taiga_sleep at p4_2
    show taiga talking1 at p4_2
    voice audio.taiga2_v_rush1a
    t "Will you two just tell me what happened?"

    show lee worry2 at p4_4
    voice audio.lee_v_thinking3a5
    l "U-Umm… How do we deliver this news in the least appalling manner…?"

    show eduard confused4 at p4_3
    voice audio.eduard_v_conjunction1c
    e "…Kieran is here at camp."

    show lee angry2 at p4_4
    voice audio.lee_v_eduard11
    l "E-Eduard! "

    hide taiga_sleep
    hide taiga talking1
    show taiga3_sleep at p4_2
    show taiga surprised2 at p4_2
    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at p4_1
    show keitaro surprised3 at p4_1
    voice audio.taiga_v_what10
    t "W-What?! Kieran?! Why?" with vpunch

    show eduard thinking1 at p4_3
    voice audio.eduard_v_thinking1c
    e "I… don’t know… "

    show lee talking2 at p4_4
    voice audio.lee_v_conjunction2c
    l "Eduard and I were on our way to our activities when we saw him having a conversation with Scoutmaster Yoshi at the campgrounds…"

    show eduard talking3 at p4_3
    voice audio.eduard_v_agree1d
    e "Yeah, and now they’re in the office talking about who-knows-what!"

    hide taiga3_sleep
    hide taiga surprised2
    show taiga2_sleep at p4_2
    show taiga2 worry2 at p4_2
    t "..."

    show lee worry2 at p4_4
    voice audio.lee_v_taiga8
    l "We know this is a sensitive matter for you, Taiga. That’s why we wanted you to know it first…"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_question2
    e "Uhm, excuse me!? Just a minute ago, you were so against telling him!"

    show taiga2 thinking4 at p4_2
    voice audio.taiga2_v_thinking2b
    t "This doesn’t make sense…"

    show lee talking1 at p4_4
    voice audio.lee_v_idea2
    l "If I may contribute a theory, one probable reason he’d be back here is to enroll at Camp Buddy again. "
    l "But then again, we’re over halfway through the term, so the motive of his return could be something else…"

    show eduard talking2 at p4_3
    voice audio.eduard_v_agree6b
    e "Yeah… It’s so weird that he’d show up here out of nowhere…"

    show taiga2 talking2 at p4_2
    voice audio.taiga2_v_disagree2a
    t "It’s not…"
    t "We met him yesterday after we went grocery shopping with Sir Goro…"

    show eduard talking4 at p4_3
    voice audio.eduard_v_oh1b
    e "Oh…! H-How did that go?"

    show taiga2 worry1 at p4_2
    voice audio.taiga2_v_conjunction1c
    t "We didn’t really talk much. We were in a hurry to get back to camp."

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction3b2
    l "Knowing he’s an old friend of yours, it’s highly likely that he’s only here to pay a visit… That’s the most feasible purpose I could think of…"

    show taiga2 shy5 at p4_2
    t "..."

    show eduard confused1 at p4_3
    voice audio.eduard_v_thinking2a
    e "A-Are you gonna talk to him…?"

    show taiga2 sigh1 at p4_2
    voice audio.taiga_v_sigh1
    t "*sigh*"
    t "I’ll get dressed and head to the office."

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_oh3
    k "O-Oh…! Mind if I come along with you, Taiga…?"

    hide taiga2_sleep
    hide taiga2 sigh1
    show taiga3_sleep at p4_2
    show taiga talking2 at p4_2
    voice audio.taiga2_v_agree2c
    t "Sure. We gotta work on our fundraising activity anyway."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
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
    play music old_friend loop

    show goro_camp at left
    show goro talking3 at left
    show yoshinori_camp at center
    show yoshinori normal1 at center
    show kieran_casual at right
    show kieran normal3 at right
    voice audio.goro_v_agree3a
    g "…So our goal is to raise enough funds to maintain the camp for another term. There are various activities that I’m sure you can volunteer in. "

    show kieran talking2 at right
    voice audio.kieran_v_yessir1c
    ki "Yes, sir! I’m just happy to be back helping."

    show yoshinori talking2 at center
    voice audio.yoshinori_v_conjunction6a
    yo "About your uniform, do you still have it? Or do you need us to provide you another one?"

    show kieran talking6 at right
    voice audio.kieran_v_oh1d
    ki "Oh, I have both my main one and a spare, sir! They’re packed in my bags!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_impressed4
    yo "Excellent. It’s a good thing you brought them. "

    hide goro_camp
    hide goro talking3
    show goro2_camp at left
    show goro2 talking2 at left
    voice audio.goro_v_conjunction4a
    g "We’ll have to ask you to wear it again while on the campgrounds."

    show kieran talking3 at right
    voice audio.kieran_v_yessir1b
    ki "Of course, sir! I understand!"

    show yoshinori talking3 at center
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, moving on to the actual activity-"

    play sound doorknock
    show goro2_camp at p5_1
    show goro2 normal1 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori talking1 at p5_2
    show kieran_casual at p5_3
    show kieran normal1 at p5_3
    with move

    show taiga2_camp at p5_4
    show taiga2 awkward1 at p5_4
    show keitaro_camp at p5_5
    show keitaro awkward1 at p5_5
    with dissolve

    voice audio.yoshinori_v_thereyouare1
    yo "Ahh! Taiga, Keitaro! Perfect timing!"
    yo "Look who decided to visit us today! It’s one of the scouts from last year, Kieran!"

    show taiga2 worry1 at p5_4
    voice audio.taiga2_v_agree3f
    t "Y-Yeah… I heard."

    show kieran talking7 at p5_3
    voice audio.kieran_v_taiga1a
    ki "Hey, Taiga!"

    show taiga2 confused1 at p5_4
    voice audio.taiga2_v_thinking2b
    t "W-What are you doing here, Kieran?"

    show yoshinori grin1 at p5_2
    voice audio.yoshinori_v_excited2
    yo "Kieran here has volunteered to work with us for the fundraiser! Isn’t that great?"

    show taiga2 confused4 at p5_4
    voice audio.taiga_v_question2c
    t "What…? Why?"

    hide goro2_camp
    hide goro2 normal1
    show goro_camp at p5_1
    show goro talking3 at p5_1
    voice audio.goro_v_conjunction4c
    g "Mr. Moreno here told us that he ran into you two after our errands yesterday."
    g "He was informed of our ongoing fundraising campaign and gave me a call last night to offer his help."

    show goro talking2 at p5_1
    voice audio.goro_v_conjunction3b
    g "Conveniently, we are currently lacking manpower to expedite the tasks around here, which is why I didn’t hesitate to accept him as a volunteer. "

    show kieran talking1 at p5_3
    voice audio.kieran_v_conjunction4d
    ki "I-It sounded like everyone was really busy, so I thought I could help out!"

    show yoshinori talking1 at p5_2
    voice audio.yoshinori_v_agree4a
    yo "That’s right! Every bit of help goes a long way!"
    yo "It’s truly heartwarming to see a past camper come back and help the camp!"

    show taiga2 worry1 at p5_4
    voice audio.taiga2_v_agree3d
    t "Right…"

    show yoshinori laugh1 at p5_2
    voice audio.yoshinori_v_conjunction6a
    yo "Also, if I remember correctly, you and Kieran are friends, right, Taiga? "
    yo "This will be a great opportunity for you to reconnect with an old acquaintance while making memories with all of your new friends!"

    show taiga2 shy1 at p5_4
    t "..."

    show yoshinori talking2 at p5_2
    voice audio.yoshinori_v_conjunction7b
    yo "Either way, we’re excited to have you back here, Kieran! We look forward to spending a productive time with you!"

    show kieran talking3 at p5_3
    voice audio.kieran_v_gratitude1d
    ki "Thank you for giving me a chance to work and enjoy Camp Buddy again, sir!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p5_1
    show goro2 talking2 at p5_1
    voice audio.goro_v_agree3b
    g "I’ll be filing all your volunteer paperwork here, Mr. Moreno, so you don’t have to worry about it. It’ll be much easier too since you’re a previous scout."
    g "In the meantime, Yoshinori will guide you to where you can help. Is that understood?"

    show kieran talking3 at p5_3
    voice audio.kieran_v_yessir2a
    ki "Yes, sir!"

    show yoshinori talking1 at p5_2
    voice audio.yoshinori_v_idea3a
    yo "Oh, Taiga and Keitaro, you two were on your way here to find an activity today, correct? I have the perfect one for you two that Kieran can join as well!"
    yo "It involves a lot of labor, so I hope you boys don’t mind that. It should keep you all occupied for the rest of the fundraiser."

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_confident2
    k "We'd love to help! But what is it, sir?"

    show yoshinori laugh1 at p5_2
    voice audio.yoshinori_v_laugh1
    yo "Haha, I'll explain later, Keitaro!"
    yo "Why don’t you and Taiga help Kieran get moved into your cabin first while I prepare the activity?"

    show yoshinori laugh1 at p5_2
    voice audio.yoshinori_v_happy1
    yo "I’m sure you all have a lot of catching up to do, haha!"
    yo "And once you guys are finished unpacking, you can meet me at the campgrounds, and we’ll get started!"

    show taiga2 sigh3 at p5_4
    voice audio.taiga_v_agree4a
    t "Yes, sir…"

    show keitaro talking2 at p5_5
    voice audio.keitaro_v_rush1
    k "Let’s go back to our cabin, guys! I’ll help you carry your luggage, Kieran."

    show kieran smile1 at p5_3
    voice audio.kieran_v_gratitude1h
    ki "Ah, thank you Keitaro!"

    show yoshinori smile1 at p5_2
    voice audio.yoshinori_v_goodbye3d
    yo "See you boys later!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_casual loop

    show taiga2_camp at left
    show taiga2 normal2 at left
    show keitaro_camp at center
    show keitaro normal2 at center
    show kieran_casual at right
    show kieran amazed1 at right
    voice audio.kieran_v_amazed1d
    ki "Wow… It feels so nostalgic to be back in this cabin…"
    ki "It looks pretty full this term though!"

    show keitaro talking2 at center
    voice audio.keitaro_v_oh4
    k "O-Oh not really…! It’s only Taiga, Eduard, Lee and I who stay here. The rest of the beds are available!"
    k "A-Although I guess it looks a bit full from all our stuff, haha!"

    show kieran talking3 at right
    voice audio.kieran_v_agree8f
    ki "I figured! I shared the same cabin with them last year too, and I know just how messy they can get."
    ki "Though it’s a lot cleaner than I’d ever expect. Guess I owe that to you, huh?"

    show keitaro talking1 at center
    voice audio.keitaro_v_well1
    k "Well… Haha, not really… We all share chores here."

    show kieran thinking3 at right
    voice audio.kieran_v_thinking1c
    ki "Where are Eduard and Lee, though? I’m sure they’d be shocked to find out I’m back!"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "They were just here a while ago. They were actually the ones who told us you were here."

    show kieran talking1 at right
    voice audio.kieran_v_response3e
    ki "I’m guessing they’re busy with the fundraiser now too, huh?"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree2
    k "Yeah! Almost all of the campers have been getting up extra early for their activities lately."

    show kieran talking3 at right
    voice audio.kieran_v_excited2e
    ki "Haha! I’m pretty excited to get to work too!"

    show keitaro talking2 at center
    voice audio.keitaro_v_oh3
    k "Oh, speaking of, we should probably get you settled in! That bed over there is available, you can bunk in it if you want!"

    show kieran talking6 at right
    voice audio.kieran_v_agree6c
    ki "Oh sure! That’s my old spot too! Right next to Taiga!"

    show keitaro awkward1 at center
    voice audio.keitaro_v_thinking2
    k "Let me go get some fresh sheets! I’m sure the ones on it now are dusty."

    show kieran talking3 at right
    voice audio.kieran_v_gratitude2d
    ki "Thanks, Keitaro! I’ll start unpacking!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide keitaro_camp
    hide keitaro awkward1
    with dissolve

    show taiga2 thinking2 at left
    t "..."

    show taiga2_camp at left2
    show taiga2 thinking2 at left2
    show kieran_casual at right2
    show kieran talking5 at right2
    with move

    play music old_friend_slow loop
    voice audio.kieran_v_hey6b
    ki "H-Hey… you haven’t said a word since we got here, Taiga…"
    ki "Aren’t you happy that I’m back…?"

    show taiga2 talking2 at left2
    voice audio.taiga2_v_conjunction3c
    t "W-Well, it’s not that… "
    t "I just wasn’t expecting you to show up here today… "

    show kieran awkward14 at right2
    voice audio.kieran_v_isee3a
    ki "Seeing you yesterday was a surprise for me too… It made me think a lot about whether or not I should come back here…"

    show kieran shy1 at right2
    ki "I guess I should’ve told you first…"

    show taiga2 shy7 at left2
    t "..."

    show kieran talking5 at right2
    voice audio.kieran_v_conjunction2a
    ki "A-Anyway, as much as the camp looks the same, it seems really different from last year!"
    ki "I’ve only been here for a couple of minutes and honestly, I didn’t expect to see everything looking so peaceful and quiet."

    show taiga2 worry1 at left2
    voice audio.taiga_v_keiran5
    t "Kieran…"
    t "Why are you really here?"

    show kieran confused2 at right2
    voice audio.kieran_v_confused1b
    ki "W-What do you mean…?"

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_conjunction3b
    t "You know what I mean… "
    t "…We saw each other for the first time in a year yesterday and suddenly you’re joining Camp Buddy again?"

    hide taiga3_camp
    hide taiga talking2
    show taiga2_camp at left2
    show taiga2 sigh3 at left2
    voice audio.taiga_v_sigh1
    t "I-I thought you meant what you said back then…"

    show kieran worry3 at right2
    voice audio.kieran_v_taiga2b
    ki "I-I know what I said before, but…"
    ki "…I’ve done a lot of thinking since then, Taiga… And I realized that I didn’t want to leave things like that."

    show kieran worry4 at right2
    voice audio.kieran_v_conjunction7h
    ki "B-Besides… I’m really over what happened last year! And it seems like you are too!"

    show taiga2 shy6 at left2
    show taiga_sweat2 at left2
    voice audio.taiga2_v_agree3d
    t "Yeah, I am…"

    show kieran compassion2 at right2
    voice audio.kieran_v_nostalgia2b
    ki "I’m sure we can be good friends again, like we used to be! "

    show kieran shy1 at right2
    voice audio.kieran_v_request1f
    ki "I-If you’re willing to give me a chance, that is…"

    hide taiga2_camp
    hide taiga2 shy6
    hide taiga_sweat2
    show taiga3_camp at left2
    show taiga sigh3 at left2
    voice audio.taiga_v_sigh1
    t "*sigh* It’s not like I have a choice… You’re already signed back up and all…"

    show kieran talking2 at right2
    voice audio.kieran_v_compassion5h
    ki "I-I promise I won’t cause trouble! "

    show kieran compassion6 at right2
    voice audio.kieran_v_missyou2b
    ki "A-And don't you think it will be fun hanging out again? I really missed spending time with you, after all…"

    hide taiga3_camp
    hide taiga sigh3
    show taiga2_camp at left2
    show taiga2 sad1 at left2
    t "..."

    show taiga2_camp at left
    show taiga2 sad1 at left
    show kieran_casual at center
    show kieran normal1 at center
    with move

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show keitaro_camp at right
    show keitaro talking1 at right
    with dissolve

    voice audio.keitaro_v_greeting4a
    k "I’m back, guys! I have the sheets now-"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at right
    show keitaro2 sad2 at right
    voice audio.keitaro_v_apology2
    k "…I-I’m sorry, am I interrupting something?"

    show kieran surprised5 at center
    voice audio.kieran_v_disagree1c
    ki "A-Ah, no! Everything’s fine, Keitaro! I was just catching up a little with Taiga!"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at right
    show keitaro talking2 at right
    voice audio.keitaro_v_isee1
    k "Oh, I see!"

    hide taiga2_camp
    hide taiga2 sad1
    show taiga3_camp at left
    show taiga talking2 at left
    voice audio.taiga_v_keiran16
    t "You better finish unpacking your stuff, Kieran."
    t "Keitaro and I will go meet up with Yoshi now. We don’t wanna keep him waiting there."

    show kieran talking3 at center
    voice audio.kieran_v_agree7a
    ki "Oh sure! I’m just gonna get changed before heading over. You guys can go ahead!"

    show taiga talking3 at left
    voice audio.taiga2_v_agree1c
    t "Alright."

    voice audio.taiga_v_keitaro1e
    t "Come on, Keitaro. Just leave the sheets there; Kieran can take care of it."

    show kieran smile2 at center
    voice audio.kieran_v_gratitude1d
    ki "Y-Yeah…! Thanks again, Keitaro!"

    show keitaro talking1 at right
    voice audio.keitaro_v_agree5a
    k "Sure! We’ll see you there, Kieran!"

    hide taiga3_camp
    hide taiga talking3
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show kieran sigh2 at center
    voice audio.kieran_v_sigh1
    ki "*sigh* I hope I’m doing the right thing here…"

    show kieran worry1 at center
    ki "..."

    show kieran confused2 at center
    voice audio.kieran_v_confused2a
    ki "H-Huh…? Something’s on Taiga’s bed…"

    show kieran_casual at left2
    show kieran confused2 at left2
    with move

    show cg_fade at truecenter
    show fx taiga7_3 at fx_pos with dissolve

    voice audio.kieran_v_surprised4b
    ki "This is… "

    voice audio.kieran_v_taiga3c
    ki "Taiga… You’ve been keeping it all this time…? "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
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
    play music summer_beetle loop
    play bgsound birds loop

    show taiga2_camp at left2
    show taiga2 shy5 at left2
    show keitaro2_camp at right2
    show keitaro2 worry2 at right2
    t "..."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_compassion6
    k "Are you alright, Taiga…? "

    show taiga2 worry3 at left2
    voice audio.taiga2_v_agree3d
    t "Yeah… I’m fine."

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_well2
    k "You’ve been pretty quiet and distant since Kieran arrived…"

    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh1
    t "*sigh* Sorry for acting so weird… It’s just strange having him around…"

    $ shuffle_menu()
    $ working = False
    menu:
        t "*sigh* Sorry for acting so weird… It’s just strange having him around…{fast}"
        "He seems like a nice guy.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop -= 1
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "He seems like such a nice guy though… I'm not sure why you look so bothered..."

            show taiga2 sad6 at left2
            voice audio.taiga2_v_conjunction1c
            t "You wouldn’t understand…"

            show keitaro2 sad4 at right2
            voice audio.keitaro_v_oh2
            k "O-Oh…"

            show taiga2 sad3 at left2
            voice audio.taiga2_v_keitaro2b
            t "I… don’t want to talk about it. It’s awkward, you know…"
            t "Just forget about it."
        "Do you have a problem with Kieran?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -= 1
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_taiga6
            k "Do you have a problem with Kieran…?"

            show taiga2 sad3 at left2
            voice audio.taiga2_v_keitaro2b
            t "I… don’t want to talk about it. It’s awkward, you know…"
            t "Just forget about it."
        "I understand.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_taiga6
            k "I understand… Kieran’s from last year, so I know he might bring back some memories..."

            show taiga2 worry3 at left2
            voice audio.taiga2_v_conjunction3a
            t "Well, kinda…"

            show taiga2 sad3 at left2
            voice audio.taiga2_v_keitaro2b
            t "I’d really rather not talk about it… Not right now at least."
        "It's fine.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop +=1
            hide keitaro2_camp
            hide keitaro2 worry3
            show keitaro_camp at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_compassion11
            k "It’s fine! Hopefully today’s activity will cheer you up some!"
            k "If you ever wanna talk about it, I’ll listen! But if not, it’s okay too!"

            show taiga2 talking2 at left2
            voice audio.taiga2_v_gratitude1a1
            t "Thanks, but... "

            show taiga2 sad3 at left2
            voice audio.taiga2_v_keitaro2b
            t "I’d really rather not talk about it… Not right now at least."

    hide keitaro talking1
    hide keitaro_camp
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_agree5c
    k "Oh… okay... I just hope we can get along and be productive today!"
    k "But more importantly, I’m worried about you... "

    show keitaro2 sad1 at right2
    voice audio.keitaro_v_taiga6
    k "I don’t mean to pry or put you on the spot but… I don’t want to see you upset like yesterday…"

    hide taiga2_camp
    hide taiga2 sad3
    show taiga3_camp at left2
    show taiga compassion2 at left2
    voice audio.taiga2_v_compassion2b
    t "Don’t worry; I won’t be a downer today."
    t "Like I said before, I’m just surprised is all… I’ll get used to it."

    show taiga3_camp at left
    show taiga normal1 at left
    show keitaro2_camp at center
    show keitaro2 normal2 at center
    with move

    show yoshinori_camp at right
    show yoshinori talking1 at right
    with dissolve

    voice audio.yoshinori_v_thereyouare1
    yo "Ah! There you guys are!"
    yo "I was on my way to pick you up for our activity. Were you able to get Kieran settled in?"

    show taiga talking1 at left
    voice audio.taiga2_v_agree3c
    t "Yeah, he’s just getting dressed. He’ll catch up."

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree6e
    yo "Okay, great!"
    yo "I’m actually glad an old friend of yours is back, Taiga!"

    show yoshinori talking5 at right
    voice audio.yoshinori_v_conjunction8c
    yo "I mean… I can’t blame him for not finishing the term after the whole mess last year."
    yo "If I remember correctly, you two enrolled at the same time too, so I feel bad that he was discouraged from returning this term."

    hide yoshinori_camp
    hide yoshinori talking5
    show yoshinori2_camp at right
    show yoshinori2 talking2 at right
    voice audio.yoshinori_v_conjunction5a
    yo "But, nevertheless, I’m glad you’re reunited again! Things just keep getting better here, huh?"

    show taiga3_camp at p4_2
    show taiga awkward1 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 normal2 at p4_3
    show yoshinori2_camp at p4_4
    show yoshinori2 talking2 at p4_4
    with move

    show kieran_camp at p4_1
    show kieran talking3 at p4_1
    with dissolve

    voice audio.kieran_v_hey2d
    ki "Hey everyone, I’m ready!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_4
    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_amazed3
    yo "Looking sharp, Kieran! Good to see your uniform still fits well!"

    show kieran talking3 at p4_1
    voice audio.kieran_v_agree8j
    ki "Yeah, I’m glad I kept it with me! I blend right into the crowd!"

    show kieran grin1 at p4_1
    voice audio.kieran_v_nostalgia2c
    ki "It’s just like old times, right Taiga?"

    hide taiga3_camp
    hide taiga awkward1
    show taiga2_camp at p4_2
    show taiga2 worry1 at p4_2
    voice audio.taiga2_v_agree3e
    t "Y-Yeah…"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree6c
    yo "Alright, since we’re all here, I’ll fill you guys in on what we’re doing today."
    yo "Remember those old cabins near the camp fence? They haven’t been touched for a while now and are in very bad shape."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "We’ve kept them off limits since they’re all broken down, for safety reasons."
    yo "I’m planning on giving them a good overhaul so that they’ll be ready for next year’s new recruits!"

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction5a
    yo "They all need a thorough cleaning, some wood repairs, and nice, new furnishing too."

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "By the time you boys are done working with me, you’ll all be expert carpenters, haha!"
    yo "I know it’s a lot of work… but I don’t think I will be able to pull it off by myself, on top of going door to door with Yoichi…"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_taiga1
    yo "Taiga’s always been great at crafts, so I thought this kind of activity would be right up you guys' alley! What do you think?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p4_3
    show keitaro excited1 at p4_3
    voice audio.keitaro_v_excited4a
    k "That sounds great, Scoutmaster Yoshi! We promised to help out anyways~ "
    k "And besides, I think we can make this cleanup fun!"

    show yoshinori excited1 at p4_4
    voice audio.yoshinori_v_encourage1
    yo "Excellent! I love the enthusiasm! Now come along, boys! There’s a lot of work in store for us, so the sooner we get started, the better!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_broken_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show keitaro_camp at p4_1
    show keitaro surprised1 at p4_1
    show taiga3_camp at p4_2
    show taiga surprised2 at p4_2
    show kieran_camp at p4_3
    show kieran surprised1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    voice audio.taiga2_v_surprised3a
    t "Whoa…! I know you said the cabin was run down, but damn this place is a wreck!"

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_agree2
    k "This place looks like it hasn’t been used in years… I-I didn’t even know the camp had cabins this old…"

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh2
    yo "Haha, I warned you boys that it was in rough shape!"

    show keitaro confused1 at p4_1
    voice audio.keitaro_v_goro3
    k "B-But, sir… How did it get like this?"

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction8b
    yo "Well, as you all know, the camp has been declining in membership for years now, and with less campers, we’ve needed less cabins."
    yo "As we’ve closed off the cabins, some of the more delinquent scouts from last year have taken to use them as ‘hideouts.’ "

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_conjunction3a
    yo "Which explains all of this uhh… destruction and vandalism…"

    show taiga sigh3 at p4_2
    voice audio.taiga2_v_annoyed1c
    t "This is gonna be a lot of work…"

    show kieran excited1 at p4_3
    voice audio.kieran_v_agree10a
    ki "Y-Yeah, but I think with all of us working together, we can handle it…! "

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_4
    show yoshinori2 talking1 at p4_4
    voice audio.yoshinori_v_encourage2
    yo "That’s the spirit, Kieran! I’m glad you’re looking at this so positively!"
    yo "You three will make a great team!"

    show taiga confused2 at p4_2
    voice audio.taiga2_v_thinking2a
    t "So, where do you want us to get started?"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_4
    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_conjunction8a
    yo "Well, before we can properly assess the damage to the structure, this place is going to need a thorough cleaning."

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_agree5a
    k "Alright! Just guide us, sir!"

    show yoshinori confused1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "We should start by getting rid of all the debris and cobwebs. As soon as that’s done, we can examine which parts need repairs."
    yo "I prepared some cleaning materials for us here that we can use. It should be enough to—"

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show taiga3_camp at p5_2
    show taiga normal1 at p5_2
    show kieran_camp at p5_3
    show kieran normal1 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori surprised1 at p5_4
    with move

    show goro_camp at p5_5
    show goro talking3 at p5_5
    with dissolve

    voice audio.goro_v_yoshinori3
    g "Uhh… Yoshinori."

    show yoshinori talking2 at p5_4
    voice audio.yoshinori_v_goro5
    yo "Oh, sir! Do you need anything from me?"

    show goro talking7 at p5_5
    voice audio.goro_v_thinking2a
    g "I just received a complaint about one of your scouts… ermmm… gluing a poster on someone’s car…"

    show yoshinori panic2 at p5_4
    voice audio.yoshinori_v_surprised3a
    yo "W-WHAT!? " with vpunch

    show yoshinori sigh1 at p5_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* It must be Yoichi… I left him in charge of putting up posters today…"

    show goro talking2 at p5_5
    voice audio.goro_v_conjunction4a
    g "Well, luckily the person said that it’s not a big deal, and he can easily remove the glue. But he was kind enough to let us know about it."

    show yoshinori sad1 at p5_4
    voice audio.yoshinori_v_apology1
    yo "I really apologize about that, sir. I’ll go see Yoichi right away."

    show goro talking3 at p5_5
    voice audio.goro_v_agree3a
    g "Alright, thank you, Yoshinori."

    hide goro_camp
    hide goro talking5
    with dissolve

    show keitaro_camp at p4_1
    show keitaro awkward1 at p4_1
    show taiga3_camp at p4_2
    show taiga annoyed2 at p4_2
    show kieran_camp at p4_3
    show kieran awkward1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori sad1 at p4_4
    with move

    voice audio.taiga_v_worry1a
    t "You left Yoichi alone? Yeah, what could possibly go wrong…?"

    show yoshinori sad2 at p4_4
    voice audio.yoshinori_v_sad2
    yo "I told him to stay close by to the camp… I didn’t think he’d find anywhere risky to stick those posters…"

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh6
    k "Haha, that does sound like typical Yoichi…"

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_request2
    yo "If you boys don’t mind, I’ll leave you here to complete this task while I handle him."

    show kieran smile1 at p4_3
    voice audio.kieran_v_agree7b
    ki "Sure thing, sir! We’ll have it all cleaned up by the time you get back!"

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you! I’m counting on you all to get this done today!"
    yo "I’ll try to come back as soon as I can, but if you run into any problems, please let Yuri or Sir Goro know – they should both be here today!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Alright, I’ll take my leave then! Good luck boys!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    play music red_tiger_casual loop
    show keitaro_camp at left
    show keitaro normal1 at left
    show taiga3_camp at center
    show taiga normal1 at center
    show kieran_camp at right
    show kieran normal1 at right
    with move

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at left
    show keitaro2 thinking2 at left
    voice audio.keitaro_v_thinking5a
    k "Hmm… so where do we start? There’s a lot to clean up…"

    show taiga talking4 at center
    voice audio.taiga2_v_idea1a
    t "Why don’t we split the work, so we can get things done faster?"
    t "There’s way too much crap on the floor, so I think that’s a two-person job."

    hide keitaro2_camp
    hide keitaro2 thinking2
    show keitaro_camp at left
    show keitaro talking2 at left
    voice audio.keitaro_v_agree4b
    k "I can start sweeping, if you want! "

    show kieran talking6 at right
    voice audio.kieran_v_oh1b
    ki "Oh, let me pick up the bigger stuff for you, Keitaro."

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5e
    k "O-Okay!"

    show taiga talking1 at center
    voice audio.taiga2_v_rush2c
    t "Then I guess that leaves me with the cobwebs. Let’s get moving then."

    show taiga3_camp at p5_5
    show taiga normal1 at p5_5
    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    with move

    hide taiga3_camp
    hide taiga normal1
    show taiga2_camp at p5_5
    show taiga2 shy1 at p5_5
    t "*looks at Keitaro and Kieran*"

    play sound fallingrocks
    ki "*gathering trash*"

    play sound sweep
    k "*sweeps floor*"

    show kieran talking3 at p5_2
    voice audio.kieran_v_keitaro7d
    ki "So, Keitaro…. How did you and Taiga meet?"
    ki "‘Cause I noticed that you two get along really well. Did you two become friends at the start of camp?"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_well1
    k "Oh… Well… I just became friends with Taiga recently."

    show kieran confused2 at p5_2
    voice audio.kieran_v_confused1a
    ki "Huh? I thought he would have gotten along with you right away!"
    ki "He was always the popular guy back then, you know. Everyone liked him!"

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_doubt1
    k "O-Oh, really…? "

    show kieran talking6 at p5_2
    voice audio.kieran_v_agree8e
    ki "Yeah, he’s quite the charmer. But I guess not many people enrolled back after the sportsfest event."
    ki "Did you know about that?"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p5_1
    show keitaro2 thinking1 at p5_1
    voice audio.keitaro_v_agree4a
    k "Y-Yeah, I’ve heard quite a few stories about it…"

    show kieran shy10 at p5_2
    voice audio.kieran_v_isee2a
    ki "I’m not surprised, it was the talk of the town back then. It was even in the news."

    show keitaro2 confused1 at p5_1
    voice audio.keitaro_v_thinking2
    k "Is that the reason why you decided to leave?"

    show kieran shy14 at p5_2
    voice audio.kieran_v_conjunction3d
    ki "W-Well... It's actually more complicated than that..."

    $ shuffle_menu()
    $ working = False
    menu:
        ki "W-Well... It's actually more complicated than that...{fast}"
        "...":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro2 thinking1 at p5_1
            k "..."

            show kieran talking3 at p5_2
            voice audio.kieran_v_conjunction1b
            ki "A-Anyway! Let’s talk about something else."
        "I see.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro2 worry1 at p5_1
            voice audio.keitaro_v_isee1
            k "I see…"

            show kieran talking3 at p5_2
            voice audio.kieran_v_conjunction1b
            ki "A-Anyway! Let’s talk about something else."
        "Can you tell me what happened?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 1
            show keitaro2 awkward1 at p5_1

            k "Can you tell me what happened then?"

            show kieran awkward1 at p5_2
            voice audio.kieran_v_conjunction3b
            ki "It’s a personal issue… "

            show keitaro2 worry1 at p5_1
            voice audio.keitaro_v_apology2
            k "Oh, sorry… "

            show kieran compassion2 at p5_2
            voice audio.kieran_v_compassion4a
            ki "It’s alright! It’s not your fault. I brought it up anyway."
        "Is there something else I should know?":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot += 1
            show keitaro2 confused1 at p5_1
            voice audio.keitaro_v_thinking5a
            k "I-Is there something else I should know about back then?"

            show kieran talking1 at p5_2
            voice audio.kieran_v_disagree1d
            ki "A-Ah, no, nothing important…"

            show keitaro2 worry1 at p5_1
            voice audio.keitaro_v_isee1
            k "I see…"

    show kieran thinking3 at p5_2
    voice audio.kieran_v_thinking4e
    ki "How has Taiga been doing though? He seems like a completely different person now."

    hide keitaro2_camp
    hide keitaro2 worry1
    hide keitaro2 thinking1
    show keitaro_camp at p5_1
    show keitaro thinking2 at p5_1
    voice audio.keitaro_v_well2
    k "Ah, well-"

    show keitaro_camp at left
    show keitaro surprised1 at left
    show taiga2_camp at center
    show taiga2 annoyed2 at center
    show kieran_camp at right
    show kieran surprised1 at right
    with move

    hide taiga2_camp
    hide taiga2 annoyed2
    show taiga_camp at center
    show taiga annoyed2 at center
    voice audio.taiga2_v_hey1e
    t "Hey. If you guys have time to chit-chat, do it while cleaning up."

    show keitaro panic2 at left
    voice audio.keitaro_v_aah2
    k "A-Ah! Right, sorry Taiga! "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}We continued to clean for the next hour, making the cabin as spotless as we could.{/i}"
    k "{i}I couldn’t help but think about what Kieran said to me the whole time I was sweeping… What could have made him leave camp?{/i}"

    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_broken2_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music old_friend loop

    show taiga3_camp at left
    show taiga normal1 at left
    show kieran_camp at center
    show kieran normal1 at center
    show keitaro_camp at right
    show keitaro talking1 at right
    voice audio.keitaro_v_taiga2
    k "We’re done over here, Taiga! "

    show kieran talking3 at center
    voice audio.kieran_v_agree8j
    ki "We cleared out most of the stuff on the floor too."

    show taiga talking2 at left
    voice audio.taiga2_v_agree2b
    t "Great. I’m done dusting off the walls and ceilings as well."
    t "Let’s work on the bathroom area next. I’m pretty sure that one’ll take the rest of our day."

    show kieran confused2 at center
    voice audio.kieran_v_thinking4f
    ki "How about we take a little break first, Taiga?"

    show keitaro talking2 at right
    voice audio.keitaro_v_agree3
    k "I think Kieran is right. We’ve made a lot of progress so far and it won’t hurt to rest some!"

    show taiga talking3 at left
    voice audio.taiga2_v_agree2b
    t "I guess I could use a drink or two. "

    show kieran talking2 at center
    voice audio.kieran_v_unsure1c
    ki "Maybe we should grab some lunch then! A cheeseburger sounds really good right now, don’t you think, Taiga? I know that’s your favorite!"

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at left
    show taiga2 talking3 at left
    voice audio.taiga2_v_agree3d
    t "Y-Yeah. But I’d rather chill here for now."

    show keitaro talking2 at right
    voice audio.keitaro_v_idea1
    k "Oh! I can get them for us! You guys can stay here while I get some food and drinks!"

    hide taiga2_camp
    hide taiga2 talking3
    show taiga3_camp at left
    show taiga surprised1 at left
    voice audio.taiga2_v_keitaro2d
    t "Ah, Keitaro. You don’t have to-"

    show keitaro talking1 at right
    voice audio.keitaro_v_goodbye2
    k "I’ll be right back! "

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show taiga3_camp at left2
    show taiga thinking1 at left2
    show kieran_camp at right2
    show kieran normal1 at right2
    with move

    hide taiga3_camp
    hide taiga thinking1
    show taiga2_camp at left2
    show taiga2 thinking2 at left2
    t "..."

    show taiga2 shy1 at left2
    voice audio.taiga2_v_thinking1c
    t "Guess let’s just wait for him then."

    show kieran talking6 at right2
    voice audio.kieran_v_agree6a
    ki "Sure thing, Taiga!"

    show taiga2 thinking2 at left2
    t "..."

    show kieran thinking1 at right2
    ki "..."

    show kieran relief2 at right2
    voice audio.kieran_v_satisfied4a
    ki "This is really nice, isn't it, Taiga?"

    hide taiga2_camp
    hide taiga2 thinking2
    show taiga3_camp at left2
    show taiga confused2 at left2
    voice audio.taiga_v_confused3b
    t "Huh? Getting all sweaty and covered in dust is nice?"

    show kieran confused3 at right2
    voice audio.kieran_v_denial1i
    ki "I meant doing activities with you again! "
    ki "It feels like just yesterday we were getting to camp for the first time."

    show kieran talking1 at right2
    voice audio.kieran_v_conjunction3c
    ki "It was rare for us to do things together like this… So it was always fun whenever we got the chance to. "

    show kieran compassion1 at right2
    voice audio.kieran_v_rush2b
    ki "Come on, admit it! You missed it too, right?"

    hide taiga3_camp
    hide taiga confused2
    show taiga2_camp at left2
    show taiga2 shy6 at left2
    voice audio.taiga2_v_thinking1e
    t "I-I guess…"

    show kieran compassion2 at right2
    voice audio.kieran_v_relief2a
    ki "I know I said it before, but even though the camp is having trouble and there’s less staff, things still seem better than they were last year."

    hide taiga2_camp
    hide taiga2 shy6
    show taiga3_camp at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_conjunction3b
    t "Well, pretty much all the troublemakers are gone now. And Yoshi’s been doing his best to keep everyone getting along with activities."

    show kieran talking3 at right2
    voice audio.kieran_v_agree8h
    ki "Yeah, I could tell from meeting you guys yesterday! You and Keitaro both seemed so passionate about Camp Buddy that I couldn’t help but volunteer!"
    ki "It really surprised me to see how much you’ve changed, Taiga. "

    show kieran shy2 at right2
    voice audio.kieran_v_thinking7e
    ki "It made me think that maybe I can get a second chance too…"

    hide taiga3_camp
    hide taiga talking2
    show taiga2_camp at left2
    show taiga2 worry2 at left2
    t "..."

    show kieran sigh2 at right2
    voice audio.kieran_v_sigh11
    ki "After everything from last year, I was too scared to enroll again… "

    show taiga2 worry1 at left2
    voice audio.taiga2_v_agree4b
    t "I get it… I felt the same way before too…"

    show kieran sad3 at right2
    voice audio.kieran_v_but1b
    ki "But unlike you, I didn’t even try to make up for anything…"
    ki "It reminded me a lot of things I regret doing… especially when I think of you, Taiga... "

    show taiga2 thinking2 at left2
    t "..."

    show kieran panic1 at right2
    voice audio.kieran_v_apology1g
    ki "A-Ah! Sorry for talking about that…!"

    show kieran compassion2 at right2
    ki "All I’m trying to say is that everything feels better here at camp now! And I just feel like I missed out on a lot of the good stuff, haha!"

    hide taiga2_camp
    hide taiga2 thinking2
    show taiga3_camp at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_conjunction1a
    t "Well, it’s not like everything went well the whole time. There were some ugly things that happened too."
    t "I was one of the troublemakers when I came back this year, but things changed a lot when I met Keitaro. "

    show kieran confused2 at right2
    voice audio.kieran_v_confused1a
    ki "Oh…?"

    show taiga talking2 at left2
    voice audio.taiga_v_conjunction4a2
    t "He and I had a really rough start, but we worked through all of it, so I really owe him a lot."

    show kieran talking2 at right2
    voice audio.kieran_v_isee3a
    ki "I see…"

    voice audio.kieran_v_conjunction1g
    ki "A-Anyway, did anything else interesting happen this term?"

    show taiga thinking2 at left2
    voice audio.taiga2_v_thinking2a
    t "Hmm… Believe it or not, we actually had another sportsfest this year. No riots this time, thankfully."
    t "Instead of a first-place prize, the scoutmasters took everyone to the beach for a vacation."

    show kieran talking4 at right2
    voice audio.kieran_v_oh5d
    ki "Oh, so it’s kinda like everyone wins….!"

    show taiga talking1 at left2
    voice audio.taiga2_v_agree3c
    t "Yeah, Yoshi sure learned his lesson."

    show taiga3_camp at p5_1
    show taiga normal1 at p5_1
    show kieran_camp at p5_2
    show kieran sigh4 at p5_2
    with move

    show keitaro_camp at p5_5
    show keitaro awkward1 at p5_5
    with dissolve

    voice audio.kieran_v_sigh1
    ki "Too bad I missed the beach trip, though! I’ve always wanted to go there!"

    show taiga relief3 at p5_1
    voice audio.taiga_v_heh2
    t "Heh… I figured you’d be jealous. The place looked amazing. "

    show kieran annoyed4 at p5_2
    voice audio.kieran_v_taiga5b
    ki "Oh, come on, Taiga. Now you’re just teasing me!"

    show taiga playful2 at p5_1
    voice audio.taiga_v_scheming1
    t "Hehehe."

    show kieran playful2 at p5_2
    voice audio.kieran_v_denial2a
    ki "The real bummer is I didn't even get to see you in a swimsuit!"

    show taiga confident5 at p5_1
    voice audio.taiga_v_annoyed2b
    t "Psh. It’s no big deal."

    show kieran wink3 at p5_2
    voice audio.kieran_v_doubt3d
    ki "Are you sure? As far as I remember, it is a ‘big’ deal."

    show taiga relief2 at p5_1
    voice audio.taiga_v_keiran11
    t "Oh, shut up, Kieran."

    show kieran laugh1 at p5_2
    voice audio.kieran_v_laugh3c
    ki "Hahaha!"

    show keitaro confused1 at p5_5
    k "{i}(Kieran and Taiga seem to be warming up to each other a little more now… Especially when they reminisce about the past together…){/i}"
    k "{i}(I guess I have nothing to worry about after all.){/i}"

    show taiga surprised3 at p5_1
    voice audio.taiga2_v_keitaro5b
    t "Oh, you’re back, Keitaro! How long have you been standing there?"

    show keitaro awkward1 at p5_5
    voice audio.keitaro_v_aah2
    k "A-Ah, I just came in! I have our snacks and drinks here!"

    show kieran_camp at left
    show kieran normal1 at left
    show taiga3_camp at center
    show taiga talking5 at center
    show keitaro_camp at right
    show keitaro normal2 at right
    with move

    voice audio.taiga2_v_impressed2c
    t "Sweet, you got soda! You really know what I like, huh?"

    show taiga munch2 at center
    play sound sodaopen
    t "*gulp* *gulp*"

    $ renpy.pause (1.0, hard=True)
    show taiga relief2 at center
    voice audio.taiga2_v_relief2a
    t "Ahh~ That hits the spot~"

    show kieran compassion6 at left
    voice audio.kieran_v_nostalgia3c
    ki "You still love junk food way too much, Taiga. I guess some things don’t change, hehe…"

    hide taiga3_camp
    hide taiga munch2
    show taiga_camp at center
    show taiga annoyed4 at center
    voice audio.taiga2_v_hey1b
    t "Hey, don’t pretend that you don’t too! You’re the reason I got hooked on it! "

    show kieran talking2 at left
    voice audio.kieran_v_but1g
    ki "But it always helped calm you down from your hangry spells, remember?"

    show keitaro talking2 at right
    voice audio.keitaro_v_amazed2
    k "Wow, Kieran, it seems like you really know how to handle Taiga."

    hide taiga_camp
    hide taiga annoyed4
    show taiga3_camp at center
    show taiga surprised5 at center
    show kieran compassion2 at left
    voice audio.kieran_v_conjunction3c
    ki "Ahh, well, it’s just a matter of getting used to him! He is pretty easy to read after all—"

    show taiga talking1 at center
    voice audio.taiga2_v_rush1b
    t "Hey, enough talking, let’s finish our lunch before it gets cold. "

    show keitaro laugh1 at right
    voice audio.keitaro_v_laugh6
    k "Haha, are you sure you’re not just excited for your burgers, Taiga?"

    show taiga playful2 at center
    voice audio.taiga_v_scheming2
    t "That’s not even a question, hehe. "
    t "But seriously, we gotta go back to work soon, we still have the whole bathroom to clean up."

    show keitaro talking1 at right
    voice audio.keitaro_v_agree5a
    k "Ah, right! Let’s eat then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}As soon as we finished our lunch, we went straight to work scrubbing the bathroom clean.{/i}"
    k "{i}Taiga and Kieran continued to chat casually about what happened so far this camp term as well as bring up old memories with each other.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Eventually, we finished the entire cabin cleanup and decided to call it a day.{/i}"
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_cabin_broken2_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show taiga3_camp2 at left
    show taiga normal1 at left
    show kieran_camp3 at center
    show kieran relief1 at center
    show keitaro_camp2 at right
    show keitaro normal1 at right
    voice audio.kieran_v_relief1c
    ki "Whew, that was really exhausting…."

    show taiga talking2 at left
    voice audio.taiga2_v_agree3b
    t "Yeah, but it’ll be easier to work in next time now that all the debris and dust are gone."

    show taiga3_camp2 at p4_1
    show taiga normal1 at p4_1
    show kieran_camp3 at p4_2
    show kieran normal1 at p4_2
    show keitaro_camp2 at p4_3
    show keitaro normal1 at p4_3
    with move

    show yoshinori_camp at p4_4
    show yoshinori tired2 at p4_4
    show yoshinori_sweat1 at p4_4
    with dissolve

    voice audio.yoshinori_v_sigh1
    yo "Whew… I made it back before you guys left!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "O-Oh! Welcome back, Scoutmaster Yoshi! "

    show taiga confused3 at p4_1
    voice audio.taiga_v_what8
    t "What happened? You look like you ran a marathon or something."

    show yoshinori awkward3 at p4_4
    voice audio.yoshinori_v_conjunction8a
    yo "Well, I might as well have…"
    yo "I went all around town looking for Yoichi and ended up cleaning up his mess along the way…"

    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_conjunction3a
    yo "I had to apologize to two property owners, got hit with a cane by a very angry old lady, and I even begged local police to forgive Yoichi for all the unintentional vandalism…"

    hide keitaro_camp2
    hide keitaro talking2
    show keitaro2_camp2 at p4_3
    show keitaro2 worry1 at p4_3
    voice audio.keitaro_v_worry2b
    k "O-Oh no… I hope he didn’t get in too much trouble…"

    show taiga talking2 at p4_1
    voice audio.taiga2_v_conjunction1a
    t "I’m still surprised you didn’t expect him to cause some kind of trouble."

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* It was very irresponsible of me, I know… but I honestly thought he understood all of my instructions."
    yo "He was perfectly well behaved yesterday when we were doing the simulations."

    show yoshinori talking5 at p4_4
    voice audio.yoshinori_v_conjunction5a
    yo "I might end up giving him a different task at this rate."

    show keitaro2 worry3 at p4_3
    voice audio.keitaro_v_unsure3
    k "Maybe Yoichi just needs you watching over him, sir…"

    show taiga talking4 at p4_1
    voice audio.taiga2_v_swear1a
    t "He’s definitely part dog, I swear."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway… it looks like you guys made significant progress with the cabin! I’m proud of you all for handling it without supervision."

    hide yoshinori_camp
    hide yoshinori talking1
    hide yoshinori_sweat1
    show yoshinori2_camp at p4_4
    show yoshinori2 talking6 at p4_4
    voice audio.yoshinori_v_apology1
    yo "I do apologize for not being able to join the cleaning… Yoichi’s circumstances really caught me off guard."
    yo "I promise I’ll make it up to you guys tomorrow."

    show taiga talking3 at p4_1
    voice audio.taiga2_v_compassion2c
    t "It’s not a big deal, Scoutmaster Yoshi. You got your hands full."

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at p4_4
    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_gratitude2
    yo "Thank you. Now, why don’t you all call it a day? I’ll take it from here and put away the equipment."

    show taiga talking4 at p4_1
    voice audio.taiga2_v_agree2b
    t "My arms are feeling a little bit sore now. I wouldn’t say no to some rest!"

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Haha, you three deserve it! Let’s meet up again tomorrow, then?"

    hide keitaro2_camp2
    hide keitaro2 worry3
    show keitaro_camp2 at p4_3
    show keitaro talking1 at p4_3
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_casual loop

    show kieran_camp3 at left
    show kieran normal1 at left
    show taiga3_camp2 at center
    show taiga normal1 at center
    show keitaro_camp2 at right
    show keitaro relief1 at right
    voice audio.keitaro_v_relief5a
    k "Fwah… It’s nice to be back here after such a long day."

    show kieran talking3 at left
    voice audio.kieran_v_agree8e
    ki "You said it… It’s been a while since I worked out like that… I feel like I just wanna pass out."

    show taiga thinking2 at center
    voice audio.taiga2_v_thinking2a
    t "Uh, dunno about you guys, but I’m hitting the shower. We’re all covered in sweat and dirt."

    show keitaro talking2 at right
    voice audio.keitaro_v_agree4b
    k "Oh yeah, me too – Let me join you!"

    show taiga talking6 at center
    voice audio.taiga2_v_impressed2b
    t "Hehe, looks like I’m getting a back scrub today!"

    show taiga3_camp2 at p5_4
    show taiga normal2 at p5_4
    show keitaro_camp2 at p5_5
    show keitaro normal1 at p5_5
    with move

    show kieran talking5 at left
    voice audio.kieran_v_oh1c
    ki "Oh, can I join you guys too..? "

    show taiga talking2 at p5_4
    voice audio.taiga_v_keiran6
    t "Just so you know, the shower cubicles are broken right now. I remember you don't like showering in front of other people."

    show keitaro compassion3 at p5_5
    voice audio.keitaro_v_agree3
    k "Oh, I totally get that, Kieran! I was pretty shy the first time I took a shower with my cabinmates too...! "

    show kieran talking3 at left
    voice audio.kieran_v_compassion5m
    ki "W-Well… Don’t worry about me…! It’s no big deal!"

    show taiga confused1 at p5_4
    voice audio.taiga2_v_doubt1a
    t "Are you sure? You don’t have to, you know."

    show kieran talking6 at left
    voice audio.kieran_v_compassion1d
    ki "N-No, it’s fine! I really want to!"
    ki "Besides, if we all take a shower together, we can all go get dinner at the same time too!"

    show taiga talking2 at p5_4
    voice audio.taiga2_v_agree2a
    t "Guess you have a point."
    t "Come on, then. I can’t stand being all sticky and dirty. "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    play sound shower_low loop

    scene bg_bathroom2_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_soap at left
    show keitaro normal1 at left
    show taiga3_soap at center
    show taiga normal1 at center
    show kieran_soap at right
    show kieran relief5 at right
    voice audio.kieran_v_satisfied1c
    ki "Ahh~ This is so nice! A hot shower after a hard day at work is the best…"

    show taiga talking6 at center
    voice audio.taiga2_v_agree3b
    t "I know right."

    show keitaro smile2 at left
    voice audio.keitaro_v_laugh4
    k "Looks like you’re not embarrassed taking a group shower at all, Kieran."

    hide kieran_soap
    hide kieran relief5
    show kieran_soap_blush1 at right
    show kieran shy5 at right
    voice audio.kieran_v_oh3a
    ki "O-Oh, trust me I am, Keitaro…! I’ve never done this before, not even with Taiga…"

    hide taiga3_soap
    hide taiga talking3
    show taiga2_soap at center
    show taiga2 playful2 at center
    voice audio.taiga_v_heh2
    t "Heh, you should’ve seen Keitaro when we first took a shower together."

    hide keitaro_soap
    hide keitaro smile2
    show keitaro2_soap at left
    show keitaro2 shy3 at left
    voice audio.keitaro_v_taiga5
    k "T-Taiga…!!"

    hide kieran_soap_blush1
    hide kieran talking2
    show kieran_soap at right
    show kieran compassion4 at right
    show keitaro2 awkward1 at left
    voice audio.kieran_v_conjunction3b
    ki "Well I wouldn’t blame Keitaro for getting distracted."

    show kieran excited1 at right
    voice audio.kieran_v_taiga1a
    ki "Your bod is still looking as good as ever, Taiga!"

    show taiga2 annoyed2 at center
    voice audio.taiga2_v_hey1e
    t "H-Hey, come on! Where did that come from?"

    show kieran laugh1 at right
    voice audio.kieran_v_laugh1c
    ki "Haha, I can’t help it. I just noticed your muscles are as well defined as I remember."

    hide taiga2_soap
    hide taiga2 annoyed2
    show taiga3_soap at center
    show taiga confused1 at center
    voice audio.taiga_v_keiran6
    t "What about you though? You've definitely slimmed down from last year."
    t "Have you stopped working out? "

    show kieran worry3 at right
    voice audio.kieran_v_agree9c
    ki "Ah, yeah… the past year hasn’t really been the best time of my life."
    ki "I guess I haven’t been eating and sleeping as much as I should…"

    show kieran laugh2 at right
    voice audio.kieran_v_laugh3c
    ki "I need to take better care of myself from now on! Hehe!"

    show taiga talking1 at center
    voice audio.taiga2_v_agree3b
    t "You should. You look better with a healthy body anyway."

    show kieran compassion2 at right
    voice audio.kieran_v_compassion5n
    ki "Don’t worry, though. We’re doing physical labor all week, so I’ll be toning my muscles again in no time!"
    ki "You better watch out ‘cause then I’ll have a better bod than you!"

    hide taiga3_soap
    hide taiga talking1
    show taiga_soap at center
    show taiga playful1 at center
    voice audio.taiga2_v_doubt1b
    t "Oh yeah?!"

    play sound splash
    hide kieran_soap
    hide kieran compassion2
    show kieran_naked at right
    show kieran panic1 at right
    hide keitaro2_soap
    hide keitaro2 awkward1
    show keitaro_soap at left
    show keitaro surprised3 at left
    voice audio.kieran_v_surprised1g
    ki "GAHH!!! That’s cold!! Where did you even get that bucket from?!" with flash
    ki "You know I don’t like getting shocked like that…!"

    hide taiga_soap
    hide taiga playful1
    show taiga3_soap at center
    show taiga playful1 at center
    voice audio.taiga_v_scheming2
    t "Hehe, exactly."

    show kieran playful4 at right
    voice audio.kieran_v_conjunction4b
    ki "Well, two can play at that game!"

    play sound splash
    hide keitaro_soap
    hide keitaro surprised3
    show keitaro_soap_blush1 at left
    show keitaro awkward1 at left
    show keitaro_sweat1 at left
    hide taiga3_soap
    hide taiga playful1
    show taiga3_naked at center
    show taiga surprised2 at center
    voice audio.taiga_v_surprised4b
    t "KKH…!! " with flash

    show kieran laugh2 at right
    voice audio.kieran_v_laugh3a
    ki "Now you know how it feels! Hahaha!"

    show taiga grin2 at center
    voice audio.taiga_v_keiran2
    t "Oh, fuck you, Kieran!"

    show taiga3_naked at right2
    show taiga playful2 at right2
    with move

    show kieran compassion5 at right
    voice audio.kieran_v_laugh3d
    ki "Hahaha, stop, Taiga...! T-That tickles!! I give up, you win…!!"

    hide keitaro_soap_blush1
    hide keitaro_sweat1
    hide keitaro awkward1
    show keitaro2_soap_blush1 at left
    show keitaro2 thinking1 at left
    k "{i}(Wow… they sure are friendly with each other…){/i}"
    k "{i}(As much as I want to join their conversation, I can’t keep up with them.){/i}"

    show keitaro2 thinking2 at left
    k "{i}(Oh well, I’m sure they had a lot to catch up on.){/i}"
    k "{i}(I'm just glad Taiga doesn't look bothered anymore.){/i}"

    hide taiga3_naked
    hide taiga playful2
    show taiga_naked at right2
    show taiga excited2 at right2
    voice audio.taiga2_v_keitaro5b
    t "Hey, Keitaro! Why are you just standing way over there? Come on, join us and wash up already!"

    hide keitaro2_soap_blush1
    hide keitaro2 thinking2
    show keitaro_soap_blush1 at left
    show keitaro talking2 at left
    voice audio.keitaro_v_agree5e
    k "A-Ah…! R-Right!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    play sound valve
    $ renpy.pause (2.0, hard=True)
    $ time_transition_sunset_to_night()

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show keitaro2_towel at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* It got really touchy in there… "
    k "I tried so hard not to look at Taiga, or else Kieran would’ve seen something embarrassing…"

    show keitaro2_towel at left2
    show keitaro2 normal2 at left2
    with move

    show kieran_undie at right2
    show kieran relief3 at right2
    with dissolve

    voice audio.kieran_v_relief1b
    ki "Whew, that was nice…"

    hide keitaro2_towel
    hide keitaro2 normal2
    show keitaro_towel at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_surprised10
    k "Oh hey, Kieran! Is Taiga still in there?"

    show kieran talking3 at right2
    voice audio.kieran_v_agree8i
    ki "Ah yeah, he was just getting dressed. You ran off as soon as you got washed, though!"

    show keitaro thinking2 at left2
    voice audio.keitaro_v_well2
    k "Ah well, I…"

    show kieran laugh1 at right2
    voice audio.kieran_v_laugh3b
    ki "I couldn’t stay in there any longer either, the heater was too much for me, hahaha!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, Kieran…! I just noticed something…"

    show kieran confused3 at right2
    voice audio.kieran_v_question1e
    ki "Yeah?"

    show keitaro confused2 at left2
    voice audio.keitaro_v_thinking2
    k "That bracelet on your wrist…"

    show kieran talking2 at right2
    voice audio.kieran_v_oh1d
    ki "Oh this? It’s something I got from last year!"
    ki "I’ve been wearing it since then! I only really ever take it off when taking a bath. I wouldn’t want it to get ruined, hehe."

    hide keitaro_towel
    hide keitaro confused2
    show keitaro2_towel at left2
    show keitaro2 thinking1 at left2
    k "{i}(Kieran's bracelet must be the pair to the one I found in Taiga's stuff the other day!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Kieran's bracelet must be the pair to the one I found in Taiga's stuff the other day!){/i}{fast}"
        "I didn't notice it until now.":
            $ working = True
            $ score_taigabot += 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_oh4
            k "O-Oh… I didn’t notice it until now."

            show kieran talking4 at right2
            voice audio.kieran_v_conjunction4c
            ki "Scoutmaster Yoshi gave it to me last year during an activity!"

            show kieran talking4 at right2
            voice audio.kieran_v_conjunction2a
            ki "It’s actually really special to me… Taiga and I earned it together."
            ki "Why do you bring it up though?"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_well2
            k "W-Well, I actually own one too…"

            show kieran confused2 at right2
            voice audio.kieran_v_doubt2b
            ki "Oh really? Who is yours paired with-"
        "You know, Taiga owns something like that too.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop +=1
            show keitaro2 talking2 at left2
            voice audio.keitaro_v_conjunction2a
            k "Actually, I think Taiga has one just like that…"

            show kieran talking3 at right2
            voice audio.kieran_v_agree8d
            ki "Yeah…! We got it from Scoutmaster Yoshi last year. "

            show kieran talking4 at right2
            voice audio.kieran_v_conjunction2a
            ki "It’s actually really special to me… Taiga and I earned it together."
            ki "Why do you bring it up though?"

            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_well2
            k "W-Well, I actually own one too…"

            show kieran confused2 at right2
            voice audio.kieran_v_doubt2b
            ki "Oh really? Who is yours paired with-"
        "Did Scoutmaster Yoshi give it you by chance?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_oh4
            k "O-Oh, did Scoutmaster Yoshi give it to you?"

            show kieran talking3 at right2
            voice audio.kieran_v_agree8d
            ki "Yep! He gave it to me during an activity last year. "

            show kieran talking4 at right2
            voice audio.kieran_v_conjunction3d
            ki "It’s actually really special to me… Taiga and I earned it together."
            ki "I’m surprised you knew that, though – did Taiga tell you about it?"

            show keitaro2 worry2 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, no, it’s actually because Scoutmaster Yoshi gave me one too."

            show kieran confused2 at right2
            voice audio.kieran_v_doubt2b
            ki "Oh really? Who is yours paired with-"
        "I actually own one too.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro2 talking2 at left2
            voice audio.keitaro_v_conjunction2a
            k "Actually, I own one too…"

            show kieran confused2 at right2
            voice audio.kieran_v_doubt2b
            ki "Oh, really? Did you get yours from Scoutmaster Yoshi too?"

            show kieran talking3 at right2
            ki "Mine is really special since I earned it with Taiga!"

            show kieran thinking1 at right2
            voice audio.kieran_v_thinking1a
            ki "Who is yours paired with-"

    show keitaro2_towel at left
    show keitaro2 worry1 at left
    show kieran_undie at right
    show kieran surprised1 at right
    with move

    show taiga3_camp at center
    show taiga talking1 at center
    voice audio.taiga2_v_greeting1a
    t "Hey, I’m all set! Whatcha guys doing?"

    show taiga confused3 at center
    voice audio.taiga_v_what8
    t "What? You’re both still not dressed?"

    show kieran talking2 at right
    voice audio.kieran_v_oh1b
    ki "Oh, I was just talking with Keitaro some!"

    hide taiga3_camp
    hide taiga confused3
    show taiga_camp at center
    show taiga annoyed2 at center
    voice audio.taiga_v_confused2a
    t "Don’t tell me you two are gossiping or I’ll have to smack you both!"

    hide keitaro2_towel
    hide keitaro2 worry1
    show keitaro_towel at left
    show keitaro talking2 at left
    voice audio.keitaro_v_denial4
    k "I-It’s nothing, really!"
    k "B-By the way, Taiga. Why are you back in your uniform? "

    hide taiga_camp
    hide taiga annoyed2
    show taiga3_camp at center
    show taiga annoyed4 at center
    voice audio.taiga2_v_sarcastic1c
    t "We’re going out for dinner, duh."

    show keitaro awkward1 at left
    voice audio.keitaro_v_agree4b
    k "Oh yeah, I almost forgot about that…!"

    show taiga talking1 at center
    voice audio.taiga2_v_rush2b
    t "I’m freaking starving – you guys must be hungry too, right?"

    play sound stomachgrowl
    show kieran shy3 at right
    ki "*tummy growls*"

    show taiga talking3 at center
    voice audio.taiga2_v_conjunction3a
    t "Well there’s Kieran’s answer."

    show kieran sad3 at right
    voice audio.kieran_v_apology1d
    ki "A-Ah, I’m sorry…! I barely ate anything today…"

    show taiga talking2 at center
    voice audio.taiga2_v_agree3c
    t "Yeah, you only had a few bites of the lunch Keitaro brought."

    show keitaro surprised1 at left
    voice audio.keitaro_v_surprised7
    k "Eh?! You mean you did all that work with us on an empty stomach, Kieran?!"

    show kieran worry3 at right
    voice audio.kieran_v_unsure4a
    ki "K-Kinda… I don’t mean to make you guys worry. I’ve just been so anxious since yesterday that I didn’t have an appetite…"

    show taiga annoyed2 at center
    voice audio.taiga2_v_annoyed1c
    t "Ugh... You need to eat, Kieran. No wonder you're so skinny."

    show kieran worry4 at right
    voice audio.kieran_v_apology2b
    ki "I know... I just forget sometimes is all."

    show taiga talking1 at center
    voice audio.taiga2_v_rush2c
    t "Go put some clothes on. We need to get something in your stomach."

    show kieran talking2 at right
    voice audio.kieran_v_agree12b
    ki "O-Of course, hold on…!"

    hide kieran_undie
    hide kieran talking2
    with dissolve

    show keitaro_towel at left2
    show keitaro normal1 at left2
    show taiga3_camp at right2
    show taiga sigh1 at right2
    with move

    hide taiga3_camp
    hide taiga sigh1
    show taiga2_camp at right2
    show taiga2 sigh1 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* Sorry ‘bout Kieran, Keitaro. I didn’t think I’d have to watch over him like this."

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh6
    k "Haha, don’t apologize, Taiga – didn’t you tell me before not to say sorry for everything?"

    hide taiga2_camp
    hide taiga2 sigh1
    show taiga3_camp at right2
    show taiga playful2 at right2
    voice audio.taiga_v_annoyed4c
    t "I blame you. Your cheesiness is contagious."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_compassion11
    k "Hahaha! Don’t worry, I really don’t mind having Kieran around. It’s nice hanging out with one of your old friends."

    show taiga talking3 at right2
    voice audio.taiga2_v_agree4b
    t "Right…"

    show keitaro_towel at left
    show keitaro normal1 at left
    show taiga3_camp at center
    show taiga normal1 at center
    with move

    show kieran_camp at right
    show kieran talking3 at right
    with dissolve

    voice audio.kieran_v_taiga1a
    ki "I’m ready, Taiga!"

    show taiga confused1 at center
    voice audio.taiga2_v_keitaro4b
    t "What about you, Keitaro? You’re not going to the mess hall butt naked like that, are you?"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh3
    k "Oh, you guys can go ahead! I’m still drying my hair out. Don’t worry, I’ll catch up! "

    voice audio.taiga2_v_confused1b
    t "Are you sure? We can wait."

    play sound stomachgrowl
    show kieran shy4 at right
    ki "*tummy growls*"

    show kieran panic3 at right
    voice audio.kieran_v_surprised3c
    ki "A-Ah…!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh6
    k "Hahaha, I don’t think you guys can."
    k "I’ll be right behind you though, just save me a spot."

    show taiga talking3 at center
    voice audio.taiga2_v_agree1a
    t "Alright! See you at the mess hall then! "

    hide kieran_camp
    hide kieran panic3
    hide taiga3_camp
    hide taiga talking3
    with dissolve

    show keitaro_towel at center
    show keitaro talking1 at center
    with move

    voice audio.keitaro_v_agree5a
    k "Alright… I should probably get dressed…"

    show keitaro_towel at left2
    show keitaro normal1 at left2
    with move

    hide keitaro_towel
    hide keitaro normal1
    show keitaro2_camp_camera at left2
    show keitaro2 thinking1 at left2
    with dissolve

    k "..."

    show keitaro2 thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "Taiga and Kieran are getting along really well, even though it’s their first day together…"
    k "I know it’s a good thing, but… I can’t help but feel a little left out."

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_thinking2
    k "It’s still kinda weird… If Kieran was this friendly, I wonder why Taiga was so bothered meeting him again…"
    k "All this time, I thought Kieran was someone that Taiga wasn’t on good terms with…"

    show keitaro2 sigh2 at left2
    voice audio.keitaro_v_sigh4
    k "*sigh* I really want to ask Taiga about it, but I don’t wanna snoop and bring that up out of nowhere… "
    k "…Especially now that he’s just started to loosen up around Kieran."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_oh4
    k "Speaking of Kieran… That reminds me of what I saw on him earlier…"
    k "That bracelet…"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Kieran seems to treasure it and Taiga kept his with him all this time, as much as he seemed like he hated the idea now..."
    k "Every little thing I learn just seems to give me more questions…"

    show keitaro2 thinking2 at left2
    voice audio.keitaro_v_thinking2
    k "I want to understand why Taiga was so upset with Kieran in the first place. "
    k "Even though I know some of Taiga’s past, there's definitely something between the two of them that I still haven’t found out!"

    hide keitaro2_camp_camera
    hide keitaro2 thinking2
    show keitaro_camp_camera at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_idea1
    k "I’ll have to read his journal again! Right now might be the only chance I get!"

    show keitaro_camp_camera at left
    show keitaro thinking2 at left
    with move

    jump day22_taiga_jmg4

label day22_taiga_afterjrnl:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music spring_bunny_slow loop

    show keitaro_camp_camera at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_amazed5
    k "I-I can’t believe this… Taiga and Kieran… "
    k "T-They were together back then…?"

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at center
    show keitaro2 sad1 at center
    voice audio.keitaro_v_thinking5a
    k "Is that why Taiga seemed to be so awkward around Kieran the first time they met…?"
    k "Now that I think about it… The way Kieran acted around Taiga, as well as the things he’s said…"

    show keitaro2 sad2 at center
    voice audio.keitaro_v_mnn1a
    k "He makes it sound like things didn't end well with them..."
    k "A-And if they did, then why would he be back here now…?"

    $ renpy.pause (1.0, hard=True)
    show keitaro2 sad4 at center
    voice audio.keitaro_v_unsure1
    k "I… really don’t know what to feel right now… Maybe I shouldn’t have read this…"
    k "B-But… why would Taiga hide something like this from me…? "

    show keitaro2_camp_camera at left2
    show keitaro2 sad4 at left2
    with move

    show kieran_camp at right2
    show kieran talking4 at right2
    with dissolve

    voice audio.kieran_v_keitaro1
    ki "Hey, Keitaro! "

    hide keitaro2_camp_camera
    hide keitaro2 sad4
    show keitaro_camp_camera at left2
    show keitaro panic1 at left2
    show keitaro_sweat1 at left2
    voice audio.keitaro_v_surprised1b
    k "G-Gah! K-Kieran?! W-What are you doing back here…?!" with vpunch

    show kieran talking1 at right2
    voice audio.kieran_v_conjunction4b
    ki "Well, Taiga felt really bad that we went without you, so I told him I’d come get you while he stands in line."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "O-Oh…!"

    show kieran thinking2 at right2
    voice audio.kieran_v_thinking6d
    ki "Umm... Is everything okay here?"

    show keitaro talking3 at left2
    voice audio.keitaro_v_agree4a
    k "Y-Yeah, I'm good...! I was just about to catch up with you guys!"

    show kieran talking6 at right2
    voice audio.kieran_v_worry2d
    ki "Wait… That book in your hand… "

    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah…! I was just tidying the place up a little before going out! "
    k "H-Haha, you know how messy Taiga’s bed can get!"

    show kieran talking1 at right2
    voice audio.kieran_v_isee3b
    ki "Oh, I see."
    ki "Well, I was just surprised to see that he’s still carrying that old thing."

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking2
    k "Y-You know about this?"

    show kieran talking3 at right2
    voice audio.kieran_v_agree8a
    ki "Oh yeah, he’s always kept that journal! He was always really picky about anyone touching it, though."
    ki "I remember him yelling at me for getting near it one time, haha!"

    show kieran laugh2 at right2
    voice audio.kieran_v_laugh1d
    ki "You might wanna put it back where it was – I’m sure he would notice if it moved, haha!"

    show keitaro awkward2 at left2
    voice audio.keitaro_v_agree3
    k "R-Right…!"

    show kieran talking6 at right2
    voice audio.kieran_v_conjunction1c
    ki "Anyway, like I was saying, the line’s not too long so Taiga will be done there soon."
    ki "We should go and catch up with him!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "O-Oh, sure thing! I’m pretty much done here anyways."

    scene cg black with fade
    k "{i}That was too close… Kieran saw me with the journal! It didn’t seem like he thought I was reading it though… {/i}"
    k "{i}But that stuff I just read... I can't believe Kieran and Taiga were a couple. No wonder he never mentioned him!{/i}"
    k "{i}The journal makes it sound like their relationship wasn't going well, so I have to wonder... How did they end up where they are now?{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_night_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music warm_touch loop

    show taiga3_camp at p5_1
    show taiga talking4 at p5_1
    show kieran_camp at p5_4
    show kieran normal1 at p5_4
    show keitaro_camp_camera at p5_5
    show keitaro normal2 at p5_5
    voice audio.taiga2_v_hey1i
    t "Hey, you two! I’m over here!"

    show taiga3_camp at left
    show taiga confused3 at left
    show kieran_camp at center
    show kieran normal1 at center
    show keitaro_camp_camera at right
    show keitaro normal2 at right
    with move

    voice audio.taiga2_v_keitaro5c
    t "Sheesh… what took you so long, Keitaro? "
    t "I had to send Kieran to fetch you ‘cause I thought you passed out back in the cabin and ditched us here or something."

    hide keitaro_camp_camera
    hide keitaro normal2
    show keitaro2_camp_camera at right
    show keitaro2 awkward1 at right
    voice audio.keitaro_v_aah2
    k "A-Ah, I just cleaned up the room a little as usual…!"

    show taiga annoyed4 at left
    voice audio.taiga2_v_conjunction3c
    t "Well, you guys better get in line with me now. Can’t carry all these trays by myself."

    show kieran amazed1 at center
    voice audio.kieran_v_amazed1e
    ki "I’ve never seen the mess hall this full during dinnertime…"

    show keitaro2 thinking1 at right
    voice audio.keitaro_v_thinking5a
    k "Everyone probably just got back from their activities!"

    show kieran talking1 at center
    voice audio.kieran_v_isee1c
    ki "Oh, I see! Should I save us a table then?"

    show taiga talking4 at left
    voice audio.taiga2_v_compassion2c
    t "Don’t sweat it. We’re gonna share a table with the others."

    show kieran confused2 at center
    voice audio.kieran_v_confused1a
    ki "Others?"

    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "Oh! Taiga means our friends, Kieran!"

    show taiga thinking1 at left
    voice audio.taiga2_v_thinking2c
    t "Hmm… now that I think about it… We haven’t introduced you to them yet."
    t "I just became friends with them recently, though… You've met some of them before."

    show taiga talking3 at left
    voice audio.taiga2_v_conjunction1a
    t "Eduard, Lee, Yoichi, and Natsumi are still here. I’m sure you remember them."

    show kieran talking2 at center
    voice audio.kieran_v_agree8f
    ki "Oh yeah, Keitaro mentioned Eduard and Lee to me, and I heard about Yoichi from Scoutmaster Yoshi earlier! "
    ki "I’m not too surprised Natsumi is still here too… He was the model scout back then, after all."

    show taiga thinking2 at left
    voice audio.taiga2_v_conjunction3c
    t "Aside from them, there’s a couple of friends here that are new this term too."
    t "I guess it’s best for you to meet them instead of me telling you."

    show kieran talking3 at center
    voice audio.kieran_v_agree6a
    ki "Sure! I hope they like me!"

    show taiga smile1 at left
    voice audio.taiga2_v_compassion3c
    t "You’re fine. I’m sure it’ll be a walk in the park for you. "

    show keitaro worry1 at right
    voice audio.keitaro_v_apology2
    k "Ah, sorry to interrupt, but our food’s ready!"

    show taiga talking4 at left
    voice audio.taiga2_v_agree1b
    t "Alright, let’s move to our table!"

    show taiga3_camp at p10_1a
    show taiga talking5 at p10_1a
    show kieran_camp at p10_2a
    show kieran normal1 at p10_2a
    show keitaro_camp_camera at p10_3a
    show keitaro normal2 at p10_3a
    with move

    show lee_camp at p10_5a
    show lee normal1 at p10_5a
    show eduard_camp at p10_6a
    show eduard normal1 at p10_6a
    show hiro_camp at p10_7a
    show hiro normal1 at p10_7a
    show yoichi_camp at p10_8a
    show yoichi normal1 at p10_8a
    show natsumi_camp at p10_9a
    show natsumi normal1 at p10_9a
    show hunter_camp at p10_10a
    show hunter normal1 at p10_10a
    with dissolve

    voice audio.taiga2_v_greeting1b
    t "Hey, everyone! "

    show eduard laugh1 at p10_6a
    voice audio.eduard_v_greeting5c
    e "Oh hiiii~! We’ve been waiting for you guys~!"

    show eduard_camp at p9_1
    show eduard normal1 at p9_1
    show lee_camp at p9_2
    show lee normal1 at p9_2
    show kieran_camp at p9_3
    show kieran normal1 at p9_3
    show taiga3_camp at p9_4
    show taiga smile1 at p9_4
    show keitaro_camp_camera at p9_5
    show keitaro normal2 at p9_5
    show hiro_camp at p9_6
    show hiro confused1 at p9_6
    show yoichi_camp at p9_7
    show yoichi normal1 at p9_7
    show natsumi_camp at p9_8
    show natsumi normal1 at p9_8
    show hunter_camp at p9_9
    show hunter normal1 at p9_9
    with move

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p9_6
    show hiro2 confused1 at p9_6
    voice audio.hiro_v_question3
    hi "Huh? Who’s that with you, Keitaro? I haven’t seen him before."

    show natsumi confused2 at p9_8
    voice audio.natsumi_v_wait3
    n "Oh! Wait a second, I recognize him!"

    show yoichi talking1 at p9_7
    voice audio.yoichi_v_agree9a1
    yi "Yeah, isn’t that the guy from last year? Curry-pan or something?"

    show eduard talking4 at p9_1
    voice audio.eduard_v_omg1
    e "OMG! It’s Kieran, you muscled meathead! How I’ve missed that drink of tall, dark and handsome~!"

    show hunter confused3 at p9_9
    voice audio.hunter_v_confused3
    hu "Y-You guys all know him?"

    show lee talking1 at p9_2
    voice audio.lee_v_agree1c
    l "Indeed! Kieran was our cabinmate during last year’s term! It is good to see you again, comrade!"

    show kieran laugh2 at p9_3
    voice audio.kieran_v_laugh1b
    ki "Haha, it’s nice to see you guys too! And to you new two, hello! My name is Kieran Moreno!"
    ki "I was at Camp Buddy last year, and now I’m back as a volunteer!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p9_6
    show hiro amazed2 at p9_6
    voice audio.hiro_v_impressed2
    hi "Oh wow, that’s cool! I’m Hiro Akiba, I enrolled here with my best friend, Keitaro!"

    show kieran talking3 at p9_3
    voice audio.kieran_v_hiro1b
    ki "Ah, nice to meet you, Hiro! "
    ki "It’s funny, Taiga and I came here the same way too!"

    show hunter talking4 at p9_9
    voice audio.hunter_v_greeting1
    hu "I’m Hunter. It’s my first year here as well."

    show kieran laugh2 at p9_3
    voice audio.kieran_v_hunter1a
    ki "It’s nice to meet you too, Hunter! It seems like you came at a great year!"
    ki "Camp Buddy is way livelier than it ever was, haha!"

    show yoichi playful3 at p9_7
    voice audio.yoichi_v_hah2
    yi "Ha! You can say that again, Eyebags. Last year was a shitshow!"

    show kieran confused3 at p9_3
    voice audio.kieran_v_confused1a
    ki "E-Eyebags…?"

    show natsumi compassion1 at p9_8
    voice audio.natsumi_v_apology2a
    n "Oh, don’t mind Yoichi, Kieran! He loves giving nicknames to people."

    show hiro talking2 at p9_6
    voice audio.hiro_v_agree4c
    hi "Yeah, but only if he’s being friendly – look how tame you’ve gotten, Wolfboy!"

    show yoichi angry5 at p9_7
    voice audio.yoichi_v_grr2
    yi "Grrr, don’t make me come kick your ass, Torch-head!"

    show natsumi compassion5 at p9_8
    voice audio.natsumi_v_compassion7b
    n "Now, now, Yoichi, don’t make a fuss right now. You’ve already caused enough trouble today."

    show hiro playful1 at p9_6
    voice audio.hiro_v_laugh1
    hi "Blehhh~"

    show hunter thinking2 at p9_9
    voice audio.hunter_v_thinking1
    hu "So, what are you here volunteering for, Kieran?"

    show kieran talking1 at p9_3
    voice audio.kieran_v_conjunction4a
    ki "Oh, I’m here helping with the fundraiser! Taiga and Keitaro here were nice enough to let me join in on their activity!"

    show eduard compassion1 at p9_1
    voice audio.eduard_v_compassion1d
    e "Aww, of course they were! They’re both sweethearts, after all~"

    show lee thinking2 at p9_2
    voice audio.lee_v_thinking3a1
    l "Hmm… I am perplexed. As of yesterday, Keitaro and Taiga did not have an activity to partake in."

    show kieran talking2 at p9_3
    voice audio.kieran_v_conjunction9d
    ki "Ah, we just started on one today! Scoutmaster Yoshi put us in charge of cleaning and repairing the old cabins!"

    show natsumi talking4 at p9_8
    voice audio.natsumi_v_doubt2
    n "Really? It’s been forever since I’ve been in one of those! There must be a lot to do in them…."

    show kieran talking3 at p9_3
    voice audio.kieran_v_agree8f
    ki "Yeah! We spent all day… "

    show taiga3_camp at p10_5
    show taiga normal1 at p10_5
    with move

    hide taiga3_camp
    hide taiga normal1
    show taiga2_camp at p10_5
    show taiga2 relief3 at p10_5
    voice audio.taiga2_v_relief2c
    t "Phew… Seems like Kieran is getting along well with everyone so far."

    hide keitaro_camp_camera
    hide keitaro normal2
    show keitaro2_camp_camera at p9_5
    show keitaro2 sad5 at p9_5
    k "..."

    hide taiga2_camp
    hide taiga2 relief3
    show taiga3_camp at p10_5
    show taiga worry1 at p10_5
    voice audio.taiga2_v_compassion1b
    t "Uhh… Keitaro? Are you alright?"

    hide keitaro2_camp_camera
    hide keitaro2 sad5
    show keitaro_camp_camera at p9_5
    show keitaro surprised2 at p9_5
    voice audio.keitaro_v_question2
    k "A-Ah! Y-Yes, I am…! What were you saying?"

    show taiga talking2 at p10_5
    voice audio.taiga2_v_surprised2b
    t "Ah, I was just saying it's good to see Kieran making new friends."

    show keitaro compassion3 at p9_5
    voice audio.keitaro_v_agree4b
    k "Y-Yeah, he seems like he's a natural at it...!"

    show taiga talking3 at p10_5
    voice audio.taiga2_v_conjunction3b
    t "He wasn’t always like this, but I guess he’s changed too."

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at p9_5
    show keitaro2 thinking1 at p9_5
    k "..."

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at p10_5
    show taiga2 worry1 at p10_5
    voice audio.taiga2_v_hey1d
    t "H-Hey… Are you sure you’re alr—"

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at p9_4
    show taiga surprised5 at p9_4
    hide keitaro2_camp_camera
    hide keitaro2 thinking1
    show keitaro_camp_camera at p9_5
    show keitaro surprised3 at p9_5
    show yoichi playful1 at p9_7
    voice audio.yoichi_v_hey2
    yi "HEY! " with vpunch

    show keitaro surprised1 at p9_5
    voice audio.keitaro_v_surprised8
    k "Ack…!"

    show yoichi annoyed3 at p9_7
    voice audio.yoichi_v_annoyed1
    yi "What are you two whispering about over there?! It’s annoying as hell!"

    show hiro talking2 at p9_6
    voice audio.hiro_v_agree4c
    hi "Yeah! Kieran’s having to tell us about you guys’ activity all by himself!"

    show eduard laugh1 at p9_1
    voice audio.eduard_v_conjunction1d
    e "Well, I’d hate to change the topic out of nowhere but if you guys are looking for an exciting, fabulous story, you just HAVE to hear about Blondie and my day today!"

    hide hunter_camp
    hide hunter thinking2
    show hunter2_camp at p9_9
    show hunter2 sigh2 at p9_9
    voice audio.hunter_v_sigh5a3
    hu "*sigh* Oh here we go…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Everyone enjoyed telling stories about their different fundraising activities while we finished our dinner. It seems like everyone likes Kieran so far.{/i}"
    k "{i}I was a little quiet the whole night, since I couldn’t get what I read in Taiga's journal off my mind…{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}Eventually, we all got tired and headed back to our cabins to sleep.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day23_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
