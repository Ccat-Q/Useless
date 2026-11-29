label day21_natsumi:
    $ day = timeline_day21
    $ day_num = "Day 21"
    $ time = timeline_timeday
    $ location = location_office
    scene bg_office_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music camping_time loop

    show goro_camp at right2
    show goro talking1 at right2
    show yuri_camp at left2
    show yuri normal1 at left2
    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    voice audio.goro_v_comein1
    g "Come in."

    show goro_camp at p4_2
    show goro talking1 at p4_2
    show yuri_camp at p4_1
    show yuri normal1 at p4_1
    with move

    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goodmorning1b
    yo "Good morning, sir! I brought Aiden with me as you requested. "

    show yoshinori sad1 at p4_3

    yo "We’re sorry if it took us a while. We had to take care of some mail along the way."

    show aiden talking4 at p4_4
    voice audio.aiden_v_thinking1
    a "What’s up, Gramps? Are we having a meeting about the camp’s bills again? Because I’ve already told y'all to cut down on the air-conditioning!"

    show goro talking7 at p4_2
    voice audio.goro_v_disagree2c
    g "No, this is about a separate matter."
    g "I’m just concerned with the state of the camp right now. If we don’t get more campers for the next summer season, this place is going to close."

    show yoshinori surprised1 at p4_3
    voice audio.yoshinori_v_surprised1b
    yo "Next summer season?! Does that mean-"

    show goro talking8 at p4_2
    voice audio.goro_v_agree6
    g "Yes, Yoshinori. I’ve decided to continue Camp Buddy for the foreseeable future. Therefore, this year will not be the last batch."

    show yoshinori surprised3 at p4_3
    voice audio.yoshinori_v_surprised3a
    yo "W-What?! R-Really?!"

    hide aiden_camp
    hide aiden talking4
    show aiden2_camp at p4_4
    show aiden2 surprised5 at p4_4
    voice audio.aiden_v_woah1
    a "Whoa!? Gramps, are you for real?! This is really great news! "
    a "What made you change your mind? I was so sure that it was time for me to pack my stuff after this term ended!"

    show yuri laugh2 at p4_1
    voice audio.yuri_v_giggle2
    yu "Haha! See, Dad? I told you they would like the surprise!"

    voice audio.yoshinori_v_yuri2
    yo "Yuri? You knew about this?"

    show yuri smile2 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yes. Dad and I talked about it last night."

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_2
    show goro2 angry7 at p4_2
    voice audio.goro_v_ignored1
    g "Ehem…"
    g "I think you all might have completely neglected the very first thing I said this meeting."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_2
    show goro confused2 at p4_2
    voice audio.goro_v_thinking2a
    g "To repeat, if we don’t get any new campers soon, we won’t be able to continue running the camp until next summer. "

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_conjunction8c
    yo "Well, the camp’s bills certainly aren’t getting any easier to manage. I can see where Sir Goro is coming from…"

    hide goro_camp
    hide goro confused2
    show goro2_camp at p4_2
    show goro2 talking7 at p4_2
    voice audio.goro_v_conjunction1a
    g "After some consideration, I’ve decided to be upfront with you all. So listen up."
    g "This camp is in a dire financial situation. The fact of the matter is that we have lost too many scouts and our reputation has plummeted too far down for us to reasonably expect to get more."

    show yoshinori confused4 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "Is this because of the incident last year..?"

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_2
    show goro sigh2 at p4_2
    voice audio.goro_v_sigh3
    g "Believe it or not, that only played a small part in the current situation."
    g "As you may know, we have at least three branches of Camp Buddy including this one, with the other two managed by me and my business partners."

    hide goro_camp
    hide goro sigh2
    show goro2_camp at p4_2
    show goro2 talking4 at p4_2
    voice audio.goro_v_conjunction2a
    g "But those two other branches did not open for this year’s summer season."
    g "Our stockholders and sponsors have decided to end the contract, and any possibility of renewal."

    show yoshinori surprised3 at p4_3
    voice audio.yoshinori_v_confused1
    yo "W-What happened, sir?! I thought the other branches had been doing well all these years?!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "That’s not true, Yoshi… It’s the reason why Dad let me help you out here in the first place. It’s because the other branches have already closed down, including the one I used to work in."

    show aiden2 surprised2 at p4_4
    voice audio.aiden_v_surprised1b
    a "What? And all this time it sounded like this place was the worst-performing one… Just what the heck happened?!"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at p4_2
    show goro sigh1 at p4_2
    voice audio.goro_v_sigh3
    g "As shameful as it is to admit, it is due to my own mismanagement. I was not able to oversee these camps properly."
    g "It seems that my business partners did not share the same vision I had for Camp Buddy. And another part of the problem is that I wasn’t as enthusiastic as I used to be."

    show goro talking1 at p4_2
    voice audio.goro_v_thinking2b
    g "The lack of passion of the leaders and scoutmasters reflected the camps' performances, delivering an underwhelming experience for the campers."
    g "And this chain of negligence continued until our campers lost their interest, resulting in fewer and fewer recruits as the years went by."

    show goro talking1 at p4_2
    voice audio.goro_v_conjunction3d
    g "Last year was the last batch for the two other branches. Continuing to host those camps was no longer feasible."
    g "The main reason we had so many visitors last year at the event that you organized was because I was trying to convince our sponsors to help us continue our cause."

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_conjunction6a
    yo "I failed at that moment and disappointed everyone…"

    hide goro_camp
    hide goro talking1
    show goro2_camp at p4_2
    show goro2 talking8 at p4_2
    voice audio.goro_v_yoshinori5
    g "We’ve already talked about this, Yoshinori. You did the best you could, even without my guidance!"
    g "What happened last year is not just your shortcoming. It’s mine as well. All of us are responsible for it."

    show yuri sad2 at p4_1
    voice audio.yuri_v_agree2a
    yu "That’s true… When Dad told me he was about to close down this branch as well, I just couldn’t let it end like that..!"
    yu "I knew I had to convince him not to give up on this dream."

    hide yoshinori_camp
    hide yoshinori sad2
    show yoshinori2_camp at p4_3
    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_sir1a1
    yo "Camp Buddy isn’t just your own dream anymore, sir! It’s ours too!"

    hide aiden2_camp
    hide aiden2 surprised2
    show aiden_camp at p4_4
    show aiden talking1 at p4_4
    voice audio.aiden_v_agree5d
    a "Right! And this place isn’t just our dream… It’s our home too!"

    voice audio.yoshinori_v_agree1b
    yo "We’re a family here… Nothing can take away our home from us!"

    hide goro2_camp
    hide goro2 talking8
    show goro_camp at p4_2
    show goro normal1 at p4_2
    g "..."

    hide goro_camp
    hide goro normal1
    show goro2_camp at p4_2
    show goro2 relief2 at p4_2
    voice audio.goro_v_impressed1b
    g "I have no words to describe how proud I am of all of you."

    show yuri compassion2 at p4_1
    voice audio.yuri_v_goro4b
    yu "Dad…"

    show goro2 talking2 at p4_2
    voice audio.goro_v_agree3b
    g "Alright! Listen up!"
    g "I’ve already made up my mind to continue Camp Buddy, and I’ve gathered you here for that reason!"

    show goro2 confident2 at p4_2
    voice audio.goro_v_expectation3
    g "We’re going to do whatever it takes to keep our home and make this family as big as we can!"
    g "We’re all aware of the camp’s current situation. We have to make some changes around here if we want to keep this place open, and we need to make them fast."

    hide goro2_camp
    hide goro2 confident2
    show goro_camp at p4_2
    show goro confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "The main problem lies with this camp’s financial standing. With no sponsors to back us up, we are barely holding this place together with the funds we have in reserve."

    show aiden talking2 at p4_4
    voice audio.aiden_v_idea1
    a "Can’t we cut down on the bills or something? Maybe we can save some money on water or power!"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "We’ve already lowered the electricity usage to the bare minimum. The cabins not in use don’t even have any power or water going into them, and all of the scouts already know to conserve."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1a
    g "Cutting down on expenses won’t solve this situation. We’re bound to close down if we don’t get a new investor."

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_3
    show yoshinori talking6 at p4_3
    voice audio.yoshinori_v_agree1a
    yo "You’re right, sir. With minimal funds, not only will we be struggling with our monthly bills; we also may not be able to provide a variety of activities for our campers in the near future."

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
    g "In addition, persuading an investor might be nothing more than a pipe dream right now, considering our reputation and the recent shutdown of our two other branches."

    show yoshinori confused2 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "How about we focus instead on getting more recruits for the next summer while we look for probable investors? "
    yo "I’m sure if we gather enough enrollees, the funds that will come with them should suffice to run the camp for a year. We can keep it running like that until we find an investor. "

    show goro talking2 at p4_2
    voice audio.goro_v_agree2a
    g "That is the only option we have given the circumstances."
    g "But then again, based on this year’s statistics, the amount of enrollees has dropped significantly."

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
    yu "Isn’t that too risky, Yoshi..? Using the only funds we have left on a gamble of faith?"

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
    g "You can’t be serious, Yoshinori. Everyone in the neighboring areas has heard the negative rumors surrounding our camp."

    show goro2 angry7 at p4_2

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
    g "Y-You’ve got to be kidding me! Should we really stoop so low?! It’s humiliating to go door to door just to beg!"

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
    g "All of these are time-consuming tasks, and I don’t know if I can manage to organize them all alone…"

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
    g "Y-Yuri-!"

    show yoshinori serious1 at right2
    yo "..."

    show goro2 angry7 at left2
    voice audio.goro_v_ignored2
    g "*ehem*"
    g "I still don’t know how you’ll be managing all these different activities… Do we even have enough manpower for all of them? "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "Actually, I was worried about that as well. With the end of the term so close, we have quite a limited amount of time."

    show goro2 confused2 at left2
    voice audio.goro_v_thinking2a
    g "Perhaps we should consider taking in some volunteers."

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "I’m not sure if there’s anyone from outside who’s willing to volunteer, sir. Not with our current standing, at least."
    yo "But I’ll try and look for someone! Hopefully, I can get someone as hardworking and capable as Aiden."

    show goro2 talking2 at left2
    voice audio.goro_v_agree3a
    g "Alright, I’ll be focusing on scouting potential investors while you’re all busy!"

    hide yoshinori_camp
    hide yoshinori talking6
    show yoshinori2_camp at right2
    show yoshinori2 excited1 at right2
    voice audio.yoshinori_v_compliment1b
    yo "That’s a great idea, sir! You can leave all the supervision work to me! "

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
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh4
    k "*sigh*"
    k "{i}(As much as I wanted to take my mind off my journal… I just couldn’t stop thinking about it…){/i}"
    k "{i}(All the pictures I took were in there too…){/i}"
    k "{i}(And just when the term was almost over…){/i}"
    k "{i}(I was so excited to finally finish it… And to think that was actually a gift from Scoutmaster Yuri…){/i}"
    k "{i}(But I can't tell the scoutmasters about what happened to my journal... Taiga would just be expelled if I did.){/i}"
    k "{i}(I… shouldn’t really think about this for now… There are still lots of things to be done today anyway.){/i}"

    show keitaro_sleep at left2
    show keitaro sigh1 at left2
    with move

    show natsumi2_sleep at right2
    show natsumi2 confused3 at right2
    with dissolve

    voice audio.natsumi_v_keitaro2
    n "Oh…? Keitaro, you’re already awake?"

    show keitaro compassion1 at left2
    voice audio.keitaro_v_agree4a
    k "Yeah, I guess I woke up earlier than usual today."

    hide natsumi2_sleep
    hide natsumi2 confused3
    show natsumi_sleep at right2
    show natsumi shy2 at right2
    voice audio.natsumi_v_compassion4
    n "Are you at least feeling any better, Keitaro? Last night was really rough for you…"

    hide keitaro_sleep
    hide keitaro compassion1
    show keitaro2_sleep at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_aah3
    k "Ah…! I’m alright, Natsumi… What happened stinks, but we can’t really do anything about it."

    hide natsumi_sleep
    hide natsumi shy2
    show natsumi2_sleep at right2
    show natsumi2 shy2 at right2
    voice audio.natsumi_v_keitaro5
    n "Keitaro…"

    show keitaro2_sleep at center
    show keitaro2 normal2 at center
    show natsumi2_sleep at right
    show natsumi2 surprised1 at right
    with move

    show aiden_camp at left
    show aiden talking1 at left
    with dissolve

    voice audio.aiden_v_goodmorning1a
    a "Hey there, guys! Rise and shi—"

    show aiden surprised1 at left
    voice audio.aiden_v_surprised2b
    a "Oh, you two are already awake."

    hide natsumi2_sleep
    hide natsumi2 surprised1
    show natsumi_sleep at right
    show natsumi talking1 at right
    voice audio.natsumi_v_greeting3b
    n "Good morning, sir! Is there an activity today?"

    show aiden thinking1 at left
    voice audio.aiden_v_conjunction2a
    a "Well, no, but we’re about to have a special announcement!"
    a "Can you wake up everyone else and gather at the mess hall for me, Natsumi? "

    show natsumi talking4 at right
    voice audio.natsumi_v_agree2a
    n "Roger that! "

    show aiden grin1 at left
    voice audio.aiden_v_amazed1
    a "Awesome! See you boys there! "

    hide aiden_camp
    hide aiden grin1
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 normal2 at left2
    show natsumi_sleep at right2
    show natsumi normal1 at right2
    with move

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_surprised6
    k "A special announcement, huh? I wonder what it could be."

    show natsumi confused1 at right2
    voice audio.natsumi_v_conjunction2
    n "Well, it is a little early for an assembly. It must be something important if we’re not following the usual schedule."

    show keitaro_sleep at p5_1
    show keitaro normal2 at p5_1
    show natsumi_sleep at p5_2
    show natsumi normal1 at p5_2
    with move

    show hunter2_sleep at p5_3
    show hunter2 tired2 at p5_3
    show hiro_sleep at p5_4
    show hiro normal2 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.hunter_v_yawn1a2
    hu "*yawn*"

    show hiro confused1 at p5_4
    voice audio.hiro_v_worry1
    hi "W-What’s going on, guys?"

    show yoichi2 angry3 at p5_5
    voice audio.yoichi_v_natsumi2
    yi "Is Mr. Perfect back to being a naggy mom again?"

    show natsumi surprised1 at p5_2
    voice audio.natsumi_v_surprised1
    n "Oh, good! You guys are awake! "
    n "Sir Aiden just came by and asked us to gather at the mess hall for a special announcement."

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_agree2
    yi "Aren’t all announcements 'special?' Even if they’re all the same boring thing over and over again. "

    show hiro confused2 at p5_4
    voice audio.hiro_v_conjunction2c
    hi "Well, I guess we’ll just have to go and find out. "

    show hunter2 talking2 at p5_3
    voice audio.hunter_v_thinking1
    hu "Let’s get ready and take a bath then. "

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh. Fine. Like I have a choice."

    hide hiro_sleep
    hide hiro confused2
    hide yoichi2_sleep
    hide yoichi2 annoyed1
    hide hunter2_sleep
    hide hunter2 talking2
    with dissolve

    show keitaro_sleep at left2
    show keitaro serious1 at left2
    show natsumi_sleep at right2
    show natsumi amazed1 at right2
    with move

    voice audio.natsumi_v_impressed1
    n "Wow… I didn’t have to wake them up and tell them to wash up this time!"

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Haha! Looks like I’m not the only who’s starting to change, huh Keitaro?"

    hide keitaro_sleep
    hide keitaro serious1
    show keitaro2_sleep at left2
    show keitaro2 sad1 at left2
    k "..."

    hide natsumi_sleep
    hide natsumi laugh1
    show natsumi2_sleep at right2
    show natsumi2 confused1 at right2
    voice audio.natsumi_v_compassion4
    n "Are you alright, Keitaro? You seem to be spacing out…"
    n "If you want, you can just skip the announcement this morning. I can just inform the scoutmasters you’re not feeling well and tell you all about it. "

    hide keitaro2_sleep
    hide keitaro2 sad1
    show keitaro_sleep at left2
    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, no, Natsumi…! I’m really fine!"

    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at right2
    show natsumi compassion2 at right2
    voice audio.natsumi_v_compassion1
    n "I understand you’re still a little upset from last night, Keitaro. So, just let me know if there’s anything I can help, alright?"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at left2
    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_gratitude3c
    k "O-Of course, Natsumi… Thank you."

    show natsumi laugh1 at right2
    voice audio.natsumi_v_agree5a
    n "Alright then. Let’s get ready too!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (3.0, hard=True)

    scene bg_messhall_day with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show yuri_camp at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking2 at center
    show aiden_camp at right
    show aiden normal1 at right
    voice audio.yoshinori_v_greeting2
    yo "Alright, campers! Listen up. We've gathered you all here today because my fellow scoutmasters and I have decided we need your help! "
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
    yo "We’ve decided to hold a fundraising activity and an advertisement campaign for all of you to participate in! "
    yo "We are doing this to promote the camp better and hopefully gather more recruits for next year!"

    voice audio.yoshinori_v_compassion2a
    yo "I’ll be in charge of getting the word out to the public."
    yo "We will go door to door to promote Camp Buddy, handing out flyers to the community to publicize our camp and possibly gather potential enrollees for next year!"

    show yuri laugh1 at left
    voice audio.yuri_v_giggle2
    yu "And for anyone interested in a bit of creativity, please feel free to join in my brochure-making activity as well!"

    show aiden grin2 at right
    voice audio.aiden_v_atyourservice2
    a "Meanwhile, I'll be hosting a little bake sale. Anyone who's got some skills in the kitchen can come see me if you'd like."

    show yoshinori smile1 at center
    voice audio.yoshinori_v_thinking1
    yo "All of you are free to volunteer for any of the different programs you want to work with."

    voice audio.yoshinori_v_conjunction6a
    yo "Also, if you come up with an idea of your own that could help, don’t hesitate to speak to us! We’d love to hear them!"
    yo "Alright everyone, once you've decided which activity you want to do, please come to the appropriate scoutmaster to begin!"

    hide yoshinori_camp
    hide yoshinori smile1
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    voice audio.yoshinori_v_goodbye3d
    yo "Dismissed!"

    hide yuri_camp
    hide yuri laugh2
    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide aiden_camp
    hide aiden grin2
    with dissolve

    show natsumi_camp at p5_3
    show natsumi excited1 at p5_3
    show hiro_camp at p5_4
    show hiro excited1 at p5_4
    show keitaro_camp at p5_2
    show keitaro normal2 at p5_2
    show hunter_camp at p5_1
    show hunter smile1 at p5_1
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_excited1
    n "Isn’t this exciting, guys? There are so many different activities for us to try!"

    show hiro playful2 at p5_4
    voice audio.hiro_v_scheming1
    hi "I kinda got my eye on that bake sale, though!"

    show hiro excited1 at p5_4
    voice audio.hiro_v_excited1
    hi "Oh, boy! This is gonna be so cool! I’ve never really sold anything I’ve cooked before~"

    show hunter talking2 at p5_1
    voice audio.hunter_v_yoichi2
    hu "How about you, Yoichi…? Have you thought about what you’re going to help the camp with?"

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh… I can’t believe those scoutmasters are making us help with the stuff they're supposed to be taking care of..."

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_comeon2
    n "Come on, Yoichi~ This is our chance to really help the camp out!"

    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_agree3a
    yi "Fine! Fine! I’ll go look for something to do!"

    hide yoichi2_camp
    hide yoichi2 talking1
    with dissolve

    hide hiro_camp
    hide hiro excited1
    show hiro2_camp at p5_4
    show hiro2 sigh2 at p5_4
    voice audio.hiro_v_sigh2
    hi "*sigh* Wolfboy’s hopeless."

    hide hiro2_camp
    hide hiro2 sigh2
    show hiro_camp at p5_4
    show hiro confused1 at p5_4
    voice audio.hiro_v_thinking1
    hi "What about you guys? What activity are you gonna join in?"

    show hunter thinking2 at p5_1
    voice audio.hunter_v_thinking1
    hu "Hmm… sounds like that brochure-making activity is where I can help out the most with."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww, it's great you've both found something you can do and really enjoy too!"

    hide natsumi_camp
    hide natsumi compassion2
    show natsumi2_camp at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_thinking3b
    n "I’m still thinking what I should do for my activity... Unlike you two, I don’t really have a skillset that's specifically useful for this campaign."

    show hiro confused2 at p5_4
    voice audio.hiro_v_conjunction2c
    hi "Well, you and Keitaro are pretty good at everything once you guys get the hang of it! There should be no problem!"

    show hunter talking1 at p5_1
    voice audio.hunter_v_agree1a
    hu "Yeah! Maybe you should go with Keitaro like back in the badge-earning activity. "
    hu "I’m sure you guys will be able to contribute something really unique to the campaign!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_3
    show natsumi laugh2 at p5_3
    voice audio.natsumi_v_laugh2
    n "Haha, I hope so! I want to be as useful to this campaign as you two will be!"

    show hunter laugh2 at p5_1
    voice audio.hunter_v_laugh2
    hu "Hehe, I guess we're all eager to help~"

    show hiro talking1 at p5_4
    voice audio.hiro_v_agree4c
    hi "Yeah, I'm really excited to bake today! It'll be just like back home!"
    hi "I'll see if Bro-Aiden will let me use the same recipes, though~"

    show hiro talking2 at p5_4

    hi "Mind if I go ahead and get started?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree5a
    n "Sure thing, Hiro!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_goodbye1
    hi "Alright! See you guys later!"

    hide hiro_camp
    hide hiro talking1
    with dissolve

    hide hunter_camp
    hide hunter laugh2
    show hunter2_camp at p5_1
    show hunter2 normal1 at p5_1
    voice audio.hunter_v_thinking2
    hu "I guess I should go to Ms. Yuri for my activity too."
    hu "Let’s just all meet once we finish our activities for the day then?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_agree4a
    n "Of course, Hunter! Good luck with your activity! "

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_1
    show hunter talking1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you! Have fun, you two!"

    hide hunter_camp
    hide hunter talking1
    with dissolve

    show keitaro_camp at left2
    show keitaro serious1 at left2
    show natsumi_camp at right2
    show natsumi confused1 at right2
    with move

    voice audio.natsumi_v_keitaro2
    n "What do you say, Keitaro? Wanna pair up with me again?"

    hide keitaro_camp
    hide keitaro serious1
    show keitaro2_camp at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_sure1
    k "S-Sure, Natsumi. I don’t mind."

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree5a
    n "Awesome! Now let’s try to think of what we can do to contribute… Maybe you prefer something, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Awesome! Now let’s try to think of what we can do to contribute… Maybe you prefer something, Keitaro?{fast}"
        "Can't we just join other groups?":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_thinking2
            k "Can’t we just join other groups, Natsumi…?"

            show natsumi talking1 at right2
            voice audio.natsumi_v_surprised1a
            n "O-Oh, I guess I don’t mind that."
        "I can't think of anything right now.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking2
            k "I can’t really think of anything right now, Natsumi…"

            hide natsumi_camp
            hide natsumi talking1
            show natsumi2_camp at right2
            show natsumi2 shy2 at right2
            voice audio.natsumi_v_agree3b
            n "O-Oh, of course! I’m sorry…!"

            hide natsumi2_camp
            hide natsumi2 shy2
            show natsumi_camp at right2
            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "Let me try to think of something. Just give me a little time. "
        "I don't really mind anything.":
            $ working = True
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking2
            k "I don’t really mind any activity, Natsumi."

            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "Hmm… Maybe we can do something you’d really enjoy too."
        "I leave it up to you.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 talking1 at left2
            voice audio.keitaro_v_natsumi10
            k "I’ll leave it up to you, Natsumi. What do you think we should do?"

            show natsumi talking1 at right2
            voice audio.natsumi_v_idea1
            n "Oh, I know! We could do something that has photography in it! You’re really good at that!"

    show keitaro2_camp at left
    show keitaro2 normal2 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    with move

    show seto_camp at right
    show seto talking3 at right
    with dissolve

    voice audio.seto_v_greeting1b
    s "Hey, guys!"

    show natsumi talking1 at center
    voice audio.natsumi_v_greeting2
    n "Oh, hi, Seto!"

    show seto thinking3 at right
    voice audio.seto_v_thinking2a
    s "I couldn't help but overhear what you guys were saying."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at center
    show natsumi2 compassion1 at center
    voice audio.natsumi_v_agree8d
    n "Yeah, haha… We’re really not sure where to help out around here…"

    show seto talking1 at right
    voice audio.seto_v_doubt1a
    s "Really? I'm surprised! I thought you guys would be off helping Scoutmaster Yoshi like usual."
    s "Either that or someone would have asked you two to join them already! I'm sure most people would wanna have you on their teams."

    hide natsumi2_camp
    hide natsumi2 compassion1
    show natsumi_camp at center
    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh1
    n "Haha, well nobody asked us yet. I think everyone's just excited getting started with their own activities for now!"

    show seto talking3 at right
    voice audio.seto_v_idea1
    s "Well, why don't you both team up with me, then!"
    s "I have this awesome idea to promote the camp, and I think you two are just the guys for it!"

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at left
    show keitaro confused1 at left
    voice audio.keitaro_v_oh7
    k "Oh? What do you have in mind, Seto?"

    show seto talking3 at right
    voice audio.seto_v_conjunction3c
    s "Well, I was thinking, maybe we could try to advertise Camp Buddy online!"
    s "I mean, everyone’s basically on their phones and computers 24/7 now. So, I think a huge chunk of people will be able to get the word of the camp if we go digital!"

    show natsumi confused3 at center
    voice audio.natsumi_v_question1
    n "Oh? That’s really smart, Seto, but… what are we gonna do for the ad? And how are we gonna do it? "

    show seto thinking1 at right
    voice audio.seto_v_thinking2d
    s "Well, I don’t know yet! "

    hide keitaro_camp
    hide keitaro confused1
    show keitaro2_camp at left
    show keitaro2 awkward1 at left
    show keitaro_sweat2 at left
    voice audio.keitaro_v_surprised6
    k "Y-You don’t know?"

    show seto confident2 at right
    voice audio.seto_v_angry4b
    s "Hey! It’s a good idea, though, isn’t it?! I’m actually also trying to recruit you guys because you might know a little something about marketing~ "

    hide natsumi_camp
    hide natsumi confused3
    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Hmm… Well, the only digital marketing I really know about are… TV commercials. "

    show natsumi2 talking2 at center
    voice audio.natsumi_v_but4
    n "But I don’t think we have the budget or equipment to make a full-fledged commercial yet, Seto…"
    n "We’d also have to register the commercial in a TV station which is just as impossible."

    show seto thinking3 at right
    voice audio.seto_v_agree1b
    s "Yeah, that is a little too much. Not to mention pricey…"

    hide keitaro2_camp
    hide keitaro2 awkward1
    hide keitaro_sweat2
    show keitaro_camp at left
    show keitaro thinking2 at left
    voice audio.keitaro_v_thinking5a
    k "Hmm… Maybe we should go ask around? I’m sure someone will be able to-"

    show keitaro_camp at p4_1
    show keitaro thinking2 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2
    show seto_camp at p4_3
    show seto thinking1 at p4_3
    with move

    show lee_camp at p4_4
    show lee talking3 at p4_4
    with dissolve

    voice audio.lee_v_thinking2a
    l "EHEM~"
    n "..."
    s "..."
    k "..."

    show seto talking2 at p4_3
    voice audio.seto_v_keitaro4
    s "Y-Yeah, I guess you’re right, Keitaro. We should go and ask someone."

    show natsumi2 awkward1 at p4_2
    show keitaro awkward1 at p4_1
    show lee angry1 at p4_4
    voice audio.lee_v_angry3b
    l "EHEEEMMMMM~!!" with vpunch

    show seto sigh1 at p4_3
    voice audio.seto_v_sigh1
    s "*sigh*"

    show seto talking3 at p4_3
    voice audio.seto_v_greeting3a
    s "Hi, Lee."

    show lee confident3 at p4_4
    voice audio.lee_v_giggle1
    l "I have overheard that you may require knowledge in the field of marketing~!"

    show lee talking2 at p4_4
    voice audio.lee_v_conjunction2b
    l "Well, I'd hate to exalt myself, but my intellect will be more than enough to be of service on this matter!"

    hide natsumi2_camp
    hide natsumi2 awkward1
    show natsumi_camp at p4_2
    show natsumi amazed1 at p4_2
    voice audio.natsumi_v_impressed2
    n "Oh, wow. That’s convenient~ Maybe Lee can help us out?"

    show seto talking2 at p4_3
    voice audio.seto_v_wait2b
    s "H-Hold on."

    show keitaro_camp at p9_1
    show keitaro normal2 at p9_1
    show natsumi_camp at p9_2
    show natsumi confused1 at p9_2
    show seto_camp at p9_3
    show seto confused2 at p9_3
    with move

    voice audio.seto_v_doubt2a
    s "A-Are you guys sure? This is Lee we’re talking about."
    s "Once we ask for his help, he’ll never leave us alone! "

    show natsumi talking2 at p9_2
    voice audio.natsumi_v_compassion6a
    n "I think it’s alright, Seto. If he can help us, then why not?"

    show seto confused3 at p9_3
    voice audio.seto_v_confused1a
    s "Wait, aren’t you guys enemies? He’s Taiga’s lackey, isn’t he?"

    show natsumi talking3 at p9_2
    voice audio.natsumi_v_unsure1
    n "W-Well, a lot of stuff happened… and we’re friends now."

    show seto talking2 at p9_3
    voice audio.seto_v_surprised3b
    s "Oh, I see."

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at p9_1
    show keitaro2 thinking1 at p9_1
    voice audio.keitaro_v_thinking2
    k "We should at least hear out what he has to say. "

    show keitaro2_camp at p4_1
    show keitaro2 normal2 at p4_1
    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    show seto_camp at p4_3
    show seto normal2 at p4_3
    with move

    show lee confident4 at p4_4
    voice audio.lee_v_conjunction2b
    l "So? Will you all be availing of my expertise?"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_gratitude2
    n "Thanks for helping us out, Lee. We’re actually having trouble deciding how we’ll be advertising Camp Buddy digitally."

    show lee confident1 at p4_4
    voice audio.lee_v_conjunction3a1
    l "Digital advertisement should be very easy! There are just a few points you need to take into account."
    l "The first, of course, is the overall theme you’ll be applying to the advertisement for everyone’s consideration and evaluation. "

    show lee talking1 at p4_4
    voice audio.lee_v_conjunction1b
    l "And the second is the platform you’ll be using to promote it. "
    l "And from what I’ve heard so far... I would say that televised media is rather obsolete."

    show lee talking2 at p4_4
    voice audio.lee_v_thinking1
    l "Thus, my recommendation for your digital advertisement would be the internet."

    show seto annoyed1 at p4_3
    voice audio.seto_v_thinking3e
    s "Just how long were you even listening to us…?"

    show lee thinking1 at p4_4
    voice audio.lee_v_idea2
    l "That means we’ll either be making an internet video ad or a poster ad."

    show keitaro2 confused1 at p4_1
    voice audio.keitaro_v_thinking5b
    k "Hmm… a poster, huh? I think Hunter’s group is already making that one. "

    show natsumi smile1 at p4_2
    voice audio.natsumi_v_but3
    n "But a video sounds quite interesting and exciting!"

    show lee talking1 at p4_4
    voice audio.lee_v_request2
    l "I suggest that we do something informative! A cinematic that will showcase all of the camp’s facilities and activities!"

    show natsumi surprised1 at p4_2
    voice audio.natsumi_v_surprised1d
    n "Oh! That’s a great idea, Lee. Kind of like a virtual tour? I think I saw one of those before!"

    show lee confident1 at p4_4
    voice audio.lee_v_agree1b
    l "That does seem plausible! A digital audience will allow us a wider scope of customers, after all."
    l "But I do have one more concern… It’s the specific medium we’ll be utilizing to publish our infomercial. "

    show seto confident2 at p4_3
    voice audio.seto_v_confident1b
    s "You can leave that to me, Lee! I can just post it on all my social media!"

    show lee talking2 at p4_4
    voice audio.lee_v_agree3d1
    l "Then it’s settled! We’ll be doing an informative video promoting Camp Buddy! "

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree5a
    n "Sounds like a plan! Although, should we tell Scoutmaster Yoshi about this?"

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_denial3c
    n "I mean, unlike the bake sale or the art department, we don’t have a scoutmaster guiding us. "
    n "I think we should get his approval first before we start!"

    show lee talking2 at p4_4
    voice audio.lee_v_agree2a
    l "Agreed! Seto and I can remain here while you and Keitaro ask him."

    show seto confused1 at p4_3
    voice audio.seto_v_confused2c
    s "What? I’m staying here with you?"

    show lee angry1 at p4_4
    voice audio.lee_v_ugh1a3
    l "No complaints, Seto! There’s much to be done! And it’s necessary to have at least one person with me for an intellectual peer review. "
    l "We leave the legalities to you two, Natsumi and Keitaro! Please report back to us as soon as we’ve been approved!"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree1a
    n "Affirmative, Lee. We’ll get back to you soon!"

    show lee talking1 at p4_4
    voice audio.lee_v_rush1
    l "Now follow my lead, Seto! We can begin our discussion on that table and I’ll present to you an organized flowchart on how this activity should proceed."

    show seto sigh1 at p4_3
    voice audio.seto_v_sigh2
    s "*sigh*"

    hide seto_camp
    hide seto sigh1
    hide lee_camp
    hide lee talking1
    with dissolve

    show keitaro2_camp at left2
    show keitaro2 normal1 at left2
    show natsumi_camp at right2
    show natsumi laugh3 at right2
    with move

    voice audio.natsumi_v_laugh2
    n "Haha, looks like we got ourselves busy in an instant, Keitaro!"

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, but it does sound like a lot of fun, though! I’m kinda excited to see what we can come up with for the camp!"

    show natsumi compassion1 at right2
    voice audio.natsumi_v_aww1
    n "Aw, I’m glad you’re excited for this too!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_rush3
    n "Now, shall we go and look for Scoutmaster Yoshi?"

    show keitaro smile1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi!"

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
    play music outdoors loop
    play bgsound birds loop

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2

    show hiro_camp at right2
    show hiro normal1 at right2
    with moveinright

    show keitaro_camp at left
    show keitaro surprised1 at left
    show natsumi_camp at center
    show natsumi surprised1 at center
    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at right
    show hiro2 pain1 at right
    with vpunch

    play sound boxesdrop
    voice audio.hiro_v_surprised3a
    hi "Wah!"

    voice audio.natsumi_v_hiro3
    n "Oh! Hiro! A-Are you okay?"

    show hiro2 pain2 at right
    voice audio.hiro_v_pain1
    hi "Owieee… Sorry, guys! I couldn’t see you with all those boxes in front of me!"

    show natsumi_camp at right3
    show natsumi worry1 at right3
    with move

    voice audio.natsumi_v_here
    n "L-Let me help you pick these up."

    hide hiro2_camp
    hide hiro2 pain2
    show hiro_camp at right
    show hiro talking1 at right
    voice audio.hiro_v_gratitude2
    hi "T-Thanks, Natsumi."

    show natsumi_camp at center
    show natsumi normal2 at center
    with move

    show keitaro confused3 at left
    voice audio.keitaro_v_hiro9
    k "What’s with the boxes, Hiro? "

    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, they’re for packaging the cookies we’re gonna sell! "
    hi "They don’t have any designs on them yet, though, which is why they’re all still plain white."

    show hiro confused1 at right
    voice audio.hiro_v_conjunction2c
    hi "I was on my way to Ms. Yuri, actually. She was gonna help us decorate the boxes with some stickers!"

    show keitaro excited2 at left
    voice audio.keitaro_v_excited4a
    k "Oh, that sounds really cool!"

    show hiro confused2 at right
    voice audio.hiro_v_thinking3a
    hi "What about you guys? What are you up to? "

    show natsumi talking1 at center
    voice audio.natsumi_v_conjunction2
    n "Ah, we’re actually helping promote Camp Buddy with an online video ad!"

    show hiro amazed1 at right
    voice audio.hiro_v_amazed2
    hi "Wow! An online ad sounds awesome to make!"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree4c
    k "Yeah! Just the idea of filming a video’s got me really excited."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at center
    show natsumi2 talking1 at center
    voice audio.natsumi_v_idea1
    n "Hmm… Maybe we can feature some of the stuff you and Sir Aiden cook, Hiro! If there’s something that’s as good as it looks, it’s the food you guys cook!"

    show keitaro amazed1 at left
    voice audio.keitaro_v_oh3
    k "That’s a really good idea, Natsumi! "

    show hiro playful2 at right
    voice audio.hiro_v_scheming1
    hi "I’d be glad to model for your video too, you know! You got two hot chefs working in the kitchen after all~ "

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh1
    k "Haha, I’ll definitely let Seto and Lee know, Hiro. "

    show hiro talking2 at right
    voice audio.hiro_v_hey2
    hi "And hey! Stop by the kitchen if you guys can. We’re actually looking for a couple of taste testers for our cookies later! "

    hide natsumi2_camp
    hide natsumi2 talking1
    show natsumi_camp at center
    show natsumi grin1 at center
    voice audio.natsumi_v_agree4a
    n "Sure thing, Hiro! "

    show hiro talking2 at right
    voice audio.hiro_v_conjunction2
    hi "Well, good luck with your video, guys! Bro-Aiden is probably waiting for me back at the kitchen to get the first batch ready!"

    show hiro laugh2 at right
    voice audio.hiro_v_goodbye1
    hi "See ya later~!"

    hide hiro_camp
    hide hiro laugh2
    with dissolve

    show keitaro_camp at left2
    show keitaro thinking2 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    with move

    voice audio.keitaro_v_thinking5a
    k "Looks like everyone is pretty serious about their activity, huh? "

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree3a
    n "Yeah! Let’s do our best as well, Keitaro! "

    show natsumi talking1 at right2
    voice audio.natsumi_v_rush3
    n "Scoutmaster Yoshi is probably in his office, right now. Let’s head there and ask him if he can help us with our activity too!"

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
    play music fireside_fast loop

    show keitaro_camp at left2
    show keitaro confused1 at left2
    show natsumi_camp at right2
    show natsumi confused1 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmm… it doesn’t look like Scoutmaster Yoshi’s here after all…"

    voice audio.eduard_v_disagree1
    e "No, no, no! This one is too bland as well!"

    show keitaro confused2 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? Is that Eduard? What is he doing in here?"

    show natsumi_camp at p6_1
    show natsumi surprised1 at p6_1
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
    voice audio.eduard_v_annoyed5b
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
    voice audio.eduard_v_omg2
    e "No way! It’s like, really important so we have to make sure we have the perfect design!"
    e "We can’t just half-ass it, or people will turn their noses at us!"

    show natsumi_camp at p4_1
    show natsumi surprised1 at p4_1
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

    show natsumi thinking2 at p4_1
    voice audio.natsumi_v_worry1c
    n "What are you two doing?"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_question1
    e "Hello??? Isn’t it obvious? We’re creating only the finest art! This will be the most fabulous poster this camp has ever seen~"

    hide keitaro2_camp
    hide keitaro2 confused2
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_oh1
    k "Oh, right! Ms. Yuri mentioned something about a creative activity earlier."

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

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p4_2
    show keitaro2 confused1 at p4_2
    voice audio.keitaro_v_thinking2
    k "Hold on… Those drawings on the floor… you’re throwing all of those away?"

    show hunter sad1 at p4_4
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, Eduard didn’t really like some of my sketches…"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p4_1
    show natsumi2 confused1 at p4_1
    voice audio.natsumi_v_question1
    n "T-These are all rejects…? But they all look incredible!"

    hide keitaro2_camp
    hide keitaro2 confused1
    show keitaro_camp at p4_2
    show keitaro compassion1 at p4_2
    voice audio.keitaro_v_agree2
    k "Yeah, Hunter! These are amazing! It’s a shame you’re just gonna throw all these away…"

    show eduard talking1 at p4_3
    voice audio.eduard_v_agree1c
    e "He’s right. They are really good, but still not good enough! "
    e "We have yet to conceptualize something astonishing… I know it’s hard to understand, but like, you have to be creative and artistic to see the details like I can!"

    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_conjunction1
    n "R-Right… W-Well, we actually came here looking for Scoutmaster Yoshi… but it doesn’t seem like he’s here. "
    n "I guess we’ll just be on our w-"

    show eduard laugh1 at p4_3
    voice audio.eduard_v_laugh2
    e "Ohoho~ I just had a brilliant idea! Would you two mind being our models and posing for us?"

    hide keitaro_camp
    hide keitaro compassion1
    show keitaro2_camp at p4_2
    show keitaro2 awkward1 at p4_2
    voice audio.keitaro_v_thinking2
    k "Uhh… We’d love to help, but we’re actually working on our activity right now!"

    show eduard surprised2 at p4_3
    voice audio.eduard_v_surprised2d
    e "What?! Why not? You two are the perfect models! Especially Mr. Tall, Smart, and Handsome over there~ Rawr~ "

    show natsumi2_camp at p8_1
    show natsumi2 thinking1 at p8_1
    with move

    voice audio.natsumi_v_thinking2a
    n "U-Umm…"

    show hunter talking1 at p4_4
    voice audio.hunter_v_surprised1
    hu "Oh, by the way, guys! What kind of activity are you two doing?"

    show keitaro2 thinking1 at p4_2
    voice audio.keitaro_v_well1
    k "A-Ahh, well, we’re actually doing something similar to this, Hunter. "
    k "We’re gonna do advertisements… but in a digital format. "

    show natsumi2 talking1 at p8_1
    voice audio.natsumi_v_hunter2a
    n "Something like a commercial, Hunter. And Seto will be the one to post it online!"
    n "We could actually use the poster you guys will be making once it’s done. I bet it’ll look great online too!"

    show hunter amazed1 at p4_4
    voice audio.hunter_v_amazed2
    hu "Oh, wow! That sounds great! I’ll definitely show it to you guys once we finalize a design!"

    show eduard thinking1 at p4_3
    voice audio.eduard_v_thinking1a
    e "Wait. I didn’t hear about any digital advertisement until just now! I could’ve applied to be a model! "

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at p4_2
    show keitaro talking1 at p4_2
    voice audio.keitaro_v_conjunction2b
    k "Well, it’s actually why we’re looking for Scoutmaster Yoshi in the first place, Eduard. We wanted to ask if the idea was okay before we did anything else."

    show eduard talking2 at p4_3
    voice audio.eduard_v_oh1c
    e "Oh, I see."

    hide hunter_camp
    hide hunter amazed1
    show hunter2_camp at p4_4
    show hunter2 thinking1 at p4_4
    voice audio.hunter_v_thinking1
    hu "Hmmm… I actually don’t know where he is. I’ve been here ever since after the announcement for the fundraiser. "

    show eduard talking1 at p4_3
    voice audio.eduard_v_daddy2
    e "If you’re looking for Daddy Scoutmaster, I saw him going around with that Hottie Werewolf~"

    show natsumi2 confused1 at p8_1
    voice audio.natsumi_v_confused3a
    n "You mean Yoichi?"

    show eduard relief3 at p4_3
    voice audio.eduard_v_agree2b
    e "Yeah~ And I think they’re doing an ‘activity’ together. I can just imagine~"

    show natsumi2 thinking1 at p8_1
    voice audio.natsumi_v_thinking2a
    n "Umm…"

    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_conjunction1a
    k "A-Anyway! Thanks for the help, Eduard…! We’ll go to them now!"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p4_4
    show hunter smile2 at p4_4
    voice audio.hunter_v_agree3a1
    hu "Alright, guys! I’ll make sure this poster is good enough for a digital version too!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_gratitude3a
    k "Thank you, Hunter! Good luck with the activities, you guys!"

    hide keitaro_camp
    hide keitaro talking1
    hide natsumi2_camp
    hide natsumi2 thinking1
    with dissolve

    show eduard_camp at left2
    show eduard angry5 at left2
    show hunter_camp at right2
    show hunter normal1 at right2
    with move

    voice audio.eduard_v_impatient2
    e "Now, what are you waiting for? You think these designs of yours are gonna snatch anyone's weaves? Nuh-uh. Back to work, chop chop!"

    show hunter sigh3 at right2
    voice audio.hunter_v_sigh5a1
    hu "*sigh*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campfence_day with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at p6_1
    show keitaro normal1 at p6_1
    show natsumi_camp at p6_2
    show natsumi surprised1 at p6_2
    show yoichi_camp at p6_5
    show yoichi angry1 at p6_5
    show yoshinori_camp at p6_6
    show yoshinori normal1 at p6_6
    voice audio.natsumi_v_surprised1
    n "Oh, I think I see Scoutmaster Yoshi over there, Keitaro."

    show keitaro confused1 at p6_1
    voice audio.keitaro_v_thinking1
    k "Looks like Eduard was right. He is with Yoichi!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p6_2
    show natsumi2 thinking2 at p6_2
    voice audio.natsumi_v_unsure1
    n "Yoichi looks pretty annoyed, though… I wonder what they’re up to."

    show yoichi angry4 at p6_5
    voice audio.yoichi_v_hey2
    yi "I said give me all of your money, old hag!"

    show yoshinori angry4 at p6_6
    voice audio.yoshinori_v_yoichi5
    yo "That won’t do, Yoichi! You need to be more polite if you want people to help you!"
    yo "We’ll be talking to strangers, so you have to give them a good impression from the start!"

    show yoichi angry5 at p6_5
    voice audio.yoichi_v_surprised2a
    yi "This is stupid! Why do I have to be polite?! Can’t I just take the donations by force?!"

    show yoshinori annoyed2 at p6_6
    voice audio.yoshinori_v_surprised3a
    yo "Then that would be robbing, Yoichi. You can’t steal from people."

    show yoshinori talking2 at p6_6

    yo "Come on. Let’s try again."

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show natsumi2_camp at p4_2
    show natsumi2 normal1 at p4_2
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori surprised1 at p4_4
    with move

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    voice audio.natsumi_v_greeting5b
    n "Good afternoon, Scoutmaster Yoshi, Yoichi! Sorry to interrupt."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 worry1 at p4_2
    voice audio.natsumi_v_sigh2
    n "Is Yoichi in trouble again, sir?"

    show yoichi angry3 at p4_3
    voice audio.yoichi_v_confused1
    yi "Why do you always think I’m in trouble, Mr. Perfect?!"
    yi "I’m just practicing how to greet people who might donate to the camp! Duh!"

    hide natsumi2_camp
    hide natsumi2 worry1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    voice audio.natsumi_v_surprised1a
    n "Oh…!"

    show yoshinori laugh2 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Yoichi really is doing his best, though! He just has to adjust his attitude slightly, and he’ll be a great help!"
    yo "Okay, Yoichi! I want you to try saying this line: “Good morning, sir/ma’am! We’re from the adventure summer camp, Camp Buddy!”"

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at p4_3
    show yoichi2 playful1 at p4_3
    voice audio.yoichi_v_hah2
    yi "“Good morning, idiots! We’re from a dying camp with a huge financial debt! Camp Shitty!”"

    hide yoshinori_camp
    hide yoshinori laugh2
    show yoshinori2_camp at p4_4
    show yoshinori2 angry2 at p4_4
    voice audio.yoshinori_v_yoichi6
    yo "Yoichi! Mind your language! Profanity won’t do! "

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi, is Yoichi really the person best suited for this job…?"

    hide yoichi2_camp
    hide yoichi2 playful1
    show yoichi_camp at p4_3
    show yoichi angry1 at p4_3
    voice audio.yoichi_v_hey2
    yi "H-Hey! Are you saying I ain’t good enough?!"

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_4
    show yoshinori sigh2 at p4_4
    voice audio.yoshinori_v_sigh2
    yo "*sigh*"

    show yoshinori sad1 at p4_4
    voice audio.yoshinori_v_agree6a
    yo "Okay, let’s just move back to something easier… You can leave the talking to me… All you have to do is look presentable, so that grumpy face won’t do!"
    yo "Now, now, Yoichi! Remember Buddy Law number three?"

    show yoichi playful3 at p4_3
    voice audio.yoichi_v_what1
    yi "What? “A buddy always sprinkles when he tinkles?”"

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* This is going to be a long day…"

    show yoshinori confused1 at p4_4
    voice audio.yoshinori_v_conjunction7c
    yo "By the way, what brings you two here? Have you two decided on what activity you’ll be working on?"

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_conjunction2
    n "Oh, we have, Scoutmaster Yoshi! We actually came here for that!"
    n "We were wondering if you could give us permission for the activity we came up with."

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_surprised2a
    yo "Interesting. What kind of activity is it?"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_conjunction8c
    n "Keitaro, Seto, Lee, and I thought of something really original that might really help the camp out!"
    n "We wanted to go in the same direction as Hunter in advertising…"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_but4
    n "But instead, we’ll be using the internet to reach a wider audience and a more modern age group for the camp."
    n "We plan to make a video with a virtual tour to highlight the camp’s facilities and activities!"

    show yoshinori smile1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "Mmm, that sounds like a great idea, Natsumi! "
    yo "But it also sounds like quite the amount of work! "

    show yoshinori talking3 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "In this day and age, I am astonished that majority of the community relies on the digital world!"
    yo "Back in my day, we had to walk outside just to see all the advertisements!"

    show yoshinori confident1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Don’t even get me started on how I first learned the—"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_rage7
    yi "Oh, for god’s sake, would you shut up and let ‘em do it already!? "

    show yoshinori angry2 at p4_4
    voice audio.yoshinori_v_yoichi5
    yo "Yoichi, what did I tell you about keeping your patience?"
    yo "That kind of temper is not socially acceptable! Just think of all the potential investors and friends we’ll all be interacting with!"
    yo "And adding to that, I really want you to learn how to—"

    show yoichi angry5 at p4_3
    voice audio.yoichi_v_omg2
    yi "CAN WE JUST GET THIS OVER WITH? STOP TALKING SO MUCH, DAMMIT!"

    show yoshinori sigh1 at p4_4
    voice audio.yoshinori_v_sigh1
    yo "*sigh* Sorry Yoichi's getting a little cranky, boys. But as for your idea, you have my full permission to do it. "
    yo "In all honesty, I'm really rooting for your boys! The idea sounds really promising! "

    show yoshinori talking1 at p4_4
    voice audio.Yoshinori_v_conjunction1a
    yo "And since Natsumi is handling things, I don't think your group needs a scoutmaster to supervise."

    show natsumi laugh2 at p4_2
    voice audio.natsumi_v_gratitude2
    n "Ah, thank you for trusting me, sir! I won't let you down!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_agree2a
    yo "Of course! Your group is also free to use any of the camp's facilities for your activity."
    yo "There's the old computer in the office and even though it's slow, it can still connect to the internet at least."

    show yoshinori thinking1 at p4_4
    voice audio.yoshinori_v_thinking1
    yo "I know I've been able to log on to Fakebook with it before, or even check out some videos, but not much else."
    yo "I'm not sure what websites you guys are using these days... Like that Instaglam site Yuri keeps talking about!"

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh2
    yo "I guess I’m just not as ‘hip’ as you newer generations might say~"

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_goro1a
    yi "Who the hell even uses the word ‘hip?!’ You sound like that old geezer!"

    show yoshinori laugh2 at p4_4
    voice audio.yoshinori_v_laugh2
    yo "You know… ‘hip!’ The fad of the times. Or as you newer generations call it, trendy~"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at p4_3
    show yoichi2 sigh1 at p4_3
    voice audio.yoichi_v_sigh1
    yi "*sigh*"

    show natsumi laugh1 at p4_2
    voice audio.natsumi_v_laugh1
    n "Haha! Well, thanks again for your time and help, Scoutmaster Yoshi! We’ll leave you and Yoichi to your activity now! "

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_response2
    yo "No problem! I’m glad I could help! I suppose I’ll just finish training Yoichi here for our door-to-door activity. "

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p4_3
    show yoichi talking5 at p4_3
    voice audio.yoichi_v_rush4c
    yi "Finally! Come on! Let’s get this over with already, Sheriff Brokeback!"

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_ignored1
    yo "R-Right… okay. I suppose we’ll continue our rehearsal now, you two… "
    yo "We’ll see you scouts another time!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide yoichi_camp
    hide yoichi talking5
    with dissolve

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi talking1 at right2
    with move

    voice audio.natsumi_v_agree5a
    n "Right. Now that we’ve got permission from Scoutmaster Yoshi, we can report back to Seto and Lee."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yep! I was paying attention to what everyone said too, in case it would help with our filming."

    show natsumi amazed1 at right2
    voice audio.natsumi_v_happy2a
    n "That’s great, Keitaro! Now, let’s go! Seto and Lee are waiting for us. "

    show keitaro talking2 at left2
    voice audio.keitaro_v_okay1
    k "Okay, Natsumi!"

    show natsumi_camp at p5_5
    show natsumi normal1 at p5_5
    show keitaro_camp at p5_4
    show keitaro normal1 at p5_4
    with move

    show felix_camp at p5_1
    show felix talking1 at p5_1
    with dissolve

    voice audio.felix_v_keitaro2
    f "A-Ah! Wait, guys!"

    show natsumi_camp at right
    show natsumi normal1 at right
    show keitaro_camp at center
    show keitaro surprised1 at center
    show felix_camp at left
    show felix normal1 at left
    with move

    voice audio.keitaro_v_oh3
    k "Oh, Felix! Did you need something?"

    show felix confused1 at left
    voice audio.felix_v_thinking1b
    f "I overheard you talking about Seto, but he’s not with you – do you know where he is?"

    show natsumi thinking2 at right
    voice audio.natsumi_v_thinking3a
    n "Ah, Seto is in the mess hall with Lee! He’s working with us for our fundraising activity."

    voice audio.felix_v_thinking1a
    f "I-I see…"

    show keitaro confused2 at center
    voice audio.keitaro_v_surprised6
    k "Are you planning on helping us too? I was surprised we didn’t see you with Seto earlier, actually."

    show felix shy1 at left
    voice audio.felix_v_conjunction2c
    f "Hmm, well I’m not actually sure I’d be any help to you guys…"

    show felix sigh1 at left
    voice audio.felix_v_sigh4
    f "Seto was pretty excited for his video, but I didn’t think I’d be able to do much there."
    f "Besides, I’m not really sure I understand the situation anyways… Couldn’t the camp just reinvest its money into more profitable stocks?"

    hide natsumi_camp
    hide natsumi thinking2
    show natsumi2_camp at right
    show natsumi2 confused1 at right
    voice audio.natsumi_v_thinking2b
    n "Err…"

    hide keitaro_camp
    hide keitaro confused2
    show keitaro2_camp at center
    show keitaro2 thinking3 at center
    voice audio.keitaro_v_thinking1
    k "Ummm… I don’t think they have the money for that, Felix."

    show felix surprised4 at left
    voice audio.felix_v_question2
    f "What? You think the camp really doesn’t have its own diverse stock portfolio? I thought everyone had one! You two do, right?"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at right
    show natsumi sad2 at right
    voice audio.natsumi_v_disagree3a
    n "N-No, Felix… I don’t think the camp has anything fancy like that…"

    hide keitaro2_camp
    hide keitaro2 thinking3
    show keitaro_camp at center
    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh2
    k "Ahaha… I think you misunderstood, Felix. The camp isn’t really as well funded as you think. There isn’t really any way for them to do something risky like that."
    k "That’s why we have to do all these activities! So we can raise funds and promote the camp for next year!"

    show felix confused1 at left
    voice audio.felix_v_thinking1b
    f "Hmm… I see."

    show felix_camp at p4_1
    show felix confused1 at p4_1
    with move

    show keitaro confused3 at center
    voice audio.keitaro_v_surprised7
    k "Eh? Are you going somewhere, Felix?"

    show felix talking2 at p4_1
    voice audio.felix_v_sympathy1
    f "I think I might have an idea about how to help with the fundraiser now."

    show natsumi talking4 at right
    voice audio.natsumi_v_felix1
    n "Oh, that’s great, Felix! Do you want us to tell Seto you were looking for him?"

    show felix compassion2 at p4_1
    voice audio.felix_v_compassion4b
    f "Ah, no, it’s alright! I can just tell him when I see him later!"

    show felix talking2 at p4_1
    voice audio.felix_v_goodbye2b
    f "I’ll see you guys later!"

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Sure! Bye, Felix!"

    hide felix_camp
    hide felix talking2
    with dissolve

    show natsumi_camp at left2
    show natsumi normal1 at left2
    show keitaro_camp at right2
    show keitaro confused1 at right2
    with move

    voice audio.keitaro_v_thinking5a
    k "Hmmm… I wonder what Felix’s idea is?"

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh1
    n "Haha, I’m sure we’ll find out soon, especially since it seemed to be about the fundraiser."
    n "For now, why don’t we head back to the mess hall? I’m sure Seto and Lee are waiting for us."

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Oh, right! Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    show natsumi_camp at p4_2
    show natsumi talking1 at p4_2
    show seto_camp at p4_3
    show seto normal1 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    voice audio.natsumi_v_greeting1
    n "Hey, guys! We’re back! "

    show seto talking2 at p4_3
    voice audio.seto_v_surprised3b
    s "Oh! Welcome back!"
    s "What did Scoutmaster Yoshi say?"

    show natsumi grin1 at p4_2
    voice audio.natsumi_v_isntitgreat1
    n "He said yes, Seto! We can start right away! "

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh2
    k "Not only that, he also gave us permission to use whatever facility we have at the camp! "

    show seto amazed1 at p4_3
    voice audio.seto_v_amazed1
    s "That’s really good news."

    show lee grin1 at p4_4
    voice audio.lee_v_amazed2
    l "Splendid! Just in time too! Seto and I have been discussing while you were gone, and we stumbled upon quite the concerning hindrance…"

    show natsumi confused1 at p4_2
    voice audio.natsumi_v_confused3a
    n "What is it, Lee?"

    show seto shy3 at p4_3
    voice audio.seto_v_thinking2c
    s "We… don’t have a video camera to shoot our film."

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_surprised1
    n "Oh! Keitaro has a camera. Maybe we can use that!"

    hide keitaro_camp
    hide keitaro laugh1
    show keitaro2_camp at p4_1
    show keitaro2 awkward1 at p4_1
    voice audio.keitaro_v_aah2
    k "A-Ahh… mine is an instant camera, Natsumi… "
    k "It won’t be able to record videos, unfortunately…"

    show lee talking3 at p4_4
    voice audio.lee_v_agree1b
    l "‘Unfortunately’ is indeed the term for it… Without a video camera, we won’t be able to execute our idea at all."

    show keitaro2 thinking1 at p4_1
    voice audio.keitaro_v_thinking1
    k "Maybe we should ask the scoutmasters if they have a video camera? They did say we could use the camp's facilities..."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2
    voice audio.natsumi_v_thinking3a
    n "Hmm… I doubt that they have a video camera, Keitaro…"
    n "Ever since I first enrolled in Camp Buddy, I haven’t seen a single digital device here aside from the phone and the computer in the office…"

    show seto talking6 at p4_3
    voice audio.seto_v_conjunction3c
    s "I have a videocam I use for my vlogs… Problem is, I live really far from here. "
    s "I doubt we’d have enough time to film if we fetch it from my place…"

    show lee sigh1 at p4_4
    voice audio.lee_v_sigh3
    l "I’m afraid we’ll have to think of other methods to promote the camp…"

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_sad1
    k "Aww… We can’t just give up on this, can we?"

    show seto sigh2 at p4_3
    voice audio.seto_v_agree3b
    s "Yeah, we already got the permission from the scoutmasters after all…"
    s "Isn’t there anywhere else we can get a video camera, Natsumi?"

    show natsumi2 thinking2 at p4_2
    voice audio.natsumi_v_unsure1a
    n "W-Well… Umm… I might know someone we can borrow it from… "
    n "I think my brother did a little bit of film-making back then… Maybe I can ask him if he has a camera we can borrow."

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_doubt1
    k "Really? He’s done film-making before? "

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p4_2
    show natsumi talking2 at p4_2
    voice audio.natsumi_v_conjunction7
    n "Well, he’s done a lot of stuff. He’s pretty much an all-around guy. "

    show lee talking1 at p4_4
    voice audio.lee_v_amazed2
    l "Perfect! We still have a chance! If he’s a film-maker, I’m certain he’ll have at least one video capturing device!"

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_theresmore2
    n "We live pretty nearby from here too. I can go call him and ask him if he has one he could lend us."

    show seto amazed1 at p4_3
    voice audio.seto_v_agree4d
    s "That’d be great, Natsumi!"

    show lee talking1 at p4_4
    voice audio.lee_v_laugh1
    l "Right! That strategy would best make use of our time. "
    l "Since there’s still a glimpse of hope left, maybe we can proceed to storyboarding the video while you call your brother, Natsumi?"

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree5a
    n "Sure! I’ll go ahead and call him immediately! "

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_natsumi2
    k "I’ll come with you, Natsumi!"

    show natsumi surprised3 at p4_2
    voice audio.natsumi_v_surprised4a
    n "A-Ah, that’s alright, Keitaro! I can talk to him by myself! "

    show lee talking2 at p4_4
    voice audio.lee_v_agree2a
    l "That is also wise! We’ll need all the brain power we can get for the storyboard!"
    l "And since you are our cameraman, Keitaro! I’ll need to discuss all the positions you need to undertake while capturing the video!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at p4_1
    show keitaro2 confused1 at p4_1
    voice audio.keitaro_v_surprised6
    k "I-I’m the cameraman?"

    show seto thinking4 at p4_3
    voice audio.seto_v_happy1d2
    s "Save it, Keitaro. He’s already decided. You know there’s no turning back."

    hide keitaro2_camp
    hide keitaro2 confused1
    show keitaro_camp at p4_1
    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh2
    k "Haha, okay, I guess…."

    show natsumi compassion1 at p4_2
    voice audio.natsumi_v_goodbye1
    n "Alright, guys! I’ll be right back!"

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

    show natsumi_camp at center
    show natsumi talking2 at center
    voice audio.natsumi_v_agree5a
    n "Okay, I better head to the scoutmaster’s office and make the phone call."

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Hmm… It’s been a while since I last talked to my brother… "

    show natsumi2 confused1 at center
    voice audio.natsumi_v_confused3a
    n "Huh? Is someone there…?"

    show natsumi2 worry2 at center
    n "..."
    n "Funny. I swear, I heard something from that bush…"

    show natsumi2_camp at left
    show natsumi2 worry2 at left
    with move

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at left
    show natsumi thinking2 at left
    voice audio.natsumi_v_thinking3a
    n "Hmm…"

    show natsumi_camp at right2
    show natsumi surprised1 at right2
    show taiga3_camp at left2
    show taiga surprised1 at left2
    voice audio.natsumi_v_surprised3a
    n "Wah!!" with vpunch

    show natsumi surprised2 at right2
    voice audio.natsumi_v_taiga1
    n "T-Taiga?! What are you doing sneaking around here?!"

    show taiga surprised3 at left2
    voice audio.taiga_v_natsumi3
    t "Shh!! Keep it down!"

    show natsumi angry2 at right2
    voice audio.natsumi_v_worry1a
    n "W-What are you doing?! Are you up to no good again!? "

    show taiga worry1 at left2
    voice audio.taiga2_v_wait1a
    t "Hold on. I can explain! I was actually looking for you! "

    hide natsumi_camp
    hide natsumi angry2
    show natsumi2_camp at right2
    show natsumi2 confused3 at right2
    voice audio.natsumi_v_confused3a
    n "H-Huh? What for? "

    hide taiga3_camp
    hide taiga worry1
    show taiga2_camp at left2
    show taiga2 worry1 at left2
    voice audio.taiga2_v_here1a
    t "For this. "

    play music summer_beetle_slow loop
    show cg_fade at truecenter
    show fx_burntjournal at fx_pos with Dissolve(0.25)
    voice audio.natsumi_v_surprised5a
    n "T-That’s Keitaro’s journal! Why is it with you now?!"

    voice audio.natsumi_v_angry1a
    n "Don’t you think you’ve done enough to it already?! "
    n "Give me that!"

    hide cg_fade
    hide fx_burntjournal
    with dissolve

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at left2
    show taiga panic3 at left2
    voice audio.taiga2_v_denial1a
    t "N-No! W-Wait! That’s not why I’m here!"

    voice audio.taiga_v_i3
    t "I-I… "

    hide taiga3_camp
    hide taiga panic3
    show taiga2_camp at left2
    show taiga2 sad5 at left2
    t "I want to fix it…!"

    show natsumi2 confused3 at right2
    voice audio.natsumi_v_question3a
    n "W-What…? "

    show taiga2 sad3 at left2
    voice audio.taiga2_v_conjunction3a
    t "I-I know you have no reason to believe me, but… I just want you to hear me out…"
    t "I’m trying to rewrite Keitaro’s journal from scratch…"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_unsure1a
    t "But… I’m not sure about everything that was in it…"
    t "You’re the one closest to him, right? I-I actually wanted to ask for your help…"

    show taiga2 sad6 at left2
    voice audio.taiga2_v_conjunction4a
    t "What I did was wrong… You must hate me for everything I’ve done…"
    t "And I know I wasn’t exactly nice to you either…"

    show taiga2 sad2 at left2
    voice audio.taiga2_v_apology1c
    t "I’m sorry… I know it probably doesn’t mean much, but I really do feel awful about all of that…"

    show natsumi2 angry2 at right2
    voice audio.natsumi_v_suspicious2
    n "W-What’s going on with you, Taiga…? Is this some sort of trick…?"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_swear1a
    t "N-No, not at all! I promise!! I’m trying really hard to fix the journal… I want to make it up to Keitaro…"
    t "But… I really need your help…"

    show natsumi2 angry1 at right2
    voice audio.natsumi_v_disagree1
    n "After all you’ve done, you think I’ll believe you just like that?! You don’t know how sad Keitaro was because of what you did!"
    n "And up until now, even when he’s smiling, I know how upset he is inside!"

    show taiga2 worry3 at left2
    voice audio.taiga2_v_agree3a
    t "I-I know…! We talked last night!"

    show natsumi2 confused2 at right2
    voice audio.natsumi_v_confused3a
    n "L-Last night? "

    show taiga2 sad5 at left2
    voice audio.taiga_v_i1
    t "Yes… I told him how I ended up doing what I did to him…"
    t "But most importantly, I told him I was sorry. For everything. "

    show taiga2 sigh1 at left2
    voice audio.taiga2_v_request1c
    t "So, please. Will you give me one more chance…? "

    $ shuffle_menu()
    $ working = False
    menu:
        t "So, please. Will you give me one more chance…? {fast}"
        "Why should I trust you?":
            $ working = True
            $ score_natsumi -= 1
            show natsumi2 angry1 at right2
            voice audio.natsumi_v_hmm1
            n "Why should I trust you? You’ve lied about changing before!"

            show taiga2 worry3 at left2
            voice audio.taiga_v_i1
            t "I-I know I have, but you have to believe me this time!"

            show taiga2 worry1 at left2
            t "There’s no reason for me to try and trick anyone again… I wouldn’t be asking this from you if there was."

            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_thinking3c
            n "Hmmm…. I can’t say that I totally believe you yet. "

            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at right2
            show natsumi talking2 at right2
            voice audio.natsumi_v_but4
            n "But I suppose that giving you a chance is what Keitaro would want."
        "Prove that you're telling the truth.":
            $ working = True
            show natsumi2 angry1 at right2
            voice audio.natsumi_v_hmm1
            n "After everything that’s happened, I need to know that you’re telling the truth."
            n "I can’t risk letting anything else happen to Keitaro."

            show taiga2 shy4 at left2
            voice audio.taiga2_v_swear1c
            t "I-I promise, I’m not trying to trick anyone!"
            t "I wouldn’t be here asking you this if I was!"

            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_thinking3c
            n "Hmmm…. I can’t say that I totally believe you yet. "

            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at right2
            show natsumi talking2 at right2
            voice audio.natsumi_v_but4
            n "But I suppose that giving you a chance is what Keitaro would want."
        "Fixing this would make Keitaro happy.":
            $ working = True
            $ score_natsumi += 1
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "Hmmm… As skeptical as I am, I know that fixing this with you would make Keitaro happy."
            n "So I’ll trust you this one last time, and we’ll do this together."

            show taiga2 worry1 at left2
            voice audio.taiga2_v_doubt1a
            t "R-Really?!"

            hide natsumi2_camp
            hide natsumi2 thinking1
            show natsumi_camp at right2
            show natsumi angry2 at right2
            voice audio.natsumi_v_agree8d
            n "Yes… It’s what Keitaro would want. "
            n "He still wants to be friends with you, and if I were to turn you away here, I’m sure he’d be upset."
        "Keitaro would want me to help you.":
            $ working = True
            $ score_natsumi += 1
            hide natsumi2_camp
            hide natsumi2 confused2
            show natsumi_camp at right2
            show natsumi serious1 at right2
            voice audio.natsumi_v_unsure1b
            n "Helping you is what Keitaro would want, so it’s what I’ll do."
            n "We’ll work on this journal together, for him. "

            show taiga2 worry1 at left2
            voice audio.taiga2_v_doubt1a
            t "R-Really?!"

            show natsumi angry2 at right2
            voice audio.natsumi_v_agree8c
            n "Yes… Keitaro still wants to be friends with you, after all. "
            n "If I were to turn you away here, I know he would be upset."

    show taiga2 compassion2 at left2
    voice audio.taiga2_v_gratitude1a1
    t "T-Thank you, Natsumi…! That’s all I could ask for!"
    t "I promise I won’t let you down! So, should we get started-"

    show natsumi thinking2 at right2
    voice audio.natsumi_v_unsure2
    n "Not right now, Taiga. I’m in the middle of an activity, and Keitaro is waiting for me back at the mess hall."
    n "And… I don’t want Keitaro getting the wrong idea if he sees us working together. "

    show natsumi talking2 at right2
    voice audio.natsumi_v_conjunction2
    n "I’m doing my best to cheer him up after everything he went through yesterday because of you."

    show taiga2 sad3 at left2
    voice audio.taiga2_v_agree1b
    t "I-I see…"

    show natsumi talking4 at right2
    voice audio.natsumi_v_conjunction8b
    n "Listen. Just let me finish all of my campaign activities for the day, and then I’ll find a better time for us to work together. "
    n "We can meet up at the mess hall by sunset… Is that okay? "

    show taiga2 talking5 at left2
    voice audio.taiga2_v_agree2a
    t "Y-Yes! That sounds great! I’ll meet you there tonight!"

    voice audio.natsumi_v_agree5a
    n "Alright then…"

    show natsumi_camp at right
    show natsumi serious1 at right
    with move

    n "…And Taiga."

    show natsumi angry1 at right
    voice audio.natsumi_v_iguaranteeit1
    n "Don't let me or Keitaro down again. Or else this will be the last time I will ever help you. "

    hide natsumi_camp
    hide natsumi angry1
    with dissolve

    show taiga2_camp at center
    show taiga2 worry2 at center
    with move

    t "..."

    show taiga2 thinking3 at center
    voice audio.taiga_v_sigh1
    t "That went better than I expected. And to think, he was gonna shut me down because he had to do something that wasn't 'right.'"
    t "Natsumi’s such a different person now. And it’s all because of Keitaro…."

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
    play bgsound birds loop
    play music summer_beetle_slow loop

    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    voice audio.natsumi_v_thinking3a
    n "Hmm… Seems like nobody’s here… "
    n "I guess Eduard and Hunter went somewhere else…"

    show natsumi2 talking2 at center
    voice audio.natsumi_v_unsure1
    n "I’m pretty sure the scoutmasters won’t mind if I use the phone to call my brother…"

    show natsumi2 thinking2 at center
    voice audio.natsumi_v_thinking1
    n "Let’s see if I still remember my brother’s number…"

    play sound dialing
    $ renpy.pause (1.0, hard=True)

    play sound phonepickup
    voice audio.naoto_v_greeting1a
    na "Hello?"

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at center
    show natsumi confused1 at center

    n "Hello, Naoto? Is that you?"

    voice audio.naoto_v_natsumi11
    na "No way! Natsumi?!"

    voice audio.naoto_v_lilbro1
    na "Li’l bro! I missed you so much! How have you been doing?!"
    na "It’s been a while since we talked! You’ve been pretty quiet since you left for camp!"

    show natsumi awkward1 at center

    n "I’m good, Naoto… Thanks for asking."

    voice audio.naoto_v_laugh1a
    na "Hahaha! Sounds like li’l bro’s all grown up now! "
    na "You must be calling in from the camp now, right? Been catching any fish lately?"

    hide natsumi_camp
    hide natsumi serious1
    show natsumi2_camp at center
    show natsumi2 confused1 at center
    voice audio.natsumi_v_question3b
    n "W-What? Fish? "

    voice audio.naoto_v_laugh1d
    na "Hahaha! Dense as always! "

    voice audio.naoto_v_conjunction3b
    na "Anyway, what’s up? I know you probably need something."
    na "Unless you really just missed me? "

    show natsumi2 talking2 at center
    voice audio.natsumi_v_unsure1
    n "A-Ah, well, I was just wondering if you had a video camera we could borrow."

    voice audio.naoto_v_thinking1d
    na "Video camera? Yeah, I’ve got one, but what are you gonna use it for?"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at center
    show natsumi thinking2 at center
    voice audio.natsumi_v_conjunction2
    n "We plan on making a digital advertisement to promote the camp, but we don’t have a video camera for it."

    voice audio.naoto_v_surprised1a2
    na "Oh, I see! I see! I’d be happy to lend you my camera, lil’ bro! I guess you just remembered your big brother was a film-maker, huh?"

    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh2
    n "H-Hahaha, y-yeah! Thanks a lot, Naoto!"

    voice audio.naoto_v_confident1b2
    na "I can get it to you by tomorrow morning, if that’s alright? It’s almost sundown and I’ve still got a bit of stuff to do."

    show natsumi talking4 at center
    voice audio.natsumi_v_compassion6d
    n "Oh, that’s alright. We can wait until tomorrow morning, no problem. Do you want to meet up somewhere?"

    voice audio.naoto_v_response3b
    na "No need! I’ll get it straight to you!"

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at center
    show natsumi2 sad1 at center
    voice audio.natsumi_v_question1
    n "H-Here at camp…?"

    voice audio.naoto_v_agree2a
    na "Of course! I figured it’d be nice to check out the camp that you keep enrolling at all these past summers!"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at center
    show natsumi surprised3 at center
    voice audio.natsumi_v_panic1
    n "A-Ah…! You don’t have to go inside, though! I know you’re really busy!"
    n "I-I can just meet you at the entrance to get the camera, and then you can leave right after…!"

    voice audio.naoto_v_laugh2a
    na "Haha, alright then! As long as I get to see my little brother! I can’t wait to give you a biggggg hug!~"

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at center
    show natsumi2 talking1 at center
    voice audio.natsumi_v_gratitude2
    n "R-Right…! Thank you again and sorry for the trouble!"

    voice audio.naoto_v_goodbye1b
    na "It’s my pleasure! See you tomorrow!"

    show natsumi2 talking2 at center

    n "Bye, Naoto."

    play sound phonebutton
    show natsumi2 sigh1 at center
    voice audio.natsumi_v_sigh2
    n "*sigh*"

    show natsumi2 worry1 at center
    n "..."

    show natsumi2 talking2 at center
    voice audio.natsumi_v_agree5a
    n "…Alright. I think that solves our video camera issue. I better join the others back at the mess hall…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}After a lot of discussing, Natsumi returned and told us the news about the video camera and Naoto dropping by to deliver it.{/i}"
    k "{i}We were all so happy that Natsumi was able to find a way for our activity to go on.{/i}"
    k "{i}Once we were able to finish our storyboard, we all decided to call it a day until we had the camera to start filming tomorrow.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_sunset with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show lee_camp at p4_1
    show lee confident3 at p4_1
    show seto_camp at p4_2
    show seto normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro normal1 at p4_3
    show natsumi_camp at p4_4
    show natsumi normal1 at p4_4
    voice audio.lee_v_gratitude6
    l "And that’s a wrap! Thank you for your hard work today, everyone! "

    show seto relief1 at p4_2
    voice audio.seto_v_relief1d
    s "Whew! I didn’t think we’d have so much progress on the first day!"
    s "I’m glad we were able to find a video camera too! Your brother’s a lifesaver, Natsumi!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p4_4
    show natsumi2 talking2 at p4_4
    voice audio.natsumi_v_surprised4b
    n "A-Ah, I suppose he is. "

    show seto thinking3 at p4_2
    voice audio.seto_v_thinking3d
    s "But all that thinking got me wasted! I just wanna lie down on my bed and sleep!"

    show lee talking2 at p4_1
    voice audio.lee_v_agree1a
    l "Indeed, storyboarding took a lot of mental work! It may need a bit of polishing tomorrow, but at least we now have a pattern to follow. "

    show seto talking2 at p4_2
    voice audio.seto_v_goodbye1b
    s "Well, since we’re all wrapped up, I’ll go ahead, guys! Thanks again!"

    show lee talking2 at p4_1
    voice audio.lee_v_goodbye1
    l "Farewell! "

    hide seto_camp
    hide seto talking2
    with dissolve

    show lee_camp at left
    show lee normal1 at left
    show keitaro_camp at center
    show keitaro confused1 at center
    show natsumi2_camp at right
    show natsumi2 normal1 at right
    with move

    voice audio.keitaro_v_thinking5a
    k "I have to say, Lee… you’re leading us a lot better than I thought."

    show lee confident1 at left
    voice audio.lee_v_agree2a
    l "Of course I am! Not only am I an expert marketing strategist; I’m also a team player! There is nothing my mind cannot overcome… except for physical labor."
    l "At any rate, I require my own respite for now as well! I’ll attempt to observe for whatever loopholes in our storyboard if I can!"

    show lee laugh2 at left
    voice audio.lee_v_laugh1
    l "Onward my noble steeds! For I shall partake in a divine, unwinding slumber!"

    hide lee_camp
    hide lee talking2
    with dissolve

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi2_camp at right2
    show natsumi2 normal1 at right2
    with move

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at right2
    show natsumi talking1 at right2

    n "Well, that was a long day. Wanna go back to the cabin and rest up, Keitaro?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Oh sure, Natsumi! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show natsumi_camp at left2
    show natsumi normal1 at left2
    show keitaro_camp at right2
    show keitaro confused1 at right2
    voice audio.keitaro_v_surprised1
    k "Huh. Where is everyone?"

    show natsumi thinking1 at left2
    voice audio.natsumi_v_thinking2a
    n "Maybe they’re all still busy with their activity."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "We probably finished a little earlier than usual, huh?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_agree3a
    n "Yeah! Not to mention we’re prepared for filming tomorrow!"

    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Whew…! I can’t believe we did so much today! "
    k "You know, I’m really excited to try that camera out tomorrow too~! Haha!"

    show natsumi compassion1 at left2
    voice audio.natsumi_v_aww1
    n "Aww~ It’s adorable seeing you so happy like this~!"

    show natsumi smile1 at left2
    voice audio.natsumi_v_happy1
    n "I’m really glad that you’re feeling a lot better now!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "I’m really glad that you’re feeling a lot better now!{fast}"
        "There's no use sulking.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_camp
            hide keitaro relief4
            show keitaro2_camp at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_agree2
            k "Yeah... There was really no use sulking over what happened yesterday, anyway."

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree3a
            n "That’s right, Keitaro."

            show natsumi compassion1 at left2
            voice audio.natsumi_v_unsure1
            n "I’m really glad I could help you find something to keep your mind off of it."

            hide keitaro2_camp
            hide keitaro2 talking1
            show keitaro_camp at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_gratitude3b
            k "Ah, thank you, Natsumi."
        "I guess I just needed some distractions.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_camp
            hide keitaro relief4
            show keitaro2_camp at right2
            show keitaro2 talking1 at right2
            voice audio.keitaro_v_agree2
            k "Yeah… I guess I just needed a distraction from what happened yesterday."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_agree8d
            n "Of course, Keitaro…"

            show natsumi compassion1 at left2
            voice audio.natsumi_v_unsure1
            n "I’m really glad I could help you find something to keep your mind off of it."

            hide keitaro2_camp
            hide keitaro2 talking1
            show keitaro_camp at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_gratitude3b
            k "Ah, thank you, Natsumi."
        "You were a big help.":
            $ working = True
            $ score_natsumi += 1
            show keitaro compassion1 at right2
            voice audio.keitaro_v_well1
            k "Well… you were a big help, Natsumi."
            k "You spent the whole day trying to cheer me up, and I really appreciate it."

            show natsumi compassion2 at left2
            voice audio.natsumi_v_compassion1
            n "Well, I just really want to see you smile, after all."

            show keitaro smile2 at right2
            voice audio.keitaro_v_laugh4
            k "You know I’m happy when I’m with you, Natsumi!"

            show natsumi compassion1 at left2
            voice audio.natsumi_v_aww1
            n "Aww~ "
        "It's all because of you.":
            $ working = True
            $ score_natsumi += 2
            show keitaro compassion1 at right2
            voice audio.keitaro_v_well1
            k "It’s all because of you, Natsumi…"
            k "I noticed you were trying all day to cheer me up and keep me from thinking too much about what happened yesterday."

            show keitaro laugh1 at right2
            voice audio.keitaro_v_gratitude1
            k "If it wasn’t for you, I wouldn’t have had fun today at all… So, thank you so much for that!"

            show natsumi compassion2 at left2
            voice audio.natsumi_v_compassion1
            n "Well, I just really want to see you smile, after all."

            show keitaro smile2 at right2
            voice audio.keitaro_v_laugh4
            k "You know I’m happy when I’m with you, Natsumi!"

            show natsumi compassion1 at left2
            voice audio.natsumi_v_aww1
            n "Aww~ "
    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction1c
    k "Anyway! I guess I’m pretty worn out now."
    k "I probably used too much of my brain on all that storyboarding… It wasn’t as easy as it looked."

    show natsumi talking2 at left2
    voice audio.natsumi_v_surprised2
    n "Oh, it’s still pretty early though, Keitaro. "

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree2
    k "Yeah, well… I usually just write in my journal in times like these, but…"

    show natsumi surprised3 at left2
    voice audio.natsumi_v_surprised4a
    n "A-Ah…! Your journal!"
    n "{i}(Oh no! I completely forgot that I was supposed to meet Taiga!){/i}"
    n "{i}(He must be waiting for me right now!){/i}"

    show keitaro confused1 at right2
    voice audio.keitaro_v_natsumi3
    k "N-Natsumi? Are you okay?"

    hide natsumi_camp
    hide natsumi surprised3
    show natsumi2_camp at left2
    show natsumi2 panic2 at left2
    voice audio.natsumi_v_apology2a
    n "A-Ah! Yes! I am! S-Sorry if I reminded you about your journal!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_compassion11
    k "It’s alright, Natsumi! I’m good, really! "
    k "I was just asking if you wanted to join me in the showers, and we can chill here in the cabin after."

    show natsumi2 awkward3 at left2
    voice audio.natsumi_v_thinking2a
    n "A-Ah, s-sorry, Keitaro… but it is still quite early and… I umm… "

    hide natsumi2_camp
    hide natsumi2 awkward3
    show natsumi_camp at left2
    show natsumi compassion1 at left2
    show natsumi_sweat1 at left2
    voice audio.natsumi_v_agree3a
    n "…have to go finish my chores! Y-Yeah! That's right!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at right2
    show keitaro2 confused3 at right2
    voice audio.keitaro_v_question3
    k "You have chores today?"

    hide natsumi_camp
    hide natsumi compassion1
    hide natsumi_sweat1
    show natsumi2_camp at left2
    show natsumi2 awkward2 at left2
    show natsumi_sweat2 at left2
    voice audio.natsumi_v_denial3c
    n "Yeah, it’s… laundry day?"

    hide natsumi2_camp
    hide natsumi2 awkward2
    hide natsumi_sweat2
    show natsumi_camp at left2
    show natsumi compassion3 at left2
    show natsumi_sweat1 at left2
    voice audio.natsumi_v_laugh2
    n "I can’t believe I forgot! Haha!"

    show keitaro2 talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Ahehe, w-well, okay, Natsumi! Mind if I go ahead then?"

    show natsumi talking4 at left2
    hide natsumi_sweat1
    voice audio.natsumi_v_agree4a
    n "Of course, Keitaro! Please don’t mind me! "

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at right2
    show keitaro talking1 at right2

    k "If anyone asks for me at dinner, just tell them I turned in early, alright?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_greeting4b
    n "Alright, Keitaro! Goodnight! "

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show natsumi sigh1 at left2
    voice audio.natsumi_v_relief2
    n "Whew… That was a close one… "

    show natsumi serious1 at left2
    n "I'd better get to the mess hall before Taiga leaves...!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_messhall_night with fade
    $ location = location_messhall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music summer_beetle_slow loop
    play bgsound night loop

    show taiga2_camp at center
    show taiga2 worry3 at center
    voice audio.taiga_v_sigh1
    t "Where is he…? I really hope he didn’t change his mind…"

    show taiga2_camp at left2
    show taiga2 worry3 at left2
    with move

    show natsumi_camp at right2
    show natsumi awkward1 at right2
    with dissolve

    voice audio.natsumi_v_apology3
    n "Ah! Sorry I’m late, Taiga!"

    show taiga2 relief2 at left2
    voice audio.taiga2_v_relief1b
    t "Whew… I was worried you weren’t gonna show up."

    show natsumi thinking3 at right2
    voice audio.natsumi_v_unsure1
    n "W-Well… to be honest, it almost slipped my mind. I was so busy with Keitaro."

    show natsumi sad2 at right2
    voice audio.natsumi_v_conjunction5
    n "Besides, we both know I can’t meet up with you if he’s still with me."

    show taiga2 talking3 at left2
    voice audio.taiga2_v_surprised2b
    t "O-Oh, right, that makes sense… I guess it’s best if he doesn’t see the journal until we’re done working on it… "

    show natsumi talking2 at right2
    voice audio.natsumi_v_conjunction8c
    n "Right. So, how do we get started?"

    show taiga2_camp at p5_1
    show taiga2 worry1 at p5_1
    show natsumi_camp at p5_2
    show natsumi surprised1 at p5_2
    with move

    show hiro_camp at p5_3
    show hiro confused1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal2 at p5_4
    show hunter_camp at p5_5
    show hunter talking2 at p5_5
    with dissolve

    voice audio.hunter_v_natsumi2
    hu "Natsumi? What are you doing here with Taiga…?"

    show natsumi panic1 at p5_2
    voice audio.natsumi_v_panic2
    n "A-Ah…!"

    show hiro angry2 at p5_3
    voice audio.hiro_v_angry3
    hi "Isn't what you did yesterday enough, you jackass?! "

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_rush4c
    yi "Come on, Torch-head. It’s about time we taught this loser a lesson!"

    show hunter_camp at p6_2
    show hunter worry2 at p6_2
    show natsumi_camp at p6_1
    show natsumi worry1 at p6_1
    show hiro_camp at p6_4
    show hiro angry1 at p6_4
    show taiga2_camp at p6_5
    show taiga2 worry1 at p6_5
    show yoichi_camp at p6_6
    show yoichi angry2 at p6_6
    with move

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at p6_5
    show taiga panic3 at p6_5
    voice audio.taiga2_v_wait1b
    t "W-Wait. I-"

    voice audio.hiro_v_disagree1
    hi "No way we’re listening to you this time! Not after all the stuff you've pulled on us. "

    show hunter worry1 at p6_2
    voice audio.hunter_v_natsumi5
    hu "Whatever he’s trying to tell you, Natsumi… don’t believe him, alright?"

    show natsumi panic1 at p6_1
    voice audio.natsumi_v_wait2
    n "W-Wait! It’s not-"

    show yoichi annoyed1 at p6_6
    voice audio.yoichi_v_teasing5
    yi "What kind of dirt does he have on you, Mr. Perfect? I'll beat it out of him!"

    show hiro_camp at p6_3
    show hiro surprised1 at p6_3
    show taiga3_camp at p6_4
    show taiga surprised1 at p6_4
    show natsumi_camp at p6_5
    show natsumi shy3 at p6_5
    show yoichi_camp at p6_6
    show yoichi surprised1 at p6_6
    with move

    voice audio.natsumi_v_guys1a
    n "Hold on a second, everyone…!"

    show natsumi sad2 at p6_5
    voice audio.natsumi_v_conjunction2
    n "Taiga’s not doing anything wrong this time…"

    show hunter confused1 at p6_2
    voice audio.hunter_v_confused1
    hu "Huh? What do you mean, Natsumi?"

    show hiro angry5 at p6_3
    voice audio.hiro_v_agree4e
    hi "Yeah! Why are you defending this jerk?!"

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at p6_5
    show natsumi2 talking2 at p6_5

    n "L-Look, I know this sounds weird, but… Taiga’s actually here to help."
    n "He actually approached me while we were working today and asked me to help him fix Keitaro’s journal…"

    show yoichi angry1 at p6_6
    voice audio.yoichi_v_what3
    yi "What?! That sounds like a load of bullcrap!"

    hide taiga3_camp
    hide taiga surprised1
    show taiga2_camp at p6_4
    show taiga2 worry1 at p6_4
    voice audio.taiga2_v_swear1a
    t "I-It’s true! I really do want to fix it! "
    t "I know I’ve been a jerk to everyone here, especially Keitaro and Natsumi, and I just want to make up for all that I’ve done…"

    show hiro angry2 at p6_3
    voice audio.hiro_v_hmph2
    hi "Hmph. I’m not falling for that lame excuse again!"

    show yoichi angry2 at p6_6
    voice audio.yoichi_v_agree9a1
    yi "Yeah! You’re seriously think we’re buying that shit?! "

    show natsumi2 worry2 at p6_5
    voice audio.natsumi_v_denial3b
    n "It’s not as if I’m trusting him completely, you guys. "
    n "But I’m doing this for Keitaro’s sake! You guys all saw how upset he was yesterday…"

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at p6_2
    show hunter2 sad6 at p6_2
    voice audio.hunter_v_agree4a
    hu "Y-Yeah… I’ve never seen Keitaro that sad before… It was even worse than when he was almost expelled…"

    show hiro angry3 at p6_3
    voice audio.hiro_v_ugh2
    hi "…Which is also this jerk’s fault!!"

    show hunter2 worry1 at p6_2
    voice audio.hunter_v_denial3
    hu "B-But… maybe Natsumi has a point…"

    show hiro surprised3 at p6_3
    voice audio.hiro_v_panic1
    hi "What?!"

    hide yoichi_camp
    hide yoichi angry2
    show yoichi2_camp at p6_6
    show yoichi2 angry5 at p6_6
    voice audio.yoichi_v_unsure2
    yi "Oh, you’ve gotta be kidding me, Twinkerbell!"

    show hunter2 talking2 at p6_2
    voice audio.hunter_v_conjunction4b1
    hu "Well… it is pretty hard to believe, considering all the things Taiga has done in the past…"
    hu "But think about it. If Keitaro and Natsumi trust him, there has to be a reason we should trust him as well. "

    show hunter2 thinking1 at p6_2
    voice audio.hunter_v_thinking1
    hu "I say we hear him out at least…"

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at p6_5
    show natsumi compassion1 at p6_5
    voice audio.natsumi_v_gratitude3
    n "Thank you, Hunter… "
    n "I just thought that Keitaro would be really happy if we actually restored his journal…"

    show natsumi angry1 at p6_5
    voice audio.natsumi_v_conjunction8c
    n "And besides, if Taiga does try anything sneaky again, he knows we won't let him off so easy."

    show hiro angry2 at p6_3
    voice audio.hiro_v_hmph2
    hi "HMPH! Fine! But I’m only doing this for Keitaro, alright?! "

    show yoichi2 angry2 at p6_6
    yi "..."

    show natsumi shy2 at p6_5
    voice audio.natsumi_v_yoichi5
    n "What do you say, Yoichi…?"

    show yoichi2 angry3 at p6_6
    voice audio.yoichi_v_agree8g1
    yi "Tch. Fine! But I’ll be watching even closer than Torch-head! So, no funny business!"
    yi "If I sniff out even the slightest hint of bullshit from you, I’ll make sure you never see sunlight again!"

    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p6_6
    show yoichi rage2 at p6_6
    voice audio.yoichi_v_argh1
    yi "YOU GOT THAT?!" with vpunch

    show taiga2 shy5 at p6_4
    voice audio.taiga2_v_agree1c
    t "*gulp* R-Right…"

    show hunter2_camp at p5_1
    show hunter2 talking2 at p5_1
    show hiro_camp at p5_2
    show hiro serious1 at p5_2
    show taiga2_camp at p5_3
    show taiga2 shy5 at p5_3
    show natsumi_camp at p5_4
    show natsumi normal2 at p5_4
    show yoichi_camp at p5_5
    show yoichi annoyed1 at p5_5
    with move

    voice audio.hunter_v_taiga4a
    hu "How do you plan on restoring Keitaro’s journal anyway, Taiga?"

    hide taiga2_camp
    hide taiga2 shy5
    show taiga3_camp at p5_3
    show taiga talking3 at p5_3
    voice audio.taiga2_v_conjunction3c
    t "Well…"

    show cg_fade at truecenter
    show fx_taigajournal at fx_pos with Dissolve(0.25)
    voice audio.taiga2_v_thinking1c
    t "This is my journal, and… I haven’t really put much into it yet, but…"
    t "I’ve started rewriting some of the moments I remember Keitaro had in the past…"
    t "I wanted to try and rewrite all of the memories he had here, from the moment he joined the camp."

    voice audio.taiga2_v_conjunction4c
    t "Besides, I could still read some of the journal's pages... so I was able get a little bit of info out of them."

    voice audio.taiga_v_sigh1
    t "I know there are lots of pages that are gone, though. That’s where I need your help… You guys were with Keitaro for most of the camp, so I know you remember all the experiences he’s had…"

    hide cg_fade
    hide fx_taigajournal
    with dissolve

    hide natsumi_camp
    hide natsumi normal2
    show natsumi2_camp at p5_4
    show natsumi2 thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "Hmm, that sounds like a good idea. I can still remember when I first met Keitaro and Hiro..."
    n "I was surprised to see any new recruits then. Scoutmaster Yoshi even asked me to give you guys a tour."

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_1
    show hunter talking2 at p5_1
    voice audio.hunter_v_agree4c1
    hu "I remember that day too. Keitaro approached me when I was reading a book in the cabin… "

    show hiro talking1 at p5_2
    voice audio.hiro_v_wait3b
    hi "Wait! Hold up! "

    hi "Even if we could rewrite everything, what’s the point? The photos are all burnt up, and that’s what he liked and worked hard on the most!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p5_4
    show natsumi sad2 at p5_4
    voice audio.natsumi_v_agree8d
    n "That is true… most of the photos really are too damaged to be used again…"

    show hunter surprised1 at p5_1
    voice audio.hunter_v_idea1a3
    hu "Oh! I have an idea! I could doodle miniature versions of ourselves to replace them! It’ll feel really special that way~!"

    hide hunter_camp
    hide hunter talking2
    show hunter2_camp at p5_1
    show hunter2 talking1 at p5_1
    voice audio.hunter_v_natsumi2
    hu "What do you think, Natsumi?"

    show natsumi thinking2 at p5_4
    n "...?"

    show hunter2 confused3 at p5_1
    voice audio.hunter_v_natsumi4
    hu "Natsumi? "

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_surprised2
    n "Oh, sorry. I was just reading the journal Taiga made so far… There’s already a lot of days written in this journal…"

    show natsumi confused3 at p5_4
    n "There are even parts that I’m sure you weren’t around for!"
    n "How did you know about us telling scary stories?!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_2
    show hiro2 confused3 at p5_2
    voice audio.hiro_v_question4
    hi "Huh? That’s in there?!"

    show natsumi awkward4 at p5_4
    voice audio.natsumi_v_yeah1
    n "Yeah, it’s all written down – even the part when Sir Goro showed up!"

    show hunter2 surprised1 at p5_1
    voice audio.hunter_v_surprised1
    hu "Oh, you’re right… Even our conversation during the sunset in the fields is here…."

    show yoichi confused3 at p5_5
    voice audio.yoichi_v_question1a
    yi "What?! How the hell did that happen?!"
    yi "There’s no way you would have known about these! Explain yourself!"

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at p5_3
    show taiga2 thinking1 at p5_3
    voice audio.taiga_v_i2
    t "I… umm…"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_hey2
    yi "You better not be hiding something from us, or I’ll punch the hell out of you! I told you, no dirty tricks!"

    show taiga2 shy6 at p5_3
    voice audio.taiga2_v_conjunction3c
    t "W-Well…"

    show yoichi annoyed5 at p5_5
    voice audio.yoichi_v_rush4f2
    yi "Spit it out already!"

    show taiga2 shy3 at p5_3
    voice audio.taiga_v_i3
    t "I…"
    t "I was secretly reading Keitaro’s journal… whenever you guys left your cabin…"

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_question1c2
    yi "What?! You’re a freaking stalker!!"

    hide taiga2_camp
    hide taiga2 shy3
    show taiga3_camp at p5_3
    show taiga shy4 at p5_3
    voice audio.taiga2_v_swear1a
    t "I know! I know! It was wrong, but that was the old me! I swear!"
    t "I’m trying to make up for acting like that…"

    show natsumi sad1 at p5_4
    voice audio.natsumi_v_unsure1c
    n "Well, at least you’re owning up to your mistakes. I don’t think you’d be acting like this if you were lying, Taiga."
    n "The longer we talk, the more I’m convinced you’re telling the truth."

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_whatever3
    yi "Even still, that’s creepy as hell! Do you have some sort of sick crush on Keitaro or something?!"

    show taiga panic3 at p5_3
    show taiga_sweat1 at p5_3
    voice audio.taiga_v_denial4a
    t "W-Wha– N-No! Nothing like that!"

    show taiga worry3 at p5_3
    voice audio.taiga2_v_conjunction4a
    t "A-And besides, it’ll help us fix the journal, right?"

    hide hiro2_camp
    hide hiro2 confused3
    show hiro_camp at p5_2
    show hiro angry1 at p5_2
    voice audio.hiro_v_ugh2
    hi "It wouldn’t have to be fixed if you didn’t burn it in the first place!"

    hide taiga3_camp
    hide taiga worry3
    show taiga2_camp at p5_3
    show taiga2 sad1 at p5_3
    t "..."

    show natsumi angry2 at p5_4
    voice audio.natsumi_v_angry2b
    n "Come on, guys! Cut it out! We aren’t getting anywhere just yelling at Taiga like this..."
    n "We have to try and move forward if we wanna get anything done together. "

    show natsumi thinking2 at p5_4
    voice audio.natsumi_v_conjunction2
    n "Besides, even though Taiga wrote most of the entries back in, there are still a lot of details missing."

    show natsumi talking2 at p5_4

    n "Let’s just focus on fixing it, alright?"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at p5_1
    show hunter talking1 at p5_1
    voice audio.hunter_v_agree1b
    hu "Natsumi’s right! I guess we can each start with the individual experiences we’ve all had with Keitaro first."

    show hiro sigh1 at p5_2
    voice audio.hiro_v_sigh3a
    hi "*sigh* Fine… Let’s get this started before Keitaro catches us. "

    show natsumi thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "Now let’s see, on our first day at camp…"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day21natsumi_afterjournal"
    $ journal_day = 18
    jump journal_start

    label day21natsumi_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day22_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
