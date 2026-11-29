label day18_yoichi:
    $ day = timeline_day18
    $ day_num = "Day 18"
    $ time = timeline_timeday
    $ location = location_cave
    scene bg_cave_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound cavedrip loop

    show yuki_normal at center
    show yuki normal at center
    show keitaro2_camp_blush2 at right
    show keitaro2 tired1 at right
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yuki whimper at center
    voice audio.yuki_v_whimper1
    y "*whimpers*"

    show yoichi_camp at left
    show yoichi surprised1 at left
    with dissolve

    voice audio.yoichi_v_yuki3a2
    yi "Yuki! What are you barking for?!"

    show yoichi grin1 at left
    voice audio.yoichi_v_hah1
    yi "Hah! You can walk now? "

    show yuki happy at center
    voice audio.yuki_v_bark1
    y "*bark*"

    show yoichi surprised1 at left
    voice audio.yoichi_v_impressed2
    yi "Wow! Your leg is all better now!"

    show yuki angry at center
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yoichi confused1 at left
    voice audio.yoichi_v_confused1
    yi "Huh? What’s wrong?"

    show yuki_normal at right3
    show yuki normal at right3
    with move

    voice audio.yuki_v_bark1
    y "*bark* *sniff* *whimpers*"

    show keitaro2 tired2 at right
    voice audio.keitaro_v_pant1b
    k "Haahh…. Haaa…"

    show keitaro2 pain2 at right
    voice audio.keitaro_v_sick1c
    k "*cough* *cough*" with vpunch

    voice audio.keitaro_v_sick2a
    k "*cough* *cough* *cough* "

    hide yoichi_camp
    hide yoichi confused1
    show yoichi2_camp at left
    show yoichi2 confused1 at left
    voice audio.yoichi_v_confused1
    yi "Huh…?"

    show keitaro2 sigh1 at right
    k "..."

    show yuki whimper at right3
    voice audio.yuki_v_whimper1
    y "*whimpers*"

    show yoichi2_camp at right3
    show yoichi2 worry2 at right3
    show yuki_normal at left3
    show yuki normal at left3
    with move

    voice audio.yoichi_v_worry1a
    yi "Hey, you okay?"

    show keitaro2 sad4 at right
    voice audio.keitaro_v_yoichi10
    k "Y-Yoichi…"

    hide yoichi2_camp
    hide yoichi2 worry2
    show yoichi_camp at right3
    show yoichi panic1 at right3
    voice audio.yoichi_v_angry4b
    yi "Shit, you’re burning up…"

    show yoichi panic3 at right3
    voice audio.yoichi_v_surprised2d
    yi "Tsk… What should I do…?"

    show yuki normal at left3
    voice audio.yuki_v_bark2
    y "*bark* *bark*"

    show yoichi surprised1 at right3
    voice audio.yoichi_v_thinking4c
    yi "M-Medicine… I need some medicine…"

    show yoichi angry5 at right3
    voice audio.yoichi_v_grr3
    yi "But all of the meds are back in the camp…"

    show yoichi annoyed4 at right3
    voice audio.yoichi_v_sigh3
    yi "Ugh… I guess I don’t have a choice…"

    show yoichi worry1 at right3
    voice audio.yoichi_v_keitaro13
    yi "I have to get you back there, Keitaro."

    show yuki normal at left3
    voice audio.yuki_v_bark1
    y "*bark*"

    show yoichi talking1 at right3
    voice audio.yoichi_v_rush4d
    yi "Come on, Yuki!"

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_fields_day with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound night loop
    play bgsound2 windy loop

    show hunter_camp at p5_1
    show hunter sigh1 at p5_1
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    show hiro_camp at p4_3
    show hiro serious1 at p4_3
    show goro2_camp at p4_4
    show goro2 normal3 at p4_4

    voice audio.hunter_v_pant1b
    hu "*pant* *pant*"

    show hunter_camp at p4_2
    show hunter sigh1 at p4_2
    show natsumi2_camp at p4_1
    show natsumi2 sad2 at p4_1
    with move

    voice audio.natsumi_v_worry3
    n "H-Here, Hunter… Have some water."

    show hunter compassion2 at p4_2
    voice audio.hunter_v_gratitude2
    hu "Thank you, Natsumi."

    show goro2 annoyed3 at p4_4
    voice audio.goro_v_thinking2a
    g "If you’re tired, you can go back. "

    show hunter angry1 at p4_2
    voice audio.hunter_v_compassion1b
    hu "N-No, sir… I’m alright…! I want to keep searching… I’m not going to give up until we find them…"

    show goro2 annoyed1 at p4_4
    g "..."

    show goro2 confused1 at p4_4
    voice audio.goro_v_question1
    g "Why would you boys go to these lengths to look for those troublemakers?"

    show hiro angry1 at p4_3
    voice audio.hiro_v_goro3
    hi "Keitaro isn’t a troublemaker, sir! He's always done his best for the camp!"

    hide goro2_camp
    hide goro2 confused1
    show goro_camp at p4_4
    show goro confused3 at p4_4
    voice audio.goro_v_confused1b
    g "Not a troublemaker, you say?! Then explain that picture he took! None of this would have even happened if he had shown the slightest bit of moral restraint."

    show hunter talking1 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "We’ve been around Keitaro long enough to know that he’s not capable of doing anything like that, especially to you, sir."

    show hiro talking1 at p4_3
    voice audio.hiro_v_agree4e
    hi "Yeah! We wouldn’t try to defend him if he wasn’t innocent!"

    hide goro_camp
    hide goro confused3
    show goro2_camp at p4_4
    show goro2 angry8 at p4_4
    voice audio.goro_v_insult4b
    g "Even if he was innocent, he didn’t have to run away with that other boy and the dog!"
    g "And don’t get me started on him! The disrespect he showed me…"

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_v_goro1a2
    hu "S-Sir, I think he really was just trying to protect Keitaro… I don’t think he meant to cause so much trouble…"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at p4_4
    show goro angry7 at p4_4
    g "..."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_2
    show hunter talking3 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "We really aren’t trying to argue with you either, sir… We just want to express our thoughts about the situation…"

    show natsumi2 worry2 at p4_1
    voice audio.natsumi_v_worry2b
    n "I don’t think this is the right time for us to talk about this… We won't accomplish anything if we just stay here..."

    show goro angry7 at p4_4
    voice audio.goro_v_cocky3
    g "Hmph. We are indeed wasting our time just standing here talking. Let's move. "

    show natsumi2_camp at p8_1
    show natsumi2 worry2 at p8_1
    show hunter_camp at p8_2
    show hunter talking3 at p8_2
    show hiro_camp at p8_3
    show hiro talking1 at p8_3
    show goro_camp at p8_4
    show goro angry7 at p8_4
    with move

    show yoshinori_camp at p8_6
    show yoshinori serious1 at p8_6
    show aiden2_camp at p8_8
    show aiden2 sigh1 at p8_8
    with dissolve

    voice audio.aiden_v_sigh1
    a "*sigh* I hope those two are okay…"

    hide yoshinori_camp
    hide yoshinori serious1
    show yoshinori2_camp at p8_6
    show yoshinori2 sad2 at p8_6
    voice audio.yoshinori_v_nevergiveup2
    yo "D-Don’t lose hope, Aiden! I have faith that Yoichi and Keitaro will use what they’ve learned and stay safe in this kind of situation—"

    hide aiden2_camp
    hide aiden2 sigh1
    show aiden_camp at p8_8
    show aiden talking2 at p8_8
    voice audio.aiden_v_yoshinori1
    a "Yoshi, look over there!"

    hide yoshinori2_camp
    hide yoshinori2 sad2
    show yoshinori_camp at p8_6
    show yoshinori surprised1 at p8_6
    voice audio.yoshinori_v_panic2c
    yo "Ah! Sir Goro?!"

    show natsumi2_camp at p6_1
    show natsumi2 surprised1 at p6_1
    show hunter_camp at p6_2
    show hunter normal1 at p6_2
    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show goro_camp at p6_4
    show goro normal1 at p6_4
    show yoshinori_camp at p6_5
    show yoshinori serious1 at p6_5
    show aiden_camp at p6_6
    show aiden surprised2 at p6_6
    with move

    voice audio.aiden_v_woah1
    a "Whoa! Don’t tell me you guys have been searching for them too?"

    hide goro_camp
    hide goro normal1
    show goro2_camp at p6_4
    show goro2 talking5 at p6_4
    voice audio.goro_v_agree4a
    g "Yes, we are. This is a grave situation; we can’t afford to risk anyone’s safety."
    g "And it is only natural that I assist with the search, as I am partly responsible for this."

    show yoshinori compassion2 at p6_5
    voice audio.yoshinori_v_goro4
    yo "Sir…"

    hide goro2_camp
    hide goro2 talking5
    show goro_camp at p6_4
    show goro talking1 at p6_4
    voice audio.goro_v_greeting1
    g "What’s the progress of your pursuit?"

    hide yoshinori_camp
    hide yoshinori compassion2
    show yoshinori2_camp at p6_5
    show yoshinori2 talking2 at p6_5
    voice audio.yoshinori_v_conjunction4a
    yo "We’ve already searched the entire beach area. I am certain that they have not returned there after they ran off yesterday."

    show goro confused1 at p6_4
    voice audio.goro_v_agree1c
    g "While our team has searched all around the outskirts of Camp Buddy and the nearby forest. "
    g "The results are the same, unfortunately."

    hide aiden_camp
    hide aiden surprised2
    show aiden2_camp at p6_6
    show aiden2 worry1 at p6_6
    voice audio.aiden_v_sympathy1
    a "Oh no… Where else could we search for them then..?"

    show natsumi2_camp at p8_1a
    show natsumi2 surprised1 at p8_1a
    show hunter_camp at p8_2a
    show hunter surprised1 at p8_2a
    show hiro_camp at p8_3a
    show hiro surprised1 at p8_3a
    show goro_camp at p8_4a
    show goro normal1 at p8_4a
    show yoshinori2_camp at p8_5a
    show yoshinori2 surprised1 at p8_5a
    show aiden2_camp at p8_6a
    show aiden2 surprised2 at p8_6a
    with move

    show yoichi_camp at p8_7a
    show yoichi surprised1 at p8_7a
    show keitaro2_camp_blush2 at p8_8a
    show keitaro2 tired1 at p8_8a
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.yoichi_v_surprised2
    yi "!!!"

    show hiro angry1 at p8_3a
    voice audio.hiro_v_keitaro13
    hi "K-Keitaro!!!"

    show hiro_camp at p8_7a
    show hiro angry5 at p8_7a
    show goro_camp at p8_3a
    show goro normal1 at p8_3a
    show yoshinori2_camp at p8_4a
    show yoshinori2 surprised1 at p8_4a
    show aiden2_camp at p8_5a
    show aiden2 surprised2 at p8_5a
    show yoichi_camp at p8_6a
    show yoichi surprised1 at p8_6a
    with move

    voice audio.hiro_v_angry3
    hi "You! What the hell did you do to Keitaro?!"

    show yoichi sad5 at p8_6a
    voice audio.yoichi_v_sad2
    yi "I-I…"

    show hiro worry1 at p8_7a
    voice audio.hiro_v_surprised2a
    hi "Oh, Keitaro! You’re burning up!!"

    show hiro talking1 at p8_7a
    voice audio.hiro_v_aiden1
    hi "Bro-Aiden! Do something! "

    show aiden2_camp at p8_7a
    show aiden2 surprised2 at p8_7a
    show yoichi_camp at p8_5a
    show yoichi sad5 at p8_5a
    show hiro_camp at p8_6a
    show hiro talking1 at p8_6a
    with move

    show aiden2 surprised5 at p8_7a
    voice audio.aiden_v_worry3b
    a "Yikes! Let’s get him to the infirmary right away!"

    show aiden2 worry2 at p8_7a
    voice audio.aiden_v_sigh4a
    a "Oh, man. What have you gotten yourself into…?"

    hide aiden2_camp
    hide aiden2 worry2
    hide keitaro2_camp_blush2
    hide keitaro2 tired1
    with dissolve

    show yoichi sad2 at p8_5a
    voice audio.yoichi_v_hiro1f
    yi "Hiro, I-"

    show hiro angry1 at p8_6a
    voice audio.hiro_v_angry3
    hi "Shut up. I don’t want to hear anything you have to say."

    hide hiro_camp
    hide hiro angry1
    with dissolve

    hide yoshinori2_camp
    hide yoshinori2 surprised1
    show yoshinori_camp at p8_4a
    show yoshinori talking2 at p8_4a
    voice audio.yoshinori_v_gratitude2
    yo "Natsumi, Hunter, please go with them. We appreciate all the help you’ve given us."

    show natsumi2 talking4 at p8_1a
    voice audio.natsumi_v_agree1a
    n "R-Right. "

    hide natsumi2_camp
    hide natsumi2 talking4
    with dissolve

    show hunter worry2 at p8_2a
    hu "..."

    hide hunter_camp
    hide hunter worry2
    with dissolve

    show goro_camp at left
    show goro normal1 at left
    show yoshinori_camp at center
    show yoshinori sad1 at center
    show yoichi_camp at right
    show yoichi sad2 at right
    with move

    hide yoichi_camp
    hide yoichi sad2
    show yoichi2_camp at right
    show yoichi2 sad4 at right
    yi "..."

    hide goro_camp
    hide goro normal1
    show goro2_camp at left
    show goro2 sigh2 at left
    voice audio.goro_v_sigh1
    g "*sigh* Do you realize what you’ve done, boy?"

    show yoichi2 sad5 at right
    yi "..."

    show goro2 angry2 at left
    voice audio.goro_v_insult3a
    g "All of us were up the entire night looking for you two! You had the whole camp worried!"

    voice audio.goro_v_insult2a
    g "What were you thinking, spending the night outside like this, without so much as a whisper to let us know?!"

    show yoichi2 angry1 at right
    voice audio.yoichi_v_annoyed2
    yi "I didn’t ask you guys to come look for me. I had everything under control."

    show goro2 angry5 at left
    voice audio.goro_v_angry1c
    g "What?! A camper got sick because of you! How can you say that you had everything under control!?"

    show yoichi2 annoyed2 at right
    yi "..."

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at left
    show goro annoyed5 at left
    voice audio.goro_v_conjunction4a
    g "Well?! Do you have anything to say for yourself?!"

    show yoshinori angry2 at center
    voice audio.yoshinori_v_goro2
    yo "S-Sir… That’s enough… Maybe we can settle this better back at the camp. "

    show goro talking9 at left
    voice audio.goro_v_agree3b
    g "Fine. Both of you will report to my office immediately when we get back."

    hide goro_camp
    hide goro talking9
    with dissolve

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    show yoichi2_camp at right2
    show yoichi2 sad3 at right2
    with move

    yi "..."

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_yoichi4
    yo "Why did you let it come to this, Yoichi…?"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_confused1
    yi "If you won't even try to understand, then maybe you shouldn't have taken me in in the first place…"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    with dissolve

    show yoshinori sigh2 at left2
    yo "..."

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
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
    play music fireside loop
    play bgsound birds loop

    show hiro_camp at p5_1
    show hiro worry1 at p5_1
    show natsumi_camp at p5_2
    show natsumi sad1 at p5_2
    show hunter2_camp at p5_3
    show hunter2 sad1 at p5_3
    show yuri_camp at p5_4
    show yuri sad1 at p5_4
    show aiden2_camp at p5_5
    show aiden2 sad5 at p5_5
    voice audio.hiro_v_aiden3
    hi "How’s Keitaro, Bro-Aiden…?"

    show aiden2 sigh1 at p5_5
    voice audio.aiden_v_conjunction2a
    a "Looks like he’s in pretty bad shape. He definitely caught a strong fever."

    show aiden2 worry1 at p5_5
    a "If he doesn’t drink medicine soon, he might be in a pinch."

    show aiden2 sigh1 at p5_5
    voice audio.aiden_v_thinking1
    a "We really can’t do anything for now but try and regulate his body temperature."

    show aiden2 talking4 at p5_5
    voice audio.aiden_v_conjunction1b
    a "It’s best to let him rest, and give him his medicine as soon as he wakes up."

    show yuri worry2 at p5_4
    voice audio.yuri_v_ohdear1
    yu "Poor boy must’ve caught a cold while staying the night in the forest… I just hope he’s not sick for too long…"

    show aiden2 talking4 at p5_5
    voice audio.aiden_v_compassion2a
    a "Well, he’ll be fine. He just needs to rest, take his meds, and avoid any kind of stress!"

    show yuri talking2 at p5_4
    voice audio.yuri_v_conjunction5a
    yu "With that in mind, maybe you guys shouldn’t tell him what’s going on with Dad right now, alright?"

    show yuri talking3 at p5_4
    voice audio.yuri_v_thinking2
    yu "There’s no need for him to worry about that yet, after all."

    show hiro angry4 at p5_1
    voice audio.hiro_v_angry3
    hi "Grr… This is all Wolfboy’s fault! If he hadn’t run away, Keitaro wouldn’t have followed him!"

    show hiro angry6 at p5_1
    voice audio.hiro_v_hmph2
    hi "I shouldn’t have let Keitaro out of my sight! I knew he would do something like this! "

    show yuri talking5 at p5_4
    voice audio.yuri_v_compassion3a
    yu "Now, now… I know Keitaro here was just worried about his friend. So please, let’s not point fingers, alright? It might just do more harm to Keitaro."

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p5_3
    show hunter talking1 at p5_3
    voice audio.hunter_v_agree1a
    hu "Ms. Yuri is right, Hiro… Maybe we should focus on making Keitaro feel better…"

    show hunter talking2 at p5_3
    voice audio.hunter_v_confident1
    hu "When he wakes up, we’ll be able to find out what really happened."

    show hiro angry3 at p5_1
    voice audio.hiro_v_hmph2
    hi "Hmph, fine! But I don’t want that stupid Wolfboy going anywhere near Keitaro! He brings trouble wherever he goes!"

    show hunter worry2 at p5_3
    hu "..."

    show aiden2 talking3 at p5_5
    voice audio.aiden_v_conjunction1b
    a "Anyway, you guys just keep replacing the towels on his forehead, alright? That should be able to regulate his temperature for the time being."

    show aiden2 talking1 at p5_5
    a "I’ll prepare something for Keitaro to nibble on as soon as he wakes up. See ya!"

    hide aiden2_camp
    hide aiden2 talking1
    with dissolve

    show yuri talking2 at p5_4
    voice audio.yuri_v_conjunction5d2
    yu "I should also go and catch up with my dad to try and keep him calm while he talks with Yoshi and Yoichi…"

    voice audio.yuri_v_goro9b
    yu "We’ll leave Keitaro in your hands, alright boys? Please inform us immediately if something happens."

    show natsumi talking4 at p5_2
    voice audio.natsumi_v_agree1a
    n "Affirmative, Ms. Yuri! We’ll take things from here."

    show yuri wink1 at p5_4
    voice audio.yuri_v_goodbye1
    yu "Good. And remember: absolutely no stress on Keitaro, alright?"

    show hiro talking1 at p5_1
    voice audio.hiro_v_agree3f
    hi "Right…"

    hide yuri_camp
    hide yuri wink1
    with dissolve

    show hiro_camp at left
    show hiro angry4 at left
    show natsumi_camp at center
    show natsumi sad1 at center
    show hunter_camp at right
    show hunter sad1 at right
    with move

    voice audio.hiro_v_angry3
    hi "Grrrr… "

    show hunter worry2 at right
    voice audio.hunter_v_worry4c4
    hu "Hiro… I know you’re still angry, but you have to calm down…"

    show hiro angry1 at left
    voice audio.hiro_v_hmph2
    hi "This wouldn’t have happened if Yoichi just shut himself up for once instead of throwing a tantrum in front of Sir Goro like that!"

    show natsumi sigh1 at center
    voice audio.natsumi_v_sigh3
    n "I’m upset that Yoichi made this situation worse too, Hiro…"

    show natsumi worry3 at center
    voice audio.natsumi_v_unsure1
    n "He could have at least made Keitaro come back instead of forcing him to stay with him out there…"
    n "He should know that Keitaro isn’t as unruly as him…"

    show hiro angry5 at left
    voice audio.hiro_v_agree4e
    hi "I know, right?! That’s why I’m so mad!"

    show hunter confused3 at right
    voice audio.hunter_v_thinking2
    hu "Didn’t we talk about this, guys? We haven’t even talked to Keitaro or Yoichi yet about what happened…"

    show hunter talking3 at right
    voice audio.hunter_v_conjunction2b
    hu "There’s still the slight possibility that Yoichi was only doing it to protect Keitaro."

    show hiro angry6 at left
    voice audio.hiro_v_hmph1
    hi "Hmph! Well, I’ve given him enough chances! I’m not changing my mind anymore! "

    k "…Hnn."

    show natsumi annoyed1 at center
    voice audio.natsumi_v_thinking3c
    n "I think we should keep it down, guys… I know we’re all upset and confused but we shouldn’t be arguing like this, especially in front of Keitaro…"

    show hiro annoyed3 at left
    voice audio.hiro_v_hmph2
    hi "Hmph. I’ll go get more towels then."

    hide hiro_camp
    hide hiro annoyed3
    with dissolve

    show natsumi_camp at left2
    show natsumi annoyed1 at left2
    show hunter_camp at right2
    show hunter talking3 at right2
    with move

    hide hunter_camp
    hide hunter talking3
    show hunter2_camp at right2
    show hunter2 sad1 at right2
    hu "..."

    hide natsumi_camp
    hide natsumi annoyed1
    show natsumi2_camp at left2
    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh2
    n "*sigh* I wonder how long this will last…"

    show natsumi2 worry3 at left2
    n "I hope everything goes back to the way it used to be…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music where_am_i loop

    show goro_camp at left
    show goro sigh1 at left
    show yoichi2_camp at center
    show yoichi2 sad1 at center
    show yoshinori_camp at right
    show yoshinori sad4 at right
    voice audio.goro_v_sigh3
    g "*sigh*"

    yo "..."

    show yoichi2 sad4 at center
    yi "..."

    show goro talking8 at left
    voice audio.goro_v_thinking2a
    g "Since it seems you don’t understand how serious the situation is, let me point this out again, boy."

    show goro talking9 at left
    voice audio.goro_v_thinking1a
    g "You made fun of your supervisors with that photograph, and you kept a dangerous animal near the campsite."

    hide goro_camp
    hide goro talking9
    show goro2_camp at left
    show goro2 angry2 at left
    g "This led to said animal almost attacking me! Then you ran away and brought one of your fellow scouts into your delinquency."

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_sigh2
    yi "I already know all of that, alright?! What else do you want from me?! "

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at center
    show yoichi angry1 at center
    voice audio.yoichi_v_rush1
    yi "If you want to expel me, just do it already! I was fine by myself before anyways."

    show goro2 angry5 at left
    voice audio.goro_v_insult3a
    g "You obviously haven’t learned a thing! You refuse to acknowledge any figure of authority, even now!"
    g "I want you to take responsibility for your actions!"

    show goro2 angry3 at left
    voice audio.goro_v_insult4b
    g "And to think that, after all of this, you still have the nerve to talk back to me! I haven’t heard you sincerely apologize even once!"

    show goro2 angry2 at left
    voice audio.goro_v_angry2c
    g "I’m trying to be reasonable with you, boy, but you’re severely testing my patience. "

    show yoshinori sad1 at right
    voice audio.yoshinori_v_yoichi1
    yo "Y-Yoichi, please just listen to Sir Goro… There's no need to keep arguing with him..."

    show yoichi angry6 at center
    voice audio.yoichi_v_unsure1
    yi "Why should I?! Neither of you have even bothered to hear me out, so why should I do the same for the two of you?!"

    show yoichi angry1 at center
    voice audio.yoichi_v_angry4
    yi "Neither of you even knows the whole story! "

    show goro2 angry5 at left
    voice audio.goro_v_annoyed1a
    g "Regardless of your reasoning, your behavior is unacceptable!"
    g "You’re leaving me no choice but to expel you and your friend from this camp. "

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 annoyed2 at center
    voice audio.yoichi_v_annoyed2
    yi "Tch…!"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    with dissolve

    show goro2_camp at left2
    show goro2 angry5 at left2
    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    with move

    voice audio.yoshinori_v_goro7
    yo "P-Please, sir. Don't make a rash decision based on Yoichi's reactions right now... I'm sure he's just exhausted... Let me at least try to clear things up with him—"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at left2
    show goro talking8 at left2
    voice audio.goro_v_disagree1a
    g "No need. "

    show goro annoyed2 at left2
    g "Keep a close eye on that boy. I cannot afford him doing anything reckless again."

    show yoshinori sigh3 at right2
    voice audio.yoshinori_v_agree5c
    yo "Y-Yes, sir…"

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
    play bgsound birds loop
    play music winter_wolf_slow loop

    play sound treepunch
    show yoichi_camp at center
    show yoichi angry1 at center
    voice audio.yoichi_v_angry1
    yi "Damn it! " with vpunch

    show yoichi_camp at left2
    show yoichi angry1 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    with dissolve

    voice audio.yoshinori_v_yoichi4
    yo "I thought I’d find you here, Yoichi…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at left2
    show yoichi2 talking5 at left2
    voice audio.yoichi_v_annoyed5a2
    yi "Why are you following me? Leave me alone."

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_compassion3a
    yo "I just wanted to check up on you… make sure everything’s alright…"

    hide yoichi2_camp
    hide yoichi2 talking5
    show yoichi_camp at left2
    show yoichi annoyed4 at left2
    voice audio.yoichi_v_confused1
    yi "Does everything look fucking alright to you?"

    show yoshinori sad6 at right2
    voice audio.yoshinori_v_worry3a2
    yo "P-Please calm down, Yoichi… I’m on your side."

    show yoichi angry1 at left2
    voice audio.yoichi_v_insult6a1
    yi "Bullshit! How can you say you’re on my side when you haven’t even tried to defend me once?!" with vpunch

    show yoichi angry6 at left2
    voice audio.yoichi_v_annoyed2
    yi "You did nothing for me back at the beach, and you’re doing nothing for me now!"
    yi "You’re supposed to know how important Yuki is to me! "

    show yoichi sad2 at left2
    voice audio.yoichi_v_unimpressed6
    yi "You know the only reason I talked back to that old geezer was to protect her!"
    yi "Instead you scared her away, which is exactly why I had to go after her! "

    show yoshinori sad4 at right2
    yo "..."

    show yoichi angry5 at left2
    voice audio.yoichi_v_grr3
    yi "And you thought that keeping Yuki away from me was enough to make me miserable."
    yi "Now, you’re letting that old fuck expel the one person who actually cares about me!"

    show yoichi worry2 at left2
    voice audio.yoichi_v_keitaro13
    yi "K-Keitaro… He… He came looking for me…"

    show yoichi sad1 at left2

    yi "Even after I pushed him away so many times, he still insisted on staying with me to help find Yuki…"

    show yoichi sad2 at left2
    voice audio.yoichi_v_sad2
    yi "And when he got sick… I knew we had to come back to camp. I didn’t want Keitaro getting hurt because of me… "

    show yoichi angry1 at left2

    yi "He cares about me and this whole damn place! "

    show yoichi angry2 at left2
    voice audio.yoichi_v_annoyed5a2
    yi "But I’m sure you know that, don’t you? Didn’t he help you too, after all?!"

    hide yoshinori_camp
    hide yoshinori sad4
    show yoshinori2_camp at right2
    show yoshinori2 worry2 at right2
    voice audio.yoshinori_v_agree1a
    yo "I-I understand, Yoichi… but I can’t just argue with Sir Goro nonstop. I have to try and reason with him! "

    hide yoshinori2_camp
    hide yoshinori2 worry2
    show yoshinori_camp at right2
    show yoshinori sad2 at right2
    yo "Please be patient while I try to talk to Sir Goro about it. "

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at left2
    show yoichi2 annoyed2 at left2
    voice audio.yoichi_v_annoyed2
    yi "Tch! Seems like you’re just gonna keep kissing that old man’s ass. "

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_whatever1
    yi "Whatever! I should’ve known better than to expect anything from you anyway."

    hide yoichi2_camp
    hide yoichi2 sad1
    with dissolve

    show yoshinori sad1 at right2
    yo "..."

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

    show yoichi_camp at center
    show yoichi angry2 at center
    voice audio.yoichi_v_apology3
    yi "That stupid scoutmaster! What the hell does he mean he’s on my side?! He hasn’t done a damn thing to help me or Keitaro with that bullshit photo fiasco!"

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at center
    show yoichi2 sigh1 at center
    voice audio.yoichi_v_sigh1
    yi "*sigh*"

    show yoichi2_camp at left2
    show yoichi2 sigh1 at left2
    with move

    show yuri_camp at right2
    show yuri talking2 at right2
    with dissolve

    voice audio.yuri_v_yoichi1
    yu "Oh, Mr. Yukimura!"

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_what2
    yi "What? Are you gonna yell at me too?"

    show yuri worry3 at right2
    voice audio.yuri_v_sad2a
    yu "Aww… You’ve probably been yelled at enough by my father already today. So, no need for me to add to that!"

    show yoichi2 annoyed2 at left2
    yi "..."

    show yuri talking1 at right2
    voice audio.yuri_v_conjunction5b
    yu "You know, you gave us quite the scare when you ran off yesterday. Yoshi was so worried about you. "

    show yoichi2 annoyed1 at left2
    voice audio.yoichi_v_yeah1
    yi "Yeah, bet he was."

    show yuri talking3 at right2
    voice audio.yuri_v_thinking1
    yu "I just hope you aren’t being too hard on him… He does care about you, you know…"

    show yoichi2 angry2 at left2
    voice audio.yoichi_v_apology1
    yi "Tch! If he cared at all about me, then why didn’t he stand up for me?!"

    show yuri thinking1 at right2
    voice audio.yuri_v_conjunction5a
    yu "There’s a time and a place for everything. If Yoshi argued with my dad while he was angry, what do you think would happen?"

    show yoichi2 shy1 at left2
    yi "..."

    show yoichi2 annoyed4 at left2
    voice audio.yoichi_v_goodbye1
    yi "I’m gonna go and check up on Keitaro."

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
    play bgsound birds loop

    show yoichi_camp at p5_1
    show yoichi annoyed3 at p5_1
    show hiro_camp at p5_2
    show hiro angry5 at p5_2
    show hunter_camp at p5_3
    show hunter surprised3 at p5_3
    show natsumi_camp at p5_4
    show natsumi surprised1 at p5_4
    show keitaro2_sleep_blush1 at p5_5
    show keitaro2 tired3 at p5_5
    voice audio.hiro_v_ugh2
    hi "Wow, you’ve got some nerve coming here!"

    show yoichi worry2 at p5_1
    voice audio.yoichi_v_what1
    yi "I just want to see Keitaro. How is he?"

    voice audio.hiro_v_disagree1
    hi "No! Not another step!"

    show yoichi annoyed1 at p5_1
    voice audio.yoichi_v_grr1
    yi "I told you, I just want to check up on him! I’m not here to pick a fight with you!"

    show hiro angry4 at p5_2
    voice audio.hiro_v_ugh2
    hi "I said stay away from him! I don’t want you anywhere near Keitaro!"

    show hiro angry6 at p5_2
    voice audio.hiro_v_hmph2
    hi "None of this would’ve happened if it weren’t for you!"

    show natsumi worry3 at p5_4
    voice audio.natsumi_v_angry2b
    n "G-Guys! P-Please, don’t argue in front of Keitaro… Sir Aiden clearly said to avoid stressing him out!"

    show hunter worry2 at p5_3
    voice audio.hunter_v_confident1
    hu "And I’m sure the last thing he wants to see right now is you two arguing…"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hmph2
    hi "Hmph. Let’s take this outside then."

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
    play bgsound birds loop
    play music winter_wolf_slow loop

    show yoichi_camp at p4_1
    show yoichi angry6 at p4_1
    show hiro_camp at p4_2
    show hiro angry6 at p4_2
    show natsumi_camp at p4_3
    show natsumi sad1 at p4_3
    show hunter_camp at p4_4
    show hunter sad1 at p4_4
    voice audio.yoichi_vsy5_line1
    yi "Why are you so freaking mad, Torch-head? I didn’t do anything to you!"

    show hiro angry5 at p4_2
    voice audio.hiro_vsy5_line1
    hi "Of course, you did! Like I said, none of this would have happened if it weren’t for you! If you just stayed quiet, none of us would have gotten into this mess!"

    show hiro angry2 at p4_2
    voice audio.hiro_vsy5_line2
    hi "And then you made Keitaro come after you into the woods! He got sick because of you!"

    show hiro angry3 at p4_2
    voice audio.hiro_vsy5_line3
    hi "I can’t believe that after everything he’s done for you, you’d hurt him like that! What is wrong with you?!"

    show yoichi angry1 at p4_1
    voice audio.yoichi_vsy5_line2
    yi "I wasn’t trying to hurt him! Why would I want that?!"

    show hiro angry4 at p4_2
    voice audio.hiro_vsy5_line4
    hi "Well, whether you wanted to or not, you did. On top of that, he’s going to get expelled now! And it’s all because of you!"

    show natsumi worry3 at p4_3
    voice audio.natsumi_vsy5_line1
    n "G-Guys… please stop fighting like this… "

    show yoichi angry1 at p4_1
    voice audio.yoichi_vsy5_line3
    yi "I’m not the one who’s screaming my head off here! Tell that to Torch-head!"

    show yoichi sigh2 at p4_1
    voice audio.yoichi_vsy5_line4
    yi "I’m just worried about Keitaro, and all he can do is yell at me for no reason!"

    show hiro angry5 at p4_2
    voice audio.hiro_vsy5_line5
    hi "WHAT DO YOU MEAN, FOR NO REASON?! " with vpunch

    show natsumi angry2 at p4_3
    voice audio.natsumi_vsy5_line2
    n "Enough!"

    show natsumi angry4 at p4_3
    voice audio.natsumi_vsy5_line3
    n "Keitaro is fine, Yoichi. So, please leave us alone for now."

    hide yoichi_camp
    hide yoichi sigh2
    show yoichi2_camp at p4_1
    show yoichi2 shy3 at p4_1
    yi "..."

    show natsumi sigh1 at p4_3
    voice audio.natsumi_vsy5_line4
    n "We can’t figure anything out while you two are both like this, so let’s take some time to cool off."

    show natsumi talking4 at p4_3
    voice audio.natsumi_vsy5_line5
    n "Especially you, Hiro… Come on, let’s go back and watch over Keitaro."

    show hiro angry5 at p4_2
    voice audio.hiro_vsy5_line6
    hi "Hmph!"

    hide hiro_camp
    hide hiro angry5
    hide natsumi_camp
    hide natsumi talking4
    with dissolve

    hide hunter_camp
    hide hunter sigh1
    show hunter2_camp at p4_4
    show hunter2 worry1 at p4_4
    voice audio.hunter_v_apology5
    voice audio.hunter_vsy5_line1
    hu "I-I’m really sorry, Yoichi…"

    hide hunter2_camp
    hide hunter2 worry1
    with dissolve

    show yoichi2 annoyed2 at p4_1
    yi "..."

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
    play bgsound birds loop
    play music summer_beetle_slow loop

    show hiro_camp at left
    show hiro angry4 at left
    show natsumi_camp at center
    show natsumi sad1 at center
    show hunter_camp at right
    show hunter sad1 at right
    voice audio.hiro_v_ugh2
    hi "Ugh! He seriously thinks I have no reason to be mad?! What the hell is wrong with him?! "

    show hiro angry5 at left
    voice audio.hiro_v_hmph2
    hi "I bet he came here to take Keitaro away again! Isn’t it enough that he already got him sick?!"

    show hunter talking2 at right
    voice audio.hunter_v_well1
    hu "Y-Yoichi did say he was worried about Keitaro…"

    show hiro angry3 at left
    voice audio.hiro_v_panic3
    hi "Come on, Hunter! You can’t seriously believe him!"

    show hunter worry2 at right
    voice audio.hunter_v_doubt2
    hu "But he came here knowing you would yell at him, just to check on Keitaro."

    show hunter sad2 at right
    hu "You may not be thinking straight about this whole situation, Hiro…"

    show hiro angry1 at left
    voice audio.hiro_v_doubt1
    hi "Are you for real?! I think I’m the only one who’s thinking straight here!"

    show hiro_camp at p4_1
    show hiro surprised1 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show hunter_camp at p4_3
    show hunter surprised1 at p4_3
    with move

    show keitaro2_sleep_blush1 at p4_4
    show keitaro2 shy1 at p4_4
    with dissolve


    k "G-Guys…?"

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_keitaro1
    n "Ah…! K-Keitaro! "

    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    show natsumi_camp at p4_1
    show natsumi talking2 at p4_1
    show hunter_camp at p4_2
    show hunter surprised1 at p4_2
    with move

    voice audio.hiro_v_surprised1a
    hi "Y-You’re awake! "

    show keitaro2 confused2 at p4_4

    k "W-What… happened…?"

    show hiro talking1 at p4_3
    voice audio.hiro_v_well2
    hi "Y-You got sick. A-And we’re here to take care of you."

    show keitaro2 confused3 at p4_4
    voice audio.keitaro_v_thinking5a
    k "W-Where’s Yoichi? I thought I heard his voice a while ago…"

    show hiro annoyed4 at p4_3

    hi "He’s outside. I don’t think you should hang around him anymore, though!"

    show keitaro2 confused1 at p4_4
    voice audio.keitaro_v_surprised2
    k "E-Eh? Why not…?"

    show hiro angry3 at p4_3
    voice audio.hiro_v_well1
    hi "W-Well… It should be obvious by now that he’s nothing but trouble when he’s around you! That’s one reason!"

    hide keitaro2_sleep_blush1
    hide keitaro2 confused1
    show keitaro_sleep_blush1 at p4_4
    show keitaro worry1 at p4_4
    voice audio.keitaro_v_hiro7
    k "Hiro… You don’t understand… Yoichi really didn’t mean to do anything wrong…"

    show keitaro worry3 at p4_4
    k "Believe it or not, he only talked back to Sir Goro because he didn’t want the blame to go all to me… "

    show keitaro sigh2 at p4_4
    voice audio.keitaro_v_sigh4
    k "He was just… trying to protect me…"

    show hiro angry1 at p4_3

    hi "E-Even still! It doesn’t change the fact that he kidnapped you and kept you outside for a whole night!"

    show keitaro angry1 at p4_4
    voice audio.keitaro_v_denial4
    k "N-No, Hiro… I was the one who went after Yoichi… I wanted to help him find his dog…"

    show keitaro sigh3 at p4_4
    voice audio.keitaro_v_sigh4
    k "Yoichi kept pushing me to go back with you guys, but I insisted on staying until we found her…"

    show keitaro worry1 at p4_4
    k "I know I broke our promise, but Yoichi needed someone to help him back then… I couldn’t just leave him… "

    show hiro angry1 at p4_3
    voice audio.hiro_v_ugh2
    hi "That’s exactly what I’m talking about, though! You did all these reckless things because of him! He’s why you’re sick right now!"

    show natsumi confused2 at p4_1
    voice audio.natsumi_v_wait3
    n "W-Wait, Hiro... Yoichi came to us himself earlier today with Keitaro in his arms, knowing that he would be scolded and yelled at."

    show natsumi talking3 at p4_1
    voice audio.natsumi_v_thinking1
    n "Even as we were talking earlier, he was actually trying to reason with you. Without getting angry..."

    show hunter talking1 at p4_2
    voice audio.hunter_v_conjunction2c
    hu "Also, he knew he wouldn’t be able to take care of Keitaro himself, so he brought him back here. "

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p4_3
    show hiro2 confused2 at p4_3
    hi "..."

    show hunter talking2 at p4_2
    voice audio.hunter_v_request1
    hu "L-Let’s not talk about this right now… We need to make sure Keitaro isn’t stressed out, after all."

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_agree3a
    n "R-Right… Keitaro, you need to take your medication. Sir Aiden told us to give this to you as soon as you woke up."

    show keitaro confused2 at p4_4
    voice audio.keitaro_v_agree5b
    k "A-Ahh… Alright… "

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

    show goro_camp at right
    show goro normal1 at right
    show yoshinori_camp at left
    show yoshinori talking2 at left
    voice audio.yoshinori_vsy6_line1
    yo "E-Excuse me, sir…"

    voice audio.goro_vsy6_line1
    g "What do you want, Yoshinori…?"

    voice audio.yoshinori_vsy6_line2
    yo "I… I wanted to talk about what happened a while ago, sir…"

    voice audio.yoshinori_vsy6_line3
    yo "I was wondering if you could reconsider Yoichi’s expulsion…"

    play music where_am_i loop
    voice audio.goro_vsy6_line2
    g "What?! You can’t be serious… Didn’t you see how he spoke to me earlier?!"

    voice audio.goro_vsy6_line3
    g "It was of the utmost insubordination! That’s not to mention the mischief he pulled back at the beach!"

    voice audio.yoshinori_vsy6_line4
    yo "S-Sir, if I may… the reason he left the beach was to go after his dog…"

    voice audio.yoshinori_vsy6_line5
    yo "More importantly, I want to point out that it was I who was responsible for letting Yoichi keep his dog around…"

    voice audio.yoshinori_vsy6_line6
    yo "You already know what that dog means to him, sir! Which is also why I couldn’t get rid of her after last year’s incident!"

    voice audio.goro_vsy6_line4
    g "What did you just say?! "

    voice audio.goro_vsy6_line5
    g "Just a few hours ago you were silent, and now you’re trying to take the blame for him? What’s gotten into you?!"

    voice audio.yoshinori_vsy6_line7
    yo "I shouldn’t have stayed silent then, sir. I’ve known Yoichi longer than anyone else here."

    voice audio.yoshinori_vsy6_line8
    yo "I was responsible for taking him in, so I want to take responsibility for what he has done."

    voice audio.yoshinori_vsy6_line9
    yo "I just don’t think that… expelling the boy is the right answer! I mean, you’re fully aware of his past too, aren’t you…?"

    voice audio.goro_vsy6_line6
    g "A man has his limits, Yoshinori. This is not some adoption agency. You can’t just accept his behavior because he has nowhere else to go!"

    voice audio.yoshinori_vsy6_line10
    yo "I-If you could just give him one last chance…"

    voice audio.goro_vsy6_line7
    g "Why are you letting him off the hook like that?! He deserves to be disciplined!"

    voice audio.goro_vsy6_line8
    g "I haven’t heard you reprimand him even once!"

    hide yoshinori2_camp
    hide yoshinori2 worry1
    show yoshinori_camp at left
    show yoshinori sad3 at left
    yo "..."

    hide goro_camp
    hide goro normal1
    show goro2_camp at right
    show goro2 angry1 at right
    voice audio.goro_vsh5_line10
    g "I made you a scoutmaster so that you could be like me! Not so that you could go soft and forget what it means to discipline ill-mannered scouts!"

    hide yoshinori_camp
    hide yoshinori sad3
    show yoshinori2_camp at left
    show yoshinori2 angry2 at left
    voice audio.yoshinori_vsh5_line6
    yo "I did try to be like you, sir! But did you already forget what happened?!"

    show yoshinori2 angry4 at left
    voice audio.yoshinori_vsh5_line7
    yo "All of the scouts stopped respecting me… because of the way YOU ordered me to act!"
    voice audio.yoshinori_vsh5_line8
    yo "That’s what made most of them leave in the first place!"

    show yoshinori2 angry3 at left
    voice audio.yoshinori_vsh5_line10
    yo "I’ve always looked up to you, sir. I had always thought that you were someone I should aspire to be like."
    voice audio.yoshinori_vsh5_line11
    yo "But when I look at you now… it’s you who’s changed for the worse, sir. "

    show goro2 angry5 at right
    voice audio.goro_vsh5_line11
    g "Don’t you raise your voice at me!"

    hide yoshinori2_camp
    hide yoshinori2 angry3
    show yoshinori_camp at left
    show yoshinori sad2 at left
    voice audio.yoshinori_vsh5_line14
    yo "I’m sorry, sir. But I can’t just sit idly by… I promised myself I’d bring back the Camp Buddy you built."
    voice audio.yoshinori_vsh5_line15
    yo "The Camp Buddy that I grew up with! The one I dreamed of working at!"

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at left
    show yoshinori2 angry1 at left
    voice audio.yoshinori_vsh5_line16
    yo "That’s the whole reason I became a scoutmaster in the first place!"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at right
    show goro angry7 at right
    g "..."

    hide yoshinori2_camp
    hide yoshinori2 angry1
    show yoshinori_camp at left
    show yoshinori talking5 at left
    voice audio.yoshinori_vsh5_line17
    yo "Respect is something you earn. Fear is something you force."
    voice audio.yoshinori_vsh5_line18
    yo "The scouts don’t respect you, sir. They’re terrified of you. "

    show yoshinori talking6 at left
    voice audio.yoshinori_vsh5_line19
    yo "I thought a buddy was always supposed to show a bright smile on his face…"
    voice audio.yoshinori_vsh5_line20
    yo "I can’t believe those words came from someone who now can’t do anything but frown at every little bad thing that happens!"

    show yoshinori talking5 at left
    voice audio.yoshinori_vsh5_line21
    yo "What happened to you, sir…? Have you really given up on yourself?"
    voice audio.yoshinori_vsh5_line22
    yo "You used to tell me that this place is what gave you happiness…"

    show yoshinori sad2 at left
    voice audio.yoshinori_vsh5_line23
    yo "But why can’t I feel that at all from you anymore..?"
    yo "..."

    show yoshinori sigh3 at left
    voice audio.yoshinori_vsy6_line11
    yo "I-I’m sorry, sir… I’ll take my leave now."

    hide yoshinori_camp
    hide yoshinori sigh3
    with dissolve

    show goro angry4 at right
    g "..."

    show yuri_camp at left
    show yuri worry2 at left
    with dissolve

    voice audio.yuri_v_goro2
    yu "He’s right, you know…"

    hide goro_camp
    hide goro sigh1
    show goro2_camp at right
    show goro2 surprised1 at right
    voice audio.goro_v_yuri3
    g "Y-Yuri, w-when did you…?"

    show yuri sad2 at left
    voice audio.yuri_v_thinking2
    yu "I heard everything, Dad…"

    hide goro2_camp
    hide goro2 surprised1
    show goro_camp at right
    show goro angry7 at right
    g "..."

    show yuri worry4 at left
    voice audio.yuri_v_sigh1
    yu "Didn’t we talk about this already…?"

    show yuri worry1 at left
    yu "I thought you said you’d try to listen and understand this situation better… Isn’t that why you went out on the search?"

    hide goro_camp
    hide goro angry7
    show goro2_camp at right
    show goro2 angry2 at right
    voice audio.goro_v_yuri5
    g "I’ve tried to be patient with them, Yuri!"

    show goro2 angry8 at right

    g "I just don’t understand why Yoshinori defends that boy so much!"

    show yuri angry1 at left
    voice audio.yuri_v_conjunction5b
    yu "Well… You know Mr. Yukimura has been at camp for quite a long time…"

    show yuri angry5 at left

    yu "At first, I couldn’t really understand why Yoshi always let him off the hook… "

    show yuri angry6 at left
    voice audio.yuri_v_thinking1
    yu "But when he told me about what happened to him, why Yoichi was here, I suddenly understood why he treated him that way… "

    show yuri worry4 at left
    yu "Yoshi is fully aware of Yoichi’s past… He tries his best to be someone Yoichi can look up to…"

    show goro2 talking8 at right
    voice audio.goro_v_disagree1d
    g "I’m well aware of Yoshinori’s intentions with that boy… But we can’t just allow him to break the rules!"

    show yuri talking3 at left
    voice audio.yuri_v_conjunction5c2
    yu "Sometimes, rules are meant to be broken. I’m sure you’re fully aware of what I mean."

    show goro2 angry1 at right
    g "..."

    show yuri worry2 at left
    voice audio.yuri_v_goro4b
    yu "You should at least try to talk to Mr. Yukimura himself, Dad. "

    show yuri thinking1 at left
    yu "Approach him calmly and with an open ear. Then maybe you’ll see what Yoshi sees in him."

    hide goro2_camp
    hide goro2 angry1
    show goro_camp at right
    show goro annoyed3 at right
    g "*mumbles*"

    show yuri compassion1 at left
    voice audio.yuri_v_request2
    yu "Come on, it’s not that hard. Just do what you did for us when you were a scoutmaster."

    show yuri talking1 at left

    yu "That’s why Yoshi looked up to you in the first place. You saw through him like no one else did."

    show goro sigh2 at right
    voice audio.goro_v_sigh3
    g "That was such a long time ago… I’m not getting any younger, Yuri."

    show yuri laugh2 at left
    voice audio.yuri_v_giggle1
    yu "But it’s like you always say - you’re not that old, right?"

    show goro worry1 at right
    g "..."

    show goro sigh2 at right
    voice audio.goro_v_agree3a
    g "Very well. I’ll try and speak with Mr. Yukimura myself."

    show goro_camp at p8_8
    show goro sigh2 at p8_8
    with move

    show yuri playful1 at left
    voice audio.yuri_v_insult3
    yu "Ah, ah, ah~ Aren’t you forgetting something?"

    show goro surprised6 at p8_8
    g "..."

    show goro sigh1 at p8_8
    voice audio.goro_v_sigh3
    g "*sigh* Thank you, dear."

    show yuri grin2 at left
    voice audio.yuri_v_conjunction5d2
    yu "That wasn’t too hard now, was it?"

    hide goro_camp
    hide goro sigh1
    with dissolve

    show yuri laugh1 at left
    voice audio.yuri_v_giggle2
    yu "Teehee~"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_forestsunset with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop
    play bgsound sfxloop_forest loop

    show yoichi2_camp at left2
    show yoichi2 sad5 at left2
    show yuki_normal at right2
    show yuki normal at right2
    voice audio.yoichi_v_conjunction1d
    yi "I guess it’s just you and me now, Yuki…"
    yi "Everyone’s against us… Even my friends…"

    show yoichi2 sigh1 at left2
    voice audio.yoichi_v_sigh2
    yi "We got ourselves into a real mess this time, huh?"

    show yuki whimper at right2
    voice audio.yuki_v_whimper2
    y "*whimper*"

    show yoichi2 worry2 at left2
    voice audio.yoichi_v_annoyed2
    yi "And now I’m getting expelled, so I guess everything’s going back to the way it was before…"

    show yoichi2 angry3 at left2
    voice audio.yoichi_v_conjunction1a2
    yi "Well, it’s not like we can’t survive out there. The two of us were doing just fine back then, right?"

    show yuki normal at right2
    voice audio.yuki_v_bark3
    y "*bark*"

    show yoichi2 sigh1 at left2
    voice audio.yoichi_v_sigh1
    yi "But I can’t help but think about Keitaro… He got into a lot of trouble because of us…"

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at left2
    show yoichi angry3 at left2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… This is all your fault, Yuki. Why did you attack the old man? You know I can handle myself."

    show yoichi angry2 at left2
    yi "They could’ve just blamed me instead of Keitaro. Everyone knows I’m a delinquent anyway, so it’s nothing new to me."

    show yuki whimper at right2
    voice audio.yuki_v_whimper1
    y "*whimpers*"

    show yoichi playful1 at left2
    voice audio.yoichi_v_nyeh1a1
    yi "But no, you really had to run away and make me worry, you pesky little fleabag!"

    show yuki_normal at center
    show yuki happy at center
    with move

    voice audio.yuki_v_bark2
    y "*bark* *lick*"

    show yoichi laugh1 at left2
    voice audio.yoichi_v_happy1
    yi "Hahaha! Stop it, you! "

    show yoichi_camp at center
    show yoichi surprised1 at center
    show yuki_normal at right
    show yuki normal at right
    with move

    show goro_camp at left
    show goro talking2 at left
    with dissolve

    voice audio.goro_v_ignored1
    g "Ahem."

    voice audio.yoichi_v_doubt2
    yi "W-What the…? W-When did you…?"

    show yoichi angry1 at center
    voice audio.yoichi_v_goro1b
    yi "S-Stay back! If you’re here to take Yuki away, you’re gonna have to go through me first!"

    show yuki angry at right
    voice audio.yuki_v_growl1
    y "*growls*"

    show goro talking2 at left
    voice audio.goro_v_hey1a
    g "Settle down. I’m not here to argue with you or take your dog away."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 angry3 at center
    voice audio.yoichi_v_confused1
    yi "…What do you want from us then?"

    show goro confused3 at left
    voice audio.goro_v_question3
    g "Was that all true? What you said a while ago?"

    show yoichi2 worry1 at center
    voice audio.yoichi_v_doubt1
    yi "W-Wha— You were spying on us?! Are you some kinda stalker or something?!"

    show goro confused2 at left
    voice audio.goro_v_rush1b
    g "J-Just answer my question, boy."

    show yoichi2 angry3 at center
    voice audio.yoichi_v_annoyed2
    yi "Pervert."

    show goro annoyed2 at left
    voice audio.goro_v_sigh3
    g "Ugh… You’re giving me a headache…"

    show goro sigh2 at left
    voice audio.goro_v_thinking2a
    g "I guess there’s no point asking you whether what you said before was true or not."

    show goro sigh1 at left

    g "I don’t see any reason why you would lie about that to your dog, anyway."

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_apology3
    yi "If you came here just to remind me I’m expelled, then I’d be happy to leave."

    show goro angry8 at left
    voice audio.goro_v_angry2b
    g "I’m serious, boy. I’m already losing my patience with you again."

    show goro talking1 at left
    voice audio.goro_v_hey1a
    g "Cooperate with me, and I’ll be on my way."

    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_sigh2
    yi "Ugh…. Fine."

    show goro talking8 at left
    voice audio.goro_v_conjunction4b
    g "Yoshinori mentioned that he was the one responsible for letting you keep that animal."

    show goro talking2 at left
    voice audio.goro_v_conjunction3a
    g "He also explained how much that dog means to you. It explains why you ran off looking for her at the beach like you did."
    g "And judging from what I just heard, your actions back at the beach were just to cover for your friend."

    show yoichi2 angry3 at center
    voice audio.yoichi_v_unsure1
    yi "That's what I've been trying to tell you, but you didn't listen-"

    hide goro_camp
    hide goro talking2
    show goro2_camp at left
    show goro2 angry8 at left
    voice audio.goro_v_conjunction2a
    g "It could’ve been resolved much earlier if you had just kept your aggressive attitude under control!"

    show yoichi2 confused3 at center
    voice audio.yoichi_v_soo1a
    yi "But now that you’ve got it all figured out, what do you want me to do?"

    show goro2 sigh2 at left
    voice audio.goro_v_sigh3
    g "*sigh* "

    show goro2 angry7 at left
    g "I have to accept that your rash actions were your own form of altruism."

    show yoichi2 angry1 at center
    voice audio.yoichi_v_whatusay1
    yi "What are you saying? I don’t understand all those big words, you know."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at left
    show goro shy5 at left

    g "N-Nevermind..."

    show goro talking9 at left
    voice audio.goro_v_conjunction1b
    g "In short, I’m reconsidering your expulsion."

    show yoichi2 confused2 at center
    yi "...!"

    show goro annoyed2 at left
    voice audio.goro_v_conjunction3b
    g "Also, I’m officially allowing you to keep your dog here under the condition that she stays just outside of camp grounds."

    show goro confused3 at left
    g "I do need you to give me your word that she will not be a danger to your fellow campers and that you will keep her under control at all times."

    show goro talking8 at left
    voice audio.goro_v_conjunction4a
    g "If you don’t meet these conditions, I’ll have no choice but to relocate her to a place where she won’t be a threat to anyone."

    show yoichi2 confused3 at center
    voice audio.yoichi_v_confused1
    yi "W-What’s gotten into you…?"

    hide goro_camp
    hide goro talking8
    show goro2_camp at left
    show goro2 confused2 at left
    voice audio.goro_v_thinking2a
    g "That’s enough of a compromise for you, isn’t it?"

    show yoichi2 talking1 at center
    voice audio.yoichi_v_agree9d
    yi "Y-Yeah, but I don’t get why you’re suddenly-"

    show goro2 annoyed2 at left
    voice audio.goro_v_conjunction4c
    g "Do you accept these terms or not?"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at center
    show yoichi angry1 at center
    voice audio.yoichi_v_agree8a
    yi "O-Of course, I do! "

    show goro2 angry8 at left
    voice audio.goro_v_cocky2
    g "Good."

    show yoichi confused1 at center
    voice audio.yoichi_v_thinking1
    yi "What about Keitaro? Is he off the hook too?"

    hide goro2_camp
    hide goro2 angry8
    show goro_camp at left
    show goro talking1 at left
    voice audio.goro_v_confused3a
    g "Don’t push your luck, boy. Just because I can excuse your misbehavior does not mean that I will overlook your friend’s actions as well."

    show goro angry4 at left
    g "Based on everything that's happened, my judgment remains the same. None of this would've happened if it weren't for that boy's photograph."

    show goro angry7 at left
    voice audio.goro_v_thinking1a
    g "With that being said, I expect you to stand aside and allow me to expel Mr. Nagame."

    $ shuffle_menu()
    $ working = False
    menu:
        g "With that being said, I expect you to stand aside and allow me to expel Mr. Nagame.{fast}"
        "Fine.":
            $ working = True
            $ score_yoichi -= 1
            show yoichi annoyed1 at center
            voice audio.yoichi_v_agree6a
            yi "Fine. But don’t expect me to believe that Keitaro is guilty of that prank."
        "Keitaro is innocent.":
            $ working = True
            show yoichi angry1 at center
            voice audio.yoichi_v_grr3
            yi "How many times do we have to tell you? Keitaro is innocent!"
        "You might as well expel me too.":
            $ working = True
            $ score_yoichi += 1
            show yoichi angry5 at center
            voice audio.yoichi_v_grr3
            yi "You might as well expel me too if you don’t believe Keitaro is innocent."

            show goro confused3 at left
            voice audio.goro_v_thinking2a
            g "That boy himself confessed that he was responsible for the picture. Isn’t that enough validation?"

            show yoichi annoyed1 at center
            voice audio.yoichi_v_annoyed5b1
            yi "That’s because he’s a stupidly nice guy who cares more about others than himself!"

            show yoichi annoyed2 at center
            voice audio.yoichi_v_thinking1
            yi "And… I gotta say, a little bit of him has rubbed off on me too. That’s why I defended him in the first place."

            show yoichi angry3 at center
            voice audio.yoichi_v_sigh1
            yi "I just know Keitaro isn’t the type of guy to do something like that."
        "You can't change my mind.":
            $ working = True
            $ score_yoichi += 2
            show yoichi sigh1 at center
            voice audio.yoichi_v_sigh1
            yi "Look, just because you let me off the hook like that doesn’t mean I’ll change my mind about Keitaro. "

            show goro confused3 at left
            voice audio.goro_v_thinking2a
            g "That boy himself confessed that he was responsible for the picture. Isn’t that enough validation?"

            show yoichi annoyed1 at center
            voice audio.yoichi_v_annoyed5b1
            yi "That’s because he’s a stupidly nice guy who cares more about others than himself!"

            show yoichi annoyed2 at center
            voice audio.yoichi_v_thinking1
            yi "And… I gotta say, a little bit of him has rubbed off on me too. That’s why I defended him in the first place."

            show yoichi angry3 at center
            voice audio.yoichi_v_sigh1
            yi "I just know Keitaro isn’t the type of guy to do something like that."
    show yoichi angry1 at center
    voice audio.yoichi_v_apology3
    yi "I may be a delinquent, but I’m not a liar. "

    show goro confused3 at left
    voice audio.goro_v_conjunction4b
    g "Merely telling me that your friend didn’t do it doesn’t prove anything either. "

    show goro confused2 at left
    voice audio.goro_v_agree3a
    g "If you believe you have some evidence to prove that Mr. Nagame didn’t take that photograph, then you are welcome to show me."
    g "But if you fail to do so, my decision will remain as is."

    show goro talking2 at left
    g "You should be thankful to your scoutmaster for changing my mind. If it weren’t for him, I wouldn’t even be here to talk about any of this with you."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at center
    show yoichi2 angry2 at center
    yi "..."

    hide goro_camp
    hide goro talking2
    show goro2_camp at left
    show goro2 annoyed3 at left
    voice audio.goro_v_goodbye2c
    g "Our conversation here is done. "

    hide goro2_camp
    hide goro2 annoyed3
    with dissolve

    show yoichi2_camp at left2
    show yoichi2 annoyed2 at left2
    show yuki_normal at right2
    show yuki normal at right2
    with move

    voice audio.yoichi_v_apology2
    yi "…Sheriff, huh?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow

    show goro_camp at center
    show goro annoyed2 at center
    play sound doorknock
    voice audio.goro_v_comein1
    g "Come in."

    show goro_camp at left2
    show goro annoyed2 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    with dissolve

    voice audio.yoshinori_v_goro4
    yo "You called for me, sir…?"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_apology1
    yo "I-If it’s about earlier… I would like to apologize for what I said…"

    show yoshinori sad4 at right2
    yo "I wasn’t thinking straight. And I was letting my emotions get the best of me. I know I shouldn’t-"

    show goro confused2 at left2
    voice audio.goro_v_disagree2b
    g "It doesn’t matter. "

    show goro talking3 at left2
    voice audio.goro_v_agree2b
    g "I fully understand why you responded so defensively a while ago, which leads me to why I’ve asked for you here."

    show yoshinori surprised3 at right2
    voice audio.yoshinori_v_sir1a2
    yo "A-Ah…"

    show goro talking8 at left2
    voice audio.goro_v_conjunction4a
    g "I’ve just recently tried to see things from a different perspective. It’s why I took matters into my own hands and spoke with Mr. Yukimura himself."

    hide yoshinori_camp
    hide yoshinori surprised3
    show yoshinori2_camp at right2
    show yoshinori2 worry1 at right2
    voice audio.yoshinori_v_apology1
    yo "I-I would like to apologize in advance if he happened to respond aggressively! That boy can be really—"

    show goro confused2 at left2
    voice audio.goro_v_thinking2a
    g "He didn’t. In fact, I was able to see his true intentions myself with regards to the incident yesterday."

    show goro playful1 at left2
    voice audio.goro_v_cocky2
    g "Let’s just say I heard enough to lift his expulsion, and allowed him to keep his dog under certain conditions as well."

    show yoshinori2 surprised1 at right2
    voice audio.yoshinori_v_surprised3a
    yo "W-What? Really?!"

    show goro talking3 at left2
    voice audio.goro_v_thinking1a
    g "As the head of the camp, I should have taken the time to understand the situation better. To listen to the campers and you."

    show goro sigh2 at left2
    voice audio.goro_v_apology2a
    g "So, I wanted to apologize for my presumption about you and Mr. Yukimura."

    hide yoshinori2_camp
    hide yoshinori2 surprised1
    show yoshinori_camp at right2
    show yoshinori panic1 at right2
    voice audio.yoshinori_v_gratitude2
    yo "It’s no problem at all, sir… And I-I’m truly grateful for your decision about Yoichi…"

    show goro talking9 at left2
    voice audio.goro_v_thinking2a
    g "Which leads me to my other concern."
    g "*hands over a paper to Yoshinori*"

    show yoshinori surprised1 at right2
    voice audio.yoshinori_v_panic2a
    yo "T-This is… an expulsion notice…? "

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_thinking1
    yo "I-I’m confused, sir… I thought Yoichi was no longer going to be expelled?"

    hide goro_camp
    hide goro talking9
    show goro2_camp at left2
    show goro2 talking2 at left2
    voice audio.goro_v_disagree2a
    g "This is not for Mr. Yukimura, but rather for Mr. Nagame."

    show goro2 talking7 at left2
    g "I’ve thought about this carefully, and I’ve reached the conclusion that this entire mess has branched out and escalated due to the photo that he took."

    show goro2 talking8 at left2
    voice audio.goro_v_sigh1
    g "It’s only fair that we punish the one who started this whole mess."

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_goro3
    yo "S-Sir, maybe we should hold off on this decision. Keitaro is sick right now after all…"

    show goro2 confused2 at left2
    voice audio.goro_v_confused3a
    g "The boy already confessed back at the beach, and I’ve already compromised with Mr. Yukimura enough."

    show goro2 angry1 at left2
    voice audio.goro_v_request2
    g "Unless it’s proven that Mr. Nagame didn’t take the photo then, he will be expelled."

    show yoshinori serious1 at right2
    yo "..."

    show goro2 confused3 at left2
    voice audio.goro_v_question4a
    g "Is that clear?"

    show yoshinori sigh1 at right2
    voice audio.yoshinori_v_agree5c
    yo "Yes sir.."

    hide goro2_camp
    hide goro2 confused3
    show goro_camp at left2
    show goro talking2 at left2
    voice audio.goro_v_agree3a
    g "Good. I want this form filed and on my desk tomorrow. "

    show goro talking3 at left2
    g "I’ll take your advice and allow him to recover first before breaking the news to him."

    voice audio.goro_v_goodbye1b
    g "That will be all. You are dismissed."

    show yoshinori talking5 at right2

    yo "Yes, sir…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show yuri_camp at center
    show yuri surprised1 at center
    show aiden2_camp at right
    show aiden2 surprised3 at right
    voice audio.aiden_v_surprised3a
    a "C-Crap, he’s coming out!"

    voice audio.yuri_v_surprised1b
    yu "O-Oh!"

    show yuri_camp at left
    show yuri surprised1 at left
    show aiden2_camp at center
    show aiden2 surprised3 at center
    with move

    show yoshinori_camp at right
    show yoshinori sad4 at right
    with dissolve

    yo "..."

    hide aiden2_camp
    hide aiden2 surprised3
    show aiden_camp at center
    show aiden talking1 at center
    voice audio.aiden_v_greeting2
    a "Hey~! You alright, tough guy?"

    show yuri sad3 at left
    voice audio.yuri_v_thinking1
    yu "W-We heard what happened, Yoshi… "

    voice audio.yuri_v_apology3
    yu "I’m really sorry about what my dad said… "

    show yoshinori sigh1 at right
    voice audio.yoshinori_v_sigh1
    yo "*sigh*"

    show yoshinori sad6 at right
    voice audio.yoshinori_v_sigh2
    yo "It just frustrates me that the scout who’s done the most for this camp is about to be expelled… and once again, I can’t do anything…"

    show yuri worry1 at left
    voice audio.yuri_v_yoshinori6
    yu "Yoshi… "

    show yoshinori sad1 at right
    voice audio.yoshinori_v_idea2
    yo "I’m going to try to talk to Keitaro myself and find out what really happened."

    show aiden_camp at right3
    show aiden annoyed3 at right3
    with move

    voice audio.aiden_v_wait2
    a "Hold your horses, Yoshi! It’s already late and Keitaro is sick as well!"

    hide yoshinori_camp
    hide yoshinori sad1
    show yoshinori2_camp at right
    show yoshinori2 worry2 at right
    voice audio.yoshinori_v_but2
    yo "But it just doesn’t make sense that Keitaro would do something like that! There has to be some sort of mistake!"

    show yoshinori2 angry2 at right
    voice audio.yoshinori_v_question1
    yo "With Sir Goro processing the expulsion tomorrow, I don’t have time to waste!"

    show yuri talking2 at left
    voice audio.yuri_v_thinking2
    yu "I can try and stall my dad tomorrow, Yoshi. Right now, we just need to let Keitaro rest."

    show aiden talking1 at right3
    voice audio.aiden_v_point1a
    a "Yeah! Just look on the bright side, Yoshi. Yoichi isn’t expelled anymore~! You got your problem half-solved already!"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at right
    show yoshinori sad2 at right
    yo "..."

    show yuri angry3 at left
    voice audio.yuri_v_aiden2
    yu "Aiden, you’re not helping…"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at right3
    show aiden2 shy3 at right3

    a "A-Ah, what I’m saying is that we’ve already done so much today. Let’s try and take it easy for tonight. Save the rest for tomorrow!"

    show yoshinori sad3 at right
    yo "..."

    hide aiden2_camp
    hide aiden2 shy3
    show aiden_camp at right3
    show aiden talking5 at right3
    voice audio.aiden_v_thinking1
    a "Hey, I know! How about we go have a drink? I’ll shell out that booze I’ve been saving since last year! That should get you relaxed a little!"

    show yoshinori sigh3 at right
    voice audio.yoshinori_v_agree1a
    yo "A-Alright…"

    hide aiden_camp
    hide aiden talking5
    hide yoshinori_camp
    hide yoshinori sigh3
    with dissolve

    show yuri_camp at center
    show yuri sigh2 at center
    with move

    voice audio.yuri_v_sigh2
    yu "This just goes to show how much Keitaro really means to Yoshi… He wants to do everything he can to keep him from being expelled."

    hide yuri_camp
    hide yuri sigh2
    with dissolve

    show taiga3_camp at center
    show taiga angry3 at center
    with dissolve

    voice audio.taiga_v_annoyed1b
    t "W-What…?! That idiot still isn’t expelled?!"

    show taiga angry3 at center
    voice audio.taiga_v_angry3b
    t "I was so sure that the old man said he would expel him as soon as we got back!"
    t "And after everything he did, Yoichi is completely off the hook?!"

    show taiga angry6 at center
    t "It’s because of that stupid Yoshinori!"

    voice audio.taiga_v_angry3a
    t "Grr… How the hell is that asshole Yoshinori under his spell anyway?!"

    show taiga angry3 at center
    voice audio.taiga_v_rage2
    t "I just don’t get it!! It’s not fair!"
    t "How come when they do something like that, they just keep getting second chances!!"

    show taiga annoyed4 at center
    voice audio.taiga_v_angry4a
    t "He'd better get rid of them soon... Or else... "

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

    scene bg_cabin_night_lightsoff with fade
    $ location = location_campsite
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show yoichi2_sleep at center
    show yoichi2 normal1 at center
    yi "..."

    show yoichi2 angry1 at center
    voice audio.yoichi_v_annoyed2
    yi "Expel Keitaro, my ass. Not if I have anything to say about it…"

    hide yoichi2_sleep
    hide yoichi2 angry1
    with dissolve

    show hiro_sleep at center
    show hiro angry3 at center
    with dissolve

    voice audio.hiro_v_suspicious1
    hi "That Wolfboy is up to something again… and I heard him say Keitaro’s name…"

    show hiro angry4 at center
    voice audio.hiro_v_angry3
    hi "Grr… Hasn’t he caused enough trouble for everyone already..?!"

    show hiro angry6 at center
    hi "I better follow him, just in case."

    show hiro_sleep at right
    show hiro angry6 at right
    with move

    show hunter_sleep at center
    show hunter worry2 at center
    with dissolve

    voice audio.hunter_v_hiro7a
    hu "Hiro."

    show hiro panic1 at right
    voice audio.hiro_v_surprised2a
    hi "Ahh! You scared me, Hunter!" with vpunch

    show hunter confused1 at center
    voice audio.hunter_v_thinking2
    hu "Are you that curious to find out where Yoichi is going?"

    voice audio.hiro_v_panic3
    hi "W-What? You saw him go out too?"

    show hunter talking2 at center
    voice audio.hunter_v_agree4a2
    hu "Y-Yeah, I thought I heard something and wanted to see what it was."

    show natsumi_sleep at left
    show natsumi worry2 at left
    with dissolve

    voice audio.natsumi_v_worry1c
    n "W-What’s going on? Why aren’t you guys asleep yet?"

    show hunter talking1 at center
    voice audio.hunter_v_doubt2
    hu "We saw Yoichi go outside, Natsumi. "

    show natsumi surprised3 at left

    n "W-What? Is he up to no good again?"

    show hiro angry1 at right
    voice audio.hiro_v_ugh2
    hi "Ugh… I know, right?! Whenever he runs off like that, it always means trouble! For him and everyone else."

    show hunter talking1 at center
    voice audio.hunter_v_rush2
    hu "Maybe we should go follow him… We can try and stop him from doing anything reckless."

    show hiro angry6 at right
    voice audio.hiro_v_hmph2
    hi "That’s what I was gonna do. I don’t want him getting involved in something he’ll regret again."

    show natsumi confused2 at left
    voice audio.natsumi_v_confused1a
    n "Eh? Are you not mad at him anymore, Hiro? It sounds like you’re worried about him."

    show hiro panic1 at right
    voice audio.hiro_v_panic1
    hi "W-What?! No! I’m still mad at the guy!"

    show hunter confused3 at center
    voice audio.hunter_v_doubt2
    hu "Maybe Keitaro convinced you he’s not that bad earlier…"

    show hiro angry1 at right
    voice audio.hiro_v_disagree1
    hi "No way! I still think he’s a huge troublemaker!"

    show hiro angry5 at right
    voice audio.hiro_v_rush3
    hi "Gah! Let’s just go before Keitaro wakes up too!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show yoichi2_sleep at center
    show yoichi2 thinking2 at center
    yi "..."

    show yoichi2_sleep at p4_4
    show yoichi2 annoyed1 at p4_4
    with move

    show hiro_sleep at p4_3
    show hiro angry1 at p4_3
    show natsumi_sleep at p4_2
    show natsumi angry1 at p4_2
    show hunter_sleep at p4_1
    show hunter normal1 at p4_1
    with dissolve

    voice audio.hiro_v_boastful3a
    hi "Aha! Caught in the act, Wolfboy! What are you up to this late?!"

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at p4_4
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_rage1
    yi "Shut up, Torch-head! I’m busy."

    show hiro confused1 at p4_3
    voice audio.hiro_v_question2
    hi "With what?! "

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p4_4
    show yoichi2 annoyed4 at p4_4
    voice audio.yoichi_v_rush4a
    yi "Come on. Seriously? We all know Keitaro didn’t take that picture!"

    show hiro annoyed2 at p4_3
    voice audio.hiro_v_sarcastic2
    hi "Way to point out the obvious, Wolfboy. We already knew somebody framed him!"

    hide yoichi2_sleep
    hide yoichi2 annoyed4
    show yoichi_sleep at p4_4
    show yoichi annoyed4 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Then why aren’t you guys doing anything to help him?! You’re just gonna sit around and wait for him to be expelled…?!"

    show natsumi confused2 at p4_2
    voice audio.natsumi_v_thinking1
    n "I… think Yoichi may have a point. Maybe it's about time that we find out who really took that photo."

    show natsumi confused4 at p4_2
    voice audio.natsumi_v_encourage1
    n "What did you have in mind, Yoichi? You must have a plan if you’re out this late…"

    hide yoichi_sleep
    hide yoichi annoyed4
    show yoichi2_sleep at p4_4
    show yoichi2 thinking2 at p4_4
    voice audio.yoichi_v_thinking2
    yi "Erm…"

    show hiro confused1 at p4_3
    voice audio.hiro_v_question3
    hi "Don’t tell me you were just gonna barge in there and scream at the scoutmasters?!"

    show yoichi2 angry1 at p4_4

    yi "I’m still thinking about it, alright?! "

    show hiro sigh3 at p4_3
    voice audio.hiro_v_sigh1
    hi "What an idiot…"

    show yoichi2 angry5 at p4_4
    voice audio.yoichi_v_hey2
    yi "Hey! At least I’m actually doing something. Hmph!"

    show hiro angry5 at p4_3
    voice audio.hiro_v_insult2
    hi "You’re just gonna get yourself in trouble, you meathead. You should have some kind of plan so you don’t get caught!"

    show yoichi2 pout1 at p4_4
    voice audio.yoichi_v_nyeh1a2
    yi "“Oh, look at me, I’m a smartass.”"

    hide hiro_sleep
    hide hiro angry5
    show hiro2_sleep at p4_3
    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_sigh1
    hi "*sigh* You really are hopeless…"

    show natsumi confused2 at p4_2
    voice audio.natsumi_v_hiro3
    n "H-How about you, Hiro? Do you have a plan?"

    hide hiro2_sleep
    hide hiro2 sigh1
    show hiro_sleep at p4_3
    show hiro panic2 at p4_3
    voice audio.hiro_v_panic3
    hi "W-What? Of course not! I’m just trying to show this dumbass why you need one!"

    show yoichi2 playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "Hah! Look who’s talking! Mc-Smarty-Pants doesn’t even have a plan to begin with!"

    show hunter worry1 at p4_1
    voice audio.hunter_v_err1a1
    hu "G-Guys…. This is going nowhere."

    show hunter angry1 at p4_1
    voice audio.hunter_v_thinking1
    hu "If we’re gonna do this, let’s talk about it somewhere else… We’re sitting ducks in the middle of the camp grounds."

    show natsumi worry3 at p4_2
    voice audio.natsumi_v_unsure3
    n "I’m worried, though… Should we really do this tonight? I’m afraid we’ll get in trouble."

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Then you can kiss Keitaro’s ass goodbye in the morning."

    show natsumi sigh1 at p4_2
    voice audio.natsumi_v_sigh2
    n "*sigh*"

    show hiro angry3 at p4_3
    voice audio.hiro_v_hmph2
    hi "Even though I’m nervous about it too, I don’t think we have a choice – let’s do this. For Keitaro!"

    show hunter talking1 at p4_1
    voice audio.hunter_v_scheming1
    hu "But first, we should find someplace to talk about this privately."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_night with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at p4_1
    show hiro talking1 at p4_1
    show yoichi2_sleep at p4_2
    show yoichi2 annoyed1 at p4_2
    show hunter2_sleep at p4_3
    show hunter2 thinking1 at p4_3
    show natsumi_sleep at p4_4
    show natsumi thinking1 at p4_4
    voice audio.hiro_v_agree3a
    hi "Alright. This should be a good hiding place."

    show yoichi2 angry1 at p4_2
    voice audio.yoichi_v_doubt1
    yi "You call this a hiding place? We’re basically out in the open."

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Yoichi! Nobody really goes here unless there’s a fishing activity!"

    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh2
    n "Just think of it as our own private club!"

    show yoichi2 sigh1 at p4_2
    voice audio.yoichi_v_sigh2
    yi "You just keep getting lamer and lamer by the day, don’t you?"

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "So, what do we know so far? "

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction4c3
    hu "Well… I think we can all agree that Taiga is the only one with the motive to hurt Keitaro like that…"

    show hunter2 talking1 at p4_3
    voice audio.hunter_v_doubt2
    hu "The problem is, we can’t really prove that he did it unless we have some sort of evidence. Accusing him blindly will only infuriate Sir Goro even more… "

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p4_1
    show hiro confused1 at p4_1
    voice audio.hiro_v_thinking1
    hi "Are we sure Wolfboy here isn’t the one who took the picture? I’m still not convinced it wasn’t him!"

    hide yoichi2_sleep
    hide yoichi2 sigh1
    show yoichi_sleep at p4_2
    show yoichi angry5 at p4_2
    play sound headbonk
    yi "*hits Hiro on the head*" with vpunch

    show hiro pain2 at p4_1
    voice audio.hiro_v_pain3
    hi "Oww!"

    show yoichi angry1 at p4_2
    voice audio.yoichi_v_insult3
    yi "You idiot. Why would I be here helping you guys solve the case then?!"

    hide hunter2_sleep
    hide hunter2 talking1
    show hunter_sleep at p4_3
    show hunter angry1 at p4_3
    voice audio.hunter_v_annoyed3
    hu "Come on, guys. Arguing isn’t helping…"

    show hiro angry6 at p4_1
    voice audio.hiro_v_hmph2
    hi "Tsk, blame Wolfboy over here. He’s not making it any easier!"

    show hiro talking1 at p4_1
    voice audio.hiro_v_hey3
    hi "Why don’t you let us handle this, and go deal with your own expulsion?"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p4_2
    show yoichi2 playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "Hah! Didn’t you hear, Torch-head? The old man is letting me stay!"

    show hiro panic1 at p4_1
    voice audio.hiro_v_panic3
    hi "What?! "

    show natsumi sigh2 at p4_4
    voice audio.natsumi_v_sigh2
    n "*sigh* This is gonna be a long night…"

    show hunter talking2 at p4_3
    voice audio.hunter_v_amazed1
    hu "T-That’s great to hear, Yoichi! B-But how did it happen?"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_agree4c
    hi "Yeah! You’ve got a lot of explaining to do!"

    show yoichi2 talking3 at p4_2
    voice audio.yoichi_v_conjunction1a1
    yi "Well…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_pier_night with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro2_sleep at p4_1
    show hiro2 confused1 at p4_1
    show yoichi2_sleep at p4_2
    show yoichi2 annoyed1 at p4_2
    show hunter_sleep at p4_3
    show hunter surprised1 at p4_3
    show natsumi_sleep at p4_4
    show natsumi surprised1 at p4_4
    voice audio.hiro_v_sooo2
    hi "So, let me get this straight…"

    show hiro2 confused2 at p4_1
    hi "Sir Goro just magically had a change of heart and decided not to expel you, but he’s still expelling Keitaro? That’s not fair!"

    hide yoichi2_sleep
    hide yoichi2 annoyed1
    show yoichi_sleep at p4_2
    show yoichi angry1 at p4_2
    voice audio.yoichi_v_hey2
    yi "Hey! Don’t you think I tried to defend Keitaro?! I couldn’t convince the old man without any evidence!"

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_apology2
    yi "That’s why we have to find something to show him he’s wrong about all this!"

    show natsumi thinking1 at p4_4
    voice audio.natsumi_v_surprised1
    n "So, that explains why you’re so eager to help Keitaro out tonight…"

    show yoichi angry1 at p4_2
    voice audio.yoichi_v_annoyed5b1
    yi "I’ve been trying to tell you guys that, but you just haven’t been listening!"

    show hunter worry1 at p4_3
    voice audio.hunter_v_conjunction4d1
    hu "Well, Hiro here has been the only really stubborn one…"

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p4_1
    show hiro angry1 at p4_1
    voice audio.hiro_v_hey1
    hi "Hey! I was only trying to protect my best friend!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_ugh2
    hi "Ugh. Let’s just get this over with. How do we prove that Taiga did it?"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p4_2
    show yoichi2 thinking2 at p4_2
    voice audio.yoichi_v_thinking1
    yi "You know, it would be easier if we just smash that turd’s face and make him admit what he did in front of the scoutmasters!"

    show hunter angry1 at p4_3
    voice audio.hunter_v_yoichi4
    hu "Yoichi! Why do you keep forgetting that we can’t resort to violence? "
    hu "Not only will the scoutmasters punish us, but Keitaro will also be so upset that we did the opposite of what he asked!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_agree1
    hi "Hunter’s right, Wolfboy. As much as I wanna hit those bastards too, Keitaro would never forgive us if he finds out. "
    hi "Plus, it would be really suspicious if Taiga goes confessing to the scoutmasters with a bloody face."

    show yoichi2 angry4 at p4_2
    voice audio.yoichi_v_sarcastic2
    yi "Duh! I wasn’t serious about actually beating the twerp up."

    hide hiro_sleep
    hide hiro annoyed2
    show hiro2_sleep at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_conjunction2
    hi "Like you said earlier, we need evidence instead. You guys have any idea how we could start getting some?"

    hide natsumi_sleep
    hide natsumi angry1
    show natsumi2_sleep at p4_4
    show natsumi2 confused2 at p4_4
    voice audio.natsumi_v_confused3e
    n "But how do we get any kind of clues? We’re already too far from the crime scene…"

    hide hunter_sleep
    hide hunter angry1
    show hunter2_sleep at p4_3
    show hunter2 thinking2 at p4_3
    voice audio.hunter_v_thinking1
    hu "Maybe we can find some kind of clue on the actual photo? It’s the only real piece of evidence we have after all…"

    hide yoichi2_sleep
    hide yoichi2 angry4
    show yoichi_sleep at p4_2
    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Hah! Good luck getting that thing – it’s probably in that old man’s office by now."

    show natsumi2 talking2 at p4_4
    voice audio.natsumi_v_agree8c
    n "That’s true… Sir Goro was really embarrassed by that photo… He probably won’t want anyone to ever see it again."
    n "But on the bright side, I didn’t see the scoutmasters dispose or destroy that picture, so I’m sure they’ve kept it safe and hidden somewhere."

    show hiro2 talking2 at p4_1
    voice audio.hiro_v_natsumi1
    hi "Natsumi, you know the scoutmasters better than us! You must know where in the office they keep the confiscated stuff, right?"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure2
    n "Well, yes…"
    n "You see, I was cleaning the scoutmaster’s office one day when I stumbled across the drawer…"

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p4_4
    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Since I wanted the whole place to be cleaned, I went in and organized it!"

    hide yoichi_sleep
    hide yoichi playful3
    show yoichi2_sleep at p4_2
    show yoichi2 playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "Hah! \"Organize,\" my ass! It sounds like you were just snooping around!"

    show natsumi surprised1 at p4_4
    voice audio.natsumi_v_disagree2
    n "N-No! That’s not it! I would never!"

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_doubt1
    hi "Are you sure that’s where the photo would even be?"

    show natsumi confident1 at p4_4
    voice audio.natsumi_v_iguaranteeit1
    n "There’s nowhere else I think it could be…"

    show hiro2 confused2 at p4_1
    voice audio.hiro_v_conjunction2c
    hi "Well, it sounds like that’s the best lead we have right now."

    show hunter2 normal1 at p4_3
    voice audio.hunter_v_suspicious2
    hu "But how do we get the picture? Isn’t the office always occupied by at least one of the scoutmasters?"
    hu "And with Sir Goro here, it’s going to be even harder to get inside and grab that photograph…"

    hide yoichi2_sleep
    hide yoichi2 playful3
    show yoichi_sleep at p4_2
    show yoichi excited1 at p4_2
    voice audio.yoichi_v_conjunction1e
    yi "I say we sneak in right now!"

    hide hiro2_sleep
    hide hiro2 confused2
    show hiro_sleep at p4_1
    show hiro surprised1 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Oh! Good idea, Wolfboy! If we do it tonight while they’re sleeping, there won’t be anyone inside the office!"

    show natsumi panic1 at p4_4
    voice audio.natsumi_v_wait2
    n "W-Wait! You guys can’t be really considering breaking into the scoutmaster’s office!"
    n "If we get caught, we’ll be expelled from the camp for sure! Besides, there aren’t many things worse than stealing!"

    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Heh, says the guy who constantly snatches ice pops from the cafeteria freezer when nobody is looking."

    show natsumi panic2 at p4_4
    voice audio.natsumi_v_annoyed2
    n "H-Hey, Sir Aiden clearly told us we’re free to take food whenever we’re hungry...! "

    show natsumi talking2 at p4_4
    voice audio.natsumi_v_conjunction1
    n "A-Anyway! Even if we did try to get inside, the doors are locked. And Scoutmaster Yuri usually keeps the keys in her bag…"

    hide yoichi_sleep
    hide yoichi playful3
    show yoichi2_sleep at p4_2
    show yoichi2 pout1 at p4_2
    voice audio.yoichi_v_confused1
    yi "You sure do know a lot about the scoutmasters, huh?"

    show hiro confused1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmmm… Are there any other doors that lead to the scoutmaster’s office, Natsumi?"

    voice audio.natsumi_v_disagree3a
    n "No… The only entrance it has is the front door…"
    n "A-Although…"

    show natsumi sigh2 at p4_4
    voice audio.natsumi_v_sigh4
    n "N-Nevermind, it’s a bad idea…"

    show hiro confused2 at p4_1
    voice audio.hiro_v_question1
    hi "W-What? What is it, Natsumi?!"

    show natsumi sad2 at p4_4
    voice audio.natsumi_v_disagree1
    n "N-No… I really don’t want to—"

    hide yoichi2_sleep
    hide yoichi2 pout1
    show yoichi_sleep at p4_2
    show yoichi angry1 at p4_2
    voice audio.yoichi_v_rush4b
    yi "Come on! Just tell us already!"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_worry2c
    n "A-Alright, alright… calm down, Yoichi…"

    hide natsumi_sleep
    hide natsumi worry2
    show natsumi2_sleep at p4_4
    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure1a
    n "T-There’s a low-hanging window right behind the office. The lock on it is broken right now…"
    n "Only me, Sir Aiden and Scoutmaster Yoshi know about this… Sir Aiden said that he’ll fix it, but he hasn’t been able to work on it yet…"

    show hunter2 surprised1 at p4_3
    voice audio.hunter_v_wow1
    hu "Wow, Yoichi's right… Natsumi does know a lot about the camp!"

    show yoichi talking2 at p4_2

    yi "Then that’s our way in!"

    show natsumi2 worry3 at p4_4
    voice audio.natsumi_v_scared3
    n "I already feel bad for getting involved in this…"

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_soo1a
    hu "So, who’s going inside the office to get the picture…?"

    show hiro grin2 at p4_1
    voice audio.hiro_v_idea5
    hi "Good question! Since Natsumi is the most familiar with the office and the camp, I think he should go in."
    hi "That way, we can find the picture as quickly as possible."

    hide natsumi2_sleep
    hide natsumi2 worry3
    show natsumi_sleep at p4_4
    show natsumi angry2 at p4_4
    voice audio.natsumi_v_question3c
    n "N-No way! Not in a million years! Absolutely not!"

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_annoyed5a1
    yi "Jeez! What are you freaking out for, Mr. Perfect?"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_but3
    n "I’ve already said way more than I should about the office! I’m now being complicit in a crime against my scoutmasters!"
    n "If they find out, I could lose my best scout reputation! I’ve had it for three years now!"

    show yoichi sigh1 at p4_2
    voice audio.yoichi_v_sigh1
    yi "Wow, just when I thought you couldn’t get any lamer."

    show natsumi worry1 at p4_4
    voice audio.natsumi_v_conjunction5
    n "B-Besides… I won’t fit through the window anyways! "

    hide hiro_sleep
    hide hiro grin2
    show hiro2_sleep at p4_1
    show hiro2 pout1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmm… You have a point…"

    show natsumi smile1 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Any of you can definitely fit through that window, I can just tell the three of you where the picture is stored exactly!"

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction2c
    hu "Actually… I don’t think I should go inside either…"
    hu "I-I can’t move well within the dark… I'll probably trip or make a loud noise that could get us caught… "

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at p4_3
    show hunter sigh1 at p4_3
    hu "I don't want to be the one who gets us all in trouble…"

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_annoyed5a1
    yi "What a bunch of chickens! If you guys won’t do it, I’ll just do it myself!"

    show yoichi confident1 at p4_2
    voice audio.yoichi_v_sigh2
    yi "You lame-os can just stand watch outside and tell me if anyone is coming."

    hide hiro2_sleep
    hide hiro2 pout1
    show hiro_sleep at p4_1
    show hiro angry1 at p4_1
    voice audio.hiro_v_hey2
    hi "H-Hey! I’m coming with you! There’s no way I can trust you to find the picture by yourself!"

    show yoichi annoyed3 at p4_2
    voice audio.yoichi_v_annoyed2
    yi "Psh. You better not slow me down, Torch-head!"

    show hiro confident1 at p4_1
    voice audio.hiro_v_agree3a
    hi "So that settles it! We’ll break into that office and get the picture!"

    hide natsumi_sleep
    hide natsumi smile1
    show natsumi2_sleep at p4_4
    show natsumi2 sigh1 at p4_4
    voice audio.natsumi_v_sigh3
    n "I can’t believe we’re doing this…"
    n "I can’t wear my ‘Good Noodle’ badge in good conscience now…"

    hide hunter_sleep
    hide hunter sigh1
    show hunter2_sleep at p4_3
    show hunter2 compassion3 at p4_3
    voice audio.hunter_v_sympathy2
    hu "It’ll all be worth it when we prove Keitaro’s innocence, Natsumi."

    show natsumi2 talking1 at p4_4
    voice audio.natsumi_v_agree3a
    n "You’re right… I guess if we’re gonna do it for Keitaro’s sake…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at p4_1
    show hiro annoyed3 at p4_1
    show natsumi2_sleep at p4_2
    show natsumi2 normal1 at p4_2
    show yoichi_sleep at p4_3
    show yoichi annoyed1 at p4_3
    show hunter2_sleep at p4_4
    show hunter2 shy2 at p4_4
    with dissolve

    voice audio.yoichi_v_rush1
    yi "Hurry up, you slowpokes! "

    show natsumi2 worry1 at p4_2
    voice audio.natsumi_v_yoichi2
    n "We can’t just run around, Yoichi! We’re already making too much noise!"

    show natsumi2 worry2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "The scoutmasters have been extra tense all day… If they find us out here we’ll get punished for sure!"
    n "I can’t stand the thought of it… It gives me the chills…!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_doubt1
    hi "For real? Chill out, Natsumi. The scoutmasters are fast asleep. There’s no way they’ll notice us out of bed!"

    show hunter2 shy2 at p4_4
    voice audio.hunter_v_doubt3
    hu "Guys, we better get started… Where exactly can they find the photo, Natsumi?"

    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_thinking3a
    n "The scoutmasters keep the confiscated items in the left drawer of the big desk in the room… You really can’t miss it."

    show hiro talking1 at p4_1
    voice audio.hiro_v_agree3a
    hi "Alright, that’s all we needed to know! Come on, Wolfboy. Let’s get inside!"

    show yoichi playful1 at p4_3
    voice audio.yoichi_v_hehe3
    yi "Hehe, now the real fun starts!"

    voice audio.hiro_v_hey4
    hi "Hunter, Natsumi – you two stand guard outside, and let us know if the scoutmasters or anyone else are coming, okay?"

    hide hunter2_sleep
    hide hunter2 shy2
    show hunter_sleep at p4_4
    show hunter talking1 at p4_4
    voice audio.hunter_v_agree2c
    hu "Got it, Hiro! You can count on us!"

    show natsumi2 worry3 at p4_2
    voice audio.natsumi_v_request1
    n "Please hurry, you two…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_office_night_lightsoff with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music where_am_i loop

    show hiro_sleep at center
    show hiro talking1 at center
    voice audio.hiro_v_hey2
    hi "What’s the holdup, Wolfboy?! Get in here already!"

    voice audio.yoichi_v_rage3
    yi "Shut up, will you?!"
    yi "This stupid thing won’t open all the way… "

    voice audio.yoichi_v_grr3
    yi "Grrhh! I think I’m stuck!"

    show hiro angry3 at center
    voice audio.hiro_v_boastful3a
    hi "It’s because of your huge butt!"

    voice audio.yoichi_v_rage4
    yi "S-Shut it, Torch-head! You better watch your mouth!"
    yi "Just pull me in already!"

    show hiro pain1 at center
    voice audio.hiro_v_hngh1a
    hi "I’m trying! Hnnnghhh!!!"

    play sound fallingbody
    show hiro_sleep at left2
    show hiro pain1 at left2
    show yoichi_sleep at right2
    show yoichi angry6 at right2
    voice audio.yoichi_v_surprised2a
    yi "GAH!" with vpunch

    voice audio.natsumi_v_annoyed4a
    n "You two are making a lot of noise!"

    show hiro angry6 at left2
    voice audio.hiro_v_ugh2
    hi "Hey! It’s Wolfboy’s fault for having such a giant butt!"

    show yoichi angry4 at right2
    voice audio.yoichi_v_rage3
    yi "I said shut it, Torch-head!!!"

    voice audio.natsumi_v_rush2
    n "Guys! Hurry up…! "

    show yoichi annoyed2 at right2
    voice audio.yoichi_v_annoyed1
    yi "Tsk! Mr. Perfect’s the one who chickened out of coming in here, so he has no right to complain!"

    show hiro angry4 at left2
    voice audio.hiro_v_shush2c
    hi "Shut up, Wolfboy! Just look for the picture! I’ll look through the bookshelves and you look in the drawers!"

    show hiro_sleep at p5_1
    show hiro angry4 at p5_1
    show yoichi_sleep at p5_5
    show yoichi annoyed2 at p5_5
    with move

    yi "..."

    show hiro angry6 at p5_1
    voice audio.hiro_v_hey4
    hi "Hey! Quit dilly-dallying and hurry up!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage1
    yi "Stop pressuring me, Torch-head! I’m at the drawer, but I can’t find the photo! "
    yi "It’s too dark in this damn office!"

    show hiro annoyed3 at p5_1
    voice audio.hiro_v_hmph1
    hi "Where’s that search-dog-tier sense of smell when you need it?!"

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_insult3
    yi "Are you freaking stupid? Why would I sniff a piece of paper?!"

    show hiro angry5 at p5_1
    voice audio.hiro_v_rush1
    hi "We don’t have all night! Just hurry up!!!"

    show yoichi annoyed2 at p5_5
    voice audio.yoichi_v_grr1
    yi "Then come over here and look too, you stupid Torch-head!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music where_am_i loop

    show natsumi2_sleep at left2
    show natsumi2 worry2 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    voice audio.natsumi_v_sigh4
    n "What is taking them so long…?! They should have been finished by now…"

    show hunter surprised2 at right2
    voice audio.hunter_v_natsumi5
    hu "Natsumi! It’s Scoutmaster Yoshi! And he's coming this way!"

    hide natsumi2_sleep
    hide natsumi2 worry2
    show natsumi_sleep at left2
    show natsumi panic2 at left2
    voice audio.natsumi_v_question3c
    n "WHAT?! No!! Oh no! I knew this was gonna happen! We’re doomed…" with vpunch
    n "What’s Scoutmaster Yoshi doing here anyway?! He should be asleep by now!"
    n "He’s gonna catch us and we’re going to be expelled! He’ll be so disappointed in me!"

    show hunter worry1 at right2
    voice audio.hunter_v_worry4c
    hu "Calm down, Natsumi! We just have to distract him until Hiro and Yoichi come out."

    show natsumi_sleep at center
    show natsumi panic2 at center
    show hunter_sleep at right
    show hunter worry1 at right
    with move

    show yoshinori2_camp_blush2 at left
    show yoshinori2 normal1 at left
    with dissolve

    voice audio.yoshinori_v_scout1d2
    yo "Hey! You two! What are you two doing out this late at night? You should both be in bed. "

    hide natsumi_sleep
    hide natsumi panic2
    show natsumi2_sleep at center
    show natsumi2 awkward3 at center
    voice audio.natsumi_v_unsure1a
    n "W-Well, y-you see, Scoutmaster Yoshi, t-there’s a perfectly logical, totally reasonable, 100 percent decent explanation for it!"

    show natsumi2 worry1 at center
    voice audio.natsumi_v_thinking2a
    n "We were just in our cabin, and then a thing happened, and now we’re out here, and well… yeah?"

    show yoshinori2 serious1 at left
    voice audio.yoshinori_v_natsumi7
    yo "That's weird. It's so unlike you to speak so nervously, Natsumi!"

    voice audio.yoshinori_v_thinking1
    yo "My best scout better not be up to no good!"

    hide natsumi2_sleep
    hide natsumi2 worry1
    show natsumi_sleep at center
    show natsumi panic1 at center
    voice audio.natsumi_v_panic2
    n "S-Sir, I... Ahh.."

    hide yoshinori2_camp_blush2
    hide yoshinori2 serious1
    show yoshinori_camp_blush1 at left
    show yoshinori serious1 at left
    voice audio.yoshinori_v_hiccups1b
    yo "As your scoutmaster, I must do- *hic* "
    yo "I must do my best to… *hic*"

    show yoshinori confused4 at left
    voice audio.yoshinori_v_drunklaugh1b
    yo "Uhh… What was I talking about…?"

    show hunter worry2 at right
    voice audio.hunter_v_worry3
    hu "…Huh? Scoutmaster Yoshi, are you alright?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yoshinori smile1 at left
    voice audio.yoshinori_v_surprised4a
    yo "Oh… I didn’t know you could talk… You’re so adorable. *hic*"

    hide yoshinori_camp_blush1
    hide yoshinori smile1
    show yoshinori2_camp_blush2 at left
    show yoshinori2 surprised1 at left
    voice audio.yoshinori_v_natsumi7
    play music fireside_fast loop
    yo "Has anybody seen my hat? Did you take my hat, Natsumi?! Is that why you’re looking so suspicious?!" with vpunch

    voice audio.natsumi_v_question3c
    n "W-What…? You’re wearing it, sir…"

    show yoshinori2 surprised1 at left
    voice audio.yoshinori_v_surprised3a
    yo "What?! I stole my own hat?!"

    show natsumi thinking2 at center
    voice audio.natsumi_v_thinking2a
    n "Umm…"

    show natsumi_sleep at right4
    show natsumi thinking2 at right4
    show hunter_sleep at right2
    show hunter worry2 at right2
    with move

    hide natsumi_sleep
    hide natsumi thinking2
    show natsumi2_sleep at right4
    show natsumi2 awkward2 at right4
    voice audio.natsumi_v_hunter1
    n "H-Hunter… I think there’s something wrong with Scoutmaster Yoshi…"

    hide hunter_sleep
    hide hunter worry2
    show hunter2_sleep at right2
    show hunter2 normal1 at right2
    voice audio.hunter_v_suspicious2
    hu "It looks like Scoutmaster Yoshi is just intoxicated… He reeks of alcohol…"

    hide natsumi2_sleep
    hide natsumi2 awkward2
    show natsumi_sleep at right4
    show natsumi surprised1 at right4
    voice audio.natsumi_v_question3a
    n "I-Intoxicated?! I didn’t know Scoutmaster Yoshi knew how to drink!"

    show hunter2 worry2 at right2
    voice audio.hunter_v_conjunction1c1
    hu "It’s not important! We have to shoo him away before he sees Hiro and Yoichi coming out of the window!"
    hu "I’ll try to reason out with him, so back me up, alright?"

    show natsumi_sleep at right4
    show natsumi awkward3 at right4
    voice audio.natsumi_v_sigh3
    n "R-Right…"

    show natsumi_sleep at center
    show natsumi awkward3 at center
    show hunter2_sleep at right
    show hunter2 worry2 at right
    with move

    show hunter2 surprised1 at right
    voice audio.hunter_v_yoshinori1
    hu "Ahh! Scoutmaster Yoshi! We saw a person running in the direction of the mess hall."

    show natsumi talking2 at center
    voice audio.natsumi_v_agree3a
    n "Y-Yeah! We’re afraid it could’ve been a burglar."

    show yoshinori2 laugh1 at left
    voice audio.yoshinori_v_drunkburger1a1
    yo "A burger?! Where?! I could use a burger right now! "

    hide yoshinori2_camp_blush2
    hide yoshinori2 laugh1
    show yoshinori_camp_blush1 at left
    show yoshinori compassion1 at left
    voice audio.yoshinori_v_compassion4b
    yo "Aww~ Did Aiden cook for me again? He’s just the sweetest guy!"
    yo "All the other staff already quit this camp except for him, you know?"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_drunklaugh1b
    yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking2b
    n "U-Umm…"

    show yoshinori smile1 at left
    voice audio.yoshinori_v_drunshh1b
    yo "And just between you and me, I’ve always liked how Aiden serves me his buns."

    hide yoshinori_camp_blush1
    hide yoshinori smile1
    show yoshinori2_camp_blush2 at left
    show yoshinori2 laugh1 at left
    voice audio.yoshinori_v_drunklaugh1b
    yo "HAHAHAA… HA!"

    hide yoshinori2_camp_blush2
    hide yoshinori2 laugh1
    with dissolve

    show natsumi2 confused2 at center
    voice audio.natsumi_v_confused3e
    n "W-What… just happened…?"

    hide hunter2_sleep
    hide hunter2 surprised1
    show hunter_sleep at right
    show hunter smile2 at right
    voice audio.hunter_v_err1a1
    hu "L-Let’s just pretend that we didn’t see any of that, Natsumi…"

    hide natsumi2_sleep
    hide natsumi2 confused2
    show natsumi_sleep at center
    show natsumi compassion2 at center
    voice audio.natsumi_v_agree8c
    n "R-Right…"

    show natsumi_sleep at p4_1
    show natsumi normal1 at p4_1
    show hunter_sleep at p4_2
    show hunter smile2 at p4_2
    with move

    show hiro_sleep at p4_3
    show hiro laugh1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    with dissolve

    voice audio.hiro_v_celebrate2
    hi "Hey, guys! We did it! We got the picture!"

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_guys1a
    n "What took you guys so long?!" with vpunch
    n "Scoutmaster Yoshi was here a while ago! Good thing we were able to brush him off!"

    show hiro annoyed1 at p4_3
    voice audio.hiro_v_hmph1
    hi "Don’t blame me! We could’ve gotten it faster if it weren’t for Yoichi‘s butt getting stuck in that window!"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5a1
    yi "Would you stop making fun of my butt already?!"

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_rush2
    n "Come on, we need to go back to the cabins now! We’ll be in trouble for real this time if another scoutmaster sees us!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)

    scene bg_cabin_night_lightsoff with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show natsumi_sleep at p4_1
    show natsumi tired1 at p4_1
    show hunter_sleep at p4_2
    show hunter normal1 at p4_2
    show hiro_sleep at p4_3
    show hiro normal1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.natsumi_v_pant1b
    n "Hah… Hah… T-That was too close… I don’t think I’ve ever been so scared in my life before…"
    n "I can’t believe we actually did something like that…! "

    show hiro talking1 at p4_3
    voice audio.hiro_v_conjunction2
    hi "Anyways, let’s take a look at the picture – maybe there’s something we can find."

    show hunter thinking2 at p4_2
    voice audio.hunter_v_thinking1
    hu "Hmm… I can’t really see it now. It’s too dark!"

    show yoichi2 annoyed3 at p4_4
    voice audio.yoichi_v_sarcastic2
    yi "Just turn on the lights, duh!"

    show natsumi angry2 at p4_1
    voice audio.natsumi_v_disagree1
    n "No way! We’ve already crossed too many lines today! If the scoutmasters see lights on this late, we’ll get in trouble for sure!"

    show natsumi worry2 at p4_1
    voice audio.natsumi_v_doubt3
    n "M-Maybe we should just call it a day for now… I don’t think I can handle any more stress!"
    n "Plus Keitaro is sleeping tightly over there… We don’t want him to find out that we did this, right?"

    voice audio.hiro_v_alright3
    hi "Then I guess we should just check it out in the morning then?"

    show hunter sad2 at p4_2
    voice audio.hunter_v_agree4a
    hu "Yeah… I’m actually feeling sleepy… The search party barely got any sleep last night, and now we’re up late again… "

    show natsumi sigh1 at p4_1
    voice audio.natsumi_v_sigh3
    n "*yawn* That’s true… We won’t be able to learn anything else tonight, I guess. Let’s check it out first thing tomorrow when we wake up!"

    hide natsumi_sleep
    hide natsumi sigh1
    hide hunter_sleep
    hide hunter talking2
    with dissolve

    show hiro_sleep at left2
    show hiro annoyed1 at left2
    show yoichi2_sleep at right2
    show yoichi2 annoyed1 at right2
    with move

    hide hiro_sleep
    hide hiro annoyed1
    show hiro2_sleep at left2
    show hiro2 confused1 at left2
    hi "..."

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_what2
    yi "What are you staring at me like that for? Are you gonna complain about how I kept y’all up late again or something?"

    show hiro2 talking1 at left2
    voice audio.hiro_v_disagree2
    hi "N-No... That's not it...."

    show yoichi2 confused1 at right2
    voice audio.yoichi_v_what1
    yi "Then spill it. We can’t let Keitaro catch us still awake and let all our efforts go to waste. "

    show hiro2 awkward1 at left2
    voice audio.hiro_v_gratitude1
    hi "I-I'm not gonna say this again so listen carefully, okay?"
    hi "T… Thank you for helping to clear Keitaro's name."

    hide hiro2_sleep
    hide hiro2 awkward1
    show hiro_sleep at left2
    show hiro sad1 at left2
    voice audio.hiro_v_thinking1
    hi "They were right all along. You're not as much of a jerk as I thought!"
    hi "But don’t get too cocky! I’m still not 100 percent convinced yet!"

    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at right2
    show yoichi playful1 at right2
    voice audio.yoichi_v_hah2
    yi "Yeah, sure, I get what you’re saying... and I guess I owe you an apology too…"

    show yoichi sad1 at right2
    voice audio.yoichi_v_apology7c1
    yi "I really didn't mean to get Keitaro into this mess..."

    hide hiro_sleep
    hide hiro sad1
    show hiro2_sleep at left2
    show hiro2 awkward1 at left2
    hi "..."

    hide yoichi_sleep
    hide yoichi sad1
    show yoichi2_sleep at right2
    show yoichi2 awkward1 at right2
    yi "..."

    show hiro2 talking1 at left2
    voice audio.hiro_v_well2
    hi "A-Anyway, we should really go to bed…"

    show yoichi2 talking1 at right2
    voice audio.yoichi_v_agree9b
    yi "Yeah..."

    show hiro2 talking2 at left2
    voice audio.hiro_v_yoichi2
    hi "G’night, Wolfboy... "

    hide hiro2_sleep
    hide hiro2 talking2
    with dissolve

    show yoichi2 grin1 at right2
    voice audio.yoichi_v_annoyed2
    yi "Tch. Stupid Torch-head... "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day19_yoichi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
