label day22_hiro:
    $ day = timeline_day22
    $ day_num = "Day 22"
    $ time = timeline_timeday
    $ location = location_office
    scene bg_office_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music camping_time loop

    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro talking8 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    voice audio.goro_v_agree3b
    g "Alright, we have gathered here today to discuss the camp’s future!"
    g "We’re all aware of the camp’s current situation. We have to make some changes around here if we want to keep this place open, and we need to make them fast."

    show goro confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "The main problem is with the camp’s finances. With no sponsors to back us up, we are barely holding this place together with the funds we have in reserve."

    show aiden talking2 at p4_4
    voice audio.aiden_v_idea1
    a "Can’t we cut down on the bills or something? Maybe we can save some money on water or power!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "We’ve already lowered the electricity usage to the bare minimum."
    yu "The cabins not in use don’t even have any power or water going to them, and all of the scouts already know to conserve."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1a
    g "Cutting down on expenses won’t solve this situation. We’re bound to close down if we don’t get a new investor."

    show yoshinori talking6 at p4_3
    voice audio.yoshinori_v_agree1a
    yo "You’re right, sir. With minimal funds, we’ll be struggling with our monthly bills and we may not be able to provide a variety of activities for our campers in the future."

    show goro talking7 at p4_2
    voice audio.goro_v_agree5
    g "Precisely. If we settle for fewer, half-hearted activities, campers will only lose interest."

    show yuri thinking1 at p4_1
    voice audio.yuri_v_thinking2
    yu "And with less interest in the camp, we’d have fewer and fewer enrollees…"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 sad4 at p4_4
    voice audio.aiden_v_sympathy1
    a "And with fewer enrollees… we won’t even have the budget to pay our bills… We’ll run out of funds eventually and…"

    show goro sad6 at p4_2
    voice audio.goro_v_agree6
    g "That’s right. We’ll be bankrupt."

    show aiden2 sad1 at p4_4
    voice audio.aiden_v_scared1
    a "Isn’t there anything we can do then? Don’t you have investor friends, Gramps?!"

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_aiden2
    yo "Aiden, it doesn’t work like that… Investing in a place like Camp Buddy means a lot of money."

    show goro talking1 at p4_2
    voice audio.goro_v_conjunction3c
    g "In addition, persuading an investor might be out of the question right now, considering our reputation and the recent shutdown of our two other branches."

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "How about we focus instead on getting more recruits for the next summer while we look for probable investors? "
    yo "I’m sure if we gather enough enrollees, the funds will allow us to run the camp for another year. We can keep it running like that until we find an investor."

    show goro talking2 at p4_2
    voice audio.goro_v_agree2a
    g "That is the only option we have given the circumstances."
    g "But then again, based on this year’s statistics, the amount of enrollees has dropped significantly."
    g "It may be due to last year’s events and the closing down of our two branches."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1b
    g "How can we possibly turn that around?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_idea2
    yo "I have an idea, sir."
    yo "How about we overhaul the current camp setup?"

    voice audio.yoshinori_v_conjunction8e
    yo "We can improve our existing facilities and conceptualize new activities, and on top of that, we make a full-blown ad campaign to generate publicity for Camp Buddy!"

    show yuri confused2 at p4_1
    voice audio.yuri_v_question2
    yu "Isn’t that too risky, Yoshi..? Using the only funds we have left on something that might not work?"

    show goro talking2 at p4_2
    voice audio.goro_v_agree5
    g "That is true, dear. Although, I believe it’s a risk worth taking."

    hide aiden2_camp
    hide aiden2 sad1
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_happy2
    a "Yeah...! If we don’t take this chance, we’ll be forced to close down, anyway! So, why not go all out now?"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking3 at p4_3
    voice audio.yoshinori_v_disagree2
    yo "We don’t have to use up all our reserved funds! I was going to suggest that we have some sort of fundraising campaign!"
    yo "We could get the community involved to help out the camp!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking2 at p4_2
    voice audio.goro_v_question1
    g "You can’t be serious, Yoshinori. Everyone in town has heard the rumors about the camp."

    show goro2 angry7 at p4_2
    voice audio.goro_v_cocky2
    g "They’ll laugh in our faces when we ask them for help, and I can’t blame them!"
    g "This was a bad idea… I shouldn’t have dragged you all into this as well."

    show yoshinori2 talking6 at p4_3
    voice audio.yoshinori_v_goro8
    yo "W-Wait, sir! You shouldn’t have to shoulder this burden alone!"
    yo "Everyone needs to do their part too! After all, we're a family here, remember?"

    hide yoshinori2_camp
    hide yoshinori2 talking6
    show yoshinori_camp at p4_3
    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_aimforbest1
    yo "We just need to do our best and get everyone to work as a team."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_2
    show goro confused1 at p4_2
    voice audio.goro_v_confused2a
    g "Then tell me… Just how do you plan to carry out this fundraising campaign?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction1
    yo "We can go door to door! Our scouts can participate in these activities as well! Together, we’ll get people to support the camp!"

    hide goro_camp
    hide goro confused1
    show goro2_camp at p4_2
    show goro2 surprised1 at p4_2
    voice audio.goro_v_insult1a
    g "Y-You’ve got to be kidding me! Can we really stoop so low?! It’s humiliating to go door to door and beg!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "Actually, Dad, it’s not that uncommon. There are quite a few organizations that go around town asking for help from the general public!"
    yu "And besides, it wouldn’t just be to earn donations – we could also spread information about the camp to the community to draw in more recruits!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "That’s right, Yuri! We can make some flyers like we used to do! If I remember correctly, most of our enrollees this year only joined the camp thanks to those old flyers!"

    show goro2 talking4 at p4_2
    voice audio.goro_v_confused3a
    g "But hiring someone to produce new flyers… that would be even more expensive! We’d just be sinking money into something without a guaranteed pay-off…"

    show yuri confident2 at p4_1
    voice audio.yuri_v_disagree1a
    yu "That’s not true, Dad! We have lots of campers here who are quite talented and would be more than happy to participate in making some posters!"
    yu "In fact, I believe Mr. Springfield and Mr. Fitzpatrick would both be excited to have an art project to work on!"

    show aiden talking1 at p4_4
    voice audio.aiden_v_idea1
    a "Oh, and I could make some baked goods to sell! Everybody loves a good cookie or cupcake~"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p4_4
    show aiden2 grin2 at p4_4
    voice audio.aiden_v_unsure3b
    a "What better way to wash out the bad taste of our old reputation than with sweets?"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at p4_2
    show goro talking8 at p4_2
    voice audio.goro_v_worry1a
    g "I’m still not sure…"
    g "These are time-consuming tasks, and I don’t know if I can organize them all alone…"

    hide aiden2_camp
    hide aiden2 grin2
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_response2
    a "You’re not alone, Gramps! We’re your loyal scoutmasters, here to support you!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_excited5
    yu "You can leave announcing the activities to me and Aiden, Dad! I’m sure they’ll all be thrilled to help!"
    yu "This is exciting! Come on, Aiden! Let’s go gather the scouts now!"

    show yuri_camp at right
    show yuri normal1 at right
    with move

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 surprised5 at p4_4
    voice audio.aiden_v_surprised4b
    a "W-Whoa!"

    hide yuri_camp
    hide yuri normal1
    hide aiden2_camp
    hide aiden2 surprised5
    with moveoutright

    show goro_camp at left2
    show goro sigh2 at left2
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    with move

    hide goro_camp
    hide goro sigh2
    show goro2_camp at left2
    show goro2 surprised4 at left2
    voice audio.goro_v_yuri7
    g "Y-Yuri-! *sigh*"

    show yoshinori serious1 at right2
    yo "..."

    show goro2 angry7 at left2
    voice audio.goro_v_ignored1
    g "*ehem*"
    g "I’ll be focusing on scouting potential investors while you all are busy!"

    hide yoshinori_camp
    hide yoshinori serious1
    show yoshinori2_camp at right2
    show yoshinori2 excited1 at right2
    voice audio.yoshinori_v_compliment1b
    yo "That’s a great idea, sir! I can begin upgrading some of the camp’s facilities in the meantime! "
    yo "You can leave all the supervision work to me! You don’t have to worry about this at all, sir!"

    show goro2 talking2 at left2
    voice audio.goro_v_expectation3
    g "Alright, Yoshinori. I’m counting on you. You’re dismissed!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at right2
    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree5b2
    yo "Yes, sir!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show goro2_camp at center
    show goro2 smile1 at center
    with move

    voice audio.goro_v_impressed2a
    g "You’ve really grown to be such a dependable leader, Yoshinori."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play music warm_touch loop
    play bgsound birds loop

    show aiden_camp at left2
    show aiden talking1 at left2
    show yuri_camp at right2
    show yuri normal1 at right2
    voice audio.aiden_v_goodmorning1a
    a "Rise and shine, sleepyheads! It’s time to get the day started!"

    show yuri talking1 at right2
    voice audio.yuri_v_agree1b
    yu "That’s right! We have a special activity planned for you all today!"

    show aiden_camp at left
    show aiden talking1 at left
    show yuri_camp at center
    show yuri talking1 at center
    with move

    show natsumi_sleep at right
    show natsumi talking2 at right
    with dissolve

    voice audio.natsumi_v_surprised1
    n "Oh! Good morning, Sir Aiden, Ms. Yuri!"
    n "I-I apologize, we must have overslept this morning!"

    show yuri talking1 at center
    voice audio.yuri_v_agree2a
    yu "That’s alright, Natsumi! Go and wake everyone up then gather them in the mess hall."
    yu "We’ll be on our way to go and wake the other scouts as well so don’t take too long, okay? "

    show natsumi talking1 at right
    voice audio.natsumi_v_agree1a
    n "Yes, ma’am!"

    hide aiden_camp
    hide aiden talking1
    hide yuri_camp
    hide yuri talking1
    with dissolve

    show natsumi_sleep at p4_1
    show natsumi talking4 at p4_1
    with move

    n "Everyone, it’s time to wake up! The scoutmasters have an activity planned for us!"

    show hiro2_sleep at p4_2
    show hiro2 tired1 at p4_2
    with dissolve

    voice audio.hiro_v_yawn1d
    hi "*yawn* What kind of activity, Natsumi?"

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p4_1
    show natsumi2 thinking3 at p4_1
    voice audio.natsumi_v_unsure1
    n "Well… To be honest, I’m not sure. The scoutmasters didn’t say!"

    show yoichi2_sleep at p4_3
    show yoichi2 annoyed2 at p4_3
    with dissolve

    voice audio.yoichi_v_apology2
    yi "It’ll probably be something lame like arts and crafts."

    hide natsumi2_sleep
    hide natsumi2 thinking3
    show natsumi_sleep at p4_1
    show natsumi amazed1 at p4_1
    voice audio.natsumi_v_impressed2
    n "I’m surprised to see you up, Yoichi!"

    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_rage3
    yi "Shut up, Mr. Perfect."

    show hunter_sleep at p4_4
    show hunter talking3 at p4_4
    with dissolve

    voice audio.hunter_v_greeting2
    hu "Good morning, everyone…"

    hide hiro2_sleep
    hide hiro2 tired1
    show hiro_sleep at p4_2
    show hiro talking1 at p4_2
    voice audio.hiro_v_surprised1a
    hi "Oh hey, Hunter! You’re up early too!"

    show natsumi laugh1 at p4_1
    voice audio.natsumi_v_laugh2
    n "It’s unusual to see you so unsurprised by Hunter now, Hiro."

    hide hiro_sleep
    hide hiro talking1
    show hiro2_sleep at p4_2
    show hiro2 talking3 at p4_2
    voice audio.hiro_v_conjunction2b
    hi "Well.. we’ve been together for a few weeks now! I already got used to it!"

    hide natsumi_sleep
    hide natsumi laugh1
    show natsumi2_sleep at p4_1
    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_conjunction1
    n "Anyway, we should get changed into our uniforms now!"

    show hunter talking2 at p4_4
    voice audio.hunter_v_suspicious2
    hu "Should we wake Keitaro up? He’s still asleep over there."

    hide hiro2_sleep
    hide hiro2 talking3
    show hiro_sleep at p4_2
    show hiro confident1 at p4_2
    voice audio.hiro_v_confident2
    hi "Leave him to me! You guys go ahead and get changed!"

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p4_1
    show natsumi smile1 at p4_1
    voice audio.natsumi_v_agree5a
    n "Alright! We’ll be going ahead then!"

    hide natsumi_sleep
    hide natsumi smile1
    hide yoichi2_sleep
    hide yoichi2 annoyed1
    hide hunter_sleep
    hide hunter talking2
    with dissolve

    show hiro_sleep at center
    show hiro playful2 at center
    with move

    voice audio.hiro_v_keitarosexy1a1
    hi "Hehe! Good morning, Keitaro~"

    voice audio.keitaro_v_snore1a
    k "Zzzzz….zzzzz…."

    hide hiro_sleep
    hide hiro playful2
    show hiro2_sleep at center
    show hiro2 compassion2 at center
    voice audio.hiro_v_sad3
    hi "Aww, he’s still knocked out! He always was a hard sleeper!"

    hide hiro2_sleep
    hide hiro2 compassion2
    show hiro_sleep at center
    show hiro laugh2 at center
    voice audio.hiro_v_laugh2
    hi "Hehe! Wake up already, sleepyhead!"

    show hiro_sleep at left2
    show hiro laugh2 at left2
    with move

    show keitaro2_sleep at right2
    show keitaro2 tired2 at right2
    with dissolve


    k "Nnn… What’s going on…?"

    hide hiro_sleep
    hide hiro laugh2
    show hiro2_sleep at left2
    show hiro2 talking3 at left2
    voice audio.hiro_v_conjunction2
    hi "You just missed out on Bro-Aiden and Ms. Yuri! They stopped by to tell us about an activity in the mess hall!"

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_surprised8
    k "E-Eh?! I slept through them coming in here?! That’s embarrassing!!"
    k "Where is everyone else?! Have they already left for the activity?"

    hide hiro2_sleep
    hide hiro2 talking3
    show hiro_sleep at left2
    show hiro talking2 at left2
    voice audio.hiro_v_disagree3
    hi "No, of course not, silly! They just woke up too. They all went to the bathroom to get ready while I got you up~"

    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Oh, phew… I was worried for a second. Come on, let’s get changed quick! I don’t want to make them wait…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show natsumi_camp at p5_1
    show natsumi talking4 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.natsumi_v_rush2
    n "Come on! Hurry up and sit down everyone! The scoutmasters are about to start!"
    n "I can’t believe we’re almost late!"

    hide natsumi_camp
    hide natsumi normal1
    hide hiro_camp
    hide hiro normal1
    hide keitaro_camp
    hide keitaro normal1
    hide hunter_camp
    hide hunter normal1
    hide yoichi2_camp
    hide yoichi2 normal1
    with dissolve

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking3 at center
    show aiden_camp at right
    show aiden normal1 at right
    with dissolve

    voice audio.yoshinori_v_greeting2
    yo "Ahem. Attention, campers! We have an exciting activity for you today!"
    yo "This activity is especially for your fun and leisure, so I hope you all enjoy working with us today! "

    voice audio.yoichi_v_goodbye2
    yi "I’m out then! Later!"

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    show yoshinori_sweat2 at center
    voice audio.yoshinori_v_yoichi2
    yo "W-Wait! Yoichi, y-you should help too!"

    show yuri sigh2 at left
    voice audio.yuri_v_sigh1
    yu "*sigh* Why don’t you just tell them the truth, Yoshi? Then I’m sure Mr. Yukimura’s attitude will change."

    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide yoshinori_sweat2
    show yoshinori_camp at center
    show yoshinori sad2 at center
    voice audio.yoshinori_v_but2
    yo "But I don’t know if we should concern-"

    show aiden talking3 at right
    voice audio.aiden_v_hey1
    a "Hey, this morning weren’t you the one who said we shouldn’t hide things because we’re a family?"

    show yoshinori sigh2 at center
    voice audio.yoshinori_v_sigh1
    yo "*sigh* You’re right…"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_request2
    yo "Alright, campers! Listen up. We've gathered you here today because we need your help!"
    yo "Most of you aren't aware of it, and I didn't want to burden you with it... but..."

    show yoshinori sigh1 at center
    voice audio.yoshinori_v_sigh1
    yo "I regret to inform you all that Camp Buddy is in a tight situation... But after discussing it with your scoutmasters and our camp president, we've come up with a solution!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_conjunction5a
    yo "We are all a big family here and every family should deal with their problems openly and together."
    yo "Thus, we’ll be asking for all of your help to get the camp back on its feet!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_request2
    yo "We’ve decided to hold a fundraising activity and an advertisement campaign for all of you to participate in!"
    yo "We'll all be doing this to promote the camp better and hopefully gather more recruits for next year!"

    show yoshinori talking3 at center

    yo "We’ll need all of you to participate in a variety of activities, ranging from making flyers and brochures, baking cookies, and going door to door around the local community. What do you all say?"

    hide yuri_camp
    hide yuri sigh2
    hide yoshinori_camp
    hide yoshinori talking3
    hide aiden_camp
    hide aiden talking3
    with dissolve

    show natsumi_camp at p5_1
    show natsumi grin1 at p5_1
    show hiro_camp at p5_2
    show hiro excited1 at p5_2
    show keitaro_camp at p5_3
    show keitaro excited1 at p5_3
    show hunter_camp at p5_4
    show hunter smile3 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_happy2
    k "Guys! This is our chance to help the camp!"

    show natsumi excited1 at p5_1
    voice audio.natsumi_v_yeah1
    n "Y-You’re right, Keitaro! I’m so glad the scoutmasters are letting us work too!"
    n "We’ll get the chance to show the community all the excellent skills we’ve learned here while giving them the opportunity to give back at the same time!"

    show hunter excited1 at p5_4
    voice audio.hunter_v_compliment1c1
    hu "It sounds like something totally new to do as well… I’m sure this will be fun!"

    show hiro talking2 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Ohhh, maybe some new campers will see those flyers just like I did and decide to come!"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh2
    k "Plus, it's a bunch of group activities! I can't wait to work on them with everyone!"

    hide natsumi_camp
    hide natsumi excited1
    hide hiro_camp
    hide hiro talking2
    hide keitaro_camp
    hide keitaro laugh2
    hide hunter_camp
    hide hunter excited1
    hide yoichi2_camp
    hide yoichi2 normal1
    with dissolve

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori compassion3 at center
    show aiden_camp at right
    show aiden grin1 at right
    with dissolve

    voice audio.yoshinori_v_gratitude2
    yo "I am truly touched by all of your devotion to the camp, and your willingness to help us in our time of need!"
    yo "You’ve all grown to be such wonderful scouts, always smiling and working through difficult times!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_laugh1
    yo "You must all think of Camp Buddy as a second home just like I have!"
    yo "Why, I remember when I was your ages-"

    show yuri thinking1 at left
    voice audio.yuri_v_yoshinori5
    yu "Yoshi? Maybe we should move on to the actual activities?"

    show yoshinori compassion3 at center
    voice audio.yoshinori_v_ignored1
    yo "Oh. Right!"

    show yoshinori talking1 at center
    voice audio.Yoshinori_v_conjunction1a
    yo "As I was saying earlier, there are a few different activities we will be performing to get ready for our fundraiser!"
    yo "I’ll be in charge of getting the word out to the public – we will be going door to door to promote Camp Buddy, handing out flyers to promote our camp and gather potential enrollees for next year!"

    show yuri laugh2 at left
    voice audio.yuri_v_giggle2
    yu "I’ll be making the brochures with everyone who wants to be creative and help!"

    show aiden grin2 at right
    voice audio.aiden_v_atyourservice1
    a "And I’ll be hosting a little bake sale! Anyone with a keen cooking sense should come see me!"

    show yoshinori smile1 at center
    voice audio.yoshinori_v_thinking1
    yo "All of you are free to volunteer for any of the different programs you want to work with."

    voice audio.yoshinori_v_conjunction6a
    yo "Also, if you come up with an idea of your own that could help, don’t hesitate to speak to us! We’d love to hear them!"
    yo "Alright, everyone please think about which activities you want to do, and come to the appropriate scoutmaster to get started!"

    hide yoshinori_camp
    hide yoshinori smile1
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center

    yo "Dismissed!"

    hide yuri_camp
    hide yuri laugh2
    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide aiden_camp
    hide aiden grin2
    with dissolve

    show natsumi2_camp at p5_1
    show natsumi2 normal1 at p5_1
    show hiro_camp at p5_2
    show hiro excited1 at p5_2
    show keitaro_camp at p5_3
    show keitaro excited2 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_excited1
    k "This is exciting! There are so many different activities for us to try!!"
    k "What is everyone going to volunteer to work on?"

    show natsumi2 thinking2 at p5_1
    voice audio.natsumi_v_thinking3a
    n "I’m thinking of trying some of the advertising activities!"

    show hunter talking2 at p5_4
    voice audio.hunter_v_conjunction2a
    hu "Ms. Yuri mentioned something about art. I might volunteer for that…"
    hu "How about you, Yoichi?"

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_thinking1
    yi "I’ll do whatever that Sheriff Brokeback tells me to do."

    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh2
    hi "I kinda got my eye on that bake sale, though!"

    show keitaro smile1 at p5_3
    voice audio.keitaro_v_laugh4
    k "I already knew that you were going for that one as soon as Sir Aiden said it."

    show hiro surprised1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oh! You should come with me, Keitaro! I’ll bake you all kinds of yummy cookies!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Alright, Hiro! But I don’t think you should be baking the cookies for me."

    show hiro talking1 at p5_2
    voice audio.hiro_v_surprised1b
    hi "Oh, right. Well, you can still try some samples!"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_1
    show natsumi talking1 at p5_1
    voice audio.natsumi_v_impressed2
    n "Looks like you guys have decided as well! I guess we’ll see each other again after we finish our activities for the day!"

    show hiro grin1 at p5_2
    voice audio.hiro_v_agree2a
    hi "Yup! "

    show natsumi smile1 at p5_1
    voice audio.natsumi_v_goodbye1
    n "We’ll be on our way then! Have fun, guys!"

    hide natsumi_camp
    hide natsumi smile1
    hide hunter_camp
    hide hunter talking2
    hide yoichi2_camp
    hide yoichi2 talking1
    with dissolve

    show hiro_camp at p4_1
    show hiro grin1 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    with move

    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_greeting3c
    yo "Hello, boys! Have you two decided what you’re going to be doing to help?"

    show aiden talking2 at p4_4
    voice audio.aiden_v_surprised2b
    a "Oh! Let me guess! You’re gonna help me out with the baking, right, Hiro?"

    show hiro talking2 at p4_1
    voice audio.hiro_v_agree2f
    hi "You bet, bro! I wouldn’t miss out on the chance to do some cooking with you!"

    show hiro laugh2 at p4_1
    voice audio.hiro_v_laugh2
    hi "Keitaro here will be coming too! He’s gonna help us both!"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 playful1 at p4_4
    voice audio.aiden_v_agree2b
    a "Well, I could always use more hands in the kitchen~"
    a "Let’s get going then!"

    show yoshinori surprised1 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh, before you go, can I have a word with Keitaro?"

    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_yoshinori3
    k "Oh, sure thing! What is it, sir?"

    hide aiden2_camp
    hide aiden2 playful1
    show aiden_camp at p4_4
    show aiden talking1 at p4_4
    voice audio.aiden_v_goodbye2
    a "Don’t hold him for too long, alright? We’ll be going ahead!"

    show hiro smile1 at p4_1
    voice audio.hiro_v_goodbye1
    hi "Bye, Keitaro! See you soon~!"

    hide hiro_camp
    hide hiro smile1
    hide aiden_camp
    hide aiden talking1
    with dissolve

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p4_2
    show keitaro2 thinking3 at p4_2
    voice audio.keitaro_v_goro3
    k "What can I help you with, sir?"

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, this is unrelated to the activity today."
    yo "I just happened to be chatting with Yuri, and she mentioned that she gave you a journal, correct?"

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_yessir1b
    k "Oh yes, sir! I’ve been writing everything that’s happened at camp in it!"
    k "I’m really loving being able to put stories down with the pictures I take!"

    show yoshinori amazed1 at p4_3
    voice audio.yoshinori_v_impressed4
    yo "That’s great! I wish I would have thought about that when I was a scout!"

    show yoshinori compassion1 at p4_3
    voice audio.yoshinori_v_apology1
    yo "I apologize if this is imposing on you, but do you mind if I could read your journal at some point?"
    yo "I’d love to see your thoughts on all of the camp’s activities so far, and maybe use them to make next year even better!"

    show yoshinori compassion2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I was thinking it could be useful as some sort of feedback on my performance as a scoutmaster! I really want to grow more as a leader!"

    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_surprised7
    k "Eh?! You really wanna read my journal, Scoutmaster Yoshi?"

    show yoshinori grin1 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "That's right! I’m sure it’ll be really helpful when planning for next year’s activities!"

    show keitaro excited1 at p4_2
    voice audio.keitaro_v_sure2
    k "I-I’d love to show you!! I’ve been recording everything, ever since the day I got it!"

    show keitaro talking3 at p4_2
    voice audio.keitaro_v_but2
    k "Although I haven’t been able to update it because of all that’s happened lately and getting sick…"
    k "Is it alright if I add some new stories to it first before I let you borrow it?"

    hide yoshinori_camp
    hide yoshinori grin1
    show yoshinori2_camp at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_agree2a
    yo "Oh, certainly! I’d love to see an up-to-date version!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_gratitude1
    yo "Thank you for being so willing to share, Keitaro!"

    show keitaro excited1 at p4_2
    voice audio.keitaro_v_excited3
    k "Of course, Scoutmaster Yoshi! I’m really excited for you to read it!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction7b
    yo "Anyway, I won’t keep you any longer! You should go catch up with Aiden and Hiro!"

    show keitaro smile1 at p4_2
    voice audio.keitaro_v_agree4b
    k "Right! Thanks again, Scoutmaster Yoshi!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide keitaro_camp
    hide keitaro smile1
    with dissolve

    show taiga2_camp at center
    show taiga2 angry1 at center
    with dissolve

    t "..."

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

    show hiro_camp at center
    show hiro normal1 at center
    show aiden_camp at right
    show aiden normal1 at right

    show keitaro_camp at left
    show keitaro panic1 at left
    with dissolve

    voice audio.keitaro_v_aah2
    k "Ah! Sorry I’m late…!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_thinking3a
    hi "What took you so long, Keitaro? We were waiting for you to get started!"

    show keitaro sad2 at left

    k "I’m sorry! I just went back to our cabin to get my journal!"

    show hiro2 confused1 at center
    voice audio.hiro_v_question1
    hi "Eh? Why’s that?"

    show keitaro talking2 at left
    voice audio.keitaro_v_well2
    k "Well, Scoutmaster Yoshi actually asked if he could read it later! I want to make sure I record everything important before I give it to him!"
    k "I’m so excited for him to see what I’ve put in there so far!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at center
    show hiro excited2 at center
    voice audio.hiro_v_amazed4
    hi "That’s cool, Keitaro! It's been a while since I've read your journal! Maybe when he’s done, you can let me read it too~"

    show keitaro talking1 at left
    voice audio.keitaro_v_sure1
    k "Sure thing, Hiro! I’d be happy to share it with you too!"

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at right
    show aiden2 talking1 at right
    voice audio.aiden_v_conjunction2b
    a "Well, now that you’re both here, why don’t we get started? You guys heard what we’re making from Yoshi, right?"

    show hiro grin1 at center
    voice audio.hiro_v_agree2c
    hi "That’s right! We’re both gonna be helping you with the cookies!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left
    show keitaro2 thinking1 at left
    voice audio.keitaro_v_thinking3
    k "What kind are we making, Sir Aiden?"

    show aiden2 thinking5 at right
    voice audio.aiden_v_thinking1
    a "Hmm… There are lots of different kinds, but we want something that will really dazzle everyone! What kind do you guys think we should make?"

    $ shuffle_menu()
    $ working = False
    menu:
        a "Hmm… There are lots of different kinds, but we want something that will really dazzle everyone! What kind do you guys think we should make{fast}?"
        "Raccoon-shaped cookies.":
            $ working = True
            $ score_hiro += 2
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left
            show keitaro excited1 at left
            voice audio.keitaro_v_idea1
            k "Oh, I know! Let’s make some cute raccoon-shaped cookies!"

            show hiro surprised1 at center
            voice audio.hiro_v_surprised1a
            hi "That would be so cute! And that would really stick out to people, bro!"

            show hiro talking2 at center
            voice audio.hiro_v_idea2
            hi "We can also make some frog-shaped cookies, for Keitaro!"

            hide aiden2_camp
            hide aiden2 thinking5
            show aiden_camp at right
            show aiden laugh1 at right
            voice audio.aiden_v_idea1
            a "That’s a great idea, bros! We can make them based on everyone’s favorite animals! I bet the town would love to have a variety to choose from!"

            show keitaro excited2 at left
            voice audio.keitaro_v_excited4a
            k "That sounds like a lot of fun! "

            show hiro excited2 at center
            voice audio.hiro_v_celebrate2
            hi "Yeah, let’s do it!"
        "Pumpkin-flavored cookies.":
            $ working = True
            $ score_hiro += 1
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left
            show keitaro talking2 at left
            voice audio.keitaro_v_idea1
            k "Maybe we can make some pumpkin cookies! Hiro loves those!"

            show hiro craving1 at center
            voice audio.hiro_v_mmm3
            hi "Oh, that sounds really yummy~ Can we, Bro-Aiden?!"

            show aiden2 thinking5 at right
            voice audio.aiden_v_unsure1
            a "Well, I gotta admit it’s out of the box! But where are we going to get any pumpkins during the summer?"

            show keitaro surprised2 at left
            voice audio.keitaro_v_oh2
            k "Oh, I guess that’s true…"

            hide hiro_camp
            hide hiro craving1
            show hiro2_camp at center
            show hiro2 sad2 at center
            voice audio.hiro_v_sad1
            hi "Aww… I really wanted some pumpkin cookies too… "

            show hiro2 confused1 at center
            voice audio.hiro_v_thinking3a
            hi "Hmmm…"

            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at center
            show hiro talking2 at center
            voice audio.hiro_v_surprised1a
            hi "Oh, how about some cute animal-shaped cookies! We can make them based on everyone’s favorite animals!"

            show keitaro excited1 at left
            voice audio.keitaro_v_agree5a
            k "That’s a great idea, Hiro!"
        "Chocolate chip cookies.":
            $ working = True
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left
            show keitaro talking2 at left
            voice audio.keitaro_v_idea1
            k "Ohh, chocolate chip cookies are delicious!"

            show hiro craving2 at center
            voice audio.hiro_v_mmm3
            hi "Mmmm… That’s true. It’s a classic!"

            show aiden2 thinking2 at right
            voice audio.aiden_v_unsure1
            a "Well, everyone does love chocolate chip, but they may be a bit too generic."
            a "I think we need to be a little bit more creative if we want them to sell like hotcakes!"

            show keitaro sad2 at left
            voice audio.keitaro_v_aww1
            k "Aww… alright."

            show hiro talking2 at center
            voice audio.hiro_v_surprised1a
            hi "Oh, how about some cute animal-shaped cookies! We can make them based on everyone’s favorite animals!"

            show keitaro excited1 at left
            voice audio.keitaro_v_agree5a
            k "That’s a great idea, Hiro!"
        "Oatmeal raisin cookies.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left
            show keitaro talking2 at left
            voice audio.keitaro_v_idea1
            k "Let’s make some oatmeal raisin cookies!"

            hide hiro_camp
            hide hiro grin1
            show hiro2_camp at center
            show hiro2 pain1 at center
            voice audio.hiro_v_ugh2
            hi "Ewww! I hate raisins! They’re not yummy at all!"
            hi "I thought you knew I didn’t like those, Keitaro!"

            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at left
            show keitaro2 awkward2 at left
            voice audio.keitaro_v_oh2
            k "Oh, I guess that’s true…"

            show aiden2 thinking3 at right
            voice audio.aiden_v_thinking1
            a "I think Hiro may not be alone on that one! We need something that appeals to everyone!"

            hide hiro2_camp
            hide hiro2 pain1
            show hiro_camp at center
            show hiro talking2 at center
            voice audio.hiro_v_surprised1a
            hi "Oh, how about some cute animal-shaped cookies! We can make them based on everyone’s favorite animals!"

            hide keitaro2_camp
            hide keitaro2 awkward2
            show keitaro_camp at left
            show keitaro excited1 at left
            voice audio.keitaro_v_agree5a
            k "That’s a great idea, Hiro!"
    hide aiden2_camp
    hide aiden2 thinking2
    hide aiden2 thinking3
    hide aiden2 thinking5
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_gottawork2
    a "Alright then, let’s get to work! If we’re making animal-shaped cookies, our best bet is to do some sugar cookies with some icing on top."

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at right
    show aiden2 thinking5 at right
    voice audio.aiden_v_thinking1
    a "Do either of you have any experience with that?"

    show hiro confident1 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, I do! My mom used to make sugar cookies all the time! "

    hide keitaro_camp
    hide keitaro excited1
    hide keitaro excited2
    show keitaro2_camp at left
    show keitaro2 talking1 at left
    voice audio.keitaro_v_agree4b
    k "Those were so yummy! Do you still remember the recipe, Hiro?"

    show hiro confident2 at center
    voice audio.hiro_v_confident2
    hi "I sure do! I memorized it after Mom taught it to me~ Can we use that recipe, bro?"

    hide aiden2_camp
    hide aiden2 thinking5
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_agree2a
    a "Sure thing! But I’ll need you to write down the ingredients we need!"

    show aiden worry1 at right
    voice audio.aiden_v_unwell1
    a "I’m betting we won’t have everything on hand, so I’ll need to go out into town today to pick everything up."
    a "And while I’m out shopping, why don’t you two go around the camp and figure out everyone’s favorite animals? We can get a list and start making the molds for the shapes we’ll need!"

    show hiro talking2 at center
    voice audio.hiro_v_agree3a
    hi "Alright! You can count on us, bro!"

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
    play music summer_beetle loop

    show hiro_camp at p7_1d
    show hiro normal1 at p7_1d
    show keitaro_camp at p7_2d
    show keitaro surprised1 at p7_2d
    show natsumi2_camp at p7_5d
    show natsumi2 serious1 at p7_5d
    show seto_camp at p7_6d
    show seto normal2 at p7_6d
    show lee_camp at p7_7d
    show lee angry1 at p7_7d
    voice audio.keitaro_v_oh3
    k "Isn’t that Natsumi, Seto and Lee over there? We can start with them!"

    show lee angry3 at p7_7d
    voice audio.lee_v_cut1a2
    l "Cut!!!! "
    l "Natsumi! You are supposed to move precisely twenty centimeters with each step before you enter a scene!"

    show natsumi2 confused2 at p7_5d
    voice audio.natsumi_v_confused2b
    n "D-Does it really matter if I move exactly that much…?"

    show lee talking2 at p7_7d
    voice audio.lee_v_agree1c
    l "Of course, it does! Viewers will immediately notice the inconsistency and be perturbed by your errors!"
    l "We need to redo the shot!"

    show natsumi2 sigh2 at p7_5d
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show keitaro talking1 at p7_2d
    voice audio.keitaro_v_natsumi1
    k "Hey, Natsumi! What are you guys up to?"

    show natsumi2_camp at p7_3d
    show natsumi2 talking1 at p7_3d
    with move

    voice audio.natsumi_v_greeting2
    n "Oh hello, you two! We’re actually working on our own advertisement for the campaign!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p7_1d
    show hiro2 confused1 at p7_1d
    voice audio.hiro_v_question4
    hi "Eh? Are you guys trying to shoot for a video or something?"

    voice audio.natsumi_v_agree3a
    n "That’s right! We’re going to make a video tour of the camp and then post it online."
    n "Seto had the idea! He apparently knows quite a bit about computers and filmmaking…"

    show lee angry1 at p7_7d
    show seto surprised2 at p7_6d
    voice audio.seto_v_wait2a
    s "Wait! Why should I have to be in the video? I’m already gonna be the one who has to edit and upload it!"

    show lee talking2 at p7_7d
    voice audio.lee_v_confused3
    l "We need someone to play one of the trees in the background, remember?"

    show seto angry2 at p7_6d
    voice audio.seto_v_disagree4c
    s "No way! You are not going to make me a tree! That would look so lame, I’d lose a ton of followers for sure…!"

    show lee confident4 at p7_7d
    voice audio.lee_v_surprised1a
    l "Oh!"

    show keitaro surprised1 at p7_2d
    show hiro2 surprised1 at p7_1d
    show lee_camp at p7_5d
    show lee confident4 at p7_5d
    with move

    l "Maybe now you don’t have to! We now have two new volunteers!"

    show lee talking2 at p7_5d

    l "Keitaro! Hiro! You’ll both be excellent side characters in our performance!"
    l "Please, hurry and put on the tree costumes!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p7_2d
    show keitaro2 awkward2 at p7_2d
    voice audio.keitaro_v_conjunction2a
    k "Err…. Actually, Lee, we’re kind of busy with our own fundraising activity…"

    show lee thinking2 at p7_5d
    voice audio.lee_v_confused3
    l "Huh? What have you two decided to participate in?"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p7_1d
    show hiro talking1 at p7_1d
    voice audio.hiro_v_surprised1a
    hi "Oh, we’re helping Bro-Aiden with the bake sale! We’re going to make cookies and sell them!"

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at p7_3d
    show natsumi laugh1 at p7_3d
    voice audio.natsumi_v_laugh2
    n "That sounds just like something you would do, Hiro!"

    show hiro_camp at p5_1
    show hiro talking1 at p5_1
    show keitaro2_camp at p5_2
    show keitaro2 awkward2 at p5_2
    show natsumi_camp at p5_3
    show natsumi laugh1 at p5_3
    show lee_camp at p5_4
    show lee thinking2 at p5_4
    show seto_camp at p5_5
    show seto talking3 at p5_5
    with move

    voice audio.seto_v_angry4b
    s "Hey, that sounds pretty fun! Let me know if you guys need a taste tester, I’ll be happy to help~"

    show lee talking2 at p5_4
    voice audio.lee_v_thinking2
    l "If you’re supposed to be baking, then why are you here?"

    hide keitaro2_camp
    hide keitaro2 awkward2
    show keitaro_camp at p5_2
    show keitaro talking2 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh! Right! We’re actually making animal-shaped cookies based on everyone’s favorite animal around the camp."
    k "So we decided to come and ask some of the campers which animals they liked!"

    show seto amazed1 at p5_5
    voice audio.seto_v_surprised3a
    s "Oh, that’s cool! Mine is definitely a cat! "

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_question4
    hi "Ehh? You’re a cat person, Seto?"

    show seto talking5 at p5_5
    voice audio.seto_v_agree2b
    s "Of course! I love cats! I love every kind of cat! I just wanna hug all of them… but I can’t!"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree5a
    k "That’s neat, Seto! We’ll be sure to make some cute cat-shaped cookies!"

    show hiro2 talking2 at p5_1
    voice audio.hiro_v_thinking3a
    hi "What about you, Natsumi?"

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_conjunction2
    n "Actually, we saw my favorite earlier in the camp! Don’t you guys remember? "

    show keitaro surprised3 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh, right! You like stag beetles, don’t you, Natsumi?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree3a
    n "I do! I know they’re a bug, and lot of people find them creepy, but I can’t help but think they’re cool!"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_1
    show hiro laugh2 at p5_1
    voice audio.hiro_v_laugh2
    hi "Actually, I kinda like them too… They look tough!"

    show keitaro talking2 at p5_2

    k "Got it! We’ll add that to the list too!"
    k "And last but not least, what about you, Lee?"

    show lee thinking2 at p5_4
    voice audio.lee_v_thinking3a1
    l "I, well, umm…"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p5_2
    show keitaro2 compassion3 at p5_2
    voice audio.keitaro_v_aww1
    k "Aww, don’t be embarrassed! We’re friends now, right? You can tell us!"

    show lee talking3 at p5_4
    voice audio.lee_v_conjunction2b
    l "W-Well… if you insist."
    l "I am quite fascinated by any class of the serpentes order. More specifically, I am captivated by the Crotalus Adamanteus which belongs to the Viperidae family."

    hide hiro_camp
    hide hiro laugh2
    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_question4
    hi "Err… Translation please?"

    show lee sigh2 at p5_4
    voice audio.lee_v_sigh2
    l "*sigh* I like snakes."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p5_1
    show hiro surprised1 at p5_1
    voice audio.hiro_v_surprised1a
    hi "Oh! That’s interesting! I’ve never known anyone to really like snakes."

    show lee talking1 at p5_4
    voice audio.lee_v_conjunction3b4
    l "They’re actually quite cute when you look at them! People always believe them to be deadly killers, but really, some snake species are harmless and friendly."
    l "I even have a small one as a pet at home! He’s been my friend for years!"

    show keitaro2 compassion1 at p5_2
    voice audio.keitaro_v_aww2
    k "Aww, that’s really nice, Lee. I actually love frogs, so I understand people thinking your favorite animal is gross!"
    k "It’s great that you get to keep one too! I would love to see pictures of it someday!"

    show lee smile1 at p5_4
    voice audio.lee_v_doubt1
    l "R-Really? I would be happy to procure some for you!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_conjunction2
    hi "Anyways! We’d better keep looking for everyone else before it gets too late. Did you get everyone, Keitaro?"

    hide keitaro2_camp
    hide keitaro2 compassion1
    show keitaro_camp at p5_2
    show keitaro laugh2 at p5_2
    voice audio.keitaro_v_agree2
    k "Yep! I wrote it all down in my journal! Seto loves cats, Natsumi loves stag beetles and Lee loves snakes! I even doodled little animals next to them, hehe."

    show hiro compassion1 at p5_1
    voice audio.hiro_v_sad3
    hi "Aww~ Those are cute, Keitaro!"

    show keitaro smile2 at p5_2
    voice audio.keitaro_v_gratitude1
    k "Thank you, everyone! Good luck with your activity!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_mess_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music fireside_fast loop
    play sound paperfalling

    show hiro_camp at left2
    show hiro surprised1 at left2
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    voice audio.hiro_v_panic4
    hi "Whoa!"
    hi "What happened? Our cabin’s so messy… What’s with all these papers scattered on the floor?"

    show keitaro surprised2 at right2
    voice audio.keitaro_v_thinking5a
    k "I’m not sure… There are all kinds of designs on them too!"

    voice audio.eduard_v_disagree1
    e "No, no, no! This one is too bland as well!"

    show keitaro confused2 at right2
    voice audio.keitaro_v_surprised7
    k "Eh? Is that Eduard? What is he doing in here?"

    show hiro_camp at p6_1
    show hiro surprised1 at p6_1
    show keitaro_camp at p6_2
    show keitaro confused2 at p6_2
    with move

    show eduard_camp at p6_5
    show eduard annoyed3 at p6_5
    show hunter2_camp at p6_6
    show hunter2 talking2 at p6_6
    with dissolve

    voice audio.hunter_v_thinking4
    hu "How about this one then? "

    show eduard annoyed1 at p6_5
    voice audio.eduard_v_annoyed5a
    e "Ugh! That has the same problem! It needs more pizzazz!"

    show hunter2 confused1 at p6_6
    voice audio.hunter_v_doubt2
    hu "Umm… What’s a pizzazz?"

    show eduard playful6 at p6_5
    voice audio.eduard_v_surprised2d
    e "Whattt? You don’t know about pizzazz? It’s sparkle! Flair! Capiche?"

    show hunter2 sigh2 at p6_6
    voice audio.hunter_v_sigh1
    hu "*sigh* Eduard, we’ve been through over twenty drafts and none of them have suited your tastes…"
    hu "Can’t you just pick one?"

    show eduard angry2 at p6_5
    voice audio.eduard_v_question3
    e "No way! It’s like, really important so we have to make sure we have the perfect design!"
    e "We can’t just half-ass it, or people will turn their noses at us!"

    show hiro_camp at p4_1
    show hiro awkward2 at p4_1
    show keitaro_camp at p4_2
    show keitaro confused2 at p4_2
    show eduard_camp at p4_3
    show eduard angry2 at p4_3
    show hunter2_camp at p4_4
    show hunter2 sigh2 at p4_4
    with move

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at p4_2
    show keitaro2 confused2 at p4_2
    voice audio.keitaro_v_thinking2
    k "Umm, hey guys! How’s it going?"

    hide hiro_camp
    hide hiro awkward2
    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Are you guys working on the fundraiser too?"

    show eduard talking1 at p4_3
    voice audio.eduard_v_agree2b
    e "Totally~! We’re creating only the finest art! This will be the most fabulous poster the world has ever seen~"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_oh1
    k "Oh, I remember Ms. Yuri mentioned poster-making! Are you guys in charge of designing it?"

    hide hunter2_camp
    hide hunter2 sigh2
    show hunter_camp at p4_4
    show hunter talking2 at p4_4
    voice audio.hunter_v_agree1b
    hu "Ah, yes… Ms. Yuri actually asked me to draft up a design, and Eduard volunteered to help."
    hu "He’s been… critiquing my designs."

    show eduard annoyed2 at p4_3
    voice audio.eduard_v_sarcastic2
    e "Well, duh! You needed the most aesthetically experienced person in the camp to make sure we create the most marvelous poster!"

    show hiro2 talking1 at p4_1
    voice audio.hiro_v_question4
    hi "Eh? You’re throwing all of these away…? Some of them are really good!"

    show hunter talking3 at p4_4
    voice audio.hunter_v_gratitude3
    hu "T-Thank you, Hiro… I’m flattered, b-but they’re really just a bunch of sketches…"

    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p4_1
    show hiro surprised1 at p4_1
    voice audio.hiro_v_panic1
    hi "These are just sketches?! There’s no way! "
    hi "You’re crazy talented, Hunter! I wish I could draw this well! "

    show eduard talking1 at p4_3
    voice audio.eduard_v_agree1c
    e "He’s right. They are really good, but still not good enough! "
    e "We have yet to conceptualize something astonishing… I know it’s hard to understand, but like, you have to be creative and artistic to see the details like I can!"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_1
    show hiro2 awkward3 at p4_1
    voice audio.hiro_v_agree3a
    hi "R-Right…"
    hi "*whisper* Keitaro… We should get out of here; it’s starting to get weird again…"

    show eduard laugh6 at p4_3
    voice audio.eduard_v_laugh2
    e "Ohoho~ I just had a brilliant idea! Hiro, Keitaro, what if you two posed for us?"

    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_sad3
    k "Aww, we’d love to help, but we’re actually working on our activity right now!"
    k "We’re helping Sir Aiden with the bake sale, and we’re making animal-shaped cookies. "

    show hunter talking2 at p4_4
    voice audio.hunter_v_amazed1
    hu "Wow, that sounds interesting. Can I have some cookies when you guys are done too?"

    hide hiro2_camp
    hide hiro2 awkward3
    show hiro_camp at p4_1
    show hiro talking1 at p4_1
    voice audio.hiro_v_agree3a
    hi "Sure! I’ll bring samples for everyone! But in the meantime, we need to know what everyone’s favorite animals are, since they’ll be the cookies’ main design."

    show hunter thinking2 at p4_4
    voice audio.hunter_v_thinking4
    hu "Hmmm… I really like rabbits. They’re so soft and quiet…"

    show keitaro surprised1 at p4_2
    voice audio.keitaro_v_oh3
    k "Oh! Now that I think about it, you do have lots of bunny-themed things, Hunter! I should’ve guessed that!"

    voice audio.hiro_v_thinking1
    hi "What about you, Eduard? What do you like?"

    show eduard relief3 at p4_3
    voice audio.eduard_v_conjunction1c
    e "Oh, me? Well, it’s none other than the fabulous flamingo, of course!"

    show eduard relief5 at p4_3
    voice audio.eduard_v_celebrate7b
    e "It reminds me of myself – its beautiful stride, elegant pose… and those GORGEOUS feathers! It’s really as—"

    show hiro talking2 at p4_1
    voice audio.hiro_v_agree3a
    hi "Alright, flamingo. Gotcha. I think that’s good! Thanks, guys!"
    hi "Let’s get going, Keitaro!"

    show keitaro talking1 at p4_2

    k "O-Oh, okay! Bye, guys!"

    hide hiro_camp
    hide hiro talking2
    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show eduard_camp at left2
    show eduard angry5 at left2
    show hunter_camp at right2
    show hunter thinking2 at right2
    with move

    voice audio.eduard_v_annoyed5a
    e "Ugh. How rude! They cut me off mid-speech!"

    hide hunter_camp
    hide hunter thinking2
    show hunter2_camp at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_thinking1
    hu "I think they’re only rushing because they have a lot left to do, Eduard."

    show eduard annoyed3 at left2
    voice audio.eduard_v_thinking2a
    e "Um, less talking more drawing please?!"

    show hunter2 sigh2 at right2
    voice audio.hunter_v_sigh1
    hu "*sigh*"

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
    play music summer_beetle loop

    show hiro2_camp at left2
    show hiro2 relief3 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    voice audio.hiro_v_relief6a
    hi "Whew… I’m glad we got out of there."

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "It’s nice to see that everyone is taking this activity seriously."

    voice audio.yoichi_v_hey2
    mys_yoichi "I said give me all of your money, old hag!"

    show hiro2 talking3 at left2
    voice audio.hiro_v_conjunction2d
    hi "Well… Not everyone…"

    show hiro2_camp at p6_1
    show hiro2 talking3 at p6_1
    show keitaro_camp at p6_2
    show keitaro laugh2 at p6_2
    with move

    show yoichi_camp at p6_5
    show yoichi angry1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori angry4 at p6_6
    with dissolve

    voice audio.yoshinori_v_yoichi5
    yo "That won’t do, Yoichi! You need to be more polite if you want people to help you!"
    yo "We’ll be talking to strangers, so you have to give them a good impression from the start!"

    show yoichi angry5 at p6_5
    voice audio.yoichi_v_surprised2a
    yi "This is stupid! Why do I have to be polite?! Can’t I just take the donations by force?!"

    show yoshinori annoyed2 at p6_6
    voice audio.yoshinori_v_surprised3a
    yo "Then that would be robbing, Yoichi. You can’t steal from people."
    yo "Come on. Let’s try again."

    show hiro2_camp at p4_1
    show hiro2 normal1 at p4_1
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    show yoichi_camp at p4_3
    show yoichi angry5 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori annoyed2 at p4_4
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Scoutmaster Yoshi, Yoichi! What are you guys doing?"

    show hiro2 sigh1 at p4_1
    voice audio.hiro_v_sigh1
    hi "Let me guess - Wolfboy is in trouble again, huh?"

    show yoichi confused3 at p4_3
    voice audio.yoichi_v_confused1
    yi "Why do you always think I’ve gotten myself into trouble, you stupid Torch-head?!"
    yi "I’m just practicing how to greet people who might donate to the camp! Duh!"

    show hiro2 tired1 at p4_1
    voice audio.hiro_v_exhale1a
    hi "Jeez, why do you have to yell like that then?!"
    hi "Good luck taming this rabid dog, Scoutmaster Yoshi!"

    show yoshinori laugh2 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Yoichi really is doing his best though, Hiro! He just has to adjust his attitude slightly and he’ll be a great help!"
    yo "Okay, Yoichi! I want you to try saying this line: “Good morning, sir/ma’am! We’re from the adventure summer camp, Camp Buddy!”"

    hide yoichi_camp
    hide yoichi confused3
    show yoichi2_camp at p4_3
    show yoichi2 playful2 at p4_3
    voice audio.yoichi_v_hah2
    yi "Good morning, idiots! We’re from a dying camp with a huge financial debt, Camp Shitty!"

    hide yoshinori_camp
    hide yoshinori laugh2
    show yoshinori2_camp at p4_4
    show yoshinori2 angry2 at p4_4
    voice audio.yoshinori_v_yoichi6
    yo "Yoichi! Mind your language! Profanity won’t do! "

    hide hiro2_camp
    hide hiro2 tired1
    show hiro_camp at p4_1
    show hiro laugh3 at p4_1
    voice audio.hiro_v_laugh1
    hi "Hahaha! You’ve got your work cut out for you, Scoutmaster Yoshi! Wolfboy is totally the best person for the job!"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_4
    show yoshinori tired1 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Okay, let’s just move back to something easier… You can leave the talking to me… All you have to do is look presentable, so that grumpy face won’t do!"
    yo "Now, now, Yoichi! Remember Buddy Law number three?"

    hide yoichi2_camp
    hide yoichi2 playful2
    show yoichi_camp at p4_3
    show yoichi playful3 at p4_3
    voice audio.yoichi_v_what1
    yi "What? “A buddy always flashes a bright dick on someone’s face?”"

    show hiro laugh3 at p4_1
    voice audio.hiro_v_laugh1
    hi "Pfftt...!"

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* This is going to be a long day…"

    show yoshinori confused1 at p4_4
    voice audio.yoshinori_v_conjunction7c
    yo "By the way, what brings you two here? Aren’t you two supposed to be helping Aiden with the bake sale?"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_yessir1a
    k "We are, sir! We’re just going around asking for each camper’s favorite animal. They’re going to be the designs of the cookies we’ll be making!"

    hide yoshinori_camp
    hide yoshinori confused1
    show yoshinori2_camp at p4_4
    show yoshinori2 excited1 at p4_4
    voice audio.yoshinori_v_excited1
    yo "Sounds great! I bet those will be a hit! You guys must be here to ask Yoichi then?"

    show hiro talking2 at p4_1
    voice audio.hiro_v_agree1
    hi "Yup! That’s right!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p4_4
    show yoshinori talking1 at p4_4

    yo "Yoichi is very fond of dogs! He even has a cute dog named Yuki!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_3
    show yoichi2 annoyed3 at p4_3
    voice audio.yoichi_v_apology3
    yi "Hmph! Out of all people, they should already know that!"

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_yoichi5
    yo "Now, now Yoichi! They just needed to know for their activity, so be nice!"

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "Come on then. Let’s let them get back to work, and we’ll keep at our own activity!"
    yo "We still have plenty to do! You might not be ready for public interactions yet!"

    show yoichi2 annoyed4 at p4_3
    voice audio.yoichi_v_lame3
    yi "Ughhh… This is so lammmme…!"

    hide yoshinori_camp
    hide yoshinori thinking1
    hide yoichi2_camp
    hide yoichi2 annoyed4
    with dissolve

    show hiro_camp at left2
    show hiro talking2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    with move

    voice audio.hiro_v_rush3
    hi "Come on, Keitaro! We’d better move on as well!"
    hi "Got any ideas who else we should ask?"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_well1
    k "Well, we still haven’t asked the campers at the mess hall. I figured we can look there last so that we can get back to the kitchen easily."

    voice audio.hiro_v_rush3
    hi "Good idea! Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop
    play music warm_touch loop

    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show felix_camp at p5_5
    show felix normal1 at p5_5
    voice audio.hiro_v_thinking3a
    hi "Hmmm, doesn’t seem like there are any activities going on in here… "

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at p5_2
    show keitaro2 confused2 at p5_2
    voice audio.keitaro_v_thinking1
    k "I guess everyone is still pretty busy with their own thing."
    k "Yeah… but isn’t that Felix over there? What’s he doing on his own?"

    show hiro2 talking4 at p5_1
    voice audio.hiro_v_yawn1e
    hi "Beats me."
    hi "Either way, we might as well ask him for his favorite animal too."

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at p5_2
    show keitaro grin1 at p5_2
    voice audio.keitaro_v_agree5a
    k "R-Right!"

    show hiro2_camp at left
    show hiro2 normal1 at left
    show keitaro_camp at center
    show keitaro talking1 at center
    show felix_camp at right
    show felix normal1 at right
    with move

    voice audio.keitaro_v_greeting2
    k "Hello, Felix!"

    show felix talking1 at right
    voice audio.felix_v_greeting3b
    f "Oh. Hello, you two. "

    show keitaro confused2 at center
    voice audio.keitaro_v_surprised6
    k "What are you doing here by yourself? Don’t you have an activity to help with?"

    show felix thinking1 at right
    voice audio.felix_v_thinking1b
    f "Hmm, well I’m not actually sure there’s one I can help with…"

    show felix sigh1 at right
    voice audio.felix_v_sigh4
    f "Seto was pretty excited for his video, but I didn’t think I’d be able to do much there."
    f "Besides, I’m not really sure I understand the situation anyways… Couldn’t the camp just re-invest its money into more profitable stocks?"

    show hiro2 confused3 at left
    voice audio.hiro_v_question4
    hi "E-Eh?"

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at center
    show keitaro2 thinking3 at center
    voice audio.keitaro_v_thinking1
    k "Ummm… I don’t think they have the money for that, Felix."

    show felix surprised4 at right
    voice audio.felix_v_question2
    f "What? You think the camp really doesn’t have its own diverse stock portfolio? I thought everyone had one! You two do, right?"

    show hiro2 awkward1 at left
    voice audio.hiro_v_thinking1
    hi "Err… no."

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at center
    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh2
    k "Ahaha… I think you misunderstood, Felix. The camp isn’t really as well-funded as you think. There isn’t really any way for them to do something risky like that."
    k "That’s why we have to do all these activities! So we can raise funds and promote the camp for next year!"

    show hiro2 confused1 at left
    voice audio.hiro_v_wait1
    hi "Wait, Keitaro you understand everything Felix said?!"

    show keitaro playful1 at center
    voice audio.keitaro_v_laugh4
    k "Ehehe, just a little bit I guess…"

    show felix confused1 at right
    voice audio.felix_v_thinking1b
    f "Hmm… I see."

    show felix_camp at p4_4
    show felix confused1 at p4_4
    with move

    show keitaro confused3 at center
    voice audio.keitaro_v_surprised7
    k "Eh? Are you going somewhere, Felix?"

    show felix talking2 at p4_4
    voice audio.felix_v_sympathy1
    f "I think I might have an idea about how to help with the fundraiser now."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left
    show hiro talking1 at left
    voice audio.hiro_v_wait1
    hi "Ah! Before you go, Felix! We wanted to ask you something!"

    show felix talking1 at p4_4
    voice audio.felix_v_agree3d
    f "Sure. What is it?"

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking1
    k "We’re making animal-shaped cookies for the camp, and we need to make sure we know everyone’s favorite animals, including yours!"

    show felix talking3 at p4_4
    voice audio.felix_v_conjunction2c
    f "Well… I guess I would have to go with an arctic fox! "

    show keitaro talking1 at center
    voice audio.keitaro_v_oh3
    k "Oh, that’s… interesting! I’ll write that down! Thanks, Felix!"

    show felix talking4 at p4_4
    voice audio.felix_v_confident2
    f "No problem! I’ll see you guys later, alright?"

    show hiro talking2 at left
    voice audio.hiro_v_thanksdude4
    hi "Alright, dude! Good luck with your activity!"

    hide felix_camp
    hide felix talking4
    with dissolve

    show hiro_camp at left2
    show hiro talking2 at left2
    show keitaro_camp at right2
    show keitaro normal1 at right2
    with move

    hi "That was weird… Why do you think he wanted to leave all of a sudden?"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking5a
    k "I’m not sure… But he seemed happy about it at least!"

    show hiro confident2 at left2
    voice audio.hiro_v_conjunction3
    hi "Anyway, I think we’ve asked enough people! We probably have a wide enough variety of animal designs for our cookies now!"
    hi "Let’s go back to the kitchen and report to Bro-Aiden!"

    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    show hiro_camp at p5_1
    show hiro confident2 at p5_1
    with move

    show taiga2_camp at p5_5
    show taiga2 normal2 at p5_5
    with dissolve

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_wait3
    k "W-Wait a minute, Hiro."

    show hiro_camp at left
    show hiro confident2 at left
    with move

    hide hiro_camp
    hide hiro confident2
    show hiro2_camp at left
    show hiro2 confused1 at left
    voice audio.hiro_v_question1
    hi "H-Huh? Did you forget anything, Keitaro?"

    show keitaro surprised2 at center
    voice audio.keitaro_v_scared1
    k "N-No… But isn’t that Taiga over there?"

    show hiro2 talking3 at left
    voice audio.hiro_v_agree2c
    hi "Oh yeah. That’s him, alright… "
    hi "Heh, he looks so pathetic now, all alone in a corner."

    hide keitaro_camp
    hide keitaro surprised2
    show keitaro2_camp at center
    show keitaro2 sad6 at center
    voice audio.keitaro_v_unsure1
    k "M-Maybe we should go ask him for his favorite animal…?"

    hide hiro2_camp
    hide hiro2 talking3
    show hiro_camp at left
    show hiro surprised3 at left
    voice audio.hiro_v_panic3
    hi "Whaaat? No way! He’s been too scary to talk to lately! You don’t know what he’s gonna do if we go near him!"
    hi "Besides, he’s been really quiet since that incident with Sir Goro… He might be scheming again…"

    hide keitaro2_camp
    hide keitaro2 sad6
    show keitaro_camp at center
    show keitaro angry1 at center
    voice audio.keitaro_v_hiro4
    k "Don’t say that, Hiro! Maybe he’s started to change his mind…"
    k "He’s had some time to think about everything now after all."

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at left
    show hiro2 sigh3 at left
    voice audio.hiro_v_agree3a
    hi "Fine… I guess we can talk to him… But if he tries anything, I’ll knock him out!"

    show taiga2_camp at right
    show taiga2 normal2 at right
    with move

    show keitaro talking1 at center
    voice audio.keitaro_v_taiga1
    k "H-Hi, Taiga! "

    show taiga2 annoyed2 at right
    voice audio.taiga_v_question2b
    t "…What the hell do you want?"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking1
    k "O-Oh, we were just wondering what activity you were doing today…"

    show taiga2 angry7 at right
    voice audio.taiga_v_annoyed2a
    t "Tch, what do you care...?"

    show taiga2 angry6 at right
    voice audio.taiga_v_annoyed3a
    t "I don’t care about any of these stupid activities. "
    t "Besides, nobody invited me to help anyways, so it’s not like anyone wanted me."

    show keitaro2 sad2 at center
    voice audio.keitaro_v_isee2
    k "O-Oh, I see…"
    t "..."

    show keitaro2 sad5 at center
    voice audio.keitaro_v_well1
    k "Well, since we’re already here… we were going around asking everyone’s favorite animal for our cookie design… And we wanted to know what yours was…"
    k "I’ll write it down, so we can make a cookie design for you too!"

    show taiga2 annoyed4 at right
    voice audio.taiga_v_worry1a
    t "And why the hell should I tell you that?"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking2
    k "U-Umm…"

    hide hiro2_camp
    hide hiro2 sigh3
    show hiro_camp at left
    show hiro annoyed3 at left
    voice audio.hiro_v_boastful1
    hi "I told you, Keitaro. This is pointless…"

    show hiro_camp at p4_2
    show hiro surprised1 at p4_2
    show keitaro2_camp at p4_3
    show keitaro2 thinking1 at p4_3
    show taiga2_camp at p4_4
    show taiga2 annoyed4 at p4_4
    with move

    show aiden_camp at p4_1
    show aiden talking1 at p4_1
    with dissolve

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p4_3
    show keitaro surprised1 at p4_3

    voice audio.aiden_v_surprised2a
    a "There you are, you two! I just got back from the store. Can you come help me with the groceries? There’s way too many!"

    show hiro grin2 at p4_2
    voice audio.hiro_v_agree3a
    hi "A-Ahh! Right. Let me help you out there, Bro-Aiden!"
    hi "Come on, Keitaro! We’d better help before he drops anything!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_sure1
    k "Sure, Hiro! Sorry Taiga, we’ll talk more later, alright?"
    t "..."

    hide aiden_camp
    hide aiden talking1
    hide hiro_camp
    hide hiro grin2
    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show taiga2_camp at center
    show taiga2 confused4 at center
    with move

    voice audio.taiga_v_surprised2c
    t "Huh…? He left his journal…"
    t "…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Hiro and I had to make several trips back and forth to help Sir Aiden with his groceries.{/i}"
    k "{i}Once we got everything inside, we spent the next few hours organizing everything, putting stuff in the fridge, and separating things for the different frostings.{/i}"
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
    play bgsound messhall loop
    play music warm_touch loop

    show hiro_camp at left
    show hiro relief3 at left
    show keitaro_camp at center
    show keitaro normal1 at center
    show aiden_camp at right
    show aiden normal1 at right
    voice audio.hiro_v_relief6a
    hi "Whew… All done, finally!"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at center
    show keitaro2 thinking2 at center
    voice audio.keitaro_v_thinking2
    k "I didn’t think it would take so long to just organize everything… It’s my first time seeing this many flour bags!"
    k "…And we haven’t even started baking yet! Will we really have time to cook everything?!"

    show hiro laugh1 at left
    voice audio.hiro_v_laugh1
    hi "Haha, don’t worry Keitaro! I’m sure everything’s gonna be easy when we start cooking!"

    show aiden talking3 at right
    voice audio.aiden_v_disagree2
    a "Don’t get too complacent, little chef! We’ve still got a ton of cookies to make! But at least we’re prepared now."

    voice audio.aiden_v_conjunction1a
    a "I think we’ll stop here for the day, though. We can start our baking tomorrow!"

    show hiro talking2 at left
    voice audio.hiro_v_thanksdude4
    hi "Thanks, bro! We’ll see you later!"

    hide aiden_camp
    hide aiden talking3
    with dissolve

    show hiro_camp at left2
    show hiro talking2 at left2
    show keitaro2_camp at right2
    show keitaro2 confused3 at right2
    with move

    voice audio.hiro_v_keitaro8
    hi "Are you ready to go, Keitaro?"

    voice audio.keitaro_v_thinking5a
    k "Just a second… I can’t seem to find my journal..."

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at left2
    show hiro2 confused1 at left2
    voice audio.hiro_v_question4
    hi "Eh? Didn’t you have it with you all day?"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_unsure5b
    k "I thought I did… I was writing down everyone’s favorite animals, and then…"
    k "Oh! I left it out on the table when we were talking to Taiga!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left2
    show hiro angry3 at left2
    voice audio.hiro_v_ugh1
    hi "Uh-oh… Come on. Let’s go and make sure it’s still there."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_messhall_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro_camp at left2
    show hiro confused1 at left2
    show keitaro2_camp at right2
    show keitaro2 normal2 at right2
    voice audio.hiro_v_thinking3a
    hi "Hmmm… It doesn’t look like there’s anyone in the mess hall anymore…"
    hi "And the tables are all empty…"

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_worry2c
    k "Oh, no… I really hope it wasn’t accidentally thrown away…"

    show hiro angry1 at left2
    voice audio.hiro_v_disagree3
    hi "No! Nobody would just toss it out like that! Nobody except…"

    hi "Oh no! I have a really bad feeling, Keitaro! We need to find Taiga, fast!" with vpunch

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_surprised7
    k "E-Eh? Why, Hiro?"

    show hiro panic2 at left2
    voice audio.hiro_v_panic1
    hi "Isn’t it obvious?! He was the last one we saw while you still had your journal. I just know he took it!"
    hi "I'll bet he stole it while you weren't looking!"

    show keitaro panic2 at right2
    voice audio.keitaro_v_worry1c
    k "C-Calm down, Hiro.... I'm sure I just left it on accident! And there’s no reason why Taiga would take my journal!"
    k "And if he did, he probably just picked it up so it wouldn't get lost! "

    show hiro angry3 at left2
    voice audio.hiro_v_sarcastic2
    hi "Tch! Yeah right! There's no way that little runt would be that nice! We'd better go and find him!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show hiro_camp at p5_1
    show hiro angry6 at p5_1
    show keitaro_camp at p5_2
    show keitaro surprised1 at p5_2
    show taiga3_camp at p5_5
    show taiga angry1 at p5_5
    voice audio.keitaro_v_hiro1
    k "Hiro, there he is..!"

    show hiro angry4 at p5_1
    voice audio.hiro_v_ugh2
    hi "And that’s your journal in his hands! I knew it!"

    hide taiga3_camp
    hide taiga angry1
    with dissolve

    hi "It looks like he’s headed to the pier! Let’s follow him!"

    hide hiro_camp
    hide hiro angry4
    with dissolve

    show keitaro worry1 at p5_2
    voice audio.keitaro_v_wait3
    k "W-Wait! Hiro!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show keitaro_camp at left
    show keitaro panic1 at left
    show hiro_camp at center
    show hiro angry6 at center
    show taiga_camp at right
    show taiga angry1 at right
    voice audio.hiro_vsh8_line1
    hi "Hey! What are you doing out here, Taiga?"
    voice audio.hiro_vsh8_line2
    hi "And why did you take Keitaro’s journal?"

    voice audio.keitaro_vsh8_line1
    k "W-Wait a second… Hiro, he’s-"

    scene cg journalburn_1 with dissolve
    voice audio.keitaro_vsh8_line2
    k "M-My journal!"

    show cg journalburn_2 with Dissolve(0.25)
    voice audio.taiga_vsh8_line1
    t "S-Stay back! One step closer, and I’ll burn it!"

    voice audio.keitaro_vsh8_line3
    k "Taiga, no!"

    voice audio.hiro_vsh8_line4
    hi "You bastard! Give it back right now!!"

    voice audio.taiga_vsh8_line2
    t "I said, stay back! Or you can say goodbye to this stupid journal forever!"

    voice audio.keitaro_vsh8_line4
    k "T-Taiga, please don’t do this…! C-Can’t we just talk it out? We’re friends, remember? "

    show cg journalburn_3 with Dissolve(0.25)
    voice audio.taiga_vsh8_line3
    t "Fuck you! You’re not my friend! Nobody here gives a shit about me anyway!"

    voice audio.taiga_vsh8_line4
    t "Even those two so-called friends of mine abandoned me and chose you! I should have never trusted any of you!"

    voice audio.keitaro_vsh8_line5
    k "Taiga… You’re the one who shut them out. You shut all of us out! P-Please, just put that down and let’s talk about this-"

    voice audio.taiga_vsh8_line5
    t "I said shut up! I’ve read everything in this stupid journal! Just how pretentious can you get?!"

    voice audio.taiga_vsh8_line6
    t "After everything I’ve done, all you’ve written is a bunch of bullshit about how I’m so confused and misunderstood?!"

    voice audio.taiga_vsh8_line7
    t "Why? So that the scoutmaster will see that you're such a kind-hearted person?!"

    voice audio.taiga_vsh8_line8
    t "You think you can impress everyone with these delusional stories you wrote, huh?! "

    voice audio.taiga_vsh8_line9
    t "Well, guess what? I'm not falling for it! "

    voice audio.taiga_vsh8_line10
    t "You're so desperate to make this place into a shitty fairy-tale fantasy that you’ll do whatever it takes, huh?!"

    voice audio.keitaro_vsh8_line6
    k "But isn't that what you want too?! That's why you came back here in the first place, isn't it?! The truth is you want to be here just as much as I do! "

    show cg journalburn_4 with Dissolve(0.25)
    voice audio.taiga_vsh8_line11
    t "What kind of bullshit are you saying?! I don't give a damn about this stupid camp!"

    voice audio.taiga_vsh8_line12
    t "It’s a good thing this place is going down! It’s about time everyone here got what they deserved!"

    voice audio.taiga_vsh8_line13
    t "Making posters? A bake sale? Soliciting the town? How pathetic is everyone here?!"

    voice audio.taiga_vsh8_line14
    t "I hope this fucking campaign fails!"

    voice audio.taiga_vsh8_line15
    t "Let this be a lesson to you, Keitaro! No matter what you do, you can’t change everyone!"

    show cg journalburn_5 with Dissolve(0.25)
    play sound flame
    voice audio.keitaro_vsh8_line7
    k "NOOO!!! MY JOURNAL!!!!" with vpunch

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop

    show keitaro_camp at left
    show keitaro panic1 at left
    show hiro_camp at center
    show hiro angry6 at center
    show taiga2_camp at right
    show taiga2 angry1 at right
    voice audio.hiro_vsh8_line5
    hi "WHY YOU!!!"

    show hiro_camp at right2
    show hiro angry6 at right2
    with move

    voice audio.taiga_vsh8_line16
    t "*grunts* L-Let… go of me!"

    show hiro angry5 at right2
    voice audio.hiro_vsh8_line6
    hi "What the hell is wrong with you, Taiga?!"
    voice audio.hiro_vsh8_line7
    hi "Don’t you realize how much that journal meant to Keitaro?!"
    voice audio.hiro_vsh8_line8
    hi "Why do you try so hard to make Keitaro’s life miserable? What did he ever do to you, huh?!"

    show taiga2_camp at p4_4
    show taiga2 angry1 at p4_4
    play sound fallingbody
    voice audio.hiro_vsh8_line9
    hi "You’re gonna pay for that!" with vpunch

    show keitaro angry1 at left
    voice audio.keitaro_vsh8_line8
    k "Hiro! Stop!"

    show hiro angry6 at right2
    voice audio.hiro_vsh8_line10
    hi "Keitaro, I swear to god, I’m going to beat the crap out of this guy! Don’t try and stop me!"

    show keitaro sad1 at left
    voice audio.keitaro_vsh8_line9
    k "N-No, Hiro… Don’t…"

    show keitaro sad2 at left
    voice audio.keitaro_vsh8_line10
    k "Just look at him… He’s not even fighting back…"

    voice audio.keitaro_vsh8_line11
    k "L-Let’s just leave, Hiro."

    hide taiga2_camp
    hide taiga2 angry1
    show taiga_camp at p4_4
    show taiga angry5 at p4_4
    voice audio.taiga_vsh8_line17
    t "Y-You’re pitying me still?! Why?!"
    voice audio.taiga_vsh8_line18
    t "Why won't you just beat me up?! That's what you want to do, right?!"

    hide taiga_camp
    hide taiga angry5
    show taiga2_camp at p4_4
    show taiga2 angry8 at p4_4
    voice audio.taiga_vsh8_line19
    t "Just… do something…"

    show hiro angry4 at right2
    voice audio.hiro_vsh8_line11
    hi "Tch. Look at you. You’re so pathetic, Taiga. Keitaro’s right, I shouldn’t stoop down to your level. "
    voice audio.hiro_vsh8_line12
    hi "I guess you really did deserve all those terrible things that happened to you."
    voice audio.hiro_vsh8_line13
    hi "You should take a long look at yourself before you keep blaming others like Keitaro."

    show taiga2 angry6 at p4_4
    t "..."

    voice audio.hiro_vsh8_line14
    hi "Come on, Keitaro. Let’s go."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide hiro_camp
    hide hiro angry4
    hide keitaro_camp
    hide keitaro sad2
    with dissolve

    show taiga2_camp at center
    show taiga2 angry1 at center
    with move

    play music spring_bunny_slow loop
    hide taiga2_camp
    hide taiga2 angry1
    show taiga3_camp at center
    show taiga angry5 at center
    voice audio.taiga_vs24b_line1
    t "Graaahhhh!!!!" with vpunch
    voice audio.taiga_vs24b_line2
    t "Dammit! I fucking hate everyone here!"

    show taiga3_camp at right
    show taiga angry5 at right
    with move

    show lee_camp at left
    show lee sad1 at left
    show eduard_camp at center
    show eduard sad1 at center
    with dissolve

    voice audio.eduard_vs24b_line1
    e "Taiga…"

    show taiga confused3 at right
    voice audio.taiga_vs24b_line3
    t "Huh?"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line2
    e "We saw what happened… "

    show lee sigh2 at left
    voice audio.lee_vs24b_line1
    l "Your behavior was truly disgraceful, Taiga."

    show taiga annoyed4 at right
    voice audio.taiga_vs24b_line4
    t "What do you care…? You traitors…"

    show eduard sad2 at center
    voice audio.eduard_vs24b_line3
    e "Taiga… Please don’t push us away, especially after everything we’ve been through together."

    show lee talking2 at left
    voice audio.lee_vs24b_line2
    l "We have been your faithful allies from the beginning. "

    show taiga angry2 at right
    voice audio.taiga_vs24b_line5
    t "Shut up! I don’t need to hear your shitty opinions!"
    voice audio.taiga_vs24b_line6
    t "Just go hang out with your new so-called ‘friend.’ See if I care!"

    show eduard sigh2 at center
    voice audio.eduard_vs24b_line4
    e "Taiga, you ARE our friend! Do you really think we’d be standing here if we didn’t care about you?"

    show taiga angry4 at right
    t "..."

    show eduard sad2 at center
    voice audio.eduard_vs24b_line5
    e "The reason why Lee and I came back to this camp was for YOU, even though it was a nightmare for us."
    voice audio.eduard_vs24b_line6
    e "That’s how much we care about you…."

    show lee talking3 at left
    voice audio.lee_vs24b_line3
    l "Eduard is correct. We only wanted to continue to engage in activities with you, our friend…"

    show taiga annoyed3 at right
    voice audio.taiga_vs24b_line7
    t "Tch. Now you two are starting to sound like that idiot!"

    show eduard angry2 at center
    voice audio.eduard_vs24b_line7
    e "Can you just please give yourself a moment to think and see who the real idiot is?!"
    voice audio.eduard_vs24b_line8
    e "Keitaro isn’t really the person you think he is…!"

    show eduard angry5 at center
    voice audio.eduard_vs24b_line9
    e "He’s kind and compassionate… He’s completely different from who you said he was!"

    show lee angry2 at left
    voice audio.lee_vs24b_line4
    l "It’s true… Your judgment on Keitaro was incorrect. There is no reason to continue hostilities."

    hide taiga3_camp
    hide taiga annoyed3
    show taiga_camp at right
    show taiga annoyed2 at right
    voice audio.taiga_vs24b_line8
    t "You guys are beyond help. You’re already brainwashed by that little runt!"
    voice audio.taiga_vs24b_line9
    t "I’ve wasted my time being friends with you! I shouldn’t have wasted my time on you both—"

    hide taiga_camp
    hide taiga annoyed2
    show taiga2_camp at right
    show taiga2 shy1 at right

    play sound slap
    show cg_fade at truecenter
    show fx6_slap at fx_pos with dissolve
    voice audio.taiga_vs24b_line10
    t "...!" with vpunch

    voice audio.eduard_vs24b_line10b
    e "Not… another… word…"

    hide cg_fade
    hide fx6_slap
    with dissolve

    voice audio.eduard_vs24b_line10
    e "I really liked you, Taiga… More than you could have realized!"

    show eduard sigh3 at center
    voice audio.eduard_vs24b_line11
    e "To me, you were more than just a friend, especially after you saved me from those bullies!"
    voice audio.eduard_vs24b_line12
    e "But now, look at you… You’ve become just as horrible as the ones who’ve hurt you last year! I’d even say you’re worse!"

    show eduard sad4 at center
    voice audio.eduard_vs24b_line13
    e "You need to think about all the mistakes you’ve made at camp so far, instead of blaming it all on everyone else."
    voice audio.eduard_vs24b_line14
    e "Maybe then you could realize why everyone loves Keitaro and not you."

    show taiga2 sad1 at right
    t "..."

    show eduard angry5 at center
    voice audio.eduard_vs24b_line15
    e "Pick yourself up, Taiga. I know you’re better than this."
    voice audio.eduard_vs24b_line16
    e "There are people who love you, even if you don’t realize it."

    show taiga2 sad4 at right
    t "..."

    $ renpy.pause (2.0, hard=True)
    show taiga2 shy8 at right
    voice audio.taiga_vs24b_line11
    t "Kkh!"

    hide taiga2_camp
    hide taiga2 shy8
    with dissolve

    show lee_camp at left2
    show lee sigh2 at left2
    show eduard_camp at right2
    show eduard angry5 at right2
    with move

    voice audio.lee_vs24b_line5
    l "He didn’t seem to be responding positively to us, Eduard…"

    show eduard sad2 at right2
    voice audio.eduard_vs24b_line17
    e "I know… But I can only hope we knocked some sense into him at least…"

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
    play music winter_wolf_slow loop

    show natsumi2_camp at p5_1
    show natsumi2 sad1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    show keitaro2_camp at p5_3
    show keitaro2 sad3 at p5_3
    show hunter2_camp at p5_4
    show hunter2 sad1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 angry1 at p5_5
    k "..."

    show hiro2 sad5 at p5_2
    voice audio.hiro_v_keitaro11
    hi "Keitaro…"

    voice audio.yoichi_v_annoyed5b2
    yi "Sheesh… There’s no way we can fix this. Just look how burnt it is."

    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)

    voice audio.hunter_v_conjunction4c3
    hu "Well… some of the pictures are still intact at least…"

    voice audio.natsumi_v_sigh2
    n "I can’t believe Taiga actually burned your journal, Keitaro… That’s terrible."

    voice audio.hunter_v_thinking1
    hu "I guess we let our guard down since he’d been quiet the last few days."

    voice audio.yoichi_v_annoyed1
    yi "Tch. There was no way that little runt had given up that easily!"
    yi "Why didn’t you kick some sense into him, Torch-head?"

    voice audio.hiro_v_ugh2
    hi "I was going to, but Keitaro stopped me."
    hi "I’ve never wanted to punch someone as bad as I did right then…"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    show natsumi2 thinking3 at p5_1
    voice audio.natsumi_v_thinking3a
    n "But I have to say, his bullying really has gotten out of hand… Shouldn’t we tell the scoutmasters about this?"

    show keitaro2 sad4 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s alright, Natsumi… We really shouldn’t involve the scoutmasters…"

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p5_4
    show hunter talking2 at p5_4
    voice audio.hunter_v_agree1b
    hu "I agree… We just finished proving Keitaro’s innocence… Another issue might make Sir Goro reconsider the expulsion…"

    hide yoichi2_camp
    hide yoichi2 angry1
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_soo1c
    yi "So, we’re just gonna let this prick keep having his way?!"

    show keitaro2 sad6 at p5_3
    voice audio.keitaro_v_thinking4b
    k "Please don’t get me wrong, guys… I’m really angry and upset about what Taiga did…"
    k "Even I have my own limits as well…"

    show hiro2 sad2 at p5_2
    voice audio.hiro_v_agree4a
    hi "Yeah… We know how much that journal meant to you, Keitaro…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed1
    yi "Tch… I guess I can understand how hard it is to lose something important to you…"

    show keitaro2 sigh2 at p5_3
    voice audio.keitaro_v_sigh5
    k "*sigh* I think I need some time alone to think about this. I’m gonna go outside and get some fresh air."

    hide keitaro2_camp
    hide keitaro2 sigh2
    with dissolve

    show natsumi2_camp at p4_1
    show natsumi2 thinking3 at p4_1
    show hiro2_camp at p4_2
    show hiro2 sad2 at p4_2
    show hunter_camp at p4_3
    show hunter sad1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 annoyed2 at p4_4
    with move

    hide natsumi2_camp
    hide natsumi2 thinking3
    show natsumi_camp at p4_1
    show natsumi sad5 at p4_1
    voice audio.natsumi_v_sigh3
    n "I… I’ve never seen Keitaro so disappointed…"

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at p4_3
    show hunter2 confused3 at p4_3
    voice audio.hunter_v_thinking1
    hu "M-Maybe we should go after him…?"

    show hiro2 sad6 at p4_2
    voice audio.hiro_v_disagree3
    hi "N-No, Hunter… If he wanted some company, he would have stayed here."
    hi "Let’s give Keitaro some time to think for himself."

    show hunter2 worry1 at p4_3
    voice audio.hunter_v_denial2
    hu "It’s so rare to see him down like that… I really hope he’ll be alright…"

    show hiro2 sigh3 at p4_2
    voice audio.hiro_v_sigh1
    hi "Me too, Hunter. Me too…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene cg resolution1 with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    k "{i}(I can't believe I'm back here, after what just happened, but… the sound of the crickets and frogs really help calm me down…){/i}"
    k "{i}(I can’t believe all of my precious memories are gone… just like that.){/i}"
    k "{i}(And here I thought… I would have something to look back to…){/i}"
    k "{i}(What if I forget about this place…? The people I met here… and maybe even all the good times I’ve spent with everyone…){/i}"
    k "{i}(…){/i}"
    k "{i}(I’m letting myself drown in my own thoughts… I just wanna yell and scream…){/i}"

    scene bg_pier_night with fade
    show keitaro2_camp at center
    show keitaro2 sad1 at center
    k "..."

    show keitaro2_camp at right2
    show keitaro2 sad1 at right2
    with move

    show taiga2_camp at left2
    show taiga2 shy1 at left2
    with dissolve

    voice audio.taiga_vs25_line1
    t "K-Keitaro…!?"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at right2
    show keitaro surprised1 at right2
    k "...!"

    show taiga2 shy4 at left2
    voice audio.tk_vs25_line21
    kta "What are you doing here?!"

    voice audio.tk_vs25_line32
    kta "I’m just getting some fresh air!"

    show keitaro surprised2 at right2
    voice audio.keitaro_vs25_line3
    k "A-Ah...!"

    show taiga2 sad1 at left2
    t "..."

    show keitaro sad1 at right2
    voice audio.keitaro_vs25_line4
    k "I’ll just head back to my cabin…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line4
    t "W-Wait!"

    show taiga2 shy1 at left2
    voice audio.taiga_vs25_line5
    t "I… um…"

    show taiga2 shy2 at left2
    voice audio.taiga_vs25_line6
    t "W-Will you stay for a minute…?"

    show keitaro sad2 at right2
    k "..."

    show taiga2 shy3 at left2
    voice audio.taiga_vs25_line7
    t "P-Please…?"

    play music greatest_memories_sad loop
    scene cg resolution2 with fade
    k "..."
    voice audio.taiga_vs25_line8
    t "You must really hate me now, huh…?"
    voice audio.taiga_vs25_line9
    t "After everything I’ve done to you…"

    show cg resolution3 with Dissolve(0.25)
    voice audio.keitaro_vs25_line5
    k "Umm… Well…"
    voice audio.keitaro_vs25_line6
    k "I hate to say it, but… yeah, I am really upset…"
    voice audio.keitaro_vs25_line7
    k "I can’t pretend to know what you’re going through because… maybe I really was wrong the whole time…"
    voice audio.keitaro_vs25_line8
    k "I tried so hard to change you… But maybe that was just a waste of time… "
    voice audio.keitaro_vs25_line9
    k "But… I really want to understand why you had to burn my journal… Especially when you knew how important it was to me."
    voice audio.keitaro_vs25_line10
    k "Do you really hate me that much…? "
    t "..."

    show cg resolution4 with Dissolve(0.25)
    voice audio.keitaro_vs25_line11
    k "*sigh*"
    voice audio.keitaro_vs25_line12
    k "I still forgive you for what you did… We all have our own monsters inside us, anyways…"
    t "..."

    show cg resolution5 with Dissolve(0.25)
    voice audio.taiga_vs25_line10
    t "Why, Keitaro…? Why would you still forgive me? Why can’t you hate me? "
    voice audio.taiga_vs25_line11
    t "Any sane person would’ve despised me by now…"

    show cg resolution6 with Dissolve(0.25)
    voice audio.taiga_vs25_line12
    t "Like everyone else did back then…"

    show cg resolution7 with Dissolve(0.25)
    voice audio.keitaro_vs25_line13
    k "I guess… everybody has a reason for the things they do… "
    voice audio.keitaro_vs25_line14
    k "I try to think about what I would do if I were in your shoes, and if I would act the same way…"
    voice audio.keitaro_vs25_line15
    k "I just really want to understand people more, so that I can see the way they see…"
    voice audio.keitaro_vs25_line16
    k "You might think that I’m just pretending to be nice… but… who would I be fooling? We’re the only ones here…"

    show cg resolution8 with Dissolve(0.25)
    voice audio.taiga_vs25_line13
    t "No… I already know that you’re not trying to pretend anymore… Even back then…"
    voice audio.taiga_vs25_line14
    t "And I’ve been thinking about all the things you told me before… "
    voice audio.taiga_vs25_line15
    t "If… If I was in your shoes… I would be furious. I don’t think I’d ever forgive you if you’d done what I’ve done… "
    voice audio.taiga_vs25_line16
    t "Eduard was right… I’m no better than the people who made me like this…"

    show cg resolution9 with Dissolve(0.25)
    voice audio.keitaro_vs25_line17
    k "T-Taiga…"
    voice audio.keitaro_vs25_line18
    k "Can you tell me what happened to you...?"
    voice audio.keitaro_vs25_line19
    k "M-Maybe if you told me the truth, I could really help you..."

    show cg resolution10 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line17
    t "When I first joined Camp Buddy last year… I was so happy… "
    voice audio.taiga_vs25_line18
    t "I met a lot of new people… I learned a lot of cool things and I got to have fun with everyone…"
    voice audio.taiga_vs25_line19
    t "But then… everything just… fell apart…"
    voice audio.taiga_vs25_line20
    t "I was blamed for something I didn’t do… "
    voice audio.taiga_vs25_line21
    t "I had to defend myself and the friends who tried to protect me, but then everyone saw it so differently…"

    show cg resolution11 with Dissolve(0.25)
    voice audio.taiga_vs25_line22
    t "I didn’t want to hurt anyone… Everyone was so convinced I was the bad guy… And everyone hated me…"
    voice audio.taiga_vs25_line23
    t "That’s why I tried so hard to prove to everyone I wasn’t like that…"
    voice audio.taiga_vs25_line24
    t "But… all my efforts weren’t enough… It just got worse every day…!"
    voice audio.taiga_vs25_line25
    t "When I was about to give up… Scoutmaster Yoshi and the friends I had left raised me up… That’s when I realized that I want to be here more than anything else…"
    voice audio.taiga_vs25_line26
    t "I begged Scoutmaster Yoshi to let me join again this year, hoping things would turn out differently for me this time. "

    show cg resolution12 with Dissolve(0.25)
    voice audio.taiga_vs25_line27
    t "It’s just so unfair… The only thing I wanted was acceptance… I worked so hard to earn it and it all just went down the drain…"
    voice audio.taiga_vs25_line27b
    t "But it was so easy for you… Everyone already loved and accepted you in just one day… I was so jealous!"
    voice audio.taiga_vs25_line28
    t "But then… I slowly started to realize why…"
    voice audio.taiga_vs25_line29
    t "I couldn’t forget all those things you did for me…"
    voice audio.taiga_vs25_line30
    t "Just like how you saw through me during the sportsfest when we were competing against each other… Or when you stopped Sir Goro from expelling me…"
    voice audio.taiga_vs25_line31
    t "Today, I did the worst thing I could possibly do to you… and you still defended me, even though I didn’t deserve it…"
    voice audio.taiga_vs25_line32
    t "And now you’re here beside me, choosing to listen to me, and forgiving me even before I can explain myself…"
    voice audio.taiga_vs25_line33
    t "You’ve always been optimistic about everyone here at camp. You’ve given me more chances than anyone else to be your friend…"
    voice audio.taiga_vs25_line34
    t "I wanted to be like you so bad that I couldn’t see past my own anger…"
    voice audio.taiga_vs25_line35
    t "I kept blaming everyone for my own mistakes… I was so stupid…"

    show cg resolution13 with Dissolve(0.25)
    t "..."
    voice audio.taiga_vs25_line36
    t "*sniff*"
    voice audio.keitaro_vs25_line20
    k "Taiga…"
    voice audio.taiga_vs25_line37
    t "I… I’m really sorry, Keitaro…"

    show cg resolution14 with Dissolve(0.25)
    voice audio.taiga_vs25_line38
    t "I’m sorry I tried to make your stay here a living hell…"

    show cg resolution15 with Dissolve(0.25)
    voice audio.keitaro_vs25_line21
    k "It’s alright, Taiga… I still forgive you. There’s no reason to hate you, even now. It wouldn’t do either of us any good…"
    voice audio.taiga_vs25_line39
    t "N-Nobody’s ever talked to me like this before…"
    voice audio.taiga_vs25_line40
    t "I-I don’t deserve your friendship, not after everything… but… I… I’m more than willing to be your friend…"
    voice audio.taiga_vs25_line41
    t "I’m just so sorry for everything, Keitaro…"
    voice audio.keitaro_vs25_line22
    k "It’s alright… You don’t have to say you’re sorry, Taiga…"
    voice audio.taiga_vs25_line42
    t "*cries*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}But you don’t know how happy I am that you did.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound night loop

    show keitaro_camp at p5_1
    show keitaro talking1 at p5_1
    show hiro2_camp at p5_3
    show hiro2 normal2 at p5_3
    show hunter2_camp at p5_2
    show hunter2 normal2 at p5_2
    show yoichi2_camp at p5_4
    show yoichi2 normal2 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 serious1 at p5_5
    voice audio.keitaro_v_greeting1
    k "Hi, everyone… I’m back."

    show hunter2_camp at p5_1
    show hunter2 normal2 at p5_1
    show hiro2_camp at p5_2
    show hiro2 normal2 at p5_2
    show keitaro_camp at p5_3
    show keitaro talking1 at p5_3
    with move

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_2
    show hiro talking1 at p5_2
    voice audio.hiro_v_compassion1a
    hi "Hey, Keitaro! How are you feeling? "
    hi "We wanted to let you have some space while you calmed down…"

    hide natsumi2_camp
    hide natsumi2 serious1
    show natsumi_camp at p5_5
    show natsumi sigh1 at p5_5
    voice audio.natsumi_v_sigh3
    n "We were worried that you might have wanted some company…"

    hide yoichi2_camp
    hide yoichi2 normal2
    show yoichi_camp at p5_4
    show yoichi talking5 at p5_4
    voice audio.yoichi_v_annoyed5b2
    yi "But stupid Torch-head told us you needed the time alone!"

    show hiro angry1 at p5_2
    voice audio.hiro_v_hey1
    hi "H-Hey! Stop it you guys! We don’t have to tell Keitaro all of that!"
    hi "Don’t worry about them, Keitaro. Have you calmed down some?"

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_response4
    k "Oh, I’m fine… Thank, guys."

    hide natsumi_camp
    hide natsumi sigh1
    show natsumi2_camp at p5_5
    show natsumi2 confused1 at p5_5
    voice audio.natsumi_v_unsure3
    n "Are you sure, Keitaro?"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_2
    show hiro2 sad1 at p5_2
    voice audio.hiro_v_sympathy1
    hi "If you need somebody to vent to, you can always talk to us!"

    show keitaro compassion1 at p5_3
    voice audio.keitaro_v_agree4b
    k "Yup! I’m really alright – today was just tiring, with so many things happening."
    k "It really sucks that my journal was burnt up like that but… there’s nothing we can do about it now! "

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_conjunction2b
    k "Actually, we have plenty of time left at the camp for me take new pictures and start all over again!"

    hide hunter2_camp
    hide hunter2 normal2
    show hunter_camp at p5_1
    show hunter shy1 at p5_1
    voice audio.hunter_v_amazed1
    hu "It’s amazing how you’re still so optimistic about all this, Keitaro…"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p5_5
    show natsumi laugh3 at p5_5
    voice audio.natsumi_v_laugh2
    n "Looks like Keitaro always keeps the third Buddy Law: “A buddy always shows a bright smile on his face!” on his mind!"

    hide yoichi_camp
    hide yoichi talking5
    show yoichi2_camp at p5_4
    show yoichi2 annoyed3 at p5_4
    hide hiro2_camp
    hide hiro2 talking1
    show hiro_camp at p5_2
    show hiro compassion3 at p5_2
    voice audio.hiro_v_laugh2
    hi "I’m glad to see you okay, Keitaro. After all you’ve been through, I knew you’d get through this!"

    show keitaro compassion2 at p5_3
    voice audio.keitaro_v_gratitude3b
    k "T-thank you, everyone… *sniff*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Everyone was really worried about me…{/i}"
    k "{i}They really do try so hard to make me feel better whenever I’m down… I don’t know what I would do without them…{/i}"
    k "{i}This must be the warmth Taiga was yearning for… {/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day23_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
