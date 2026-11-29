label day18_hiro:
    $ day = timeline_day18
    $ day_num = "Day 18"
    $ time = timeline_timeday
    $ location = location_fields
    scene bg_fields_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 windy loop

    show hunter_camp at p5_1
    show hunter sigh1 at p5_1
    show natsumi2_camp at p4_2
    show natsumi2 sad1 at p4_2
    show yoichi_camp at p4_3
    show yoichi normal1 at p4_3
    show goro2_camp at p4_4
    show goro2 normal3 at p4_4

    voice audio.hunter_v_pant1d
    hu "*pant* *pant*"

    show hunter_camp at p4_2
    show hunter sigh1 at p4_2
    show natsumi2_camp at p4_1
    show natsumi2 sad2 at p4_1
    with move

    voice audio.natsumi_v_hunter6a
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
    voice audio.goro_v_wait3b
    g "Why would you boys go to these lengths to look for those troublemakers?"

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_confused1
    yi "Again?! You’ve already asked that question three times, old man!"

    show natsumi2 sad1 at p4_1
    voice audio.natsumi_v_goro4
    n "They are not troublemakers, sir… They’re our friends… We know they’d never do something like that, especially to you, sir."

    hide hunter_camp
    hide hunter angry1
    show hunter2_camp at p4_2
    show hunter2 shy3 at p4_2
    voice audio.hunter_v_agree1a
    hu "I agree… We wouldn’t try to defend them so much if we didn’t believe that they were innocent…"

    hide goro2_camp
    hide goro2 confused1
    show goro_camp at p4_4
    show goro angry2 at p4_4
    voice audio.goro_v_angry1c
    g "Even if those boys were innocent, they still should have never ran away. Hiro's behavior was unacceptable as well!"

    voice audio.hunter_v_thinking1
    hu "Hiro was just protecting Keitaro from all of the accusations… He's that willing to fight for the sake of his friend…"

    show goro angry1 at p4_4
    g "..."

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_annoyed5a2
    yi "Give us a break! We’re just telling the truth. "
    yi "Don’t believe us if you don’t want to!"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p4_1
    show natsumi tired2 at p4_1
    voice audio.natsumi_v_worry2b
    n "C-Calm down, Yoichi... We won't accomplish anything if we just stay here arguing..."

    show goro angry7 at p4_4
    voice audio.goro_v_hmph1b
    g "Hmph. We are indeed wasting our time just standing here talking. Let's move. "

    show natsumi_camp at p8_1
    show natsumi tired2 at p8_1
    show hunter2_camp at p8_2
    show hunter2 shy3 at p8_2
    show yoichi_camp at p8_3
    show yoichi annoyed1 at p8_3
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
    voice audio.yoshinori_v_aiden5
    yo "D-Don’t lose hope, Aiden! I have faith that Keitaro and Hiro will use what they’ve learned and stay safe in this kind of situation—"

    hide aiden2_camp
    hide aiden2 sigh1
    show aiden_camp at p8_8
    show aiden talking2 at p8_8
    voice audio.aiden_v_surprised3a
    a "Yoshi, look over there!"

    hide yoshinori2_camp
    hide yoshinori2 sad2
    show yoshinori_camp at p8_6
    show yoshinori surprised1 at p8_6
    voice audio.yoshinori_v_panic2c
    yo "Ah! Sir Goro?!"

    show natsumi_camp at p6_1
    show natsumi surprised1 at p6_1
    show hunter2_camp at p6_2
    show hunter2 normal1 at p6_2
    show yoichi_camp at p6_3
    show yoichi normal1 at p6_3
    show goro_camp at p6_4
    show goro normal1 at p6_4
    show yoshinori_camp at p6_5
    show yoshinori serious1 at p6_5
    show aiden_camp at p6_6
    show aiden surprised2 at p6_6
    with move

    voice audio.aiden_v_amazed3b
    a "Whoa! Don’t tell me you guys have been searching for them too?"

    hide goro_camp
    hide goro normal1
    show goro2_camp at p6_4
    show goro2 talking5 at p6_4
    voice audio.goro_v_agree6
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
    g "While our team has searched all around the outskirts of Camp Buddy and the nearby forest..."
    g "The results are the same, unfortunately."

    hide aiden_camp
    hide aiden surprised2
    show aiden2_camp at p6_6
    show aiden2 worry1 at p6_6
    voice audio.aiden_v_sympathy1
    a "Oh no… Where else could we search for them then..?"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p6_5
    show yoshinori talking2 at p6_5
    voice audio.yoshinori_v_thinking1
    yo "Don’t fret. This field is the only passage that leads to Camp Buddy. "
    yo "And assuming they’ve set up a camp… they couldn’t be anywhere else but the woods nearby the beach."

    voice audio.yoshinori_v_request1
    yo "When the sun comes up, they will continue making their way back to camp, and they can only end up either reaching this field or the beach."

    show aiden2 talking2 at p6_6
    voice audio.aiden_v_surprised2b
    a "That makes perfect sense! When you and I began our search, we went straight ahead to the beach. We barely went around the woods before it, so it’s highly likely we’ll find them there!"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p6_5
    show yoshinori2 talking1 at p6_5
    voice audio.yoshinori_v_thinking1
    yo "Now with more people searching, we’re definitely going to find them faster! Let’s split up! "

    hide goro_camp
    hide goro confused1
    show goro2_camp at p6_4
    show goro2 talking5 at p6_4
    voice audio.goro_v_wait2b
    g "Wait a minute, we can’t just leave! We need to have a plan!"

    show yoshinori2 talking2 at p6_5
    voice audio.yoshinori_v_idea1
    yo "I’m well aware of the situation, sir! My plan is to form three groups, with each group accompanied by a supervisor to avoid letting anyone else get lost."
    yo "The first group will stay here in the fields on the lookout in case Keitaro or Hiro come this way."

    show natsumi talking4 at p6_1
    voice audio.natsumi_v_thinking2a
    n "Hunter and I would like to volunteer for that group, sir."

    hide hunter2_camp
    hide hunter2 shy3
    show hunter_camp at p6_2
    show hunter talking2 at p6_2
    voice audio.hunter_v_agree4c3
    hu "I agree… I’m not the most fit, so I might just slow a search party down if I try to go with one…"

    show natsumi confident1 at p6_1
    voice audio.natsumi_v_relief1
    n "You can count on me, sir! I’ll make sure we don’t move until all the groups are together again!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p6_5
    show yoshinori talking1 at p6_5
    voice audio.yoshinori_v_ignored1
    yo "Very well then! The two of you will remain here and stay on the lookout."

    show yoshinori talking2 at p6_5
    voice audio.yoshinori_v_conjunction6a
    yo "Next we need a group to head to the beach. We can’t ignore the possibility that the two of them will have tried to go back where they last saw us."
    yo "This will likely be the most difficult task, since the beach is a long hike from here. "

    show yoichi confident2 at p6_3
    voice audio.yoichi_v_response1
    yi "I can do that, no problem. I can try and track their scent along the way too."

    show yoshinori compassion1 at p6_5
    voice audio.yoshinori_v_impressed4
    yo "That’s great, Yoichi! But I can’t let you go there alone. Aiden, would you—"

    show goro2 talking9 at p6_4
    show yoshinori surprised2 at p6_5
    voice audio.goro_v_conjunction4a
    g "I’ll go with him."

    voice audio.yoshinori_v_goro4
    yo "S-Sir…"

    hide goro2_camp
    hide goro2 talking9
    show goro_camp at p6_4
    show goro confused1 at p6_4
    voice audio.goro_v_thinking2a
    g "I assume that your third plan is for someone to search within the forest while both ends of the path are blocked?"

    show yoshinori talking2 at p6_5
    voice audio.yoshinori_v_agree5a
    yo "R-Right…"

    show goro talking1 at p6_4
    voice audio.goro_v_thinking1a
    g "You’ll need all the strength you can get in that task. I believe you should be assisted by the most physically fit of us."

    hide aiden2_camp
    hide aiden2 talking2
    show aiden_camp at p6_6
    show aiden confident3 at p6_6
    voice audio.aiden_v_confident1
    a "Sounds like that’s my cue~!"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p6_5
    show yoshinori2 talking2 at p6_5
    voice audio.yoshinori_v_agree5b1
    yo "U-Understood, sir! Aiden, you’ll be coming with me again then!"

    show aiden confident5 at p6_6
    voice audio.aiden_v_scheming2
    a "Oho! Now you’re sounding like a real scoutmaster, Gramps!"

    hide goro_camp
    hide goro confused1
    show goro2_camp at p6_4
    show goro2 annoyed3 at p6_4
    voice audio.goro_v_sigh4
    g "Stop. Calling me. Gramps."

    show yoshinori2 talking1 at p6_5
    voice audio.yoshinori_v_conjunction5a
    yo "If we don't find them by sunrise, let's all meet back here in the fields."
    yo "Okay, now that we all know what needs to be done, let’s split up and find them! Good luck everyone!"

    show aiden talking2 at p6_6
    voice audio.aiden_v_agree3c
    a "You heard the man! Let’s go!"

    show natsumi talking1 at p6_1
    show hunter talking1 at p6_2
    show yoichi talking5 at p6_3
    all "Yes, sir!"

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_cave_day with fade
    $ location = location_pit
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound cavedrip loop
    play bgsound2 birds loop

    show keitaro_camp at left4
    show keitaro normal1 at left4
    show hiro2_camp at right4
    show hiro2 tired1 at right4
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s morning already…"
    k "And we’re still stuck here…"

    voice audio.yoshinori_v_keitarohiro1a
    mys_yoshi "Hiroooo!! Keitarooooo!"

    show keitaro surprised1 at left4
    voice audio.keitaro_v_surprised4
    k "Huh? Am I hearing things?"

    voice audio.aiden_v_hiro5
    mys_aiden "Little chef!! Can you hear me?!"

    show keitaro surprised2 at left4
    voice audio.keitaro_v_hiro1
    k "T-Those voices! Hiro!! Wake up!"

    show keitaro_camp at left2
    show keitaro surprised2 at left2
    show hiro2_camp at right2
    show hiro2 tired2 at right2
    with move

    voice audio.hiro_v_question3
    hi "H-Huh…? What is it Keitaro?"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh7
    k "I think I hear someone!"

    hide hiro2_camp
    hide hiro2 tired2
    show hiro_camp at right2
    show hiro surprised1 at right2
    voice audio.hiro_v_doubt5
    hi "R-Really?!"

    show keitaro surprised3 at left2
    voice audio.keitaro_v_hey1a
    k "HEEEEY! WE’RE DOWN HERE!"

    show hiro pain2 at right2
    voice audio.hiro_v_greeting2a
    hi "HELLOOOO!! WE’RE RIGHT OVER HERE!!!"

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show aiden_camp at left2
    show aiden talking2 at left2
    show yoshinori_camp at right2
    show yoshinori surprised2 at right2
    voice audio.aiden_v_yoshinori1
    a "Yoshi, did you hear that?!"

    hide yoshinori_camp
    hide yoshinori surprised2
    show yoshinori2_camp at right2
    show yoshinori2 surprised1 at right2
    voice audio.yoshinori_v_agree2a
    yo "Yeah! I think so! "

    show yoshinori2 angry4 at right2
    voice audio.yoshinori_v_keitarohiro1
    yo "Keitaro, Hiro!! If you can hear us, stay where you are! We’re coming for you!!"

    voice audio.keitaro_v_yoshinori2
    k "Be careful, Scoutmaster Yoshi! There’s a pit nearby! That’s where we are!"

    hide yoshinori2_camp
    hide yoshinori2 angry4
    show yoshinori_camp at right2
    show yoshinori panic2 at right2
    voice audio.yoshinori_v_panic2c
    yo "Ah! Here, Aiden! I think they fell down this hole!"

    show aiden surprised2 at left2
    voice audio.aiden_v_amazed3
    a "Whoa! How did you two end up down there?!"

    hide yoshinori_camp
    hide yoshinori panic2
    show yoshinori2_camp at right2
    show yoshinori2 talking2 at right2

    yo "Keitaro, Hiro! Are you two alright down there?!"

    voice audio.keitaro_v_agree1
    k "Y-Yes, we are, Scoutmaster Yoshi! "

    voice audio.hiro_v_amazed1
    hi "Thank goodness you found us!"

    voice audio.yoshinori_v_compassion2a
    yo "Hold on, you two! We’re going to fetch you guys!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    voice audio.yoshinori_v_aiden1
    yo "Aiden, can you climb down?"

    show aiden talking1 at left2
    voice audio.aiden_v_confident1
    a "I think so… Here, let me tie this rope around my waist. Hold on to the other end, will you?"

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_agree2b
    yo "Of course! Be careful down there, Aiden!"

    show aiden grin3 at left2
    voice audio.aiden_v_agree1a
    a "Right!"

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu

    scene bg_cave_day with fade
    $ location = location_pit
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play bgsound2 cavedrip loop

    show keitaro2_camp at center
    show keitaro2 normal2 at center
    show hiro_camp at left
    show hiro normal2 at left

    show aiden_camp at right
    show aiden surprised2 at right
    with dissolve

    voice audio.aiden_v_amazed3c
    a "Good lord! How the heck did you two end up in a place like this?!"

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at left
    show hiro2 sigh1 at left
    voice audio.hiro_v_sigh1
    hi "I-It was my fault, bro… I wasn’t watching where I was running."
    hi "Keitaro tried to stop us both from falling but we had nothing to hold on to."

    show hiro2 sad1 at left
    voice audio.hiro_v_apology1
    hi "I’m so sorry… It’s because of me that you guys are all so worried…"

    show aiden compassion4 at right
    voice audio.aiden_v_compassion1a
    a "Save those tears for later! What matters is that you two are safe now, okay?"

    show aiden confused2 at right
    a "Are you two injured? Can you walk?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at center
    show keitaro smile1 at center
    voice audio.keitaro_v_disagree3a
    k "We’re not hurt at all, sir!"

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at left
    show hiro compassion2 at left
    voice audio.hiro_v_agree4c
    hi "Yeah! Nothing more than a few scrapes and bruises!"

    show aiden grin2 at right
    voice audio.aiden_v_amazed2
    a "Good to hear that! Let’s get you two out of here, then!"
    a "One at a time though, we don’t want to snap the rope, and all end up stuck down here!"

    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound pebbles
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show hiro2_camp at p4_1
    show hiro2 normal2 at p4_1
    show keitaro_camp at p4_2
    show keitaro normal1 at p4_2
    show aiden_camp at p4_3
    show aiden normal1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori compassion1 at p4_4
    voice audio.yoshinori_v_compassion3a
    yo "Thank goodness, we were able to find you two! Are you both alright?!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_yessir1c
    k "Y-Yes sir, we’re okay! I don’t think either of us is hurt!"

    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_gratitude1
    k "Thank you so much for rescuing us!"
    k "We really thought that you guys wouldn’t be able to find us!"

    hide yoshinori_camp
    hide yoshinori compassion1
    show yoshinori2_camp at p4_4
    show yoshinori2 confident1 at p4_4
    voice audio.yoshinori_v_response1
    yo "Don’t mention it, Keitaro. It’s our duty."

    show hiro2 shy2 at p4_1
    voice audio.hiro_v_apology1
    hi "I’m sorry, Scoutmaster Yoshi! This wouldn’t have happened if I didn’t run off like that in the first place...!"

    hide yoshinori2_camp
    hide yoshinori2 confident1
    show yoshinori_camp at p4_4
    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_whatmatters1
    yo "Don’t worry about that, Hiro. What’s important is that the two of you are safe now."

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p4_3
    show aiden2 laugh2 at p4_3
    voice audio.aiden_v_scheming2
    a "Thankfully, your buddies all came out to search as well, so we were able to spread out our search more."

    show keitaro surprised2 at p4_2
    voice audio.keitaro_v_doubt1
    k "Natsumi, Hunter and Yoichi are helping look for us too?"

    voice audio.aiden_v_happy1
    a "Yeah! Even Gramps was looking for you guys too! I’m sure he was worried sick – they’ll all be so relieved to see you both safe!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_conjunction7c
    yo "Anyway, if you two are both okay to walk, we should head back to camp! We can meet up with Sir Goro and the others on the way back!"

    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}I’m so glad Sir Aiden and Scoutmaster Yoshi were able to find us… I was really worried we’d be stuck in that hole for a while!{/i}"
    k "{i}We started heading to the fields as soon as Scoutmaster Yoshi made sure Hiro and I could walk properly.{/i}"
    k "{i}On the way there, I heard Scoutmaster Yoshi call Sir Goro on his cellphone... I guess they were all out looking too.{/i}"
    k "{i}Before long, the fields were in sight... I could see Sir Goro in the distance.{/i}"
    k "{i}I couldn’t help but be a little bit scared about what he would say…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fields_day with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play bgsound2 windy loop
    play music fireside_fast loop

    show natsumi_camp at p8_1a
    show natsumi normal2 at p8_1a
    show hunter_camp at p8_2a
    show hunter normal2 at p8_2a
    show goro_camp at p8_3a
    show goro normal1 at p8_3a
    show yoichi2_camp at p8_4a
    show yoichi2 normal1 at p8_4a
    show aiden_camp at p8_5a
    show aiden talking1 at p8_5a
    show keitaro2_camp at p8_6a
    show keitaro2 normal2 at p8_6a
    show hiro2_camp at p8_7a
    show hiro2 normal2 at p8_7a
    show yoshinori_camp at p8_8a
    show yoshinori normal1 at p8_8a
    voice audio.aiden_v_celebrate1
    a "Look who we found trapped in a hole in the ground!"

    show hunter surprised1 at p8_2a
    voice audio.Hunter_v_hirokeitaro1
    hu "Hiro! Keitaro!"

    show goro_camp at p8_1a
    show goro normal1 at p8_1a
    show natsumi_camp at p8_2a
    show natsumi surprised3 at p8_2a
    show hunter_camp at p8_3a
    show hunter surprised1 at p8_3a
    show yoichi2_camp at p8_4a
    show yoichi2 normal1 at p8_4a
    with move

    voice audio.natsumi_v_happy2a
    n "F-Finally! I’m glad that you two are okay! We were so worried!"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p8_4a
    show yoichi rage2 at p8_4a
    voice audio.yoichi_v_argh4
    yi "WHAT THE HELL WERE YOU TWO IDIOTS THINKING?!" with vpunch
    yi "WE HAD TO SEARCH FOR YOU ALL NIGHT LONG BECAUSE YOU RAN AWAY LIKE LITTLE BABIES!!"

    show natsumi worry2 at p8_2a
    voice audio.natsumi_v_compassion4
    n "Are you two injured at all?"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p8_6a
    show keitaro awkward2 at p8_6a
    voice audio.keitaro_v_disagree3b
    k "No, we’re really fine, Natsumi!"

    show yoichi annoyed1 at p8_4a
    voice audio.yoichi_v_hey1
    yi "HEY!! I WASN’T DONE SCOLDING THEM!!"

    show yoshinori relief1 at p8_8a
    voice audio.yoshinori_v_thinking1
    yo "Now, now, Yoichi. Save it for later."

    show yoshinori talking2 at p8_8a
    voice audio.yoshinori_v_rush2
    yo "These two must be exhausted! Come on, let’s get you both back to camp!"
    yo "We need to attend to those injuries, get you something to eat, and get you two some proper rest!"

    show keitaro compassion1 at p8_6a
    voice audio.keitaro_v_gratitude1
    k "Everyone… thank you so much…"

    show yoshinori talking1 at p8_8a
    voice audio.yoshinori_v_response1
    yo "Save your strength, Keitaro! We still have some more walking to do!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p8_8a
    show yoshinori2 laugh1 at p8_8a
    yo "Now all of you follow me this way!"

    hide natsumi_camp
    hide natsumi worry2
    hide hunter_camp
    hide hunter surprised1
    hide yoichi_camp
    hide yoichi annoyed1
    hide aiden_camp
    hide aiden talking1
    hide yoshinori2_camp
    hide yoshinori2 laugh1
    hide hiro2_camp
    hide hiro2 normal2
    with dissolve

    show goro_camp at left
    show goro normal1 at left
    show keitaro_camp at right
    show keitaro surprised1 at right
    with move

    voice audio.keitaro_v_goro1
    k "S-Sir Goro..!"

    hide keitaro_camp
    hide keitari surprised1
    show keitaro2_camp at right
    show keitaro2 sad1 at right
    voice audio.keitaro_v_apology1
    k "I-I’m sorry… I know we’ve caused you so much trouble…"

    show keitaro2 sad2 at right
    voice audio.keitaro_v_thinking4c
    k "I really didn’t mean to cause a huge fuss…"
    k "It was really just an accident—"

    show goro confused1 at left
    voice audio.goro_v_thinking2a
    g "Nevermind that. Just get yourself back to camp now."
    g "We can discuss it when we get there."

    hide goro_camp
    hide goro confused1
    with dissolve

    show keitaro2 sad1 at right
    k "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)
    k "{i}And so, all of us marched back to Camp Buddy.{/i}"
    k "{i}I was surprised that Sir Goro came along to search for us despite what happened…{/i}"

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop

    show natsumi_camp at p9_1
    show natsumi normal1 at p9_1
    show hunter_camp at p9_2
    show hunter normal1 at p9_2
    show yoichi2_camp at p9_3
    show yoichi2 angry2 at p9_3
    show hiro2_camp at p9_4
    show hiro2 normal2 at p9_4
    show keitaro2_camp at p9_5
    show keitaro2 normal2 at p9_5
    show aiden_camp at p9_6
    show aiden normal1 at p9_6
    show goro_camp at p9_7
    show goro normal1 at p9_7
    show yoshinori_camp at p9_8
    show yoshinori normal1 at p9_8
    show yuri_camp at p9_9
    show yuri compassion1 at p9_9
    voice audio.yuri_v_gratitude3
    yu "Keitaro! Hiro!! Oh, thank goodness! You’re both alright!"

    hide keitaro2_camp
    hide keitaro2 normal2
    show keitaro_camp at p9_5
    show keitaro talking2 at p9_5
    voice audio.keitaro_v_yuri2
    k "Scoutmaster Yuri!"

    show hiro2 sad2 at p9_4
    voice audio.hiro_v_apology1
    hi "We’re really sorry, Ms. Yuri… We didn’t mean to make you worry so much…"

    show yuri smile1 at p9_9
    voice audio.yuri_v_confident4a
    yu "Don’t worry about it at all! I’m just so happy to see you both again!"

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at p9_8
    show yoshinori2 talking2 at p9_8

    yo "Aiden, Yuri, I’d like you to help me prepare their food and lodging! These two must really be exhausted."

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p9_6
    show aiden2 grin2 at p9_6
    voice audio.aiden_v_agree3a
    a "Gotcha!"

    show natsumi talking1 at p9_1
    voice audio.natsumi_v_confident1
    n "We’ll help prepare the cabin, sir!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p9_8
    show yoshinori talking1 at p9_8
    voice audio.yoshinori_v_agree2b
    yo "Of course!"

    show yuri talking3 at p9_9
    voice audio.yuri_v_rush2b
    yu "Let’s all meet inside, everyone!"

    hide natsumi_camp
    hide natsumi talking1
    hide hunter_camp
    hide hunter normal1
    hide yoichi2_camp
    hide yoichi2 angry2
    hide aiden2_camp
    hide aiden2 grin2
    hide yoshinori_camp
    hide yoshinori talking1
    hide yuri_camp
    hide yuri talking3
    with dissolve

    show hiro2_camp at left
    show hiro2 normal2 at left
    show keitaro_camp at center
    show keitaro talking2 at center
    show goro_camp at right
    show goro confused1 at right
    with move

    voice audio.goro_v_thinking2a
    g "As for you, Mr. Nagame and Mr. Akiba…"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at center
    show keitaro2 worry1 at center
    k "...!"

    voice audio.goro_v_goodbye2a
    g "I’d like you two to come to my office immediately. "

    hide goro_camp
    hide goro confused1
    with dissolve

    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    show hiro2_camp at left2
    show hiro2 sad2 at left2
    with move

    voice audio.hiro_v_sigh3a
    hi "Oh no…"
    hi "S-Sir Goro is probably still mad at us…"

    show hiro2 sad5 at left2
    voice audio.hiro_v_thinking3a
    hi "I’m worried he’ll just pin my mistakes on you, Keitaro…"

    hide keitaro2_camp
    hide keitari2 worry1
    show keitaro_camp at right2
    show keitaro worry3 at right2
    voice audio.keitaro_v_hiro5
    k "Don’t say that, Hiro! It’s my fault too. You don’t need to take all the blame on yourself!"

    show hiro2 sad1 at left2
    voice audio.hiro_v_keitaro11
    hi "Keitaro…"

    show keitaro worry2 at right2
    voice audio.keitaro_v_rush1
    k "Come on, we need to go see Sir Goro now. We can’t keep him waiting."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play music where_am_i loop

    show hiro2_camp at left
    show hiro2 sad3 at left
    show keitaro2_camp at center
    show keitaro2 sad1 at center
    show goro_camp at right
    show goro sigh2 at right
    voice audio.goro_v_sigh3
    g "*sigh*"
    k "..."
    hi "..."

    show goro talking2 at right
    voice audio.goro_v_insult4a
    g "Do you two realize how much trouble you’ve caused us all? We were out all night looking for you!"

    show keitaro2 sad2 at center
    voice audio.keitaro_v_apology2
    k "We’re really sorry, sir…"

    show hiro2 sad4 at left
    voice audio.hiro_v_apology1
    hi "M-Me too… This is all my fault, after all…"

    show keitaro2 worry1 at center
    voice audio.keitaro_v_hiro6
    k "H-Hiro…!"

    show goro confused1 at right
    voice audio.goro_v_confused3a
    g "Sorry? Is that all you have to say?"
    g "Will your apology make up for how worried you made your friends and your scoutmasters?"
    hi "..."

    show goro angry1 at right
    voice audio.goro_v_angry2b
    g "Well?!"

    show hiro2 shy2 at left
    voice audio.hiro_v_but1a
    hi "W-We didn’t mean to do it. We actually got lost and fell in the—"

    show hiro2 sad3 at left
    show keitaro2 sad1 at center
    hide goro_camp
    hide goro angry1
    show goro2_camp at right
    show goro2 angry2 at right
    voice audio.goro_v_angry1c
    g "You're still trying to reason out your mistake?!"
    g "None of these things would’ve happened if you two hadn’t ran off in the first place!"

    show hiro2 sigh2 at left
    hi "..."

    show goro2 sigh2 at right
    voice audio.goro_v_sigh3
    g "*sigh* What am I going to do with the both of you…?"
    g "At this rate I’ll have no choice but to terminate your stay here at Camp Buddy. "
    khi "..."

    hide goro2_camp
    hide goro2 sigh1
    show goro_camp at right
    show goro talking8 at right
    voice audio.goro_v_wait1c
    g "This is going nowhere. Go back to your cabins. I will need some time to think what punishment is best suited for you two."

    show keitaro2 sad2 at center
    show hiro2 sad2 at left
    khi "Yes, sir."

    hide keitaro2_camp
    hide keitaro2 sad2
    hide hiro2_camp
    hide hiro2 sad2
    with dissolve

    show goro shy5 at right
    g "..."

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play music outdoors loop
    play bgsound birds loop

    show hiro2_camp at left2
    show hiro2 sad3 at left2
    show keitaro2_camp at right2
    show keitaro2 sigh2 at right2
    voice audio.keitaro_v_relief4
    k "Whew… Sir Goro is really scary…"

    show hiro2 sad4 at left2
    voice audio.hiro_v_apology2
    hi "I’m so sorry, Keitaro. This is all my fault…"

    show keitaro2 worry3 at right2
    voice audio.keitaro_v_surprised6
    k "Huh? No, Hiro! Why do you keep saying it’s your fault?!"
    k "If anything, I should be the one to blame for all of this..! None of this would’ve happened if that picture didn’t exist in the first place!"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at left2
    show hiro shy2 at left2
    voice audio.hiro_v_disagree1
    hi "N-No, Keitaro! Not about that, what I mean is… about this camp."

    show hiro sad5 at left2
    voice audio.hiro_v_thinking1
    hi "I should have never forced you to come here with me."
    hi "We could have been having a great summer somewhere else, but instead we’re here miserable, all thanks to me…"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "We could have been having a great summer somewhere else, but instead we’re here miserable, all thanks to me…{fast}"
        "You're right.":
            $ working = True
            $ score_hiro -= 1
            show keitaro2 sad4 at right2
            voice audio.keitaro_v_unsure2
            k "Maybe you’re right, Hiro… "
            k "I just wanted to have fun and make precious memories here…"

            hide keitaro2_camp
            hide keitaro2 sad4
            show keitaro_camp at right2
            show keitaro sigh1 at right2
            voice audio.keitaro_v_but2
            k "But instead we’re just getting scolded and bullied all the time…"
        "You know that's not true.":
            $ working = True
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_disagree3c
            k "You know that’s not true, Hiro…"
            k "We couldn't have known any of this would happen."

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at right2
            show keitaro compassion1 at right2
            voice audio.keitaro_v_but2
            k "But there’s no point sulking about it… We shouldn’t let this bring us down."

            show keitaro compassion3 at right2
            voice audio.keitaro_v_compassion9
            k "I’m sure things will turn out better if we give it more time."
        "Don't blame yourself.":
            $ working = True
            $ score_hiro += 1
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_hiro7
            k "Hiro… Please don’t blame yourself."
            k "All these ups and downs are all part of the adventure!"

            hide keitaro2_camp
            hide keitaro2 sad2
            show keitaro_camp at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_dontworry1
            k "So keep your chin up! Everything will be alright!"

            hide hiro_camp
            hide hiro sad5
            show hiro2_camp at left2
            show hiro2 compassion3 at left2
            voice audio.hiro_v_sad1
            hi "Aww… You really know how to cheer me up, don’t you?"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh4
            k "Hehe, anything for that smile of yours, Hiro."
        "I don't regret anything at all.":
            $ working = True
            $ score_hiro += 2
            hide keitaro2_camp
            hide keitaro2 worry3
            show keitaro_camp at right2
            show keitaro confused3 at right2
            voice audio.keitaro_v_surprised7
            k "What are you talking about, Hiro?"
            k "I’m already having a great summer so far!"

            voice audio.keitaro_v_thinking5a
            k "You know why?"
            k "Because I’m spending it all with you!"

            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh4
            k "All these ups and downs are all part of the adventure!"
            k "Even though things are like this right now, I don’t regret anything at all!"

            show keitaro compassion3 at right2
            voice audio.keitaro_v_dontworry1
            k "So keep your chin up! Everything will be alright!"

            hide hiro_camp
            hide hiro sad5
            show hiro2_camp at left2
            show hiro2 compassion3 at left2
            voice audio.hiro_v_sad1
            hi "Aww… You really know how to cheer me up, don’t you?"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh4
            k "Hehe, anything for that smile of yours, Hiro."

    hide hiro_camp
    hide hiro sad5
    show hiro2_camp at left2
    show hiro2 sigh2 at left2
    voice audio.hiro_v_sigh1
    hi "*sigh* I wonder what will happen to us now, Keitaro…"

    hide keitaro_camp
    hide keitaro laugh1
    hide keitaro compassion3
    hide keitaro sigh1
    show keitaro2_camp at right2
    show keitaro2 thinking3 at right2
    voice audio.keitaro_v_thinking1
    k "I don’t know either… Sir Goro said that he will still need some time to think about it…"
    k "B-But he did say that he wasn’t sure whether we would be expelled or not!"

    show hiro2 worry1 at left2
    voice audio.hiro_v_worry2a
    hi "I’m not sure what we should be doing right now… Are we even allowed to participate in any activities…?"

    voice audio.keitaro_v_unsure3
    k "Maybe we should just wait for Sir Goro's decision…"

    show hiro2 compassion1 at left2
    voice audio.hiro_v_agree1
    hi "You’re probably right, Keitaro. Though I can’t stand the thought of you getting yelled at again…"

    show hiro2_camp at p5_1
    show hiro2 compassion1 at p5_1
    show keitaro2_camp at p5_2
    show keitaro2 thinking3 at p5_2
    with move

    show natsumi_camp at p5_3
    show natsumi talking1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 normal1 at p5_4
    show hunter2_camp at p5_5
    show hunter2 normal2 at p5_5
    with dissolve

    voice audio.natsumi_v_keitarohiro1
    n "Keitaro, Hiro! There you two are!"

    show hunter2 worry2 at p5_5
    voice audio.hunter_v_worry2
    hu "A-Are you two alright…? "

    show yoichi2 angry2 at p5_4
    voice audio.yoichi_v_apology1
    yi "I bet that old geezer yelled at you two again, didn’t he?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_3
    show natsumi2 confused1 at p5_3
    voice audio.natsumi_v_worry4a
    n "D-Did Sir Goro punish you two…?"

    show keitaro2 awkward2 at p5_2
    voice audio.keitaro_v_disagree33c
    k "N-No… He actually hasn’t given us any punishment yet…"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p5_3
    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_relief2
    n "Whew, that’s good news at least…"

    show hiro_sweat2 at p5_1
    show hiro2 awkward2 at p5_1
    voice audio.hiro_v_conjunction2a
    hi "Well… we might hear from him soon… We just have to be ready for whatever he decides…"

    show hunter2 thinking2 at p5_5
    voice audio.hunter_v_doubt1
    hu "Umm… Maybe we should tell Hiro and Keitaro what we talked about yesterday while they were gone?"

    hide hiro_sweat2
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_question3
    hi "Huh? What do you mean, Hunter?"

    show hunter2 talking2 at p5_5
    voice audio.hunter_v_conjunction4c1
    hu "W-Well… We may have figured something out about where that picture came from…"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at p5_2
    show keitaro confused3 at p5_2
    voice audio.keitaro_v_doubt1
    k "Really?! "

    show yoichi2 normal1 at p5_4
    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_conjunction4
    n "W-well… We don’t have any concrete evidence… But we all discussed it, and we all agree that there was no way Keitaro could have taken that photo."

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_doubt1
    hi "What?! Then tell Sir Goro that! No matter what I say, he just doesn’t listen to me!"

    voice audio.natsumi_v_disagree3a
    n "I don’t think it’ll make a difference if we tell him that we think someone else took the picture though. At least not without any solid evidence…"

    show hunter2 confused1 at p5_5
    voice audio.hunter_v_thinking1
    hu "Well, either way we suspect that Taiga was most likely the one who took the picture."
    hu "He's the only one who really would have any motive to hurt you considering he lied to Sir Goro yesterday about the two of you..."

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_question3
    hi "Huh?! What did he say?"

    show yoichi2 angry2 at p5_4
    voice audio.yoichi_v_annoyed2
    yi "That little turd said the two of you were hiding and laughing at the old man behind his back! All while you two were trapped!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_1
    show hiro angry5 at p5_1
    voice audio.hiro_v_panic1
    hi "WHAT?! No, we did not! That good-for-nothing liar! I’m gonna get back at him!"

    show keitaro angry1 at p5_2
    voice audio.keitaro_v_hiro4
    k "H-Hiro! Don’t say things like that! Taiga said he wanted to be friends with us! We can’t just assume he’s guilty just because of our fights with him...!"
    k "And just because Taiga said something like that to Sir Goro doesn't prove anything... Maybe he really thought we were the ones who did it?"

    show hiro angry4 at p5_1
    voice audio.hiro_v_keitaro12
    hi "B-But Keitaro! It’s so obvious that it was all an act now! Who else at camp would have wanted to frame you like that?! You know none of us would!"
    hi "Just wait till I get my hands on him and his stupid little minions…. Grrr…."

    hide yoichi2_camp
    hide yoichi2 angry2
    show yoichi_camp at p5_4
    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah1
    yi "Hah! Now Torch-head is speaking my language!"

    show yoichi playful1 at p5_4
    voice audio.yoichi_v_slapem1
    yi "Just say the word, Keitaro, and he and I will go and punch those losers right in their scheming faces!"

    show keitaro angry4 at p5_2
    voice audio.keitaro_v_rage2
    k "N-No! Did you guys already forget what happened with the last batch? We don’t want to end up being as bad as they were...!"
    k "If we make this a big deal, Sir Goro will only get angrier. We can't make a scene, especially a violent one."

    show keitaro sigh4 at p5_2
    voice audio.keitaro_v_sigh5
    k "That’s wrong, and it’s not the kind of people we should be!"

    show hiro angry4 at p5_1
    voice audio.hiro_v_ugh2
    hi "B-But-"

    show keitaro angry4 at p5_2
    voice audio.keitaro_v_hiro6
    k "No, Hiro! If we cause any more conflict, we’ll be expelled for sure without a second thought."
    k "I know that all of you have already done so much for me…"

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking5a
    k "You all put yourselves at risk to make sure you were able to find me and Hiro and bring us back here safe and sound. "
    k "I already feel so bad about that… I don’t want us to cause any more trouble for all of you!"
    hi "..."

    show keitaro sigh2 at p5_2
    voice audio.keitaro_v_sigh5
    k "I really appreciate you guys trying to help clear my name, really."
    k "I’m sure you’re all more exhausted than Hiro and I, staying up all night looking for us…"

    show hiro normal1 at p5_1
    voice audio.hiro_v_agree1
    hi "Keitaro’s right...! We should just cool down first and not make this any worse than it already is!"
    hi "Let’s just set this aside for now! Like Keitaro said, I’m sure we all need some rest!"

    show keitaro compassion3 at p5_2
    voice audio.keitaro_v_aww1
    k "Aw… Thank you, Hiro! I’m glad you understand…"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_conjunction5
    hi "Why don’t you lie down and rest for a while back in our cabin, Keitaro? You look super tired! "

    hide keitaro_camp
    hide keitaro compassion3
    show keitaro2_camp at p5_2
    show keitaro2 thinking1 at p5_2
    voice audio.keitaro_v_sure2
    k "Sure thing… But how about you, Hiro?"

    show hiro2 confused2 at p5_1
    voice audio.hiro_v_thinking3a
    hi "Hmm… After everything that’s happened, I’m actually really hungry. I might get a snack first at the mess hall and get back to you after I’m done."

    show keitaro2 confused2 at p5_2
    voice audio.keitaro_v_thinking4a
    k "A-Are you sure…? I can come with you at least—"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p5_1
    show hiro annoyed3 at p5_1
    voice audio.hiro_v_keitaro12
    hi "I told you! you need to reeeessstt~"

    show hiro_camp at p5_2
    show hiro annoyed3 at p5_2
    with move

    hide keitaro2_camp
    hide keitaro2 confused2
    with moveoutleft

    show hiro_camp at p4_1
    show hiro annoyed3 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2
    show yoichi_camp at p4_3
    show yoichi playful1 at p4_3
    show hunter2_camp at p4_4
    show hunter2 confused1 at p4_4
    with move

    hide hiro_camp
    hide hiro annoyed3
    show hiro2_camp at p4_1
    show hiro2 relief3 at p4_1
    voice audio.hiro_v_relief4
    hi "Whew…"

    show yoichi angry1 at p4_3
    voice audio.yoichi_v_question1c2
    yi "WHAT?! You’re seriously just gonna let it slide like that?!"

    show yoichi annoyed2 at p4_3
    voice audio.yoichi_v_apology2
    yi "Hmph! I’m disappointed in you, Torch-head! You can’t even defend Keitaro!"

    show natsumi2 confused2 at p4_2
    voice audio.natsumi_v_hiro4
    n "Hiro… Are you sure about this? If we don’t do anything, you and Keitaro will be expelled for sure…"

    show hiro2 awkward3 at p4_1
    voice audio.hiro_v_sigh3a
    hi "*sigh* Can’t you guys take a hint?!"
    hi "You guys heard Keitaro, right?! No matter what you want to say to him, he won’t agree to clear his name!"

    show hiro2 confident1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "He’s so busy worrying about us that he can’t even think about defending himself! He’s afraid that if we try and help him, we’ll get in trouble too!"

    hide hiro2_camp
    hide hiro2 confident1
    show hiro_camp at p4_1
    show hiro playful3 at p4_1
    voice audio.hiro_v_scheming1
    hi "So it’s up to us to clear his name, without him knowing!"

    show hunter2 laugh2 at p4_4
    voice audio.hunter_v_laugh1
    hu "I guess that makes sense…"
    hu "Knowing Keitaro, he might just get in the way…"

    show natsumi2 sigh2 at p4_2
    voice audio.natsumi_v_sigh3
    n "Keitaro is such a selfless person… "

    hide yoichi_camp
    hide yoichi annoyed2
    show yoichi2_camp at p4_3
    show yoichi2 angry2 at p4_3
    voice audio.yoichi_v_agree6a
    yi "I take back what I said, maybe you aren’t such a wuss, Torch-head!"
    yi "Way to think ahead of us all! "

    hide hiro_camp
    hide hiro playful3
    show hiro2_camp at p4_1
    show hiro2 annoyed3 at p4_1
    voice audio.hiro_v_ugh2
    hi "*facepalm* You’re so fickle, Wolfboy."

    show hunter2 talking2 at p4_4
    voice audio.hunter_v_scared4
    hu "What’s our plan going to be though, Hiro…?"

    show hiro2 serious2 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmmm… Maybe we should discuss this somewhere else where Keitaro won’t see or hear us."
    hi "This might take a lot of thinking…"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh*"

    k "{i}(Maybe I shouldn’t have scolded my friends for wanting to clear my name… They were only trying to protect me after all…){/i}"
    k "{i}(I just couldn’t help but worry that it would just make the situation worse, especially after seeing Sir Goro still furious…){/i}"
    k "{i}(I don’t want anyone else to be in trouble because of me…){/i}"
    $ renpy.pause (1.0, hard=True)

    show keitaro2 thinking3 at center
    k "{i}(Though I can’t help but wonder too… What will happen to me and Hiro…?){/i}"
    k "{i}(Even though I told everyone not to make it a big deal… here I am worrying about it even more than they are...){/i}"
    k "{i}(None of this would even have happened if it weren’t for that stupid photo…){/i}"
    k "..."

    $ renpy.pause (2.0, hard=True)
    show keitaro2 thinking2 at center
    k "{i}(Although… if it weren’t for the photo… We wouldn’t have fallen into that pit…){/i}"
    k "{i}(And… Hiro wouldn’t have told me that he-){/i}"

    show cg hiro6_1 with Dissolve(0.25)
    hi "I really like you, Keitaro."
    $ renpy.pause (2.0, hard=True)

    hide cg hiro6_1 with Dissolve(0.25)
    hide keitaro2_sleep
    hide keitaro2 thinking2
    show keitaro2_sleep_blush2 at center
    show keitaro2 shy3 at center
    k "{i}(Ah! Why did I suddenly think about that out of nowhere?){/i}"

    hide keitaro2_sleep_blush2
    hide keitaro2 shy3
    show keitaro2_sleep_blush1 at center
    show keitaro2 shy3 at center
    k "{i}(Still… I can’t believe that Hiro said something like that to me…){/i}"
    k "{i}(Not to mention that… he also kissed me…){/i}"
    $ renpy.pause (1.0, hard=True)

    show keitaro2 sad5 at center
    k "{i}(Hiro…){/i}"
    k "{i}(Just how long were you waiting for me…?){/i}"
    k "{i}(Now I feel bad that I didn’t really give you a proper response…){/i}"
    k "{i}(I’m starting to worry about what might happen to our friendship…){/i}"
    $ renpy.pause (1.0, hard=True)

    show keitaro2 pain1 at center
    k "{i}(I need some more time to think about this…){/i}"
    k "{i}(I should really just brush this off my mind and find something else I should do for now…){/i}"

    hide keitaro2_sleep_blush1
    hide keitaro2 pain1
    show keitaro2_sleep at center
    show keitaro2 shy1 at center
    k "{i}(Ah...!){/i}"

    show cg_fade at truecenter
    show fx_journal at fx_pos with Dissolve(0.25)
    k "{i}(That’s right… I haven’t really updated my journal for a while…){/i}"
    k "{i}(I guess this is a good way for me to keep my mind off of everything.){/i}"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day18hiro_afterjournal"
    $ journal_day = 5
    jump journal_start

label day18hiro_afterjournal:
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show hiro_camp at p4_1
    show hiro normal1 at p4_1
    show yoichi2_camp at p4_2
    show yoichi2 thinking2 at p4_2
    show hunter2_camp at p4_3
    show hunter2 normal1 at p4_3
    show natsumi2_camp at p4_4
    show natsumi2 normal2 at p4_4
    voice audio.yoichi_v_annoyed5b2
    yi "You know, it would be easier if we just smash that turd’s face and make him admit what he did in front of the scoutmasters!"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_question1
    n "T-Turd…? You mean Taiga???"

    show yoichi2 playful2 at p4_2
    voice audio.yoichi_v_sarcastic2
    yi "Duh!"

    show hunter2 angry1 at p4_3
    voice audio.hunter_v_yoichi4
    hu "Yoichi! Why do you keep forgetting that we can’t resort to violence? "
    hu "Not only will the scoutmasters punish us, but Keitaro will also be so upset that we did the opposite of what he asked!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_agree1
    hi "Hunter’s right, Wolfboy. As much as I wanna hit those bastards too, Keitaro would never forgive us if he finds out. "
    hi "Plus, it would be really suspicious if Taiga goes confessing to the scoutmasters with a bloody face."

    show yoichi2 angry4 at p4_2
    voice audio.yoichi_v_annoyed1
    yi "Tch. Somehow, I knew you guys were gonna pick the lame option. Fine, what do we need to do then?"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_conjunction2
    hi "Well, we need to get some clues about how the photo was taken in the first place. Then we can maybe use those to prove Keitaro’s innocence."

    show natsumi2 confused2 at p4_4
    voice audio.natsumi_v_confused3e
    n "But how do we get any kind of clues? We’re already too far from the crime scene…"

    show hunter2 thinking2 at p4_3
    voice audio.hunter_v_thinking1
    hu "Maybe we can find some kind of clue on the actual photo? It’s the only real piece of evidence we have after all…"

    hide yoichi2_camp
    hide yoichi2 angry4
    show yoichi_camp at p4_2
    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Hah! Good luck getting that thing – it’s probably in that stupid old man’s office by now."
    yi "There’s no way he’ll just give it to us either!"

    show natsumi2 talking2 at p4_4
    voice audio.natsumi_v_agree8c
    n "That’s true… Sir Goro was really embarrassed by that photo… He probably won’t want it to ever be seen again."
    n "But on the bright side, I didn’t see the scoutmasters dispose or destroy that picture, so I’m sure they’ve kept it safe and hidden somewhere."

    show hiro2 talking2 at p4_1
    voice audio.hiro_v_natsumi1
    hi "Natsumi, you know the scoutmasters better than us! You must know where they keep confiscated items, right?"

    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure2
    n "Well, yes…"
    n "You see, I was cleaning the scoutmaster’s office one day when I stumbled across the drawer…"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_4
    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Since I wanted the whole place to be cleaned, I went in and organized it!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_2
    show yoichi2 playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "Hah! ‘Organize,’ my ass! It sounds like you were just snooping around!"

    show natsumi surprised1 at p4_4
    voice audio.natsumi_v_disagree2
    n "N-No! That’s not it! I would never!"

    show hiro2 confused1 at p4_1
    voice audio.hiro_v_doubt1
    hi "Are you sure that’s even where the photo would be?"

    show natsumi confident1 at p4_4
    voice audio.natsumi_v_iguaranteeit1
    n "There’s nowhere else I would really think it could be…"

    show hiro2 confused2 at p4_1
    voice audio.hiro_v_conjunction2c
    hi "Well, it sounds like that’s the best lead we have right now."

    show hunter2 normal1 at p4_3
    voice audio.hunter_v_suspicious2
    hu "But how do we get the picture? Isn’t the office always occupied by at least one of the scoutmasters?"
    hu "And with Sir Goro here, it’s going to be even harder to get inside and grab that photograph…"

    hide yoichi2_camp
    hide yoichi2 playful3
    show yoichi_camp at p4_2
    show yoichi excited1 at p4_2
    voice audio.yoichi_v_conjunction1e
    yi "I say we sneak in when they’re all asleep!"

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p4_1
    show hiro surprised1 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Oh! Good idea, Wolfboy! If we break in at night while they’re sleeping, there won’t be anyone inside the office!"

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
    n "A-Anyway! Even if we did try and break in, the doors will be locked at night. Scoutmaster Yuri usually keeps the keys in her bag as well…"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_2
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
    voice audio.natsumi_v_annoyed3c
    n "N-Nevermind, it’s a bad idea…"

    show hiro confused2 at p4_1
    voice audio.hiro_v_question1
    hi "W-What? What is it, Natsumi?!"

    show natsumi sad2 at p4_4
    voice audio.natsumi_v_disagree1
    n "N-No… I really don’t want to—"

    hide yoichi2_camp
    hide yoichi2 pout1
    show yoichi_camp at p4_2
    show yoichi angry1 at p4_2
    voice audio.yoichi_v_rush4b
    yi "Speak up or I’ll make you talk!"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_worry2c
    n "A-Alright, alright… calm down, Yoichi…"

    hide natsumi_camp
    hide natsumi worry2
    show natsumi2_camp at p4_4
    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_unsure1a
    n "T-There’s a low-hanging window right behind the office. The lock on it is broken right now…"
    n "Only me, Sir Aiden and Scoutmaster Yoshi know about this… Sir Aiden said that he’ll fix it, but he hasn’t been able to work on it yet…"

    show hunter2 surprised1 at p4_3
    voice audio.hunter_v_wow1
    hu "Wow, Yoichi's right… Natsumi does know a lot about the camp!"

    show hiro talking2 at p4_1
    voice audio.hiro_v_compliment1b
    hi "Good job, Natsumi! That will be our way in! "

    show natsumi2 worry3 at p4_4
    voice audio.natsumi_v_scared3
    n "I already feel bad about getting involved in this…"

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_soo1a
    hu "So, who’s going inside the office to get the picture…?"

    show hiro grin2 at p4_1
    voice audio.hiro_v_idea5
    hi "Good question! Since Natsumi is the most familiar with the office and the camp, I think he should go in."
    hi "That way, we can find the picture as quickly as possible."

    hide natsumi2_camp
    hide natsumi2 worry3
    show natsumi_camp at p4_4
    show natsumi angry2 at p4_4
    voice audio.natsumi_v_question3a
    n "N-No way! Not in a million years! Absolutely not!"

    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_annoyed5b2
    yi "Jeez! What are you freaking out for, Mr. Perfect?"

    show natsumi worry2 at p4_4
    voice audio.natsumi_v_but3
    n "I’ve already said way more than I should about the office! I’m now being complicit in a crime against my scoutmasters!"
    n "If they find out, I could lose my best scout reputation! I’ve had it for three years now!"

    show yoichi sigh1 at p4_2
    voice audio.yoichi_v_sigh1
    yi "Wow, you really are just the most disappointing guy."

    show natsumi worry1 at p4_4
    voice audio.natsumi_v_conjunction5
    n "B-Besides… I won’t fit through the window anyways! "

    hide hiro_camp
    hide hiro grin2
    show hiro2_camp at p4_1
    show hiro2 pout1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmm… You have a point…"

    show natsumi smile1 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Any of you can definitely fit through that window, I can just tell the three of you where the picture is stored exactly!"

    show hunter2 talking2 at p4_3
    voice audio.hunter_v_conjunction2c
    hu "Actually… I don’t think I should go inside either…"
    hu "I-I can’t move well within the dark… I'll probably trip or make a loud noise that could get us caught…"

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p4_3
    show hunter sigh1 at p4_3
    hu "I don't want to be the one who gets us all in trouble…"

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at p4_1
    show hiro compassion3 at p4_1
    voice audio.hiro_v_compassion2
    hi "It’s alright, Hunter. Me and Wolfboy can do it! You two can just stand watch outside for us and tell us if anyone is coming."

    show yoichi excited1 at p4_2
    voice audio.yoichi_v_agree8c2
    yi "Sounds good to me! You better not screw this up, Torch-head!"

    show hiro playful2 at p4_1
    voice audio.hiro_v_celebrate1
    hi "So that settles it! We’ll break in tonight and get the picture!"

    hide natsumi_camp
    hide natsumi smile1
    show natsumi2_camp at p4_4
    show natsumi2 sigh1 at p4_4
    voice audio.natsumi_v_sigh3
    n "I can’t believe we’re doing this…"
    n "I can’t wear my ‘Good Noodle’ badge in good conscience now…"

    hide hunter_camp
    hide hunter sigh1
    show hunter2_camp at p4_3
    show hunter2 compassion3 at p4_3
    voice audio.hunter_v_sympathy2
    hu "It’ll all be worth it when we prove Keitaro’s innocence, Natsumi."

    show natsumi2 talking1 at p4_4
    voice audio.natsumi_v_agree3a
    n "You’re right… I guess if we’re gonna do it for Keitaro’s sake…"

    show hiro grin2 at p4_1
    voice audio.hiro_v_encourage3
    hi "Alright, guys! We can do this, tonight!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_office_sunset with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu

    play sound doorknock
    show goro_camp at center
    show goro talking7 at center
    voice audio.goro_vsh5_line1
    g "Come in."

    show goro_camp at left2
    show goro talking7 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    with dissolve

    voice audio.yoshinori_vsh5_line1
    yo "You wanted to see me, sir?"
    g "*hands over a paper to Yoshinori*"

    play music winter_wolf_slow loop
    show yoshinori surprised3 at right2
    voice audio.yoshinori_vsh5_line2
    yo "Is... Is this an expulsion notice…?"

    show goro talking8 at left2
    voice audio.goro_vsh5_line2
    g "Yes, I have made up my mind. This camp is no place for those two."

    show goro talking9 at left2
    voice audio.goro_vsh5_line3
    g "They have humiliated and disrespected me long enough. And that’s not to mention the distress they caused by running away."
    voice audio.goro_vsh5_line4
    g "They have violated enough rules to make me expel them."

    hide yoshinori_camp
    hide yoshinori surprised3
    show yoshinori2_camp at right2
    show yoshinori2 talking2 at right2
    voice audio.yoshinori_vsh5_line3
    yo "B-But sir, y-you can’t do that!"

    show yoshinori2 talking2 at right2
    voice audio.yoshinori_vsh5_line4
    yo "Those two are good scouts! L-Let me at least talk to them first!"

    hide goro_camp
    hide goro talking9
    show goro2_camp at left2
    show goro2 annoyed2 at left2
    voice audio.goro_vsh5_line5
    g "Don’t you think I’ve already tried that?!"
    voice audio.goro_vsh5_line6
    g "They still haven’t admitted to their mistake!"

    show goro2 angry8 at left2
    voice audio.goro_vsh5_line7
    g "Even after all that’s happened, they still can’t do the mature thing and just admit what they did wrong!"

    show yoshinori2 worry1 at right2
    voice audio.yoshinori_vsh5_line5
    yo "C-Could you give them another chance? M-Maybe they were just scared—"

    show goro2 angry2 at left2
    voice audio.goro_vsh5_line8
    g "Why are you letting them off the hook like that?! They deserve to be disciplined!"
    voice audio.goro_vsh5_line9
    g "I didn’t hear you reprimand your subordinates even once!"

    hide yoshinori2_camp
    hide yoshinori2 worry1
    show yoshinori_camp at right2
    show yoshinori sad3 at right2
    yo "..."

    show goro2 angry1 at left2
    voice audio.goro_vsh5_line10
    g "I made you a scoutmaster so that you could be like me! Not so that you could go soft and forget what it means to discipline ill-mannered scouts!"

    hide yoshinori_camp
    hide yoshinori sad3
    show yoshinori2_camp at right2
    show yoshinori2 angry2 at right2
    voice audio.yoshinori_vsh5_line6
    yo "I did try to be like you, sir! But did you already forget what happened?!"

    show yoshinori2 angry4 at right2
    voice audio.yoshinori_vsh5_line7
    yo "All of the scouts stopped respecting me… because of the way YOU ordered me to act!"
    voice audio.yoshinori_vsh5_line8
    yo "That’s what made most of them leave in the first place!"

    show yoshinori2 angry3 at right2
    voice audio.yoshinori_vsh5_line9
    yo "Just when I thought you finally had a change of heart when you joined the search for Hiro and Keitaro."
    voice audio.yoshinori_vsh5_line10
    yo "I’ve always looked up to you, sir. I had always thought that you were someone I should aspire to be like."
    voice audio.yoshinori_vsh5_line11
    yo "But when I look at you now… it’s you who’s changed for the worse, sir."

    show yoshinori2 angry4 at right2
    voice audio.yoshinori_vsh5_line12
    yo "Hiro and Keitaro ran away because you frightened them! I’ve never seen those boys look so afraid during their stay here in this camp!"
    voice audio.yoshinori_vsh5_line13
    yo "You told them they were being expelled! It’s only natural they wanted to get as far away from you as possible!"

    show goro2 angry5 at left2
    voice audio.goro_vsh5_line11
    g "Don’t you raise your voice at me!"

    hide yoshinori2_camp
    hide yoshinori2 angry4
    show yoshinori_camp at right2
    show yoshinori sad2 at right2
    voice audio.yoshinori_vsh5_line14
    yo "I’m sorry, sir. But I can’t just sit idly by… I promised myself I’d bring back the Camp Buddy you built."
    voice audio.yoshinori_vsh5_line15
    yo "The Camp Buddy that I grew up with! The one I dreamed of working at!"

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at right2
    show yoshinori2 angry1 at right2
    voice audio.yoshinori_vsh5_line16
    yo "That’s the whole reason I became a scoutmaster in the first place!"

    hide goro2_camp
    hide goro2 angry5
    show goro_camp at left2
    show goro angry7 at left2
    g "..."

    hide yoshinori2_camp
    hide yoshinori2 angry1
    show yoshinori_camp at right2
    show yoshinori talking5 at right2
    voice audio.yoshinori_vsh5_line17
    yo "Respect is something you earn. Fear is something you force."
    voice audio.yoshinori_vsh5_line18
    yo "The scouts don’t respect you, sir. They’re terrified of you. "

    show yoshinori talking6 at right2
    voice audio.yoshinori_vsh5_line19
    yo "I thought a buddy was always supposed to show a bright smile on his face…"
    voice audio.yoshinori_vsh5_line20
    yo "I can’t believe those words came from someone who now can’t do anything but frown at every little bad thing that happens!"

    show yoshinori talking5 at right2
    voice audio.yoshinori_vsh5_line21
    yo "What happened to you, sir…? Have you really given up on yourself?"
    voice audio.yoshinori_vsh5_line22
    yo "You used to tell me that this place is what gave you happiness…"

    show yoshinori sad2 at right2
    voice audio.yoshinori_vsh5_line23
    yo "But why can’t I feel that at all from you anymore..?"
    yo "..."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at right2
    show yoshinori2 angry6 at right2
    voice audio.yoshinori_vsh5_line24
    yo "I… I’ll go talk to them myself."

    hide yoshinori2_camp
    hide yoshinori2 angry6
    with dissolve

    show goro angry4 at left2
    g "..."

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

    show aiden2 surprised2 at center
    voice audio.aiden_v_wait1
    a "W-Whoa there! Slow down, Yoshi!"

    show yuri sad3 at left
    voice audio.yuri_v_thinking1
    yu "W-We heard what happened, Yoshi… "
    yu "You and Dad are both upset right now… Maybe you both need some time to calm down…?"

    hide yoshinori_camp
    hide yoshinori sad4
    show yoshinori2_camp at right
    show yoshinori2 angry2 at right
    voice audio.yoshinori_v_disagree1
    yo "H-How can I calm down when the scout who’s done the most for this camp is about to be expelled?!"

    show yuri worry4 at left
    voice audio.yuri_v_yoshinori6
    yu "Yoshi… "

    show yoshinori2 angry3 at right
    voice audio.yoshinori_v_idea1
    yo "I’m going to talk to them myself and find out what really happened!"

    show yoshinori2_camp at right2
    show yoshinori2 angry3 at right2
    show aiden2_camp at left4
    show aiden2 surprised2 at left4
    with move

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at left4
    show aiden annoyed3 at left4
    voice audio.aiden_v_yoshinori2
    a "Enough, Yoshi. You might end up scolding them both too."

    show aiden talking2 at left4
    voice audio.aiden_v_thinking1
    a "Let them rest, they had such a long day. And I’m sure you need it as well."

    voice audio.aiden_v_agree3p
    a "We’ll talk to them later, alright?"

    yo "..."

    show aiden talking5 at left4
    voice audio.aiden_v_idea1
    a "Hey, I know! How about we go have a drink? I’ll shell out that booze I’ve been saving since last year! That should help you relax a little!"

    hide yoshinori2_camp
    hide yoshinori2 angry3
    show yoshinori_camp at right2
    show yoshinori sigh3 at right2
    voice audio.yoshinori_v_sigh2
    yo "A-Alright…"

    hide aiden_camp
    hide aiden talking5
    hide yoshinori_camp
    hide yoshinori sigh3
    with dissolve

    show yuri_camp at center
    show yuri sigh2 at center
    with move

    voice audio.yuri_v_sigh1
    yu "*sigh* Maybe this camp really is destined to be shut down…"

    voice audio.yuri_v_ohdear1
    yu "If this keeps up, Yoshi and Dad will no longer get along…"
    yu "I should try calm down my dad as well…"

    hide yuri_camp
    hide yuri sigh2
    with dissolve

    show taiga3_camp at center
    show taiga angry3 at center
    with dissolve

    voice audio.taiga_v_annoyed1b
    t "W-What…?! Those idiots still aren’t expelled?!"

    show taiga angry3 at center
    t "I was so sure that the old man said he would expel those two as soon as possible!"
    t "It’s because of that stupid Yoshinori! "

    show taiga angry6 at center
    voice audio.taiga_v_angry3a
    t "Grrr… I wish they would have just rotted in that stupid hole!"
    t "What did that stupid brat do to gain Yoshinori’s trust so much?!"

    show taiga angry3 at center
    voice audio.taiga_v_rage2
    t "I just don’t get it!! It’s not fair!"
    t "If that stupid old geezer doesn't kick them out soon, then what was the point of all this?!"

    show taiga annoyed4 at center
    voice audio.taiga_v_angry4a
    t "He'd better get rid of them soon... Or else..."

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

    scene bg_campsite_night_lightsoff with fade
    $ location = location_campsite
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show hiro_sleep at center
    show hiro annoyed3 at center
    voice audio.hiro_v_ugh2
    hi "Ugh… Where are those three?! This is when we were supposed to meet up!"
    hi "They better not have bailed on the plan…"

    show hiro_sleep at p4_1
    show hiro annoyed3 at p4_1
    with move

    show natsumi2_sleep at p4_2
    show natsumi2 normal1 at p4_2
    show yoichi2_sleep at p4_3
    show yoichi2 normal1 at p4_3
    show hunter2_sleep at p4_4
    show hunter2 shy2 at p4_4
    with dissolve

    voice audio.hunter_v_apology5
    hu "S-Sorry we’re late, Hiro!"

    show hiro angry3 at p4_1
    voice audio.hiro_v_hmph2
    hi "What took you guys so long? I was about to go all by myself!"

    hide yoichi2_sleep
    hide yoichi2 normal1
    show yoichi_sleep at p4_3
    show yoichi angry5 at p4_3
    voice audio.yoichi_v_natsumi2
    yi "Mr. Perfect here was freaking out, so we had to calm him down first and assure him the scoutmasters wouldn’t see us."

    show natsumi2 worry2 at p4_2
    voice audio.natsumi_v_thinking2a
    n "The scoutmasters have been extra tense all day… if they find us out here we’ll get punished for sure!"
    n "I can’t stand the thought of it… It gives me the chills…!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_doubt1
    hi "For real? Chill out, Natsumi. The scoutmasters are fast asleep. There’s no way they’ll notice us out of bed!"

    show hunter2 shy2 at p4_4
    voice audio.hunter_v_doubt3
    hu "Guys, we better get this started… Where exactly can they find the photo, Natsumi?"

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
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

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
    hi "Shut up, Wolfboy! Just look for the picture! I’ll look in the bookcase and you look in the drawers!"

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

    show natsumi2_sleep at left2
    show natsumi2 worry2 at left2
    show hunter_sleep at right2
    show hunter normal1 at right2
    voice audio.natsumi_v_annoyed3b
    n "What is taking them so long…?! They should have been finished by now…"

    show hunter surprised2 at right2
    voice audio.hunter_v_natsumi5
    hu "Natsumi! It’s Scoutmaster Yoshi! And he's coming this way!"

    hide natsumi2_sleep
    hide natsumi2 worry2
    show natsumi_sleep at left2
    show natsumi panic2 at left2
    voice audio.natsumi_v_question3a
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
    voice audio.yoshinori_v_drunkthinking1b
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
    yo "Has anybody seen my hat? Did you take my hat, Natsumi?! Is that why you’re looking so suspicious?!" with vpunch

    voice audio.natsumi_v_question3a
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
    n "I-Intoxicated…?! I didn’t know Scoutmaster Yoshi even drank!"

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
    voice audio.yoshinori_v_compassion4e
    yo "Aww~ Did Aiden cook for me again? He’s just the sweetest guy!"
    yo "All the other staff already quit this camp except for him, you know?"

    show yoshinori sad1 at left
    voice audio.yoshinori_v_hiccups1f
    yo "I sure hope he doesn’t leave me too! I’d be *hic*… so sad if he does."

    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking2a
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
    voice audio.hunter_v_err1b1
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
    n "Scoutmaster Yoshi was here a while ago! Good thing we managed to brush him off!"

    show hiro annoyed1 at p4_3
    voice audio.hiro_v_hmph1
    hi "Don’t blame me! We could’ve gotten it faster if it weren’t for Yoichi‘s butt being stuck in that window!"

    show yoichi2 annoyed2 at p4_4
    voice audio.yoichi_v_annoyed5a2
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
    hu "I’m sure you haven’t been able to rest properly yourself either, Hiro."

    show hiro tired1 at p4_3
    voice audio.hiro_v_agree2b
    hi "*yawn* That’s true… We won’t be able to learn anything else tonight, I guess. Let’s check it out first thing tomorrow when we wake up!"

    show yoichi2 tired1 at p4_4
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh. Finally! A chance to get some sleep!"

    show hiro talking1 at p4_3
    voice audio.hiro_v_shush2a
    hi "Don’t forget! Not a word of this to Keitaro!"

    show natsumi grin1 at p4_1
    voice audio.natsumi_v_agree5a
    n "R-Right…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day19_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
