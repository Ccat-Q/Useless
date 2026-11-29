label day20_taiga:
    $ day = timeline_day20
    $ location = location_office
    $ time = timeline_timeday
    scene bg_office_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    play sound doorknock
    show yuri_camp_cap at left2
    show yuri normal1 at left2
    show goro_camp at right2
    show goro talking1 at right2
    voice audio.goro_v_comein1
    g "Come in."

    show yuri_camp_cap at p4_1
    show yuri normal1 at p4_1
    show goro_camp at p4_2
    show goro normal1 at p4_2
    with move

    show yoshinori_camp at p4_3
    show yoshinori talking1 at p4_3
    show aiden_camp at p4_4
    show aiden normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, sir! I brought Aiden with me as you requested. "

    show yoshinori confused1 at p4_3
    voice audio.yoshinori_v_apology1
    yo "We’re sorry if it took us a while. We had to take care of some mail along the way."

    show aiden talking1 at p4_4
    voice audio.aiden_v_greeting1
    a "What’s up, Gramps? Are we in trouble?"

    show goro talking7 at p4_2
    voice audio.goro_v_disagree2c
    g "N-No, none of you did anything wrong."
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
    hide aiden talking1
    show aiden2_camp at p4_4
    show aiden2 excited1 at p4_4
    voice audio.aiden_v_amazed3b
    a "Whoa!? Gramps, are you for real?! This is really great news! "
    a "What made you change your mind? I was so sure that it was time for me to pack my stuff after this term ends!"

    show yuri laugh1 at p4_1
    voice audio.yuri_v_laugh2b2
    yu "Haha! See, Dad? I told you they would like the surprise~ "

    voice audio.yoshinori_v_yuri2
    yo "Yuri? You knew about this?"

    show yuri smile2 at p4_1
    voice audio.yuri_v_agree1a
    yu "Yes. Dad and I talked about it last night."

    hide goro_camp
    hide goro talking8
    show goro2_camp at p4_2
    show goro2 talking7 at p4_2
    voice audio.goro_v_ignored1
    g "Ehem…"
    g "I think you all might have completely neglected the very first thing I said this meeting."

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_2
    show goro talking2 at p4_2
    voice audio.goro_v_conjunction4a
    g "To repeat, if we don’t get any new campers soon, we won’t be able to continue running the camp until next summer. "

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction2b
    yo "Well, the camp’s bills certainly aren’t getting any easier to manage. I can see where Sir Goro is coming from…"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_2
    show goro2 talking7 at p4_2
    voice audio.goro_v_conjunction1a
    g "After some consideration, I’ve decided to be upfront with you all. So, listen up."
    g "This camp is in a dire financial situation. The fact of the matter is that we have lost too many scouts, and our reputation has plummeted too far down for us to reasonably expect to get more."

    show yoshinori confused4 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "Is this because of the incident last year..?"

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_2
    show goro sigh2 at p4_2
    voice audio.goro_v_sigh3
    g "Believe it or not, that only played a small part in the current situation."
    g "As you may know, we have at least three branches of Camp Buddy, including this one with the other two managed by me and my business partners."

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

    show goro confused3 at p4_2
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

    yu "Dad…"

    show goro2 talking2 at p4_2
    voice audio.goro_v_agree3b
    g "Alright! Listen up!"
    g "As I said before, I’ve already made up my mind to continue Camp Buddy, and that’s why I’ve gathered you all here!"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at p4_2
    show goro talking2 at p4_2
    voice audio.goro_v_conjunction2a
    g "We have to make some changes around here if we want to keep this place open, and we need to make them fast."

    show goro confused1 at p4_2
    voice audio.goro_v_thinking2a
    g "The main problem is with the camp’s finances. With no sponsors to back us up, we are barely holding this place together with the funds we have in reserve."

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at p4_4
    show aiden2 talking3 at p4_4
    voice audio.aiden_v_idea2
    a "Can’t we cut down on the bills or something? Maybe we can save some money on water or power! "

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5b
    yu "We’ve already lowered the electricity usage to the bare minimum. "
    yu "The cabins not in use don’t even have any power or water going to them, and all of the scouts already know to conserve."

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1a
    g "Cutting down on expenses won’t solve this situation. We’re bound to close down if we don’t get a new investor."

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_3
    show yoshinori talking6 at p4_3
    voice audio.yoshinori_v_agree1a
    yo "You’re right, sir. With minimal funds, we’ll be struggling with our monthly bills and we may not be able to provide a variety of activities for our campers in the future."

    show goro talking7 at p4_2
    voice audio.goro_v_agree5
    g "Precisely. If we settle for fewer, half-hearted activities, campers will only lose interest."

    show yuri thinking1 at p4_1
    voice audio.yuri_v_thinking2
    yu "And with less interest in the camp, we’d have fewer and fewer enrollees…"

    show aiden2 sad4 at p4_4
    voice audio.aiden_v_sympathy1
    a "And with fewer enrollees… we won’t even have the budget to pay our bills… We’ll run out of funds eventually and…"

    show goro worry2 at p4_2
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
    g "But then again, based on this year’s records, the amount of enrollees has dropped significantly. "

    show goro confused2 at p4_2
    voice audio.goro_v_thinking1b
    g "How can we possibly turn that around?"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_idea2
    yo "I have an idea, sir."
    yo "How about we overhaul the current camp setup?"

    voice audio.yoshinori_v_conjunction8e
    yo "We can improve our existing facilities and conceptualize new activities, and on top of that we make a full-blown ad campaign to generate hype for Camp Buddy!"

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
    a "Yeah..! If we don’t take this chance, we’ll be forced to close down anyway! So why not go all out now?"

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
    g "They’ll laugh in our faces when we ask them for help, and I can’t blame them!"

    show yoshinori2 talking2 at p4_3
    voice audio.yoshinori_v_disagree1
    yo "That’s not true, sir! I’m sure the town will help us when they see how different the scouts are now!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p4_3
    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_aimforbest1
    yo "We just need to do our best and get everyone to work as a team."

    hide goro2_camp
    hide goro2 angry7
    show goro_camp at p4_2
    show goro confused2 at p4_2
    voice audio.goro_v_confused2a
    g "Then tell me… Just how do you plan to carry out this fundraising campaign?"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_conjunction1
    yo "We can go door to door! Our scouts can participate in these activities as well! Together, we’ll get people to support the camp!"

    show goro confused3 at p4_2
    voice audio.goro_v_thinking2a
    g "Hmm…. Like an ad campaign? Wouldn’t most people turn their noses at us? People aren’t fond of solicitors…"

    show yuri talking2 at p4_1
    voice audio.yuri_v_conjunction5a
    yu "I don’t think so, Dad! There are quite a few organizations that go around town asking for help from the general public! "
    yu "And besides, it wouldn’t just be to earn donations – we could also spread information about the camp to the community to draw in more recruits!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_agree4a
    yo "That’s right, Yuri! We can make some flyers like we used to do! If I remember correctly, most of our enrollees this year only joined the camp thanks to those old flyers!"

    hide goro_camp
    hide goro confused3
    show goro2_camp at p4_2
    show goro2 talking2 at p4_2
    voice audio.goro_v_agree3b
    g "Hmm… That isn’t a bad idea. The old flyers could use an update, and I suppose creative work does fall into our camp curriculum."

    show yuri talking1 at p4_1
    voice audio.yuri_v_agree1f2
    yu "Exactly, Dad! We have lots of campers here who are quite talented and would be more than happy to participate in making some posters! "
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
    hide goro2 talking2
    show goro_camp at p4_2
    show goro talking8 at p4_2
    voice audio.goro_v_worry1a
    g "These are all good ideas… But they could be difficult to oversee."
    g "I’ll need all of your help in order to ensure everything will go according to plan!"

    hide aiden2_camp
    hide aiden2 grin2
    show aiden_camp at p4_4
    show aiden talking2 at p4_4
    voice audio.aiden_v_response2
    a "Of course, Gramps! We’re your loyal scoutmasters, here to support you!"

    show yuri talking1 at p4_1
    voice audio.yuri_v_excited5
    yu "You can leave announcing the activities to me and Aiden, Dad! I’m sure they’ll all be thrilled to help!"
    yu "This is exciting! Come on, Aiden! Let’s go gather the scouts now!"

    show yuri_camp_cap at p6_6
    show yuri talking1 at p6_6
    with move

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_4
    show aiden2 surprised5 at p4_4
    voice audio.aiden_v_surprised4b
    a "W-Whoa!"

    hide yuri_camp_cap
    hide yuri talking1
    hide aiden2_camp
    hide aiden2 surprised5
    with moveoutright

    show goro_camp at left2
    show goro normal1 at left2
    show yoshinori_camp at right2
    show yoshinori normal1 at right2
    with move

    hide goro_camp
    hide goro normal1
    show goro2_camp at left2
    show goro2 angry7 at left2
    voice audio.goro_v_ignored2
    g "*ehem*"
    g "We should discuss how we plan on managing all these activities. Do we have enough manpower for all of them?"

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

    show goro2 smile2 at left2
    voice audio.goro_v_impressed2a
    g "You’ve really grown to be such a dependable leader, Yoshinori."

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
    play music adventure loop
    play bgsound birds loop

    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show hunter_camp_cap at p6_4
    show hunter normal1 at p6_4
    show hiro_camp at p6_5
    show hiro normal1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 normal2 at p6_6
    show keitaro_camp at p6_1
    show keitaro normal1 at p6_1
    show taiga3_camp at p6_2
    show taiga talking4 at p6_2
    voice audio.taiga2_v_greeting1b
    t "Hey, guys! Good morning!"

    show natsumi talking1 at p6_3
    voice audio.natsumi_v_greeting3b
    n "Oh, good morning, you two!"

    show yoichi2 annoyed4 at p6_6
    voice audio.yoichi_v_nyeh1a2
    yi "Blech, do you two go everywhere together now? Guess you have no plans to move outta their cabin either, Frogboy."

    show hiro talking1 at p6_5
    voice audio.hiro_v_agree4c
    hi "Oh yeah! Don't you wanna move back in with us now that Taiga's nice, Keitaro?"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at p6_1
    show keitaro2 talking3 at p6_1
    voice audio.keitaro_v_well2
    k "W-Well…"

    show natsumi compassion1 at p6_3
    voice audio.natsumi_v_compassion7b
    n "Now, now, you two, Keitaro can choose to stay wherever he wants! Don’t pressure him!"

    show hunter talking1 at p6_4
    voice audio.hunter_v_agree4b1
    hu "Yeah, we're all doing activities together now anyway, so it's not like we don't see Keitaro!"

    hide keitaro2_camp
    hide keitaro2 talking3
    show keitaro_camp at p6_1
    show keitaro laugh1 at p6_1
    voice audio.keitaro_v_laugh6
    k "Haha, I guess the whole bet thing worked out in the end!"

    hide taiga3_camp
    hide taiga talking4
    show taiga2_camp at p6_2
    show taiga2 sigh2 at p6_2
    voice audio.taiga_v_sigh2
    t "I-I still feel bad about that… It was really immature of me to make you do something so petty…"

    show yoichi2 talking1 at p6_6
    voice audio.yoichi_v_agree9c
    yi "You bet it was."

    show hiro laugh1 at p6_5
    voice audio.hiro_v_laugh3a
    hi "Pfft, says the most ‘mature’ one here!"

    hide yoichi2_camp
    hide yoichi2 talking1
    show yoichi_camp at p6_6
    show yoichi annoyed1 at p6_6
    voice audio.yoichi_v_hey1
    yi "HEY! You’re way worse, you clingwrap!"

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p6_3
    show natsumi2 sigh1 at p6_3
    voice audio.natsumi_v_sigh3
    n "*sigh* Please don’t start, you two… I already had to deal with you both arguing all day yesterday over cookies…"

    show keitaro talking2 at p6_1
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, do you guys know what the activity is today? The scoutmasters only told us to get ready and gather here."

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p6_3
    show natsumi talking2 at p6_3
    voice audio.natsumi_v_conjunction2
    n "Actually, it’s the same for us. It must be an announcement, since we've all gathered in the campgrounds."

    show keitaro_camp at p10_5a
    show keitaro normal1 at p10_5a
    show taiga2_camp at p10_6a
    show taiga2 normal2 at p10_6a
    show natsumi_camp at p10_7a
    show natsumi normal1 at p10_7a
    show hunter_camp_cap at p10_8a
    show hunter normal1 at p10_8a
    show hiro_camp at p10_9a
    show hiro normal1 at p10_9a
    show yoichi_camp at p10_10a
    show yoichi normal1 at p10_10a
    with move

    show felix_camp at p10_1a
    show felix normal1 at p10_1a
    show seto_camp at p10_2a
    show seto normal1 at p10_2a
    show lee_camp at p10_3a
    show lee normal1 at p10_3a
    show eduard_camp at p10_4a
    show eduard talking1 at p10_4a
    with dissolve

    voice audio.eduard_v_greeting5b
    e "Helllloooo~! Queen Eduard coming th-roughhhh~"

    hide taiga2_camp
    hide taiga2 normal2
    show taiga3_camp at p10_6a
    show taiga talking1 at p10_6a
    voice audio.taiga2_v_greeting2a
    t "Oh, hey guys."

    show seto talking3 at p10_2a
    voice audio.seto_v_amazed3
    s "Woah, I never would have guessed I’d see you all together. Does that mean you’re all friends now?"

    show hunter talking2 at p10_8a
    voice audio.hunter_v_conjunction4a2
    hu "W-Well, we settled our differences and decided to make the most out of this summer term as friends…"

    show hiro panic2 at p10_9a
    voice audio.hiro_v_panic4
    hi "Ack…! You make it sound like everything was so bad to begin with, Hunter!"

    show yoichi playful3 at p10_10a
    voice audio.yoichi_v_sarcastic2
    yi "Duh, it was. But it’s all Dynamite’s fault anyways."

    hide taiga3_camp
    hide taiga talking1
    show taiga2_camp at p10_6a
    show taiga2 shy3 at p10_6a
    voice audio.taiga2_v_hey1e
    t "H-Hey… I’m doing my best here."

    show seto laugh1 at p10_2a
    voice audio.seto_v_laugh1c
    s "Haha, who knew Taiga could play nice all along?"

    show lee talking2 at p10_3a
    voice audio.lee_v_conjunction3a2
    l "*ehem* If I may add, the Taiga you see now is the same amazing person we’ve always known. There should be no reason to be surprised at all!"

    show felix talking2 at p10_1a
    voice audio.felix_v_conjunction2a
    f "W-Well, I’m just glad no one is fighting anymore…"

    show keitaro thinking2 at p10_5a
    voice audio.keitaro_v_thinking3
    k "I’m kinda surprised though, Eduard and Lee. Did you guys come here together with Seto and Felix?"

    hide taiga2_camp
    hide taiga2 shy3
    show taiga3_camp at p10_6a
    show taiga talking4 at p10_6a
    voice audio.taiga2_v_agree3b
    t "Yeah. I haven’t seen you two at all this morning."

    show eduard talking1 at p10_4a
    voice audio.eduard_v_conjunction1b
    e "You won’t believe this, but since Lee and I made some spare cookies, we decided to give them to these two yesterday!"

    show seto talking3 at p10_2a
    voice audio.seto_v_agree2b
    s "Oh yeah, those were good! Except that edible glitter that got stuck on my teeth."

    show felix talking2 at p10_1a
    voice audio.felix_v_conjunction3b1
    f "We thought the least we could do after that is invite them to hang out…"

    show eduard talking4 at p10_4a
    voice audio.eduard_v_agree2b
    e "Turns out, Felix here has a wardrobe full of luxury, bougie items! Trying them on, I felt like one of those booty gurus on the internet."

    show felix talking2 at p10_1a
    voice audio.felix_v_conjunction3a3
    f "You actually looked like a celebrity in them, Eduard."

    show eduard laugh1 at p10_4a
    voice audio.eduard_v_celebrate10a
    e "Yasssss! I know right!? So opulent, like I own everything!"

    show lee talking1 at p10_3a
    voice audio.lee_v_excited1
    l "Seto has also lent me one of his videogame consoles, and there were some interesting strategy and card games in it, which I thoroughly enjoyed!"

    show seto talking3 at p10_2a
    voice audio.seto_v_agree1e
    s "I was just surprised to find out Lee liked video games too - I thought it was just Hiro and I!"

    show eduard laugh4 at p10_4a
    voice audio.eduard_v_laugh2
    e "Who knew we could get along with them, right? Totally shook me."

    show taiga laugh3 at p10_6a
    voice audio.taiga2_v_laugh1b
    t "Hehe, I’m glad you two are making friends now too."

    show lee talking1 at p10_3a
    voice audio.lee_v_gratitude3
    l "It’s all thanks to you, Taiga! Your recent camaraderie encouraged us to expand our horizons when it comes to social relationships."
    l "I can already envision the exciting activities I could make you all partake in! I have been desiring to set up a mock quiz bowl!"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p10_10a
    show yoichi2 confused1 at p10_10a
    voice audio.yoichi_v_confused1
    yi "Huh? The only bowl I’m seeing here is your lame-ass haircut."

    show natsumi laugh1 at p10_7a
    voice audio.natsumi_v_laugh3
    n "Haha, don’t mind Yoichi. We’d love to be friends with both of you! That’s what Camp Buddy is all about, after all!!"

    show eduard talking4 at p10_4a
    voice audio.eduard_v_oh1b
    e "Oh, I just had a fabulous idea! Now that we’re all hashtag besties, I can do a makeup workshop for us! "
    e "Blondie over here has that feminine touch already, so a fresh glam look would be perfect on him~"

    hide hunter_camp_cap
    hide hunter talking2
    show hunter2_camp_cap at p10_8a
    show hunter2 thinking1 at p10_8a
    voice audio.hunter_v_doubt3
    hu "Umm… "

    show keitaro laugh1 at p10_5a
    voice audio.keitaro_v_laugh6
    k "Hahaha! I guess we’re all just starting to get used to each other’s hobbies."

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at p10_10a
    show yoichi annoyed1 at p10_10a
    voice audio.yoichi_v_nyeh1a1
    yi "Meh, everything’s boring now without someone to fight. At least I can still pick on Torch-head!"

    show yoichi_camp at p10_10
    show yoichi grin1 at p10_10
    with move

    show hiro angry2 at p10_9a
    voice audio.hiro_v_hey2
    hi "H-Hey! Stop it! "

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.yoshinori_v_greeting1
    yo "Attention!"

    show natsumi talking2 at p10_7a
    voice audio.natsumi_v_surprised1
    n "Oh, it seems like Scoutmaster Yoshi is ready to announce the activity! Pay attention, everyone!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide felix_camp
    hide felix talking2
    hide seto_camp
    hide seto talking3
    hide lee_camp
    hide lee talking1
    hide eduard_camp
    hide eduard talking4
    hide keitaro_camp
    hide keitaro laugh1
    hide taiga3_camp
    hide taiga laugh3
    hide natsumi_camp
    hide natsumi talking2
    hide hunter2_camp_cap
    hide hunter2 thinking1
    hide hiro_camp
    hide hiro angry2
    hide yoichi_camp
    hide yoichi grin1
    with dissolve

    play music camping_time loop
    show yuri_camp_cap at left
    show yuri normal1 at left
    show yoshinori_camp at center
    show yoshinori talking3 at center
    show aiden_camp at right
    show aiden normal1 at right
    with dissolve

    voice audio.yoshinori_v_greeting2
    yo "Alright, campers! I’m sure you’re all wondering why we’ve gathered you here today. "
    yo "But today, we’re gonna do something different… something that we’ve never done before."

    show yoshinori talking2 at center
    yo "Most of you aren't aware of our situation… mostly because you scouts shouldn’t be burdened with it."
    yo "As you may know, Camp Buddy hasn’t been getting a lot of new scouts lately, and we’ve been cutting back on amenities like activity materials, electricity, water, and food."

    show yoshinori sigh1 at center
    voice audio.yoshinori_v_sigh1
    yo "I regret to inform you all that Camp Buddy is in a tight situation... but do not fret. It’s not too late to do something about it."
    yo "After a long discussion with your scoutmasters and our camp president, we've come up with a solution!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_conjunction5a
    yo "We are all a big family here and every family should deal with their problems openly and together. "
    yo "Thus, we’ll be asking for all of your help to get the camp back on its feet!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_request2
    yo "We’ve decided to hold a little fundraising activity and an advertising campaign for all of you to participate in! "
    yo "We are doing this to get a little financial help for the rest of the term, and at the same time, promote the camp better and hopefully gather more recruits for next year!"

    show yoshinori talking2 at center

    yo "As part of this, we’ll be hosting various camp-related activities on the curriculum as fundraising events, with each of your scoutmasters in charge of different categories! "
    yo "You are welcome to choose any option to volunteer in!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_compassion2a
    yo "I’ll be in charge of getting the word out to the public. Going door to door to promote Camp Buddy, handing out flyers to publicize our camp and possibly gather potential enrollees for next year!"

    show yuri laugh1 at left
    voice audio.yuri_v_giggle2
    yu "And for anyone interested in a bit of creativity, please feel free to join in my brochure-making activity as well!"

    show aiden grin2 at right
    voice audio.aiden_v_atyourservice1
    a "Meanwhile, I'll be hosting a bake sale. Anyone who's got skills in the kitchen can come see me!"

    show yoshinori talking3 at center
    voice audio.yoshinori_v_conjunction6a
    yo "Also, if anyone comes up with their own ideas about how to help, we’d love to hear your suggestions!"

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    voice audio.yoshinori_v_goodbye3d
    yo "Dismissed!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide aiden_camp
    hide aiden grin2
    hide yoshinori2_camp
    hide yoshinori2 talking2
    hide yuri_camp_cap
    hide yuri laugh1
    with dissolve

    play music adventure loop
    show felix_camp at p10_1a
    show felix worry1 at p10_1a
    show seto_camp at p10_2a
    show seto normal2 at p10_2a
    show lee_camp at p10_3a
    show lee normal2 at p10_3a
    show eduard_camp at p10_4a
    show eduard normal2 at p10_4a
    show keitaro_camp at p10_5a
    show keitaro normal2 at p10_5a
    show taiga3_camp at p10_6a
    show taiga normal1 at p10_6a
    show natsumi_camp at p10_7a
    show natsumi serious1 at p10_7a
    show hunter2_camp_cap at p10_8a
    show hunter2 worry2 at p10_8a
    show hiro2_camp at p10_9a
    show hiro2 normal2 at p10_9a
    show yoichi_camp at p10_10a
    show yoichi normal1 at p10_10a
    with dissolve

    voice audio.hunter_v_panic6
    hu "Oh no… I didn’t realize the camp was in so much trouble…"

    show hiro2 sad2 at p10_9a
    voice audio.hiro_v_agree4b
    hi "Me either – I didn’t know I was dragging you into a dying camp, Keitaro!"

    show keitaro worry1 at p10_5a
    voice audio.keitaro_v_hiro4
    k "A-Ack…! Don’t say that, Hiro!"

    show natsumi talking3 at p10_7a
    voice audio.natsumi_v_conjunction2
    n "I’ve always known our camp was struggling with bills this term, which is why I try to help in little ways I can, like saving energy."
    n "But then Yoichi undoes whatever I do with things like leaving the water heater on!"

    show yoichi talking1 at p10_10a
    voice audio.yoichi_v_question1e2
    yi "What? The camp's already going down, so it doesn't matter."

    show taiga thinking1 at p10_6a
    voice audio.taiga_v_thinking3a
    t "Not if we do something about it. That’s why the scoutmasters reached out to us in the first place."

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_agree4b
    k "Yeah! We get to help save the camp! Isn’t this exciting?"

    show yoichi confused1 at p10_10a
    voice audio.yoichi_v_confused1
    yi "Exciting?! They’re just using us for free labor!"

    show natsumi thinking1 at p10_7a
    voice audio.natsumi_v_thinking2a
    n "Think of it as our contribution to the legacy of Camp Buddy! Don’t you think it would be an honor to be “the batch that saved Camp Buddy?”"

    hide natsumi_camp
    hide natsumi thinking1
    show natsumi2_camp at p10_7a
    show natsumi2 grin1 at p10_7a
    voice audio.natsumi_v_laugh4a
    n "Hehe, that kinda has a nice ring to it~"

    hide hiro2_camp
    hide hiro2 sad2
    show hiro_camp at p10_9a
    show hiro playful2 at p10_9a
    voice audio.hiro_v_boastful3b
    hi "Heh, don’t let him fool you – Wolfboy complains a lot, but he’ll help anyway."

    show keitaro talking2 at p10_5a
    voice audio.keitaro_v_compassion11
    k "Don’t worry, Yoichi! I’m sure there will be some kind of fun activity for you to do!"
    k "There’s so many to choose from, after all! I’m excited, I had no idea we’d be doing this today!"

    show keitaro laugh2 at p10_5a
    voice audio.keitaro_v_laugh6
    k "Haha, I bet I know what Hiro is gonna participate in!"

    show hiro talking2 at p10_9a
    voice audio.hiro_v_mykeitaro1
    hi "Hehe, you know me well, Keitaro~ The bake sale has my name written all over it!"
    hi "I already got to try some baking techniques yesterday, so I’m sure Bro-Aiden and I can come up with something extra special!"

    show yoichi talking1 at p10_10a
    voice audio.yoichi_v_conjunction1d
    yi "If you’re planning on making cookies again, then you’ll need a taste tester, right?"

    show hiro angry3 at p10_9a
    voice audio.hiro_v_insult1
    hi "Stay away from me, Wolfboy! I know you just wanna snack on our work!"

    show yoichi playful1 at p10_10a
    voice audio.yoichi_v_sarcastic2
    yi "Duh! Someone's gotta see if they're good enough!"

    show hiro angry3 at p10_9a
    voice audio.hiro_v_annoyed2
    hi "I swear, you’re like a stray dog scavenging for scraps!"

    show yoichi annoyed1 at p10_10a
    voice audio.yoichi_v_rush4a
    yi "Come on, all the other activities sound lame! At least with this one I’ll get to eat!"

    show hiro talking1 at p10_9a
    voice audio.hiro_v_disagree1
    hi "Nope! Go find something else to do! I’m off to talk to Bro-Aiden!"

    hide hiro_camp
    hide hiro talking1
    with moveoutright

    show yoichi playful3 at p10_10a
    voice audio.yoichi_v_hah1
    yi "I’ll just make Buttcheeks let me join! You can’t stop me!"

    hide yoichi_camp
    hide yoichi playful3
    with moveoutright

    show felix_camp at p8_1a
    show felix normal1 at p8_1a
    show seto_camp at p8_2a
    show seto normal1 at p8_2a
    show lee_camp at p8_3a
    show lee normal1 at p8_3a
    show eduard_camp at p8_4a
    show eduard normal1 at p8_4a
    show keitaro_camp at p8_5a
    show keitaro normal1 at p8_5a
    show taiga3_camp at p8_6a
    show taiga talking4 at p8_6a
    show natsumi2_camp at p8_7a
    show natsumi2 normal1 at p8_7a
    show hunter2_camp_cap at p8_8a
    show hunter2 normal1 at p8_8a
    with move

    voice audio.taiga2_v_boastful1b
    t "Heh… he ended up getting excited for the activity after all."

    hide hunter2_camp_cap
    hide hunter2 normal1
    show hunter_camp_cap at p8_8a
    show hunter talking4 at p8_8a
    voice audio.hunter_v_agree4c1
    hu "Haha, yeah. Yoichi’s always like that."

    show keitaro talking1 at p8_5a
    voice audio.keitaro_v_guys1a
    k "How about you guys? Do you have anything in mind you want to do?"

    hide hunter_camp_cap
    hide hunter talking4
    show hunter2_camp_cap at p8_8a
    show hunter2 thinking1 at p8_8a
    voice audio.hunter_v_thinking3
    hu "Hmmm… The poster making did sound interesting. It’s a different kind of art than I’ve ever made before."

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at p8_7a
    show natsumi talking1 at p8_7a
    voice audio.natsumi_v_compliment1a
    n "Oh, that sounds cool, Hunter! It’s right up your alley to work on something creative like that!"

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap at p8_8a
    show hunter worry2 at p8_8a
    voice audio.hunter_v_denial4
    hu "I’m kinda worried though… I think I’m the only one here who’s super interested in art."

    show eduard confused1 at p8_4a
    voice audio.eduard_v_question1
    e "Ehem~! "

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p8_7a
    show natsumi2 talking3 at p8_7a
    voice audio.natsumi_v_unsure2
    n "W-Well, I’d join you, but I know my skills in art aren’t up to par."

    show keitaro_camp at p8_4a
    show keitaro surprised2 at p8_4a
    show taiga3_camp at p8_5a
    show taiga surprised2 at p8_5a
    show natsumi2_camp at p8_6a
    show natsumi2 normal2 at p8_6a
    show eduard_camp at p8_7a
    show eduard confused1 at p8_7a
    with move

    hide natsumi2_camp
    hide natsumi2 normal2
    show natsumi_camp at p8_6a
    show natsumi surprised2 at p8_6a
    show eduard angry2 at p8_7a
    voice audio.eduard_v_rage3
    e "Uhm, hello?! How dare you just ignore me!"
    e "You are missing LITERALLY the only person here who has the best taste when it comes to art, fashion, and glamour!"

    hide hunter_camp_cap
    hide hunter worry2
    show hunter2_camp_cap at p8_8a
    show hunter2 thinking1 at p8_8a
    voice audio.hunter_v_err1a1
    hu "E-Erm…"

    show natsumi talking2 at p8_6a
    voice audio.natsumi_v_surprised2
    n "O-Oh, I didn’t know you could draw, Eduard!"

    show eduard talking1 at p8_7a
    voice audio.eduard_v_rush5b
    e "You don’t have to know how to draw to be artistic! Now, come along, Blondie, we have a poster to make. Chop chop!"

    show hunter2 sad3 at p8_8a
    voice audio.hunter_v_agree3d4
    hu "I-I guess…"

    hide hunter2_camp_cap
    hide hunter2 sad3
    hide eduard_camp
    hide eduard talking1
    with dissolve

    show felix_camp at p6_1
    show felix normal1 at p6_1
    show keitaro_camp at p6_2
    show keitaro normal1 at p6_2
    show taiga3_camp at p6_3
    show taiga normal1 at p6_3
    show lee_camp at p6_4
    show lee normal1 at p6_4
    show natsumi_camp at p6_5
    show natsumi surprised1 at p6_5
    show seto_camp at p6_6
    show seto talking4 at p6_6
    with move

    voice audio.seto_v_natsumi3
    s "Oh hey, Natsumi, since you’re free, wanna join us?"

    show lee talking1 at p6_4
    voice audio.lee_v_agree2b
    l "Yes! I have determined that you would be the ideal actor to perform in our exciting commercial!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p6_5
    show natsumi2 confused2 at p6_5
    voice audio.natsumi_v_confused3a
    n "C-Commercial…?"

    show seto amazed1 at p6_6
    voice audio.seto_v_agree2c
    s "Yeah! We figured you’re a charismatic and friendly-looking guy, so you’d be perfect for the job!"

    show natsumi2 panic2 at p6_5
    voice audio.natsumi_v_panic1
    n "A-Ah… I’m really flattered to hear that, but-"

    show lee talking2 at p6_4
    voice audio.lee_v_amazed1
    l "Then the contract is signed! You are now part of our team!"

    show seto talking3 at p6_6
    voice audio.seto_v_amazed1
    s "It’ll be fun, dude! I’ll fill you in on the details later!"

    show lee talking1 at p6_4
    voice audio.lee_v_agree1b
    l "I agree! I have a multitude of ideas for promotion and exposure of the camp to the common populace!"

    show lee talking2 at p6_4
    voice audio.lee_v_rush1
    l "Onwards! We shall embark on our quest to gain more gold for our guild!"

    hide lee_camp
    hide lee talking2
    hide natsumi2_camp
    hide natsumi2 panic2
    hide seto_camp
    hide seto talking3
    with dissolve

    show felix worry1 at p6_1
    voice audio.felix_v_wait2
    f "H-Hey…! W-Wait for me!"

    hide felix_camp
    hide felix worry1
    with dissolve

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show taiga3_camp at right2
    show taiga confused2 at right2
    with move

    voice audio.taiga2_v_thinking2a
    t "That leaves us then."

    show taiga talking4 at right2
    voice audio.taiga2_v_keitaro1e
    t "Do you wanna join in any of your friends' activities, Keitaro?"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Hmm… I haven’t actually picked anything yet, since they all sound fun! But I don’t think I’m any help with most of them."
    k "What about you? Have you thought of anything?"

    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction1b
    t "Actually, I’m in the same boat as you – I think all the activities sound fun, but I’m not especially talented at any of them. "
    t "I did have an idea, though!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, what’s that?"

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction3a
    t "Well, each of your friends is off doing something different, right? "
    t "Now that we’re starting to get along, maybe I could go help each of them with something for a little while today?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Now that we’re starting to get along, maybe I could go help each of them with something for a little while today?{fast}"
        "Don't you think you're trying too hard?":
            $ working = True
            $ score_taiga -= 2
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_taiga6
            k "D-Don’t you think you’re trying too hard, Taiga…?"
            k "I-I mean, you don’t have to try and impress everyone anymore."

            show taiga surprised2 at right2
            voice audio.taiga2_v_surprised1c
            t "Oh… I-It’s nothing like that, Keitaro…"

            show taiga compassion2 at right2
            t "I figured since we don’t have anything to do yet, we could tag along with them ‘til we think of something…"

            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_isee1
            k "Oh, I see…!"

            show keitaro talking2 at left2
            k "But before we go and look for them, can I get my camera from our cabin? "
        "That sounds like a lot of work.":
            $ working = True
            $ score_taiga -= 1
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at left2
            show keitaro2 thinking1 at left2
            voice audio.keitaro_v_thinking5a
            k "That sounds like a lot of work, Taiga."

            show taiga talking2 at right2
            voice audio.taiga2_v_conjunction3a
            t "W-Well, it’s not like we have anything to do yet either. Might as well make ourselves useful ‘til we think of something, yeah?"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_isee1
            k "Oh, I see…!"

            show keitaro talking2 at left2
            k "But before we go and look for them, can I get my camera from our cabin? "
        "I don't mind!":
            $ working = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_agree5e
            k "I don’t mind, Taiga!"
            k "It’s not like we have anything to do yet either. "

            show taiga talking4 at right2
            voice audio.taiga2_v_agree3a
            t "Yeah! Might as well make ourselves useful ‘til we think of something, right?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "But before we go and look for them, can I get my camera from our cabin? "
        "That sounds fun!":
            $ working = True
            $ score_taiga += 2
            show keitaro talking1 at left2
            voice audio.keitaro_v_excited4a
            k "That sounds fun, Taiga!"
            k "They’ll appreciate our help for sure!"

            show taiga talking5 at right2
            voice audio.taiga2_v_agree3b
            t "Yeah! And we can make ourselves useful ‘til we come up with our own activity!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "But before we go and look for them, can I get my camera from our cabin? "

    show taiga talking4 at right2
    voice audio.taiga2_v_compliment2b
    t "Sure, good idea. We could probably do something with it for the activity."

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush1
    k "Alright. Let’s go then! "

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
    play music fireside_fast loop

    show eduard_camp at p6_1
    show eduard angry1 at p6_1
    show hunter2_camp_cap at p6_2
    show hunter2 tired1 at p6_2
    show taiga3_camp at p6_5
    show taiga surprised2 at p6_5
    show keitaro_camp at p6_6
    show keitaro surprised1 at p6_6
    voice audio.keitaro_v_surprised3
    k "Ack…! What happened here?"

    show taiga surprised1 at p6_5
    voice audio.taiga2_v_surprised1b
    t "Oh, there’s Hunter and Eduard. Looks like they’re working on some drawings."

    show eduard annoyed1 at p6_1
    voice audio.eduard_v_annoyed3
    e "EW, NO! There’s no way that will work! You’re thinking about this all wrong!"

    hide hunter2_camp_cap
    hide hunter2 tired1
    show hunter_camp_cap at p6_2
    show hunter worry2 at p6_2
    voice audio.hunter_v_denial4
    hu "B-But, Eduard… Ms. Yuri already told us that the design must be themed around the camp!"
    hu "We can’t just put all the campers in designer gowns... It’s not a fashion show…"

    show eduard annoyed3 at p6_1
    voice audio.eduard_v_disagree3
    e "I didn’t say to make it like a fashion show, I said to make it pop and flash, instead of all these boring things!"
    e "If you don’t have pizzazz, then what’s the point?!"

    hide hunter_camp_cap
    hide hunter worry2
    show hunter2_camp_cap at p6_2
    show hunter2 sigh1 at p6_2
    voice audio.hunter_v_sigh5a1
    hu "I-I already told you, I don’t know what that word means…"

    show eduard angry1 at p6_1
    voice audio.eduard_v_rush5c
    e "Come on, pizzazz?! I expected you, the bookworm, to know this!"

    show taiga sigh2 at p6_5
    voice audio.taiga_v_sigh1
    t "*sigh* It hasn’t been five minutes and Eduard’s already throwing a tantrum…"

    show eduard_camp at p4_1
    show eduard normal1 at p4_1
    show hunter2_camp_cap at p4_2
    show hunter2 normal1 at p4_2
    show taiga3_camp at p4_3
    show taiga normal1 at p4_3
    show keitaro_camp at p4_4
    show keitaro worry1 at p4_4
    with move

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_compassion5
    k "Err… Is everything alright, you two?"

    hide hunter2_camp_cap
    hide hunter2 normal1
    show hunter_camp_cap at p4_2
    show hunter talking4 at p4_2
    voice audio.hunter_v_greeting2
    hu "O-Oh, hi guys…!"

    show eduard talking4 at p4_1
    voice audio.eduard_v_annoyed5a
    e "Taiga, Keitaro! Finally, two people who will understand me!"
    e "Tell this loon to stop drawing such bland art pieces! It’s stifling my creativity!"

    show hunter talking2 at p4_2
    voice audio.hunter_v_disagree1
    hu "Like I said, it won’t work… We’re making an informative ad, not a fashion magazine…"

    show taiga annoyed2 at p4_3
    voice audio.taiga_v_eduard2
    t "Come on, Eduard… What did I tell you about overreacting all the time?"

    show eduard worry1 at p4_1
    voice audio.eduard_v_taiga3
    e "B-B-But, Taiga, I was assigned to critique his art! He should listen to my ideas!"

    show taiga sigh2 at p4_3
    voice audio.taiga_v_sigh1
    t "*sigh* What are you two doing anyway?"

    show hunter talking4 at p4_2
    voice audio.hunter_v_conjunction4a1
    hu "Ms. Yuri told us to come up with a design for a promotional poster for the camp."
    hu "She plans on posting it around town to get people to come register for next year, but Eduard and I are having trouble agreeing on a concept."

    show hunter talking2 at p4_2
    voice audio.hunter_v_err1a1
    hu "We’re supposed to make it camp themed, but Eduard keeps telling me that all my ideas are boring…"

    show eduard annoyed1 at p4_1
    voice audio.eduard_v_insult1c
    e "That’s because they are! Nobody is gonna be wowed by a picture of a cabin, or that dusty old entrance arch!"

    show hunter worry2 at p4_2
    voice audio.hunter_v_denial5
    hu "But I’m trying to make something that we can put information on, too. If people just see something flashy, they’ll just get distracted."

    show eduard annoyed3 at p4_1
    voice audio.eduard_v_sarcastic1
    e "Uh, this is a poster, not a book. You can put your little words on the brochure, since we still have to do that as well."

    $ shuffle_menu()
    $ working = False
    menu:
        e "Uh, this is a poster, not a book. You can put your little words on the brochure, since we still have to do that as well.{fast}"
        "You both make a good point.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p4_4
            show keitaro thinking2 at p4_4
            voice audio.keitaro_v_thinking3
            k "I think you both make a good point."

            show eduard annoyed1 at p4_1
            voice audio.eduard_v_conjunction1d
            e "Well, that didn’t help. We can’t just apply both our ideas, you know."

            show taiga talking2 at p4_3
            voice audio.taiga_v_conjunction4a2
            t "Of course you can. I agree with Keitaro, you’re both onto something here."

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "The poster needs to be eye-catching at first glance to get someone’s attention."
            t "All the details won’t matter if they don’t notice the poster itself, right?"

            show taiga worry1 at p4_3
            voice audio.taiga_v_worry2b
            t "But on the other hand, once you grab that person’s attention, it has to be worth their time."
            t "The poster should have detailed information about Camp Buddy or else people won’t know what this place is about. "

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "They won’t be able to contact us or look it up online if it’s only a pretty picture with no info on it. After all, that’s what this fundraising is about, for us to help the camp get more recruits."

            show eduard talking2 at p4_1
            voice audio.eduard_v_agree3b
            e "Y-You’re right about that…"

            hide hunter_camp_cap
            hide hunter worry2
            show hunter2_camp_cap at p4_2
            show hunter2 talking2 at p4_2
            voice audio.hunter_v_agree3d1
            hu "I understand too… But do you have any idea of how we could do that, Taiga?"
        "Hunter is right.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -= 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p4_4
            show keitaro worry1 at p4_4
            voice audio.keitaro_v_apology1
            k "I’m sorry, Eduard, but I think Hunter’s right about this one."

            show taiga talking2 at p4_3
            voice audio.taiga2_v_wait2c
            t "Hold on a second, I think Eduard has a good point too."

            show eduard talking4 at p4_1
            voice audio.eduard_v_agree1b
            e "See?! I knew Taiga here would understand!"

            show taiga talking1 at p4_3
            voice audio.taiga_v_eduard27
            t "W-Wait, Eduard, listen to me for a second…"

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "The poster needs to be eye-catching at first glance to get someone’s attention."
            t "All the details won’t matter if they don’t notice the poster itself, right?"

            show taiga worry1 at p4_3
            voice audio.taiga_v_worry2b
            t "But on the other hand, once you grab that person’s attention, it has to be worth their time."
            t "The poster should have detailed information about Camp Buddy or else people won’t know what this place is about. "

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "They won’t be able to contact us or look it up online if it’s only a pretty picture with no info on it. After all, that’s what this fundraising is about, for us to help the camp get more recruits."

            show eduard talking2 at p4_1
            voice audio.eduard_v_agree3b
            e "Y-You’re right about that…"

            hide hunter_camp_cap
            hide hunter worry2
            show hunter2_camp_cap at p4_2
            show hunter2 talking2 at p4_2
            voice audio.hunter_v_agree3d1
            hu "I understand too… But do you have any idea of how we could do that, Taiga?"
        "Maybe try reaching a middle ground?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p4_4
            show keitaro thinking2 at p4_4
            voice audio.keitaro_v_thinking5a
            k "If it’s really tough to decide, maybe try reaching a middle ground?"

            hide hunter_camp_cap
            hide hunter worry2
            show hunter2_camp_cap at p4_2
            show hunter2 talking2 at p4_2
            voice audio.hunter_v_agree4b1
            hu "I’m trying to… But it’s hard to make Eduard here see my point…"

            show taiga talking4 at p4_3
            voice audio.taiga2_v_conjunction1a
            t "I actually agree with Keitaro here, I think if we combine both your ideas, we could come up with something you and Eduard will both like!"

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "The poster should have detailed information about Camp Buddy or else people won’t know what this place is about."
            t "They won’t be able to contact us or look it up online if it’s only a pretty picture with no info on it. After all, that’s what this fundraising is about, for us to help the camp get more recruits."


            show taiga worry1 at p4_3
            voice audio.taiga_v_worry2b
            t "But on the other hand, if you can’t make someone notice the poster to begin with, then all those details will just go to waste."
            t "And that’s where the design comes in. The poster needs to be eye-catching at first glance to get someone’s attention."

            show hunter2 talking2 at p4_2
            voice audio.hunter_v_isee1
            hu "That makes a lot of sense…"

            show eduard talking3 at p4_1
            voice audio.eduard_v_agree3b
            e "I guess I get it now too… But how are we even gonna do that, Taiga?"
        "Eduard is right.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at p4_4
            show keitaro worry1 at p4_4
            voice audio.keitaro_v_apology1
            k "I’m sorry, Hunter, but I think Eduard’s right about this one."

            show taiga talking2 at p4_3
            voice audio.taiga2_v_wait2c
            t "Hold on a second, I think Hunter has a good point too."

            show eduard surprised1 at p4_1
            voice audio.eduard_v_surprised2c
            e "What?! Not you too, Taiga…!"

            show taiga talking1 at p4_3
            voice audio.taiga_v_eduard27
            t "W-Wait, Eduard, listen to me for a second…"

            show taiga talking2 at p4_3
            voice audio.taiga2_v_conjunction3b
            t "The poster should have detailed information about Camp Buddy or else people won’t know what this place is about."
            t "They won’t be able to contact us or look it up online if it’s only a pretty picture with no info on it. After all, that’s what this fundraising is about, for us to help the camp get more recruits."

            show taiga worry1 at p4_3
            voice audio.taiga_v_worry2b
            t "But on the other hand, if you can’t make someone notice the poster to begin with, then all those details will just go to waste."
            t "And that’s where the design comes in. The poster needs to be eye-catching at first glance to get someone’s attention."

            hide hunter_camp_cap
            hide hunter worry2
            show hunter2_camp_cap at p4_2
            show hunter2 talking2 at p4_2
            voice audio.hunter_v_isee1
            hu "That makes a lot of sense…"

            show eduard talking3 at p4_1
            voice audio.eduard_v_agree3b
            e "I guess I get it now too… But how are we even gonna do that, Taiga?"

    show taiga thinking1 at p4_3
    voice audio.taiga2_v_thinking2a
    t "Hmm… Why not just make something simple? …Like scouts by a campfire and overlay some text of the info onto that. "
    t "Then people will know exactly what they’re getting with just one look!"

    show eduard talking1 at p4_1
    voice audio.eduard_v_impressed2
    e "Oooh~! A minimalistic approach! That’s a nice aesthetic you’re going for, Taiga!"

    hide hunter2_camp_cap
    hide hunter2 talking2
    show hunter_camp_cap at p4_2
    show hunter excited1 at p4_2
    voice audio.hunter_v_compliment2b1
    hu "And a simple setting is easy to make eye-catching with the right colors… I think that idea is great!"

    show hunter talking4 at p4_2
    voice audio.hunter_v_confident1
    hu "I already have something in my head that would hit both of those things."

    show eduard laugh1 at p4_1
    voice audio.eduard_v_celebrate8c
    e "Me too~ Leave it to Taiga to come in and save the day!"

    show taiga talking4 at p4_3
    voice audio.taiga2_v_response1b
    t "W-Well, I’m glad I could help a little."

    show hunter smile1 at p4_2
    voice audio.hunter_v_gratitude3
    hu "Thanks, Taiga and Keitaro. We would’ve been in circles if you guys hadn’t come."

    show keitaro laugh2 at p4_4
    voice audio.keitaro_v_oh3
    k "Oh, haha! I really didn’t do anything here!"

    show eduard talking2 at p4_1
    voice audio.eduard_v_hunter2
    e "Well? What are you standing there for, Blondie? Taiga’s idea isn’t gonna bring itself to life!"

    show hunter talking4 at p4_2
    voice audio.hunter_v_agree3e1
    hu "Right, I’ll get sketching right away! Thank you, Taiga!"

    show eduard laugh1 at p4_1
    voice audio.eduard_v_celebrate10c
    e "Yasss, I can already see it coming to life~! "

    show eduard_camp at p6_1
    show eduard normal1 at p6_1
    show hunter_camp_cap at p6_2
    show hunter smile1 at p6_2
    show taiga3_camp at p6_5
    show taiga smile1 at p6_5
    show keitaro_camp at p6_6
    show keitaro amazed1 at p6_6
    with move

    voice audio.keitaro_v_amazed2
    k "Wow, Taiga… I’ve never seen Hunter that excited about his art before… It seems like you really inspired him!"
    k "And at the same time, you were able to make Eduard compromise with his demands, haha!"

    show taiga talking2 at p6_5
    voice audio.taiga2_v_conjunction3b
    t "Well, they both have a much better sense of design than I do, but I’m glad I was able to help."
    t "And besides, what I said to them is really generic and simple too, hehe… "

    show keitaro laugh1 at p6_6
    voice audio.keitaro_v_laugh6
    k "Haha! When you put it that way, I guess they were overthinking the activity a little bit."

    show taiga relief1 at p6_5
    voice audio.taiga_v_worry2d
    t "But I’m surprised they listened to me so easily… I thought Hunter wouldn’t be willing to take my ideas yet."

    show keitaro talking1 at p6_6
    voice audio.keitaro_v_conjunction2a
    k "Hunter’s actually a very calm and understanding person, so I’m not surprised!"
    k "I think he’s been observing you ever since he started to see you change, and even yesterday he seemed like he was ready to trust you."

    show taiga compassion2 at p6_5
    voice audio.taiga2_v_impressed3b
    t "That’s a relief to hear… I thought there was no way I could get through to any of them. I’m glad he was able to forgive me."

    show keitaro talking2 at p6_6
    voice audio.keitaro_v_oh3
    k "Oh I almost forgot why we came here! Let me go get my camera!"

    show keitaro_camp at p6_3
    show keitaro talking1 at p6_3
    with move

    voice audio.keitaro_v_guys1d
    k "Excuse me, guys! Lemme just get my camera!"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro_camp_camera at p6_3
    show keitaro normal1 at p6_3
    with dissolve

    show hunter talking1 at p6_2
    voice audio.hunter_v_surprised2
    hu "Oh! You didn’t tell me you two were working with Natsumi, Seto, and Lee on their activity!"

    show keitaro talking2 at p6_3
    voice audio.keitaro_v_disagree3c
    k "Ah, we weren’t. I just wanted to bring it around in case Taiga and I come up with something to work on."

    show eduard talking2 at p6_1
    voice audio.eduard_v_conjunction1a
    e "Well, they’re filming a commercial or something, so maybe your photography skills could be useful there, Brunette~"

    show keitaro talking1 at p6_3
    voice audio.keitaro_v_compliment1c
    k "That’s a great idea, Eduard! I think we have our activity now, Taiga!"

    show taiga talking4 at p6_5
    voice audio.taiga2_v_impressed1c
    t "Hehe, cool!"

    show hunter talking4 at p6_2
    voice audio.hunter_v_agree3a2
    hu "You guys can find them somewhere around the obstacle course! They’re filming their first location there!"

    show keitaro talking1 at p6_3
    voice audio.keitaro_v_gratitude3a
    k "Thanks again, you guys! We’ll get going then!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show taiga3_camp at p8_1a
    show taiga normal1 at p8_1a
    show keitaro_camp_camera at p8_2a
    show keitaro talking1 at p8_2a
    show lee_camp at p8_6a
    show lee angry1 at p8_6a
    show natsumi2_camp at p8_7a
    show natsumi2 worry2 at p8_7a
    show seto_camp at p8_8a
    show seto annoyed1 at p8_8a
    voice audio.keitaro_v_oh3
    k "Oh, there they are…!"

    show lee talking2 at p8_6a
    voice audio.lee_v_cut1a2
    l "Cut!! That was horrendous! What kind of feature do you think we’re producing?!"

    show seto surprised1 at p8_8a
    voice audio.seto_v_disagree2c
    s "There’s no way I’m doing that! You’ve gotta be kidding me!"

    show lee talking2 at p8_6a
    voice audio.lee_v_disagree3a
    l "You have to! It is our only option!"
    l "I have agreed to create a meticulous storyboard for this activity, and I demand that you follow it to the letter!"

    show seto talking1 at p8_8a
    voice audio.seto_v_denial3
    s "I agreed to be a cameraman and editor, not an actor!"

    show lee talking2 at p8_6a
    voice audio.lee_v_but1a3
    l "Hmph! We have no choice, as our current performer is lacking and failing to meet expectations."

    show natsumi2 sad2 at p8_7a
    voice audio.natsumi_v_lee3
    n "I already told you, Lee… I don’t think it matters if I was three inches off from where I’m supposed to stand…"

    show lee talking1 at p8_6a
    voice audio.lee_v_conjunction2b
    l "YES! It’s important! Have you heard of proper blocking?!"

    show seto annoyed2 at p8_8a
    voice audio.seto_v_ugh1
    s "Ugh… Why did I think it would be a fun idea to do an activity with you?"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at p8_2a
    show keitaro2 worry1 at p8_2a
    voice audio.keitaro_v_thinking3
    k "I-It seems like it’s kinda tense over there… Maybe we should come back later?"

    show taiga annoyed2 at p8_1a
    voice audio.taiga2_v_swear1a
    t "I swear… I leave Eduard or Lee for a minute and they stir up trouble…"

    show taiga sigh1 at p8_1a
    voice audio.taiga_v_sigh1
    t "*sigh* Let me handle this…"

    show taiga3_camp at p5_1
    show taiga talking1 at p5_1
    show keitaro2_camp_camera at p5_2
    show keitaro2 normal1 at p5_2
    show lee_camp at p5_3
    show lee normal2 at p5_3
    show natsumi2_camp at p5_4
    show natsumi2 worry2 at p5_4
    show seto_camp at p5_5
    show seto annoyed1 at p5_5
    with move

    voice audio.taiga2_v_guys1a
    t "Hey, guys."

    show lee talking2 at p5_3
    voice audio.lee_v_taiga4
    l "Ah, finally! Someone else who shares my level of intellect! "

    show taiga talking2 at p5_1
    voice audio.taiga_v_confused2a
    t "Lee, what are you yapping on about this time?"

    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_compassion6
    k "Are you guys okay? It seems like you were arguing…"

    hide natsumi2_camp
    hide natsumi2 worry2
    show natsumi_camp at p5_4
    show natsumi talking2 at p5_4
    voice audio.natsumi_v_surprised1
    n "Oh, hi, you two! We’re filming an advertisement for the camp - Seto came up with the idea! He’s going to post it online for his followers to see!"

    show seto annoyed2 at p5_5
    voice audio.seto_v_ugh2
    s "But we keep getting stuck thanks to Lee’s ridiculous requests… "

    show lee panic1 at p5_3
    voice audio.lee_v_panic2
    l "Ridiculous?! Why, I never! I have planned everything out perfectly, and if you hooligans followed what I said word for word, then we wouldn’t have any problem!"

    show lee talking2 at p5_3
    voice audio.lee_v_request2
    l "Taiga, Keitaro, inform them of how important it is to follow instructions from the appointed director precisely!"

    $ shuffle_menu()
    $ working = False
    menu:
        l "Taiga, Keitaro, inform them of how important it is to follow instructions from the appointed director precisely!{fast}"
        "I think your instructions are too much...":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            show keitaro2 talking2 at p5_2
            voice audio.keitaro_v_apology1
            k "I’m sorry, Lee… But I kinda agree with Seto and Natsumi here. Your instructions may be too much…"
        "You should listen to your teammates.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot + 1
            show keitaro2 worry1 at p5_2
            voice audio.keitaro_v_unsure1
            k "Maybe you should try listening to your teammates, Lee…"
        "Seems like you're the one being a pain, Lee.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -= 1
            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at p5_2
            show keitaro talking2 at p5_2
            voice audio.keitaro_v_well2
            k "It seems like you’re the one being a pain here, Lee."
        "That's not the way to lead people.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_camp_camera
            hide keitaro2 worry1
            show keitaro_camp_camera at p5_2
            show keitaro talking2 at p5_2
            voice audio.keitaro_v_lee1
            k "That’s not the way to lead people, Lee."

    show lee surprised1 at p5_3
    voice audio.lee_v_surprised1c
    l "*gasp*"

    show seto talking3 at p5_5
    voice audio.seto_v_agree2c
    s "Finally, somebody said it!"

    show lee talking2 at p5_3
    voice audio.lee_v_but1a1
    l "B-B-But why?!"

    show taiga annoyed1 at p5_1
    voice audio.taiga_v_lee1
    t "Come on, didn’t we talk about this before, Lee…?"
    t "You gotta know when you’re being too much."

    show taiga thinking3 at p5_1
    voice audio.taiga2_v_thinking2a
    t "Remember why you were bullied before?"

    show lee sad2 at p5_3
    voice audio.lee_v_agree3a2
    l "B-Because I always act like a know-it-all…"

    show lee sigh1 at p5_3
    voice audio.lee_v_sigh3
    l "*sigh* Fine, I apologize for being rude and dismissive…"

    show seto annoyed3 at p5_5
    voice audio.seto_v_relief2a
    s "Geez, you should be here from now on, Taiga, I think you’re the only one he listens to."

    show taiga talking2 at p5_1
    voice audio.taiga2_v_conjunction3c
    t "W-Well, he’s kind of a control freak, but he just wants everything to be perfect."

    show natsumi talking4 at p5_4
    voice audio.natsumi_v_agree3a
    n "I get that - I’m a bit of a perfectionist too! But I must say, Lee definitely outdoes me!"

    show taiga thinking2 at p5_1
    voice audio.taiga2_v_thinking1c
    t "Well… Do you guys need any help?"

    show lee talking1 at p5_3
    voice audio.lee_v_agree4b1
    l "Most certainly! Since we’ve been unable to proceed, we are very far from completion!"

    show taiga talking2 at p5_1
    voice audio.taiga2_v_conjunction2b
    t "You guys are doing a video, right? Can you tell me more about it?"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree1a
    n "Oh yeah, Seto thought of an original way to help the fundraiser. We’re filming a video about the camp to upload on the internet! "

    show taiga talking4 at p5_1
    voice audio.taiga2_v_conjunction1b
    t "That’s actually a good idea. I think you guys will be able to reach out to more people that way."

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    hide keitaro2 talking2
    show keitaro_camp_camera at p5_2
    show keitaro confused1 at p5_2
    voice audio.keitaro_v_surprised6
    k "What kind of video are you guys making?"

    show seto talking3 at p5_5
    voice audio.seto_v_conjunction2b
    s "Hmm, we’re going for an informative virtual tour of the camp—Natsumi is gonna be our charming tour guide!"
    s "People will go crazy once they see that there’s a heartthrob at camp~"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_4
    show natsumi2 relief1 at p5_4
    voice audio.natsumi_v_i2
    n "I-I wouldn’t call myself a heartthrob, S-Seto… Though, I appreciate the compliment."

    hide keitaro_camp_camera
    hide keitaro confused1
    show keitaro2_camp_camera at p5_2
    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_oh4
    k "That sounds like a lot of work…"

    show lee talking2 at p5_3
    voice audio.lee_v_agree1b
    l "It is! That’s precisely why I’ve taken the initiative on the execution of this project!"

    show lee confident2 at p5_3
    voice audio.lee_v_scheming1
    l "My devised formula for the perfect documentary shall showcase all the redeeming qualities of this camp and its amenities!"
    l "That’s why I demanded that Natsumi and Seto follow my vision to the tiniest detail so that everything aligns into its intended place!"

    show taiga annoyed4 at p5_1
    voice audio.taiga_v_lee1
    t "Ugh… There you go again, Lee."

    show taiga talking2 at p5_1
    voice audio.taiga2_v_conjunction1c
    t "Handling a project like this, you’ve gotta be practical and learn how to take ideas from the people you work with. "
    t "Just ‘cause you’re in charge doesn’t mean you can just boss people around, you know."

    show lee sad2 at p5_3
    voice audio.lee_v_agree3a4
    l "Understood, Taiga! I am forever grateful for the wisdom regarding leadership and pragmatism you have shared. It truly is the solution in this current predicament!"

    show taiga talking4 at p5_1
    voice audio.taiga2_v_conjunction2b
    t "A-Anyway, what have you guys done so far?"

    show seto talking3 at p5_5
    voice audio.seto_v_conjunction3a
    s "Well, we already have a storyboard prepped. All we need to do is film it with our actor, and I’ll edit it all together to make a video!"

    hide natsumi2_camp
    hide natsumi2 shy3
    show natsumi_camp at p5_4
    show natsumi talking2 at p5_4
    voice audio.natsumi_v_conjunction8c
    n "So far we’ve filmed the opening sequence at the entrance arch, and now we’re taking some action shots over here at the obstacle course."

    show lee talking2 at p5_3
    voice audio.lee_v_conjunction3a2
    l "And based on my scheduling, we will have everything filmed in approximately three days of shooting. Add another day or two for Seto to assemble and upload!"

    show taiga talking3 at p5_1
    voice audio.taiga2_v_conjunction3b
    t "Well, that’s if you won’t be so strict, Lee."
    t "You have to compromise and let go of little unnoticeable details if you really wanna complete this project."

    show taiga talking2 at p5_1
    voice audio.taiga_v_conjunction4a2
    t "And you have to put in your share of work too, instead of just telling Seto and Natsumi what they should do."
    t "You better not be giving them a hard time, you got that? "

    show lee talking1 at p5_3
    voice audio.lee_v_agree3c3
    l "I-I understand…! Thank you again, Taiga! I’ll be sure all my requests are reasonable and to listen to my fellow crewmates!"

    show seto laugh1 at p5_5
    voice audio.seto_v_laugh1c
    s "Well, that worked like a charm."

    show natsumi thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "I hope this means you won’t need extra actors anymore, Lee."

    hide keitaro2_camp_camera
    hide keitaro2 worry1
    show keitaro_camp_camera at p5_2
    show keitaro confused1 at p5_2
    voice audio.keitaro_v_surprised6
    k "Extra actors? What for?"

    show seto annoyed3 at p5_5
    voice audio.seto_v_ugh1
    s "Ugh… He was gonna drag in other campers to dress up as bushes and trees."

    show lee talking2 at p5_3
    voice audio.lee_v_conjunction2a
    l "I was trying to take a whimsical approach to this performance! After all, it’s what Eduard had advised me regarding theatrics!"

    show taiga annoyed2 at p5_1
    voice audio.taiga_v_lee1
    t "Don’t be silly, Lee. There’s bushes and trees all around you. No wonder they thought you were being ridiculous."

    show lee talking1 at p5_3
    voice audio.lee_v_compassion1b
    l "Fear not, I shall strive not to suggest such inconvenient ideas anymore…! "

    show taiga confused2 at p5_1
    voice audio.taiga2_v_conjunction3c
    t "Well, is there anything else we can help with aside from being… uhh… trees?"

    show natsumi talking2 at p5_4
    voice audio.natsumi_v_surprised2
    n "Oh, actually there is… "
    n "Seto and I were talking a while ago, and I think Seto needs uhh… a flash dick to store some of the videos we recorded, since the camcorder we’ve borrowed can’t hold them all."

    hide taiga3_camp
    hide taiga talking5
    show taiga2_camp at p5_1
    show taiga2 thinking1 at p5_1
    voice audio.taiga2_v_thinking1c
    t "You mean… flash drive…? "

    show seto laugh2 at p5_5

    voice audio.seto_v_agree3d
    s "Y-Yeah, that’s what he said…! Ahaha…!"

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking2
    k "Where can we get one?"

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_idea1
    n "Sir Aiden should have one we can borrow! He has all the tools and gadgets around camp after all!"

    hide taiga2_camp
    hide taiga2 thinking1
    show taiga3_camp at p5_1
    show taiga talking4 at p5_1
    voice audio.taiga2_v_agree4a
    t "Sure, we’ll go and fetch it for you guys."

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_gratitude2
    n "We totally appreciate the help, you two!"

    show natsumi grin1 at p5_4
    voice audio.natsumi_v_happy1
    n "Especially you, Taiga! I’m really glad we’re getting along better than before."

    show taiga talking4 at p5_1
    voice audio.taiga2_v_agree3b
    t "Y-Yeah, me too…!"

    show taiga talking1 at p5_1
    voice audio.taiga2_v_rush2c
    t "W-Well, I’ll see you guys around. Come on, Keitaro."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree5a
    k "Right behind you, Taiga!"

    hide keitaro_camp_camera
    hide keitaro talking1
    hide taiga3_camp
    hide taiga talking1
    with dissolve

    show lee_camp at left
    show lee thinking1 at left
    show natsumi_camp at center
    show natsumi sigh1 at center
    show seto_camp at right
    show seto annoyed1 at right
    with move

    voice audio.lee_v_thinking2a
    l "So, is the CGI dragon out of the question too?"

    show seto annoyed3 at right
    voice audio.seto_v_disagree3a
    s "For the third time, Lee, we’re not adding a dragon to our video!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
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

    show taiga3_camp at right2
    show taiga smile1 at right2
    show keitaro_camp_camera at left2
    show keitaro amazed1 at left2
    voice audio.keitaro_v_amazed2
    k "Wow, Taiga! You’re on a roll today with helping everyone~"

    show taiga laugh1 at right2
    voice audio.taiga2_v_agree3b
    t "Hehe, yeah…! I guess Natsumi and Seto were both willing to open up to me a little bit more today as well."

    show taiga talking5 at right2
    voice audio.taiga2_v_impressed2a
    t "I'm glad everyone let me help them. It feels like forever since I got to do that!"
    t "I wish I could have started the camp term like this."

    show keitaro talking1 at left2
    voice audio.keitaro_v_hey2a
    k "Hey, better late than never, right?"

    show taiga talking4 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah!"

    show hiro_camp at right2
    show hiro normal1 at right2
    with moveinright

    play sound boxesdrop
    show keitaro_camp_camera at left
    show keitaro surprised1 at left
    show taiga3_camp at center
    show taiga surprised2 at center
    show hiro_camp at right
    show hiro pain1 at right
    with vpunch

    voice audio.hiro_v_pain2
    hi "Oww!"

    show taiga talking2 at center
    voice audio.taiga2_v_apology1a
    t "Ack! I-I’m sorry, Hiro! I didn’t realize you were coming in!"

    show taiga3_camp at right3
    show taiga worry3 at right3
    with move

    voice audio.taiga2_v_compassion1a
    t "H-Here, lemme help you pick those up!"

    show taiga3_camp at center
    show taiga normal1 at center
    with move

    show hiro talking1 at right
    voice audio.hiro_v_gratitude1
    hi "Whew! Thanks, Taiga…! Sorry, I didn’t see you standing there!"

    show taiga talking4 at center
    voice audio.taiga2_v_compassion2b
    t "I-It’s fine! I was blocking the way too!"

    show keitaro confused1 at left
    voice audio.keitaro_v_hiro9
    k "What are all of these boxes for, Hiro?"

    show hiro talking1 at right
    voice audio.hiro_v_surprised1a
    hi "Oh, they’re for our part of the activity! Bro-Aiden and I are baking a bunch of cookies to sell!"
    hi "We needed something to store them in, so we asked the other campers to make us a bunch of decorative boxes for the packaging!"

    show taiga grin1 at center
    voice audio.taiga2_v_impressed1c
    t "That sounds cool! I heard from Keitaro that you’re a really good cook, Hiro. I can’t wait to taste them!"

    show hiro excited1 at right
    voice audio.hiro_v_idea2
    hi "Oh! Now that you mention it, do you guys want to try some? We just finished baking the first sample batch in the kitchen! "

    show keitaro confused2 at left
    voice audio.keitaro_v_surprised7
    k "Eh? I thought Yoichi was your taste tester."

    show hiro angry3 at right
    voice audio.hiro_v_annoyed2
    hi "I kicked him out! He kept eating the raw cookie dough and icing! There’s no way we’ll finish if he eats all our ingredients!"
    hi "Plus, he kept sticking his fingers in the batter, licking them, then putting them in again since he \"didn’t get enough of a taste the first time!\""

    hide keitaro_camp_camera
    hide keitaro confused2
    show keitaro2_camp_camera at left
    show keitaro2 awkward1 at left
    voice audio.keitaro_v_oh5
    k "That sounds unsanitary…"

    show hiro playful2 at right
    voice audio.hiro_v_agree4e
    hi "I know right?! That’s why dogs have no place in the kitchen!"

    show taiga laugh3 at center
    voice audio.taiga2_v_laugh2a
    t "Haha, we’d be happy to taste-test for you! I promise we won’t eat all the samples!"

    show hiro talking2 at right
    voice audio.hiro_v_impressed2
    hi "Awesome! Bro-Aiden's still working on the second batch right now! I just gotta get these boxes inside the kitchen for him!"

    show taiga talking4 at center
    voice audio.taiga2_v_agree2a
    t "Okay! Let me help you carry those!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_casual loop

    play sound ovending
    show aiden_apron at p4_1
    show aiden talking3 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show keitaro_camp_camera at p4_3
    show keitaro normal1 at p4_3
    show taiga3_camp at p4_4
    show taiga normal2 at p4_4
    voice audio.aiden_v_agree3m
    a "…And another batch done!"

    show keitaro amazed1 at p4_3
    voice audio.keitaro_v_amazed2
    k "Oh wow, that smells delicious!"

    show taiga laugh3 at p4_4
    voice audio.taiga2_v_laugh2a
    t "Hehe, it reminds me of yesterday’s activity."

    show aiden talking1 at p4_1
    voice audio.aiden_v_greeting2
    a "Oh, hey you two, I didn’t realize you were here! Looks like you needed help with those boxes, huh little chef?"

    show hiro talking2 at p4_2
    voice audio.hiro_v_agree2d
    hi "Haha yeah, and I brought them here to taste some of the cookies!"

    show aiden talking5 at p4_1
    voice audio.aiden_v_conjunction2b
    a "Well, perfect timing! These cookies are our samples, made from a recipe that Hiro got from his mom!"
    a "You can tell us anything that we need to improve! "

    show keitaro laugh2 at p4_3
    voice audio.keitaro_v_laugh6
    k "Haha, knowing Hiro’s mom, I bet they’re really good!"

    show aiden talking1 at p4_1
    voice audio.aiden_v_offer1a
    a "Here, come get a cookie! "

    show keitaro_camp_camera at p4_2
    show keitaro normal1 at p4_2
    show taiga3_camp at p4_3
    show taiga normal2 at p4_3
    show hiro_camp at p4_4
    show hiro normal1 at p4_4
    with move

    kta "*munch* *munch*"

    show keitaro amazed2 at p4_2
    voice audio.keitaro_v_amazed3
    k "Mmm! This is delicious!"

    show taiga talking4 at p4_3
    voice audio.taiga2_v_agree3b
    t "Y-Yeah, it’s incredible!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_4
    show hiro2 compassion2 at p4_4
    voice audio.hiro_v_aww1a
    hi "D’aww, you guys are too kind!"

    show taiga talking4 at p4_3
    voice audio.taiga2_v_impressed2a
    t "This is the best sugar cookie I’ve ever had! I’m sure they’ll sell out really quick!"

    show hiro2 playful1 at p4_4
    voice audio.hiro_v_thinking3a
    hi "Now you’re complimenting me too much. You sure you’re not just saying that to get on my good side?"

    hide taiga3_camp
    hide taiga talking4
    show taiga2_camp at p4_3
    show taiga2 talking2 at p4_3
    voice audio.taiga2_v_disagree2b
    t "O-Of course not… hehe…"

    show hiro2 compassion3 at p4_4
    voice audio.hiro_v_conjunction2d
    hi "W-Well, I’m glad you guys liked them~ "
    hi "But is there anything that you think we can improve on? This is our first batch after all."

    show keitaro playful2 at p4_2
    voice audio.keitaro_v_laugh4
    k "Well all I can say is… I could eat a whole box of them."

    show aiden talking2 at p4_1
    voice audio.aiden_v_hiro2
    a "This recipe is pretty polished anyway, Hiro. I don’t think it could get any better than it is. "

    show hiro2 talking2 at p4_4
    voice audio.hiro_v_agree2f
    hi "Hehe, I guess that’s true…"

    hide taiga2_camp
    hide taiga2 talking2
    show taiga3_camp at p4_3
    show taiga thinking1 at p4_3
    voice audio.taiga_v_thinking3a
    t "I’m curious though, how do you guys plan to sell them?"

    show aiden talking2 at p4_1
    voice audio.aiden_v_conjunction2a
    a "We plan to pack half a dozen of these in each box and sell them like that."

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p4_4
    show hiro talking1 at p4_4
    voice audio.hiro_v_aiden3
    hi "Yeah, about that, Bro-Aiden… I’m a little worried about selling just plain sugar cookies…"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "Yeah, about that, Bro-Aiden… I’m a little worried about selling just plain sugar cookies…{fast}"
        "The decorated packaging will help a lot.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            show keitaro thinking2 at p4_2
            voice audio.keitaro_v_thinking2
            k "I think the decorated box already helps a lot!"

            show hiro talking1 at p4_4
            voice audio.hiro_v_idea3
            hi "Wait, wait, I just had an idea!"

            show hiro excited1 at p4_4
            hi "Remember Taiga’s multi-flavored animal-shaped cookies from yesterday? We could totally copy that idea!"
        "I think it's already good as it is.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -= 1
            show keitaro thinking2 at p4_2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I think they’re already good as is…"

            show hiro talking1 at p4_4
            voice audio.hiro_v_idea3
            hi "Wait, wait, I just had an idea!"

            show hiro excited1 at p4_4
            hi "Remember Taiga’s multi-flavored animal-shaped cookies from yesterday? We could totally copy that idea!"
        "We could use different icing flavors like Taiga did!":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro talking1 at p4_2
            voice audio.keitaro_v_idea1
            k "Well, Taiga’s cookies from yesterday were really interesting. They had different flavored icing!"

            show taiga surprised2 at p4_3
            voice audio.taiga2_v_keitaro2d
            t "Ack! Keitaro… I don’t think the cookies I made yesterday could compare to Hiro’s."

            show hiro talking2 at p4_4
            voice audio.hiro_v_wait2c1
            hi "Wait, wait, you have a point! I think we could copy Taiga’s idea!"

            show taiga talking2 at p4_3
            voice audio.taiga_v_confused3b
            t "W-What…?"

            show hiro laugh1 at p4_4
            voice audio.hiro_v_laugh2
            hi "Your multi-flavored animal-shaped cookies that you made yesterday! We could totally copy that idea!"
        "We could design them like Taiga did!":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro talking1 at p4_2
            voice audio.keitaro_v_idea1
            k "Well, Taiga’s cookies from yesterday were really interesting. They had different designs!"

            show taiga surprised2 at p4_3
            voice audio.taiga2_v_keitaro2d
            t "Ack! Keitaro… I don’t think the cookies I made yesterday could compare to Hiro’s."

            show hiro talking2 at p4_4
            voice audio.hiro_v_wait2c1
            hi "Wait, wait, you have a point! I think we could copy Taiga’s idea!"

            show taiga talking2 at p4_3
            voice audio.taiga_v_confused3b
            t "W-What…?"

            show hiro laugh1 at p4_4
            voice audio.hiro_v_laugh2
            hi "Your multi-flavored animal-shaped cookies that you made yesterday! We could totally copy that idea!"

    show taiga confused2 at p4_3
    voice audio.taiga2_v_confused1a
    t "A-Are you sure, Hiro…? Those were just something I thought of out of the blue."

    show hiro talking1 at p4_4
    voice audio.hiro_v_agree4c
    hi "Yeah, I think it’s a really cool idea! Imagine the combination of my mom’s recipe with your design, it’ll be the perfect cookie!"
    hi "What do you think, bro? We can make some molds and decorate them all with different flavored frostings!"

    show aiden talking1 at p4_1
    voice audio.aiden_v_compliment1c
    a "Way to use your noggin, Hiro! I’m sure the colorful, flavored cookies will be a huge hit!"

    show hiro talking2 at p4_4
    voice audio.hiro_v_rush3
    hi "Alright, I’m pumped up now! Let’s start making those molds! "

    show hiro talking1 at p4_4
    voice audio.hiro_v_gratitude1
    hi "Thanks for the critiques, you two! I’ll head over and start making more cookie dough!"

    hide hiro_camp
    hide hiro talking1
    with dissolve

    show aiden_apron at left
    show aiden laugh2 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show taiga3_camp at right
    show taiga normal2 at right
    with move

    voice audio.aiden_v_laugh1
    a "Haha, you sure got the little dude excited."

    show aiden talking1 at left
    voice audio.aiden_v_compliment1a
    a "And I didn’t know you gave them a cookie during yesterday’s activity, Taiga! Looks like you’re getting along with everyone now, eh?"
    a "Even Yoshi told me that you two finally made up! Look at you being so mature! Hahaha!"

    hide taiga3_camp
    hide taiga normal2
    show taiga2_camp at right
    show taiga2 shy4 at right
    voice audio.taiga2_v_conjunction3a
    t "W-Well… I’m doing my best."

    show aiden laugh1 at left
    voice audio.aiden_v_agree3a
    a "Haha, good! Just keep spreading positivity!"

    show aiden talking1 at left
    voice audio.aiden_v_conjunction1a
    a "Anyway, I better get started whipping up the different icing flavors. Hiro is so quick in the kitchen, it’s hard to keep up!"

    show keitaro talking2 at center
    voice audio.keitaro_v_oh8
    k "A-Ah! Sir Aiden! I forgot to ask something!"

    show aiden talking2 at left
    voice audio.aiden_v_greeting1
    a "Oh? What’s up?"

    show keitaro talking2 at center
    voice audio.keitaro_v_thinking2
    k "We wanted to ask if you could lend us your flash drive. I think Natsumi’s group needs it for their activity."

    hide aiden_apron
    hide aiden talking2
    show aiden2_apron at left
    show aiden2 thinking1 at left
    voice audio.aiden_v_thinking2
    a "Oh… well, I lent it to Yoshi yesterday… "

    show aiden2 playful4 at left
    voice audio.aiden_v_conjunction2a
    a "Aaaaand, I’m not sure if you boys would wanna borrow it… It was kinda full of videos the last time I checked."

    show taiga2 confused1 at right
    voice audio.taiga2_v_confused1b
    t "Videos…?"

    show aiden2 playful2 at left
    voice audio.aiden_v_scheming2
    a "Trust me, you don’t wanna know."

    hide aiden2_apron
    hide aiden2 playful2
    show aiden_apron at left
    show aiden talking1 at left
    voice audio.aiden_v_conjunction1a
    a "Anyway, I’m sure he’s done using it by now, so go ahead and ask him! Let him know I gave you guys permission to use it!"
    a "You should see him with Yoichi somewhere around the camp fence! "

    show keitaro talking1 at center
    voice audio.keitaro_v_gratitude3a
    k "Oh, thank you, sir!"

    show aiden grin1 at left
    voice audio.aiden_v_goodbye2
    a "Thanks for the sales tips too! Seeya around! "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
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
    play music red_tiger_casual loop
    play bgsound birds loop

    show keitaro_camp_camera at left2
    show taiga3_camp at right2
    show keitaro normal1 at left2
    show taiga normal1 at right2
    voice audio.taiga2_v_thinking2a
    t "Hmm… They should be here somewhere…"

    voice audio.yoichi_v_hey2
    yi "I said give me all of your money, old hag!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised7
    k "T-That sounds like…"

    show keitaro2_camp_camera at p6_1
    show keitaro2 confused1 at p6_1
    show taiga3_camp at p6_2
    show taiga confused1 at p6_2
    with move

    show yoshinori_camp at p6_5
    show yoshinori angry4 at p6_5
    show yoichi_camp at p6_6
    show yoichi angry1 at p6_6
    with dissolve

    voice audio.yoshinori_v_yoichi5
    yo "That won’t do, Yoichi! You need to be more polite if you want people to help you!"
    yo "We’ll be talking to strangers, so you have to give them a good impression from the start!"

    show yoichi angry5 at p6_6
    voice audio.yoichi_v_surprised2a
    yi "This is stupid! Why do I have to be polite?! Can’t I just take the donations by force?!"

    show yoshinori annoyed2 at p6_5
    voice audio.yoshinori_v_surprised3a
    yo "Then that would be robbing, Yoichi. You can’t steal from people."
    yo "Come on. Let’s try again."

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at p6_6
    show yoichi2 annoyed1 at p6_6
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh… I should’ve stayed with Torch-head. Free cookies are way better than this."

    show keitaro2_camp_camera at p4_1
    show keitaro2 normal1 at p4_1
    show taiga3_camp at p4_2
    show taiga normal2 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori serious1 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 annoyed1 at p4_4
    with move

    hide keitaro2_camp_camera
    hide keitaro2 normal1
    show keitaro_camp_camera at p4_1
    show keitaro talking1 at p4_1
    voice audio.keitaro_v_greeting2
    k "Hello, Scoutmaster Yoshi and Yoichi!"

    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_rush4a
    yi "Ugh, great, now the stalker’s here too. Isn’t Keitaro enough for you to creep on, Dynamite?"

    show yoshinori sigh1 at p4_3
    voice audio.yoshinori_v_sigh2
    yo "*sigh*"

    show keitaro confused1 at p4_1
    voice audio.keitaro_v_thinking2
    k "What are you guys doing…? Is Yoichi causing trouble again?"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh, no, I just noticed that Yoichi here didn’t have an activity yet, so I persuaded him to join me today!"
    yo "I also needed someone strong enough to carry all the fliers and pamphlets around town with me! They’re actually pretty hefty when they’re all piled up together!"

    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at p4_4
    show yoichi annoyed3 at p4_4
    voice audio.yoichi_v_annoyed4
    yi "More like you tricked me! You said we'd be ripping people off and then you'd give me ice cream, but we haven't done either of those things!"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p4_3
    show yoshinori2 angry3 at p4_3
    voice audio.yoshinori_v_disagree1
    yo "T-That’s not what I said at all!"
    yo "And I told you I’d give you ice cream when we finish rehearsing…"

    show keitaro laugh1 at p4_1
    voice audio.keitaro_v_laugh6
    k "Hehe… I-It sounds like you have your hands full, Scoutmaster Yoshi…"

    hide yoshinori2_camp
    hide yoshinori2 angry3
    show yoshinori_camp at p4_3
    show yoshinori sigh1 at p4_3
    voice audio.yoshinori_v_sigh1
    yo "You can say that again…"

    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_conjunction7c
    yo "Anyway, what brings you two here? "

    show keitaro talking2 at p4_1
    voice audio.keitaro_v_conjunction2a
    k "We wanted to borrow Sir Aiden’s flash drive, sir! Natsumi’s group needs it for their activity! "

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh, I happen to have it here in my wallet! I emptied it earlier today as well, so it should be good to go!"
    yo "Here you go, you two."

    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    with move

    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    with move

    show yoichi angry1 at p4_4
    voice audio.yoichi_v_rush3
    yi "Hurry up and finish this stupid activity already! I want my treat!"

    hide yoshinori_camp
    hide yoshinori normal1
    show yoshinori2_camp at p4_3
    show yoshinori2 angry2 at p4_3
    voice audio.yoshinori_v_yoichi1
    yo "Yoichi! That’s not the right attitude! You need to be passionate about helping the camp!"

    show taiga talking2 at p4_2
    voice audio.taiga_v_yoichi4
    t "Maybe you should find a way to make the activity fun for Yoichi too?"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p4_4
    show yoichi2 confused1 at p4_4
    voice audio.yoichi_v_question1b2
    yi "You’re the last person I would ask for advice on what fun is, Dynamite."

    hide yoshinori2_camp
    hide yoshinori2 angry2
    show yoshinori_camp at p4_3
    show yoshinori talking5 at p4_3
    voice audio.yoshinori_v_conjunction8c
    yo "Well, I thought we were having fun—we’ve been doing a roleplay activity for a while now, but Yoichi just doesn’t seem interested."

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at p4_4
    show yoichi playful3 at p4_4
    voice audio.yoichi_v_hah2
    yi "Of course I’m not interested in you acting like some stuck-up old lady!"
    yi "Plus, it’s lame that you’re making me go by a script! If you let me do it my way, I’d get us way more money!"

    show yoshinori sigh1 at p4_3
    voice audio.yoshinori_v_yoichi5
    yo "Y-Your way might land us both in jail, Yoichi…"

    show taiga talking4 at p4_2
    voice audio.taiga2_v_yoshinori1c
    t "Scoutmaster Yoshi, maybe if you increase the reward, Yoichi would be more willing to help. "

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_4
    show yoichi2 talking2 at p4_4
    voice audio.yoichi_v_agree8c2
    yi "Hmm… I like where this is going~"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_surprised4a
    yo "Oh, is the ice cream not enough of a reward?"

    hide yoichi2_camp
    hide yoichi2 talking2
    show yoichi_camp at p4_4
    show yoichi laugh1 at p4_4
    voice audio.yoichi_v_happy1
    yi "I say you upgrade my treat every time I get something right!"

    show yoshinori sad2 at p4_3
    voice audio.yoshinori_v_yoichi4
    yo "Y-Yoichi… I don’t know how else I can make ice cream better... I’m not a cook like Aiden."

    hide yoichi_camp
    hide yoichi laugh1
    show yoichi2_camp at p4_4
    show yoichi2 annoyed3 at p4_4
    voice audio.yoichi_v_apology4
    yi "HMPH! Go find someone else who can carry stuff for you, then!"

    show yoshinori sigh2 at p4_3
    voice audio.yoshinori_v_sigh1
    yo "*sigh* What else could I give you, then?"

    show taiga talking5 at p4_2
    voice audio.taiga2_v_idea1a
    t "Oh, how about a marshmallow for each successful practice, Yoichi? Don’t you like those?"

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I guess that’s more… uhh… easy on the budget."

    show yoichi2 pout1 at p4_4
    yi "..."

    hide yoichi2_camp
    hide yoichi2 pout1
    show yoichi_camp at p4_4
    show yoichi angry3 at p4_4
    voice audio.yoichi_v_agree3a
    yi "FINE! "

    hide yoichi_camp
    hide yoichi angry3
    show yoichi2_camp at p4_4
    show yoichi2 playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "You’re lucky I like marshmallows, Dynamite. You drive a hard bargain."

    show keitaro laugh2 at p4_1
    voice audio.keitaro_v_laugh6
    k "Haha, Yoichi is really like a dog… If you want him to do something you gotta give him a treat."

    show yoichi2 confused1 at p4_4
    voice audio.yoichi_v_confused1
    yi "What did you say, Frogboy?!"

    hide keitaro_camp_camera
    hide keitaro laugh2
    show keitaro2_camp_camera at p4_1
    show keitaro2 playful1 at p4_1
    voice audio.keitaro_v_scheming1b
    k "N-Nothing… Hehe."

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_conjunction8a
    yo "Well… I guess it would all be worth it to have you around when I go door to door."

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at p4_4
    show yoichi talking1 at p4_4
    voice audio.yoichi_v_rush4e
    yi "Come on, Sheriff Brokeback, let’s get this over with! I want those marshmallows!"

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_agree6c
    yo "R-Right, well I guess Yoichi and I will get back to our rehearsal, you two."

    show yoshinori amazed1 at p4_3
    voice audio.yoshinori_v_impressed5b
    yo "Oh! And, I wanted to say how happy I am to see you both together and helping your fellow campers!"
    yo "You two have made truly remarkable progress! I can tell that you’ve both became great friends!"

    $ shuffle_menu()
    $ working = False
    menu:
        yo "You two have made truly remarkable progress! I can tell that you’ve both became great friends!{fast}"
        "My efforts paid off.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            hide keitaro2_camp_camera
            hide keitaro2 playful1
            show keitaro_camp_camera at p4_1
            show keitaro laugh1 at p4_1
            voice audio.keitaro_v_scheming1a
            k "Hehe, I guess all of my efforts really paid off."

            show yoshinori talking1 at p4_3
            voice audio.yoshinori_v_agree1a
            yo "True, but you can’t ignore Taiga’s hard work either! He’s done his very best to make up for his behavior!"

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_agree2
            k "R-Right…! Of course! "
        "Do you think we were faking it?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot -= 1
            show keitaro2 thinking1 at p4_1
            voice audio.keitaro_v_thinking1
            k "D-Do you think we were faking being friends?"

            show yoshinori panic1 at p4_3
            voice audio.yoshinori_v_panic2a
            yo "A-Ah, no, not at all! I-I was just trying to say that I can feel how much closer you two have gotten!"

            show taiga talking2 at p4_2
            voice audio.taiga2_v_keitaro1d
            t "He’s just trying to compliment us, Keitaro. Don’t take it the wrong way."

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_agree5a
            k "R-Right..! Of course! "
        "We couldn't have done it without your help, sir!":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro2_camp_camera
            hide keitaro2 playful1
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_gratitude3a
            k "We couldn’t have done it without your help, sir!"

            show yoshinori talking2 at p4_3
            voice audio.yoshinori_v_surprised4a
            yo "Ah, I’m flattered, but it’s really Taiga who pushed for this change. "
            yo "His determination is what has made everything turn out so well!"

            hide taiga3_camp
            hide taiga talking5
            show taiga2_camp at p4_2
            show taiga2 compassion3 at p4_2
            voice audio.taiga2_v_yoshinori3b
            t "Y-You still helped out too, Yoshi. "
            t "If it wasn’t for you, I wouldn’t have even been back here."
        "It's all thanks to Taiga!":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_camp_camera
            hide keitaro2 playful1
            show keitaro_camp_camera at p4_1
            show keitaro compassion3 at p4_1
            voice audio.keitaro_v_well1
            k "It’s all thanks to Taiga!"

            show yoshinori talking1 at p4_3
            voice audio.yoshinori_v_agree1a
            yo "Haha, that’s true! Taiga’s determination is what made everything turn out so well!"

            hide taiga3_camp
            hide taiga talking5
            show taiga2_camp at p4_2
            show taiga2 compassion3 at p4_2
            voice audio.taiga2_v_yoshinori3b
            t "Y-You still helped out too, Yoshi. "
            t "If it wasn’t for you, I wouldn’t have even been back here."

    show yoshinori talking3 at p4_3
    voice audio.yoshinori_v_conjunction8c
    yo "Well, regardless, I-"

    hide taiga2_camp
    hide taiga2 compassion3
    show taiga3_camp at p4_2
    show taiga normal1 at p4_2
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_annoyed5e2
    yi "UGHHH haven’t you had enough of the cheesy speeches yet, Sheriff?!"
    yi "I thought you wanted to rehearse? Come on, I want those marshmallows!!"

    show yoshinori laugh1 at p4_3
    voice audio.yoshinori_v_laugh1
    yo "Haha, right. I guess I shouldn’t keep you waiting."
    yo "If you’ll excuse us, Keitaro and Taiga, we’ll get back to work!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_gratitude3a
    k "Alright! Thank you again for the flash drive, sir!"

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_response1
    yo "No problem! I’ll see you boys later!"

    hide yoshinori_camp
    hide yoshinori talking1
    hide yoichi_camp
    hide yoichi angry1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show taiga3_camp at right2
    show taiga compassion1 at right2
    with move

    t "..."

    show taiga compassion2 at right2
    voice audio.taiga2_v_conjunction2c
    t "I never expected Yoshi to be so proud of me like that."

    show keitaro amazed1 at left2
    voice audio.keitaro_v_compliment1b
    k "Well, you deserve it, Taiga! You’ve really been working hard to make yourself better!"

    show taiga compassion3 at right2
    voice audio.taiga2_v_agree4a
    t "Yeah, and I know I’ve said it a lot, but I couldn’t have done it without you. You’ve been by my side the whole way."
    t "Even today, you tagged along with me to help everyone with their activities. "

    show taiga talking3 at right2
    voice audio.taiga_v_conjunction4a1
    t "I honestly thought it would go a lot rougher too – but even Yoichi was willing to interact with me! I thought he’d be much more annoyed with me still, to be honest…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction2b
    k "Haha, that’s Yoichi for you. He usually just plays hard to get, but he’s actually a real softy."

    show taiga laugh1 at right2
    voice audio.taiga2_v_laugh1a
    t "Tell me about it. He’s like a roasted marshmallow… Hahaha!"

    show taiga talking4 at right2
    voice audio.taiga2_v_conjunction2b
    t "Anyway, let’s give this flash drive to Natsumi and the others; they must be waiting for it!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I’m so glad that everyone is opening up to Taiga and giving him a second chance…{/i}"
    k "{i}Camp Buddy has definitely changed a lot since I first enrolled.{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}After returning the flash drive to Natsumi’s group, we continued to volunteer with the other scouts throughout the day.{/i}"
    k "{i}Taiga and I weren’t able to pick an activity to stick with yet, but it was fun trying lots of different things!{/i}"
    k "{i}It was a long day, but I’m glad we made ourselves productive!{/i}"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show taiga3_camp at right2
    show taiga sigh2 at right2
    voice audio.taiga_v_sigh1
    t "Whew… I’m exhausted! Today was super busy, walking around camp and helping everyone."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_agree4a
    k "Haha, yeah, we basically participated in every activity! "

    show taiga thinking2 at right2
    voice audio.taiga2_v_thinking2c
    t "Yeah, too bad we weren’t able to use your camera though. "

    show keitaro talking2 at left2
    voice audio.keitaro_v_compassion10
    k "It’s okay, we managed to make ourselves useful and that’s more important!"

    show taiga talking4 at right2
    voice audio.taiga2_v_agree3b
    t "Haha, right. I guess we can figure out our contribution for the fundraiser tomorrow anyways."

    voice audio.taiga2_v_conjunction2b
    t "Anyway, what do you wanna do now that we have the chance to relax?"

    show keitaro talking3 at left2
    voice audio.keitaro_v_well1
    k "Well, going around the camp got me all sweaty and sticky… especially when we helped Sir Aiden and Hiro in the kitchen…"
    k "I think I might want to take a long bath and relax in bed."

    show taiga laugh1 at right2
    voice audio.taiga2_v_impressed2b
    t "Heh, that sounds awesome… I do love the feel of fresh sheets after a bath. "

    hide keitaro_camp_camera
    hide keitaro talking3
    show keitaro2_camp_camera_blush1 at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_thinking2
    k "W-Well, you could join me if you want. "

    hide taiga3_camp
    hide taiga laugh1
    show taiga2_camp at right2
    show taiga2 playful2 at right2
    voice audio.taiga_v_heh6
    t "Heh, you and your schemes…"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 shy4
    show keitaro_camp_camera_blush1 at left2
    show keitaro panic1 at left2
    voice audio.keitaro_v_question4
    k "W-What! N-No! I just—"

    hide taiga2_camp
    hide taiga2 playful2
    show taiga3_camp at right2
    show taiga talking4 at right2
    voice audio.taiga2_v_compassion3b
    t "It’s fine, I’ll join you. I was thinking of washing up anyway."

    hide keitaro_camp_camera_blush1
    hide keitaro panic1
    show keitaro2_camp_camera_blush1 at left2
    show keitaro2 shy3 at left2
    voice audio.keitaro_v_agree5b
    k "I-I’ll get the towels…!"

    hide keitaro2_camp_camera_blush1
    hide keitaro2 shy3
    with dissolve

    show taiga normal1 at right2
    t "..."

    show taiga compassion2 at right2
    voice audio.taiga_v_sigh2
    t "Still can’t get over how similar you two are… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_bathroom2_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_towel at left2
    show keitaro normal2 at left2
    show taiga3_towel at right2
    show taiga laugh1 at right2
    voice audio.taiga2_v_laugh1a
    t "Hehe, taking a nice shower is something I always look forward to after a long day."
    t "It’s the best time to chill and just zone out, you know? "

    show keitaro awkward2 at left2
    voice audio.keitaro_v_agree4b
    k "Y-Yeah…"

    show taiga talking3 at right2
    voice audio.taiga_v_thinking3a
    t "It’d be much better if we had hot water always, though… I guess that’s the reason we worked so hard today."
    t "But then again it is summer, so cooling down like this feels nice too."

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction3b
    t "Oh well, if this fundraising goes well, I’m sure we’ll have hot water all the time!"

    show taiga3_towel at right
    show taiga smile1 at right
    with move

    hide taiga3_towel
    hide taiga smile1
    show taiga3_naked at right
    show taiga smile1 at right
    with dissolve

    hide keitaro_towel
    hide keitaro awkward2
    show keitaro2_towel at left2
    show keitaro2 awkward1 at left2
    k "..."

    play bgsound shower_low
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene cg taiga3v2_1 with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    k "{i}(I couldn’t help but stare whenever I see Taiga naked like this...){/i}"
    k "{i}(This reminds me of the first time I took a shower with him… I accidentally said something embarrassing…){/i}"
    k "{i}(It’s hard to believe that we’ve done all those naughty things together since then…){/i}"

    show cg taiga3v2_2 with Dissolve(0.25)
    k "{i}(Although it has been a while...){/i}"
    k "{i}(He’s been working really hard the past few days… I wonder if he could use a release…?){/i}"
    k "{i}(Who am I kidding? Even if Taiga has been nicer, there’s no way I could ask him directly for something like ‘that’…){/i}"

    show cg taiga3v2_3 with Dissolve(0.25)
    t "..."

    show cg taiga3v2_4 with Dissolve(0.25)
    voice audio.taiga_vst8_line1
    t "You do realize that I can see you looking at me. "

    voice audio.keitaro_vst8_line1
    k "A-Ah…! "

    voice audio.taiga_vst8_line2
    t "You’re so predictable, Keitaro."

    voice audio.keitaro_vst8_line2
    k "I… I’m sorry, it seems like every time we get into the shower together, I can’t help but stare…"

    voice audio.taiga_vst8_line3
    t "Well, you’re not really very good at hiding it, with your mouth hanging open like that."

    show cg taiga3v2_5 with Dissolve(0.25)
    voice audio.taiga_vst8_line4
    t "Heh.... This isn't anything new, though."

    voice audio.taiga_vst8_line5
    t "You've always been a pervert."

    voice audio.keitaro_vst8_line3
    k "W-Wah, Taiga…!!"

    show cg taiga3v2_6 with Dissolve(0.25)
    voice audio.taiga_vst8_line6
    t "Hahaha! Messing with you is so easy!"

    show cg taiga3v2_7 with Dissolve(0.25)
    voice audio.taiga_vst8_line7
    t "Anyway, I’m ready to soap up now – mind if I turn the water off?"

    voice audio.keitaro_vst8_line4
    k "N-No, go ahead!"

    play sound valve
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    show cg taiga3v2_8 with Dissolve(0.25)
    k "{i}(Oh gosh, seeing Taiga lather up like this, I can hardly resist him…){/i}"
    k "{i}(I wish those were my hands running over his tight muscles...){/i}"
    k "{i}(The steam's faded away too now that the water's off, and I can see his dick clearly... The thin, wispy patch of pubes, and-){/i}"
    k "{i}(GAH! I can’t take it anymore! Maybe he’d let me wash his body if I asked…){/i}"

    show cg taiga3v2_9 with Dissolve(0.25)
    voice audio.keitaro_vst8_line5
    k "S-So, Taiga... D-Do you need me to help scrub you? "

    voice audio.taiga_vst8_line8
    t "Heh, are you sure you just wanna 'scrub' me? "

    voice audio.keitaro_vst8_line6
    k "I-I-"

    voice audio.taiga_vst8_line9
    t "Help yourself, I don’t mind at all."

    show cg taiga3v2_10 with Dissolve(0.25)
    voice audio.taiga_vst8_line10
    t "Hehe, I thought you were going for my back?"

    voice audio.keitaro_vst8_line7
    k "I-I can't help it... The view's so nice from here..."

    voice audio.taiga_vst8_line11
    t "Yeah, it’s much better up close~ Now you can see everything."

    show cg taiga3v2_11 with Dissolve(0.25)
    voice audio.taiga_vst8_line12
    t "But didn’t you come over here to scrub me clean? Or you just gonna stare?"

    voice audio.keitaro_vst8_line8
    k "*gulp*"

    voice audio.taiga_vst8_line13
    t "Come on, where do you wanna clean me first?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Come on, where do you wanna clean me first?{fast}"
        "Your abs.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show cg taiga3v2_12a_1 with Dissolve(0.25)
            voice audio.keitaro_vst8_line9a
            k "R-Right here…"
            k "{i}(Thanks to the suds, my hands were slipping all over the curves of Taiga’s muscles… They’re so firm and tight…){/i}"

            voice audio.taiga_vst8_line14a
            t "Heh… You really like my abs, huh?"

            voice audio.keitaro_vst8_line10a
            k "Y-Yeah… They’re so sexy…"

            voice audio.taiga_vst8_line15a
            t "Why don’t you start scrubbing then? They won’t clean themselves, you know~ "

            show cg taiga3v2_12a_2 with Dissolve(0.25)
            voice audio.keitaro_vst8_line11a
            k "*gulp*"
            k "{i}(I started to massage Taiga’s body, feeling it warm up slowly under my fingers…){/i}"

            show cg taiga3v2_12a_3 with Dissolve(0.25)
            voice audio.taiga_vst8_line16a
            t "Ahh… Yeaahh…"
            k "{i}(Suddenly, Taiga let out a steamy breath, and his sexy moan echoed inside the bathroom.){/i}"
            k "{i}(I could see the pleasure on his face as I continued to touch him…){/i}"

            show cg taiga3v2_12a_4 with Dissolve(0.25)
            voice audio.taiga_vst8_line17a
            t "M-Mfff…"
            k "{i}(Taiga’s voice was slightly stifled while his body kept getting warmer.){/i}"
            k "{i}(I suddenly noticed that his dick had hardened from my touch, standing straight up.){/i}"

            voice audio.keitaro_vst8_line12a
            k "Taiga…"
            k "{i}(With every slight tickle of my fingers, Taiga’s dick twitched… It was so mesmerizing to watch…){/i}"

            show cg taiga3v2_12a_5 with Dissolve(0.25)
            voice audio.keitaro_vst8_line13a
            k "Nnghh…"
            k "{i}(I couldn’t handle it anymore, and my own dick stiffened up, the tip poking against Taiga’s.){/i}"

            voice audio.taiga_vst8_line18a
            t "Hehehe…"
            k "{i}(He laughed playfully as our dicks grazed against each other, almost as if we were sparring.){/i}"
            k "{i}(This is turning me on too much…!){/i}"

            show cg taiga3v2_12a_6 with Dissolve(0.25)
            voice audio.taiga_vst8_line19a
            t "Haha, looks like we’re both in the mood for more, huh?"

            voice audio.keitaro_vst8_line14a
            k "A-Ah… It has been a while since we last did it…"

            voice audio.taiga_vst8_line20a
            t "Wanna catch up on what we missed then?"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg taiga3v2_12a_7 with Dissolve(0.25)
            play sound doorclose
            kta "...!"
        "Your dick.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 2
            show cg taiga3v2_12b_1 with Dissolve(0.25)
            voice audio.keitaro_vst8_line9a
            k "R-Right here…"

            voice audio.taiga_vst8_line14b
            t "Damn, going straight for the prize, huh Keitaro?"
            k "{i}(Taiga’s soft dick is so warm and squishy in my hands… It’s sliding around easily thanks to the suds…){/i}"

            voice audio.taiga_vst8_line15b
            t "Hehe… Feels nice, doesn’t it?"

            voice audio.taiga_vst8_line16b
            t "Go ahead, start rubbing it clean~"

            show cg taiga3v2_12b_2 with Dissolve(0.25)
            voice audio.keitaro_vst8_line11a
            k "*gulp*"
            k "{i}(I began to wrap my fingers around Taiga’s dick, gently pulling on it.){/i}"

            voice audio.taiga_vst8_line17b
            t "Mmff… Make sure you don’t miss any spots, alright?"

            voice audio.keitaro_vst8_line9b
            k "R-Right…"

            show cg taiga3v2_12b_3 with Dissolve(0.25)
            k "{i}(Taiga’s dick responded slightly every time my palm rubbed the crown of his tip.){/i}"

            voice audio.taiga_vst8_line18b
            t "Ahh… Yeaahh… That’s the spot…"
            k "{i}(Taiga let out a steamy breath, and his sexy moan echoed inside the bathroom. ){/i}"
            k "{i}(I could see the pleasure on his face as I continued to touch him…){/i}"

            show cg taiga3v2_12b_4 with Dissolve(0.25)
            voice audio.keitaro_vst8_line10b
            k "W-Whoa, Taiga…!"
            k "{i}(As soon as I released my grip, Taiga’s cock stood straight up, stiff and eager.){/i}"
            k "{i}(I didn’t want to stop pleasuring him, so I grabbed his balls, squeezing them gently as they rolled around my fingers…){/i}"

            voice audio.taiga_vst8_line19b
            t "F-Fuck…"
            k "{i}(With every slight tickle of my fingers, Taiga’s dick twitched… It was so mesmerizing to watch…){/i}"

            show cg taiga3v2_12b_5 with Dissolve(0.25)
            voice audio.keitaro_vst8_line13a
            k "Nnghh…"
            k "{i}(I couldn’t handle it anymore, and my own dick stiffened up, the tip poking against Taiga’s.){/i}"

            voice audio.taiga_vst8_line18a
            t "Hehehe…"
            k "{i}(He laughed playfully as our dicks grazed against each other, almost as if we were sparring.){/i}"
            k "{i}(This is turning me on too much…!){/i}"

            show cg taiga3v2_12b_6 with Dissolve(0.25)
            voice audio.taiga_vst8_line19a
            t "Haha, looks like we’re both in the mood for more, huh?"

            voice audio.keitaro_vst8_line14a
            k "A-Ah… It has been a while since we last did it…"

            voice audio.taiga_vst8_line20b
            t "Well, there’s only one way to fix this problem now."

            voice audio.taiga_vst8_line21b
            t "Come on, turn around and I’ll-"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg taiga3v2_12b_7 with Dissolve(0.25)
            play sound doorclose
            kta "...!"
        "Your chest.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show cg taiga3v2_12c_1 with Dissolve(0.25)
            voice audio.keitaro_vst8_line9a
            k "R-Right here…"

            voice audio.taiga_vst8_line14c
            t "Ooh…"
            k "{i}(I couldn’t help but notice how firm and tight Taiga’s pecs were as my hands slipped over them…){/i}"
            k "{i}(And just between my thumb and fingers were his pink nipples, teasing me to play with them…){/i}"

            voice audio.keitaro_vst8_line9c
            k "I-I’ll start scrubbing you now…"

            show cg taiga3v2_12c_2 with Dissolve(0.25)
            voice audio.taiga_vst8_line15c
            t "K-Kkhh…"
            k "{i}(I began gently massaging Taiga’s chest, causing his body to warm up and shiver…){/i}"
            k "{i}(The more I groped, the harder his nipples became…){/i}"

            show cg taiga3v2_12c_3 with Dissolve(0.25)
            voice audio.taiga_vst8_line16c
            t "A-Aaah…"
            k "{i}(Suddenly, Taiga let out a steamy breath, and his sexy moan echoed inside the bathroom.){/i}"
            k "{i}(I could see the pleasure on his face as I continued to touch him…){/i}"

            show cg taiga3v2_12c_4 with Dissolve(0.25)
            voice audio.keitaro_vst8_line12a
            k "Taiga…"
            k "{i}(Playing with Taiga’s body like this, I couldn’t help but get hard…){/i}"

            voice audio.taiga_vst8_line17c
            t "G-Grrhh…"
            k "{i}(Taiga’s nipples twitched even harder with every caress, and I could feel his body heating up even more…){/i}"

            show cg taiga3v2_12c_5 with Dissolve(0.25)
            voice audio.taiga_vst8_line18c
            t "A-Aghh… Keitaro…"
            k "{i}(Suddenly, Taiga’s dick stiffened up too, its tip poking against mine.){/i}"
            k "{i}(Each time I squeezed his chest, Taiga’s cock twitched with pleasure…){/i}"
            k "{i}(I’m so happy I was finally able to do this with Taiga after just fantasizing about it…){/i}"

            show cg taiga3v2_12c_6 with Dissolve(0.25)
            voice audio.keitaro_vst8_line10c
            k "Y-You’re really turned on now, huh Taiga…?"

            voice audio.taiga_vst8_line19c
            t "O-Of course, you dummy… I-It’s been a few days since the last time we did something like this…"

            voice audio.keitaro_vst8_line11c
            k "I-I hope you don’t mind if we catch up then…?"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg taiga3v2_12c_7 with Dissolve(0.25)
            play sound doorclose
            kta "...!"
        "Your butt.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 2
            show cg taiga3v2_12d_1 with Dissolve(0.25)
            voice audio.keitaro_vst8_line11a
            k "*gulp*"

            voice audio.taiga_vst8_line14d
            t "H-Hngh…! "
            k "{i}(I couldn't help but admire how Taiga's butt was firm yet so soft as my hands slipped over it...){/i}"

            show cg taiga3v2_12d_2 with Dissolve(0.25)
            voice audio.keitaro_vst8_line9d
            k "I-It’s so tight and squishy…"

            voice audio.taiga_vst8_line15d
            t "H-Hey! I-I’m the one in charge here, so-"

            show cg taiga3v2_12d_3 with Dissolve(0.25)
            voice audio.taiga_vst8_line16d
            t "Mngh! "

            voice audio.keitaro_vst8_line10d
            k "Hehe…"
            k "{i}(I began gently massaging Taiga’s cheeks, feeling how warm they were under my palms…){/i}"

            show cg taiga3v2_12d_4 with Dissolve(0.25)
            voice audio.taiga_vst8_line16c
            t "A-Aaah…"
            k "{i}(Taiga let out a steamy breath, and his sexy moan echoed inside the bathroom. ){/i}"
            k "{i}(I could see the pleasure on his face as I continued to touch him…){/i}"

            show cg taiga3v2_12d_5 with Dissolve(0.25)
            voice audio.keitaro_vst8_line12a
            k "Taiga…"
            k "{i}(Playing with Taiga’s body like this, I couldn’t help but get hard…){/i}"

            voice audio.taiga_vst8_line17c
            t "G-Grrhh…"
            k "{i}(Taiga’s body heated up even more as I stretched his cheeks, exposing his hole to the cool bathroom air…){/i}"

            show cg taiga3v2_12d_6 with Dissolve(0.25)
            voice audio.taiga_vst8_line18c
            t "A-Aghh… Keitaro…"
            k "{i}(Suddenly, Taiga’s dick stiffened up too, its tip poking against mine.){/i}"
            k "{i}(Each time I squeezed his butt, Taiga’s cock twitched with pleasure…){/i}"
            k "{i}(I’m so happy I was finally able to do this with Taiga after just fantasizing about it…){/i}"

            show cg taiga3v2_12d_7 with Dissolve(0.25)
            voice audio.keitaro_vst8_line10c
            k "Y-You’re really turned on now, huh Taiga…?"

            voice audio.taiga_vst8_line19c
            t "O-Of course, you dummy… I-It’s been a few days since the last time we did something like this…"

            voice audio.keitaro_vst8_line11c
            k "I-I hope you don’t mind if we catch up then…?"

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg taiga3v2_12d_8 with Dissolve(0.25)
            play sound doorclose
            kta "...!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_bathroom2_sunset with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music foolish_trio loop

    show keitaro_naked_hard_blush2 at right3
    show keitaro surprised1 at right3
    show taiga3_naked_hard_blush2 at left3
    show taiga surprised2 at left3
    voice audio.eduard_v_annoyed5b
    e "Ugh! I can’t believe I got paint all over my hair AND my clothes!! How on earth am I gonna wash this off?!"

    voice audio.lee_v_eduard4
    l "You’re overreacting, Eduard. Based on the chemical composition of the paint splatters, I can clearly tell they’re water-based."
    l "A simple trip to the shower and laundry should solve your dilemma."

    voice audio.eduard_v_agree3a
    e "Ugh. Fine!"

    show taiga surprised1 at left3
    voice audio.taiga_v_rage1
    t "C-Crap! They’re heading over here…!"
    t "Quick hide your junk, wear this!"

    show keitaro panic1 at right3
    voice audio.keitaro_v_panic3
    k "G-Got it…!"

    hide keitaro_naked_hard_blush2
    hide keitaro panic1
    show keitaro_towel_blush1 at right3
    show keitaro awkward1 at right3
    hide taiga3_naked_hard_blush2
    hide taiga surprised1
    show taiga3_towel_blush1 at left3
    show taiga awkward1 at left3
    with dissolve

    show keitaro_towel_blush1 at p5_5
    show keitaro awkward1 at p5_5
    show taiga3_towel_blush1 at p5_4
    show taiga awkward1 at p5_4
    with move

    show lee_camp at p5_1
    show lee surprised3 at p5_1
    show eduard_camp at p5_2
    show eduard annoyed1 at p5_2
    with dissolve

    voice audio.eduard_v_lee4
    e "I told you I only put organi—"

    show eduard talking4 at p5_2
    voice audio.eduard_v_oh1b
    e "O-Oh… "

    show eduard playful6 at p5_2
    voice audio.eduard_v_omg2
    e "Oh, wow…"

    hide taiga3_towel_blush1
    hide taiga awkward1
    show taiga_towel_blush1 at p5_4
    show taiga annoyed2 at p5_4
    voice audio.taiga_v_eduard28
    t "Eduard, how many times do I have to tell you to knock before you come in the bathroom?!"

    show eduard worry1 at p5_2
    voice audio.eduard_v_taiga4
    e "I-I’m sorry, I didn’t realize someone was here…"
    e "Anyway, I have an emergency situation! My hair is all messed up! "

    hide taiga_towel_blush1
    hide taiga annoyed2
    show taiga3_towel_blush1 at p5_4
    show taiga talking1 at p5_4
    voice audio.taiga2_v_agree3c
    t "Yeah, I heard you guys yelling."

    show eduard worry2 at p5_2
    voice audio.eduard_v_scared5
    e "I need to wash my hair immediately before it completely dries! "

    show eduard_camp at p5_3
    show eduard talking4 at p5_3
    with move

    show keitaro panic1 at p5_5
    show taiga surprised2 at p5_4
    voice audio.eduard_v_taiga5
    e "Taiga, would you be a dear and shampoo my hair back to its fabulous state?!"

    show taiga surprised1 at p5_4
    voice audio.taiga_v_surprised4a
    t "G-Gah! "

    show eduard_camp at p5_2
    show eduard talking4 at p5_2
    show taiga3_towel_blush1 at p5_3
    show taiga surprised1 at p5_3
    show lee_camp at p5_4
    show lee angry2 at p5_4
    with move

    voice audio.lee_v_eduard11
    l "N-No fair, Eduard…! You already went first the other time! It’s my turn to get a quality full-body scrub from Taiga!!"

    hide taiga3_towel_blush1
    hide taiga surprised1
    show taiga_towel_blush1 at p5_3
    show taiga panic1 at p5_3
    voice audio.taiga2_v_hey1h
    t "S-Stop sticking so close to me you guys, I-"

    hide taiga_towel_blush1
    hide taiga panic1
    show taiga3_naked_hard_blush2 at p5_3
    show taiga panic5 at p5_3
    hide keitaro_towel_blush1
    hide keitaro awkward1
    show keitaro_towel_blush2 at p5_5
    show keitaro surprised2 at p5_5
    show lee surprised1 at p5_4
    show eduard surprised1 at p5_2
    k "...!!!" with vpunch

    show taiga panic4 at p5_3
    voice audio.taiga_v_thefuck1
    t "F-Fuck..!! I’m outta here!!!"

    hide taiga3_naked_hard_blush2
    hide taiga panic4
    with moveoutleft

    show keitaro awkward2 at p5_5
    voice audio.keitaro_v_aah1
    k "I, uh… gotta go too, I guess…?"

    hide keitaro_towel_blush2
    hide keitaro awkard2
    with moveoutleft

    show eduard_camp at left2
    show eduard surprised2 at left2
    show lee_camp at right2
    show lee panic1 at right2
    with move

    e "..."
    l "..."

    show lee awkward1 at right2
    voice audio.lee_v_eduard9
    l "E-Ed… Did you see that too…?"

    show eduard surprised4 at left2
    voice audio.eduard_v_omg1
    e "I’m shook…. I’m deceased… "

    show lee surprised3 at right2
    voice audio.lee_v_thinking1
    l "By split-second visual estimation, it stood at about five and a half inches from base to tip…"

    show eduard laugh1 at left2
    voice audio.eduard_v_hashtag2c
    e "My eyes are so hashtag blessed…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show keitaro2_sleep_blush1 at left2
    show keitaro2 normal1 at left2
    show taiga3_sleep_blush1 at right2
    show taiga shy3 at right2
    voice audio.taiga_v_rage1
    t "Fuuuucck…. That was so embarrassing…"

    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_well2
    k "W-Well… I don’t think they saw it completely."

    show taiga worry3 at right2
    voice audio.taiga2_v_disagree2b
    t "They totally did. Didn’t you see that stupid look on their faces?"

    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_taiga6
    k "I-It’s not like they haven’t seen you naked before, right? You’ve been taking showers with them lately!"

    hide taiga3_sleep_blush1
    hide taiga worry3
    show taiga_sleep_blush1 at right2
    show taiga annoyed4 at right2
    voice audio.taiga_v_dummy1
    t "Yeah, they’ve seen my dick but not when it’s hard, you dummy!"

    show keitaro_sweat2 at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_oh1
    k "O-Oh…"

    show keitaro2 playful1 at left2
    voice audio.keitaro_v_scheming1a
    k "Well… If it makes you feel any better, it’s no wonder they liked it. It’s so sexy~"

    show taiga surprised1 at right2
    voice audio.taiga_v_wtf1
    t "GAH! What the fuck, Keitaro?! No way I’m letting everyone at camp see my fucking boner!"

    show keitaro2 playful2 at left2
    voice audio.keitaro_v_laugh4
    k "A-Ah, right…. Of course, hehe."

    show keitaro2 sad1 at left2
    voice audio.keitaro_v_thinking4a
    k "It’s too bad we didn’t get to finish though, huh?"

    hide taiga_sleep_blush1
    hide taiga surprised1
    show taiga2_sleep_blush1 at right2
    show taiga2 talking2 at right2
    voice audio.taiga2_v_agree3d
    t "Yeah. Talk about cockblocking."

    hide keitaro_sweat2
    hide keitaro2_sleep_blush1
    hide keitaro2 sad1
    show keitaro_sleep at left2
    show keitaro compassion1 at left2
    voice audio.keitaro_v_compassion9
    k "On the bright side, at least I got to spend the entire day with you, Taiga!"

    hide taiga2_sleep_blush1
    hide taiga2 talking2
    show taiga3_sleep at right2
    show taiga talking4 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah, it’s been a while since I’ve had this much fun."

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking5a
    k "It does make me wonder though, what did you usually do for fun before?"

    show taiga talking1 at right2
    voice audio.taiga2_v_conjunction3a
    t "You saw what I was up to the moment you joined camp. "
    t "All I ever did was scheme and try to make you miserable, tricking myself into thinking it was fun. And you know how that turned out."

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_agree4a
    k "R-Right… "

    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction2b
    t "Although, watching Eduard and Lee goof around was kinda entertaining sometimes."

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_v_conjunction2a
    k "Haha, well I meant before things went downhill. I never really had the chance to ask what exactly your interests are."

    show taiga compassion2 at right2
    voice audio.taiga_v_conjunction4a2
    t "Oh, uh… well, I may pretend not to, but I do enjoy the activities that the scoutmasters prepare for us."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "That makes sense, I never saw you skip or turn down an activity… no matter how embarrassing it was."

    show taiga thinking1 at right2
    voice audio.taiga_v_thinking3a
    t "I guess getting involved with the other campers and seeing who can complete their activities the best really brings out my competitive side, too."
    t "Especially before, when there were more people to hang out with… That was a lot of fun."

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at left2
    show keitaro2 awkward1 at left2
    k "{i}(Even though we’ve talked about it before, Taiga’s mood still shifts every time he thinks about his past.){/i}"
    k "{i}(I wonder if this is the right moment to ask about… him…?){/i}"

    show taiga thinking1 at right2
    t "..."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_taiga3
    k "U-Uh, Taiga…?"

    show taiga confused1 at right2
    voice audio.taiga2_v_confused1a
    t "Yeah?"

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I hope you don’t mind me asking but—"

    show keitaro2_sleep at p4_1
    show keitaro2 normal2 at p4_1
    show taiga3_sleep at p4_2
    show taiga normal1 at p4_2
    with move

    show eduard_sleep at p4_3
    show eduard annoyed1 at p4_3
    show lee_camp_wet at p4_4
    show lee normal2 at p4_4
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 normal2
    show keitaro_sleep at p4_1
    show keitaro surprised1 at p4_1
    voice audio.eduard_v_annoyed5b
    e "UGHH! That was a nightmare!!! I’m never gonna touch paint again!"

    hide taiga3_sleep
    hide taiga normal1
    show taiga2_sleep at p4_2
    show taiga2 annoyed4 at p4_2
    voice audio.taiga2_v_annoyed1c
    t "Sheesh… You two sure know how to make an entrance, huh?"

    show eduard laugh1 at p4_3
    voice audio.eduard_v_laugh2
    e "Ahehe, sorry about not knocking a while ago again, Taiga!"

    hide taiga2_sleep
    hide taiga2 annoyed4
    show taiga3_sleep at p4_2
    show taiga compassion2 at p4_2
    voice audio.taiga2_v_compassion2b
    t "It’s alright, we were finished there anyway."

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at p4_1
    show keitaro2 awkward1 at p4_1
    show taiga awkward2 at p4_2
    show eduard playful1 at p4_3
    voice audio.eduard_v_agree5b
    e "Okay great, for a second I thought we interrupted something."

    show keitaro_sweat2 at p4_1
    show taiga_sweat1 at p4_2
    show lee talking2 at p4_4
    voice audio.lee_v_agree1c
    l "I-Indeed, the alluring image from a while ago still burns in my deepest consciousness. "

    hide taiga3_sleep
    hide taiga awkward2
    hide keitaro_sweat2
    hide taiga_sweat1
    show taiga_sleep_blush1 at p4_2
    show taiga annoyed2 at p4_2
    voice audio.taiga_v_disagree2
    t "S-Shut it, Lee!! "
    t "And why the hell are you soaking wet in your clothes?"

    show lee surprised1 at p4_4
    voice audio.lee_v_surprised1c
    l "I-It’s Eduard’s fault! He was making me wash his hair until every speck of paint had dispersed!"

    show eduard angry2 at p4_3
    voice audio.eduard_v_lee4
    e "Don’t be such a drama queen, Lee! "

    show lee surprised2 at p4_4
    voice audio.lee_v_surprised4b
    l "W-What?! Now I’m the drama queen?!"

    hide taiga_sleep_blush1
    hide taiga annoyed2
    show taiga_sleep at p4_2
    show taiga annoyed1 at p4_2
    voice audio.taiga_v_edlee5
    t "Come on, Eduard. Help Lee change into something dry or else I’ll make you take care of him if he gets sick."

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_annoyed3
    e "EW! I am NEVER going to be a nurse again for this snotty booger machine!"

    show lee angry2 at p4_4
    voice audio.lee_v_angry3b
    l "Hey! Mucus secretion is a completely normal bodily response to the common cold!"

    show eduard angry5 at p4_3
    voice audio.eduard_v_agree3a
    e "Yeah, yeah! Back to the bathroom, we go."

    hide eduard_sleep
    hide eduard angry5
    hide lee_camp_wet
    hide lee angry2
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 awkward1 at left2
    show taiga_sleep at right2
    show taiga talking2 at right2
    with move

    hide taiga_sleep
    hide taiga talking2
    show taiga2_sleep at right2
    show taiga2 worry1 at right2
    voice audio.taiga2_v_apology1b
    t "S-Sorry about those two… What were you saying again?"

    hide keitaro2_sleep
    hide keitaro2 awkward1
    show keitaro_sleep at left2
    show keitaro laugh2 at left2
    show keitaro_sweat1 at left2
    voice audio.keitaro_v_laugh6
    k "Haha! It’s nothing… I was gonna ask if you wanted to call it a night~"

    hide taiga2_sleep
    hide taiga2 worry1
    show taiga3_sleep at right2
    show taiga talking4 at right2
    voice audio.taiga2_v_rush2c
    t "Ahh, yeah! Those sheets are calling my name! Come on, let’s get comfy~"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5e
    k "R-Right!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}There never seems to be a good chance for me to ask Taiga about Kieran…. Who he was, and what he did…{/i}"
    k "{i}Even now, I stopped myself from bringing it up… I’m afraid it would just cause stress with Taiga and I when things are going so well… {/i}"
    k "{i}Maybe eventually I’ll learn the truth…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day21_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
