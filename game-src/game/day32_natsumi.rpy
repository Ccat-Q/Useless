label day32_natsumi:
    $ day = timeline_day32
    $ day_num = "Day 32"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show naoto_camp at center
    show naoto talking1 at center
    voice audio.naoto_v_greeting4a
    na "Hey, guys! Wakey wakey! The scoutmasters ordered me to wake everyone up for a morning ceremony! "

    show naoto_camp at p6_1
    show naoto normal1 at p6_1
    with move

    show keitaro2_sleep at p6_2
    show keitaro2 tired1 at p6_2
    show natsumi2_sleep at p6_3
    show natsumi2 confused1 at p6_3
    show hiro_sleep at p6_4
    show hiro normal1 at p6_4
    show yoichi2_sleep at p6_5
    show yoichi2 tired1 at p6_5
    show hunter_sleep at p6_6
    show hunter normal1 at p6_6
    with dissolve

    voice audio.keitaro_v_mnn1a
    k "Hnn…"

    show natsumi2 confused2 at p6_3
    voice audio.natsumi_v_question3b
    n "A… morning ceremony…?"

    show yoichi2 annoyed3 at p6_5
    voice audio.yoichi_v_apology2
    yi "What are those dorks up to this time?"

    show hiro surprised1 at p6_4
    voice audio.hiro_v_surprised1a
    hi "Ooh! What if it’s a party?!"

    show hunter talking1 at p6_6
    voice audio.hunter_v_hiro1
    hu "We just had a party the other day, Hiro…"

    show naoto laugh1 at p6_1
    voice audio.naoto_v_laugh2a
    na "Haha! Well, why don’t you guys get ready for the assembly now? Don’t want to keep the scoutmasters waiting, after all~"

    hide natsumi2_sleep
    hide natsumi2 confused2
    show natsumi_sleep at p6_3
    show natsumi talking4 at p6_3
    voice audio.natsumi_v_agree5a
    n "Sure, Naoto. We’ll be there right away."

    hide naoto_camp
    hide naoto laugh2
    with dissolve

    show keitaro2_sleep at p5_1
    show keitaro2 tired1 at p5_1
    show natsumi_sleep at p5_2
    show natsumi talking4 at p5_2
    show hiro_sleep at p5_3
    show hiro normal1 at p5_3
    show yoichi2_sleep at p5_4
    show yoichi2 tired1 at p5_4
    show hunter_sleep at p5_5
    show hunter normal1 at p5_5
    with move

    hide natsumi_sleep
    hide natsumi talking4
    show natsumi2_sleep at p5_2
    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_thinking3a
    n "Hmm… It’s been a while since we had a morning ceremony like this…"

    show hiro confused1 at p5_3
    voice audio.hiro_v_question3
    hi "What’s a morning ceremony anyway?"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_5
    show hunter2 talking2 at p5_5
    voice audio.hunter_v_conjunction4a1
    hu "If I remember correctly, the last time we had one was in the first week… when Ms. Yuri was introduced to everyone."

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p5_2
    show natsumi talking1 at p5_2
    voice audio.natsumi_v_agree3a
    n "Yes, that’s right, Hunter. Morning ceremonies are usually for important announcements regarding the camp."

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at p5_2
    show natsumi2 talking2 at p5_2
    voice audio.natsumi_v_but4
    n "But I wonder what it could be about this time. "

    hide hiro_sleep
    hide hiro confused1
    show hiro2_sleep at p5_3
    show hiro2 confused1 at p5_3
    voice audio.hiro_v_thinking1
    hi "Maybe it has something to do with the next term? I mean, this camp term’s almost over, after all…"

    hide keitaro2_sleep
    hide keitaro2 tired1
    show keitaro_sleep at p5_1
    show keitaro smile2 at p5_1
    voice audio.keitaro_v_laugh4
    k "It almost feels like it was just yesterday when Hiro and I were introduced to Natsumi, and he gave us a tour of the camp."

    hide hunter2_sleep
    hide hunter2 talking2
    show hunter_sleep at p5_5
    show hunter laugh1 at p5_5
    voice audio.hunter_v_laugh2
    hu "It’s really nice to see just how much we all grew together as friends."

    show yoichi2 annoyed4 at p5_4
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, you guys are gonna make me barf…"

    hide hiro2_sleep
    hide hiro2 confused1
    show hiro_sleep at p5_3
    show hiro angry2 at p5_3
    voice audio.hiro_v_rush4
    hi "Oh, come on! We all know you had an awesome time with us, Wolfboy!"

    hide yoichi2_sleep
    hide yoichi2 annoyed4
    show yoichi_sleep at p5_4
    show yoichi talking1 at p5_4
    voice audio.yoichi_v_whatever3
    yi "Whatever, Torch-head!"

    hide natsumi2_sleep
    hide natsumi2 talking2
    show natsumi_sleep at p5_2
    show natsumi talking2 at p5_2
    voice audio.natsumi_v_rush3
    n "We should get ready, guys. Everyone’s probably at the camp grounds by now."

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_oh3
    k "Oh, that’s right! Let’s prepare now!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show yoichi_camp at p10_1a
    show yoichi normal1 at p10_1a
    show hiro_camp at p10_2a
    show hiro normal1 at p10_2a
    show hunter_camp at p10_3a
    show hunter normal1 at p10_3a
    show natsumi_camp at p10_4a
    show natsumi normal2 at p10_4a
    show keitaro_camp at p10_5a
    show keitaro normal1 at p10_5a
    show taiga3_camp at p10_6a
    show taiga talking5 at p10_6a
    show eduard_camp at p10_7a
    show eduard normal1 at p10_7a
    show lee_camp at p10_8a
    show lee normal1 at p10_8a
    show seto_camp at p10_9a
    show seto normal1 at p10_9a
    show felix_camp at p10_10a
    show felix normal1 at p10_10a
    voice audio.taiga2_v_greeting1a
    t "Hey, guys! "

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_greeting5a
    k "Oh, good morning, Taiga~"

    show taiga talking1 at p10_6a
    voice audio.taiga2_v_thinking1a
    t "Looks like everyone’s really out here, huh?"

    show seto confused1 at p10_9a
    voice audio.seto_v_thinking3a
    s "You guys got any idea what’s up this morning?"

    show natsumi talking2 at p10_4a
    voice audio.natsumi_v_unsure1
    n "We were told this was for a morning ceremony."

    show eduard talking1 at p10_7a
    voice audio.eduard_v_oh1a
    e "Ooh~ I remember the one we had on the first day!"

    show lee talking1 at p10_8a
    voice audio.lee_v_idea2
    l "Perhaps the purpose of this particular one is to declare the incoming conclusion of this camp term."

    show taiga sigh3 at p10_6a
    voice audio.taiga_v_sigh1
    t "Man, can you believe we’ve only got a few days left here? "
    t "I never thought I’d finish the term with so many friends like you guys!"

    show eduard sigh1 at p10_7a
    voice audio.eduard_v_sigh2
    e "*sigh* There he goes again, with that “so many friends” schtick."

    show taiga laugh1 at p10_6a
    voice audio.taiga2_v_laugh1b
    t "Haha! Give me a break, you guys! I finally feel like I actually belong in camp this year!"

    show lee talking3 at p10_8a
    voice audio.lee_v_apology2
    l "Please don’t mind Taiga. He’s just in shock about the extraordinary series of events lately."

    show keitaro laugh2 at p10_5a
    voice audio.keitaro_v_laugh1
    k "Haha, it’s alright, you guys! I’m really glad everything turned out well for us in the end!"

    show lee thinking2 at p10_8a
    voice audio.lee_v_thinking2a
    l "I suppose the fundraising went well enough, however… The camp will, in all likelihood, prosper for years to come."

    show eduard talking2 at p10_7a
    voice audio.eduard_v_thinking1c
    e "Although, we still don’t know what this whole announcement is all about. Wonder if it’s got something to do with us totally werking it in the campaign."

    show hunter talking2 at p10_3a
    voice audio.hunter_v_conjunction2c
    hu "We were actually thinking about that as well… Mr. Naoto went to our cabin earlier asking us to gather here."

    show lee thinking2 at p10_8a
    voice audio.lee_v_gratitude6
    l "Speaking of Naoto, Seto and I would really like to extend our gratitude to thank him by the way! He has been quite the addition to our fundraising activities! "

    show seto laugh1 at p10_9a
    voice audio.seto_v_agree3b
    s "Yeah, Naoto’s a real lifesaver, huh?"

    show felix sad2 at p10_10a
    voice audio.felix_v_sad2
    f "It’s a shame that he’s only here as a volunteer. He would be able to help the camp a lot more."

    show eduard talking3 at p10_7a
    voice audio.eduard_v_agree2a
    e "I agree. I’d sure love to get to know the guy a little better~"

    show eduard laugh1 at p10_7a
    voice audio.eduard_v_laugh2
    e "That gorgeous hunk actually passed by our cabin earlier too! Now, that’s something I want to wake up to every day~ "

    show lee talking2 at p10_8a
    voice audio.lee_v_eduard4
    l "Eduard, kindly refrain from being so head over heels for Naoto in front of his younger sibling. It’s quite embarrassing. "

    show eduard confused1 at p10_7a
    voice audio.eduard_v_confused2
    e "Why? I mean, it’s a compliment to the blueberry too! Gorgeous runs in the family! "

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p10_4a
    show natsumi2 confused1 at p10_4a
    voice audio.natsumi_v_thinking2a
    n "Do you guys really like my brother that much…?"

    show taiga laugh2 at p10_6a
    voice audio.taiga2_v_laugh1c
    t "Haha! Of course! Naoto is pretty popular by now! "

    hide taiga3_camp
    hide taiga laugh2
    show taiga2_camp at p10_6a
    show taiga2 thinking1 at p10_6a
    voice audio.taiga2_v_conjunction1a
    t "Actually, we had a little talk yesterday while you guys were busy sorting out letters and stuff."

    show taiga2 thinking5 at p10_6a
    t "I told him about everything that happened between me and Keitaro! I expected him to be a little shocked, but he was actually really cool about it. "

    show taiga2 grin1 at p10_6a
    voice audio.taiga2_v_impressed2c
    t "He told me that kind of thing happens, and the things I do now are what matter. It was really helpful! You have such an awesome brother, Natsumi!"

    show natsumi2 awkward1 at p10_4a
    voice audio.natsumi_v_surprised4b
    n "A-Ah…"

    show keitaro talking1 at p10_5a
    voice audio.keitaro_v_oh3
    k "O-Oh, guys! The scoutmasters are here! It looks like they’re ready to make the announcement."

    hide hiro_camp
    hide hiro normal1
    hide yoichi_camp
    hide yoichi normal1
    hide hunter_camp
    hide hunter talking2
    hide natsumi2_camp
    hide natsumi2 panic2
    hide keitaro_camp
    hide keitaro talking1
    hide taiga2_camp
    hide taiga2 thinking5
    hide eduard_camp
    hide eduard confused1
    hide lee_camp
    hide lee talking2
    hide seto_camp
    hide seto talking2
    hide felix_camp
    hide felix sad2
    with dissolve

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    show goro_camp at p4_3
    show goro normal1 at p4_3
    show yuri_camp at p4_4
    show yuri normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_goodmorning1c2
    yo "Hello! And good morning, everyone! Thank you so much for taking the time to assemble this morning."
    yo "And all on time too! You guys have really grown since your first days here! "
    yo "It makes me so proud to see all of you believing in our cause and becoming better scouts for the sake of the ca—"

    show yuri talking2 at p4_4
    voice audio.yuri_v_yoshinori1
    yu "Ehem, Yoshinori. You’re getting a little sidetracked again~"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p4_2
    show yoshinori2 talking2 at p4_2
    voice audio.yoshinori_v_request2
    yo "We, your scoutmasters, have gathered here today to deliver the status of our camp to you, our scouts, with full transparency!"
    yo "As mentioned at our party the other day, the fundraising campaign was a complete success thanks to everyone’s hardwork."
    yo "Evidence of our success has been overwhelming the camp mailbox and website as some of you might know."

    show yoshinori2 laugh1 at p4_2
    voice audio.yoshinori_v_celebrate1
    yo "Pre-registration forms, inquiries, and even some fan mail has been swarming us left and right! I’m proud to say that Camp buddy will only continue to prosper from here on! "

    show goro confused1 at p4_3
    voice audio.goro_v_thinking2a
    g "But while you all have my gratitude for this outstanding work, this is not the reason we have asked you to gather this morning."
    g "We will be expecting many more campers for the next term, which also means a corresponding amount of preparation on our part."

    show goro talking2 at p4_3
    voice audio.goro_v_conjunction2a
    g "We scoutmasters are already searching for any business partners and potential sponsorships to prepare for the incoming term! "
    g "Accommodating all our new campers will be our number one priority!"

    show goro talking3 at p4_3
    voice audio.goro_v_conjunction3b
    g "I am also giving out an open invitation to all of you, who have made this all possible, to come back and attend next term. "
    g "I will assure to you that the Camp Buddy that you know now will be a new and improved compound by the next term! "

    show goro talking3 at p4_3

    g "We will be improving our facilities, amenities, and of course, implementing a brand new range of activities for you all to participate in! "

    hide yoshinori2_camp
    hide yoshinori2 laugh1
    show yoshinori_camp at p4_2
    show yoshinori talking2 at p4_2
    voice audio.Yoshinori_v_conjunction1b
    yo "And we know you all might be wondering how we will be managing the much busier Camp Buddy by then, but don’t worry!"

    show yoshinori grin1 at p4_2
    yo "We already have plans in motion to increase our workforce! And we’ll begin by welcoming none other than Aiden Flynn as one of our new official scoutmasters!"

    show aiden laugh2 at p4_1
    voice audio.aiden_v_laugh2
    a "It’s an honor, you guys!"

    show yoshinori talking3 at p4_2
    voice audio.yoshinori_v_conjunction4a
    yo "As you may know, Aiden has been our all-around helper the past few years~ But starting next term, he will be working with us full-time! "
    yo "Based on his track record, as well as his unwavering passion to serve the camp, we have all decided that he is more than qualified for this position."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_laugh2
    yo "You may all address him as Scoutmaster Aiden from now on!"

    hide aiden_camp
    hide aiden laugh2
    hide yoshinori_camp
    hide yoshinori talking1
    hide goro_camp
    hide goro talking3
    hide yuri_camp
    hide yuri talking2
    with dissolve

    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show hunter_camp at p5_3
    show hunter smile1 at p5_3
    show natsumi_camp at p5_4
    show natsumi amazed1 at p5_4
    show keitaro_camp at p5_5
    show keitaro normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_impressed2
    n "Oh, wow, I can’t believe they finally promoted Sir Aiden to scoutmaster after so long!"

    show hiro laugh1 at p5_2
    voice audio.hiro_v_laugh2
    hi "Haha, well it’s about time! "

    show yoichi2 annoyed1 at p5_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. What’s the difference? He’s pretty much been one this whole time."

    show hiro laugh2 at p5_2
    voice audio.hiro_v_conjunction2d
    hi "Well he did say he was just a helper back when he introduced himself to me and Keitaro."

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_oh3
    k "Oh, I remember that! That was when I accidentally made him trip onto Scoutmaster Yoshi!"

    show hunter talking1 at p5_3
    voice audio.hunter_v_conjunction2a
    hu "Honestly, everyone probably already respects Sir Aiden like a scoutmaster. This just makes it official for him! "

    show natsumi talking1 at p5_4
    voice audio.natsumi_v_agree3a
    n "That’s true. Sir Aiden’s always been one of the reasons I work so hard as well! I guess this isn’t any big surprise, haha!"

    show yoichi2 annoyed4 at p5_1
    voice audio.yoichi_v_annoyed5b2
    yi "Ugh, I knew this whole thing was gonna be boring. Please tell me that’s everything these lame-os have to say."

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p5_3
    show hunter2 talking2 at p5_3
    voice audio.hunter_v_conjunction4d2
    hu "Well, they did give us an open invitation to come back to the camp next term, Yoichi. Isn’t that pretty special?"

    show yoichi2 talking1 at p5_1
    voice audio.yoichi_v_disagree3
    yi "Twinkerbell, you have no idea how wrong you are."

    show keitaro thinking2 at p5_5
    voice audio.keitaro_v_thinking5a
    k "The ceremony was probably just to be clear with all of us scouts about what to expect for the next term!"

    hide yoichi2_camp
    hide yoichi2 talking1
    hide hiro_camp
    hide hiro laugh2
    hide hunter2_camp
    hide hunter2 talking2
    hide natsumi_camp
    hide natsumi talking1
    hide keitaro_camp
    hide keitaro thinking2
    with dissolve

    show aiden_camp at p4_1
    show aiden normal1 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori talking1 at p4_2
    show goro_camp at p4_3
    show goro normal1 at p4_3
    show yuri_camp at p4_4
    show yuri normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_campers1a
    yo "But that’s not all, campers. We also have one more addition to make to Camp Buddy’s official roster of staff!"
    yo "His selflessness, diligence, and outstanding work ethic were essential to this fundraising campaign’s success! "

    show yoshinori laugh1 at p4_2
    voice audio.yoshinori_v_laugh2
    yo "Working so hard without expecting anything in return throughout the campaign, he is undeniably a pillar of all Camp Buddy’s activities."

    show yoshinori talking1 at p4_2

    yo "We would like to officially announce that starting next term, Mr. Naoto Hamasaki will be joining Camp Buddy as an official scoutmaster!"

    show aiden_camp at p5_1
    show aiden normal1 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori talking1 at p5_2
    show goro_camp at p5_4
    show goro normal1 at p5_4
    show yuri_camp at p5_5
    show yuri normal1 at p5_5
    with move

    show naoto_camp2 at p5_3
    show naoto normal1 at p5_3
    with dissolve

    voice audio.yoshinori_v_aimforbest1
    yo "Naoto here has exemplified all of Camp Buddy’s ideals and vision from the moment he was recruited as a volunteer for the campaign. "

    show yoshinori laugh1 at p5_2
    voice audio.yoshinori_v_laugh2
    yo "And we’re glad to have him as a permanent addition to our official staff!"

    hide aiden_camp
    hide aiden normal1
    hide yoshinori_camp
    hide yoshinori laugh1
    hide naoto_camp2
    hide naoto normal1
    hide goro_camp
    hide goro normal1
    hide yuri_camp
    hide yuri normal1
    with dissolve

    show natsumi2_camp at left2
    show natsumi2 panic2 at left2
    show keitaro_camp at right2
    show keitaro worry2 at right2
    with dissolve

    voice audio.natsumi_v_question3a
    n "W-What?! My brother?! B-But I thought…."

    hide natsumi2_camp
    hide natsumi2 panic2
    hide keitaro_camp
    hide keitaro worry2
    with dissolve

    show aiden_camp at p5_1
    show aiden normal1 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori talking1 at p5_2
    show naoto_camp2 at p5_3
    show naoto normal1 at p5_3
    show goro_camp at p5_4
    show goro normal1 at p5_4
    show yuri_camp at p5_5
    show yuri normal1 at p5_5
    with dissolve

    voice audio.yoshinori_v_gratitude2
    yo "It’s a pleasure to have you, Naoto! We’ve put a lot of thought into your recruitment! "

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p5_1
    show aiden2 relief2 at p5_1
    voice audio.aiden_v_relief1
    a "Whew! Finally, got a new guy to help us out!"

    show yuri laugh2 at p5_5
    voice audio.yuri_v_giggle2
    yu "Ahh~ What an amazing addition to the camp’s list of hunky, model scoutmasters!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_gratitude2a
    na "Thank you so much for having me! I’ll make sure not to let everyone down!"

    show goro talking2 at p5_4
    voice audio.goro_v_impressed2a
    g "Good! Then can we expect you to undertake your new duties as soon as the next term starts?"

    show naoto talking2 at p5_3
    voice audio.naoto_v_confident1b1
    na "If I may sir, I want you all to be confident that I'm the right guy for the job. So, I'll be acting as an official scoutmaster starting now, all the way through to the next term."

    hide goro_camp
    hide goro talking2
    show goro2_camp at p5_4
    show goro2 laugh1 at p5_4
    voice audio.goro_v_expectation3
    g "Haha! Well spoken! I’m looking forward to seeing you continue your fruitful efforts here at Camp Buddy."
    g "At the end of this term, you can all expect even more new scoutmasters added to Camp Buddy’s staff in order to facilitate the changes for next year as well."

    hide goro2_camp
    hide goro2 laugh1
    show goro_camp at p5_4
    show goro talking2 at p5_4
    voice audio.goro_v_gratitude3
    g "This should conclude our morning ceremony! Thank you all for attending!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at p5_4
    show goro2 talking6 at p5_4
    voice audio.goro_v_goodbye1a
    g "You’re all dismissed!"

    hide aiden2_camp
    hide aiden2 relief2
    hide yoshinori_camp
    hide yoshinori talking1
    hide naoto_camp2
    hide naoto talking2
    hide goro2_camp
    hide goro2 talking6
    hide yuri_camp
    hide yuri laugh2
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show yoichi_camp at p5_1
    show yoichi playful1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show hunter_camp at p5_3
    show hunter smile1 at p5_3
    show natsumi2_camp at p5_4
    show natsumi2 sad1 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 worry2 at p5_5
    with dissolve

    voice audio.yoichi_v_hah1
    yi "Hah! I totally saw that coming! They didn’t need to get us all gathered out here just to tell the obvious."

    show hiro laugh2 at p5_2
    voice audio.hiro_v_laugh1
    hi "Haha, I get what you mean, Wolfboy! I knew it wouldn't be long before they actually took Naoto in as a scoutmaster!"

    show hunter smile1 at p5_3

    hu "Yeah, it’s amazing just how much he helped us all here at camp in such a short time."
    n "..."

    show hiro laugh1 at p5_2
    voice audio.hiro_v_natsumi5
    hi "You must be excited, Natsumi~! It's really cool, having your big brother as one of our scoutmasters!"

    show hunter talking1 at p5_3
    voice audio.hunter_v_agree4c1
    hu "Oh, yeah! But Natsumi has plans of being one next term too! They’ll both be scoutmasters then!"

    show yoichi playful3 at p5_1
    voice audio.yoichi_v_hah2
    yi "Hah! Don’t lead him on, Twinkerbell. He’s probably really jealous that his big bro made it first right now!"

    show natsumi2 sad2 at p5_4
    voice audio.natsumi_v_i1
    n "I have to go…"

    play music spring_bunny loop
    hide natsumi2_camp
    hide natsumi2 sad2
    with dissolve

    show yoichi_camp at p4_1
    show yoichi playful1 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show hunter_camp at p4_3
    show hunter smile1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    with move

    voice audio.keitaro_v_natsumi2
    k "N-Natsumi, wait!"

    show hiro confused2 at p4_2
    voice audio.hiro_v_question2
    hi "Huh? What’s wrong with him?"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p4_1
    show yoichi2 annoyed3 at p4_1
    voice audio.yoichi_v_annoyed2
    yi "Psh. He probably just needed to go to the bathroom."

    hide hunter_camp
    hide hunter talking1
    show hunter2_camp at p4_3
    show hunter2 confused2 at p4_3
    voice audio.hunter_v_unsure5
    hu "Are you guys sure…?"

    show yoichi2_camp at p5_1
    show yoichi2 normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show hunter2_camp at p5_4
    show hunter2 worry1 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 worry1 at p5_5
    with move

    show naoto_camp2 at p5_3
    show naoto talking1 at p5_3
    with dissolve

    voice audio.naoto_v_greeting1b
    na "Hey there, guys~! "

    show hiro talking1 at p5_2
    voice audio.hiro_v_compliment1a
    hi "Hey, Naoto! Congrats on being our new scoutmaster! "

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at p5_1
    show yoichi laugh2 at p5_1
    voice audio.yoichi_v_happy2
    yi "Haha! Finally, a scoutmaster who isn’t totally lame!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_gratitude2a
    na "Aww, thank you guys!"

    show naoto thinking1 at p5_3
    voice audio.naoto_v_thinking1b
    na "Where’s my li’l bro, anyway? Was he here for the announcement?"

    show keitaro2 awkward2 at p5_5
    voice audio.keitaro_v_aah2
    k "Ah… he was, but I don’t exactly know where he went just now, Naoto. I was gonna go after him, though."

    show naoto talking2 at p5_3
    voice audio.naoto_v_compassion3a1
    na "Oh, no worries~ I can look for him instead, Keitaro! "

    show naoto smile1 at p5_3
    na "I just wanted to thank him for inviting me to this place to meet all you guys and helping me get this opportunity!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_gratitude2a
    na "Thanks again for the support, guys! Next year, I’ll do my best to make sure we all have a great time too!"

    hide naoto_camp2
    hide naoto talking1
    with dissolve

    show yoichi_camp at p4_1
    show yoichi normal1 at p4_1
    show hiro_camp at p4_2
    show hiro normal1 at p4_2
    show hunter2_camp at p4_3
    show hunter2 worry1 at p4_3
    show keitaro2_camp at p4_4
    show keitaro2 worry1 at p4_4
    with move

    voice audio.keitaro_v_wait2
    k "N-Naoto! Wait! I’m not sure that’s a good idea!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_1
    show yoichi2 angry1 at p4_1
    voice audio.yoichi_v_hey1
    yi "Hey! The hell’s wrong with you? Why are you getting all panicky for some reason?"

    show keitaro2 shy1 at p4_4
    voice audio.keitaro_v_thinking1
    k "It’s a really long story, guys… but I just can’t let Naoto and Natsumi see each other right now…!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p4_2
    show hiro2 confused1 at p4_2
    voice audio.hiro_v_worry1
    hi "What’s the big deal? Naoto just wants to give Natsumi a little thank you. "

    show hunter2 worry2 at p4_3
    voice audio.hunter_v_keitaro2
    hu "I… I’m getting worried. Keitaro, what’s going on?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "I… I’m getting worried. Keitaro, what’s going on?{fast}"
        "Natsumi is upset about his brother.":
            $ working = True
            $ score_natsumi -= 2
            show keitaro2 talking2 at p4_4
            voice audio.keitaro_v_guys1d
            k "Natsumi’s upset about his brother, you guys…"
        "I can't explain right now.":
            $ working = True
            show keitaro2 worry2 at p4_4
            voice audio.keitaro_v_thinking1
            k "I can’t explain right now, you guys."
        "There’s something I have to take care of.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry2 at p4_4
            voice audio.keitaro_v_thinking5a
            k "There’s just something I have to take care of, guys."
        "I have to make sure they’re alright.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 talking2 at p4_4
            voice audio.keitaro_v_guys1d
            k "I just have to make sure they’re alright, guys."

    show keitaro2 worry1 at p4_4
    voice audio.keitaro_v_apology2
    k "I’m sorry, but I have to go!"

    hide keitaro2_camp
    hide keitaro2 worry1
    with dissolve

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_2
    show hiro confused1 at p4_2
    voice audio.hiro_v_keitaro1
    hi "Hey! Keitaro! "

    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_thinking1
    hu "S-Should we go after them…?"

    show yoichi2 talking4 at p4_1
    voice audio.yoichi_v_agree3c
    yi "Hngh, fine! Just so we can stop ‘em from doing anything stupid!"

    show hiro talking1 at p4_2
    voice audio.hiro_v_rush3
    hi "Alright! Let’s go, guys!"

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
    play music spring_bunny_slow loop
    play bgsound birds loop

    show natsumi2_camp at center
    show natsumi2 sigh2 at center
    voice audio.natsumi_vsn11_line1
    n "I can’t believe this happened all over again… "

    show natsumi2 angry1 at center
    voice audio.natsumi_vsn11_line2
    n "Damn it!" with vpunch

    show natsumi2_camp at right2
    show natsumi2 angry1 at right2
    with move

    show naoto_camp2 at left2
    show naoto talking2 at left2
    with dissolve

    voice audio.naoto_vsn11_line1
    na "There you are, Natsumi! Glad I caught up to you~!"

    show naoto confused2 at left2
    voice audio.naoto_vsn11_line2
    na "What are you doing all the way here in the cabin? Weren’t you at the ceremony?"

    show natsumi2 angry3 at right2
    n "..."

    show naoto talking1 at left2
    voice audio.naoto_vsn11_line3
    na "H-Hey, can you believe I’m a scoutmaster now? They’ve been discussing it with me and the president for a few days now!"

    show naoto amazed1 at left2
    voice audio.naoto_vsn11_line4
    na "It’s really amazing they considered me for the position! Looks like all the hardwork I’ve done since I got here really paid off!"

    show naoto confused2 at left2
    voice audio.naoto_vsn11_line5
    na "Aren’t you excited, li’l bro? We’re gonna have so much fun together next summer now that I’ll always be here to watch over!"

    show naoto laugh1 at left2
    voice audio.naoto_vsn11_line6
    na "It’ll be just like the good ol’ days!"

    show naoto laugh2 at left2
    voice audio.naoto_vsn11_line7
    na "Haha! Wait ‘til our folks hear about this! I’m sure they’ll be so proud when they— "

    show natsumi2 sad2 at right2
    voice audio.natsumi_vsn11_line4
    n "Why are you even here, Naoto…?"

    show naoto confused2 at left2
    voice audio.naoto_vsn11_line8
    na "H-Huh…?"

    show natsumi2 sad5 at right2
    voice audio.natsumi_vsn11_line5
    n "Don’t act like you don’t know what I’m talking about…"

    show natsumi2 angry2 at right2
    voice audio.natsumi_vsn11_line6
    n "The only reason you’re here is to look down on me, again, right?"

    show naoto shy3 at left2
    voice audio.naoto_vsn11_line9
    na "What are you talking about, Natsumi? I’m just—"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at right2
    show natsumi shy2 at right2
    voice audio.natsumi_vsn11_line7
    n "You’ve always done this to me! Every single time! "

    show natsumi angry2 at right2
    voice audio.natsumi_vsn11_line8
    n "Why do you always have to show off that you’re better than me to everyone?!"

    show naoto sad6 at left2
    voice audio.naoto_vsn11_line10
    na "C-Calm down, Natsumi! That’s not what I’m trying to do…!"

    show naoto panic2 at left2
    voice audio.naoto_vsn11_line11
    na "I’m just here to help everyone out… I’m here to help you…!"

    show natsumi angry4 at right2
    voice audio.natsumi_vsn11_line9
    n "You’re not here to help me! I was having the time of my life without you here!"

    show natsumi angry3 at right2
    voice audio.natsumi_vsn11_line10
    n "From the moment you got here, everyone already loved you! They even started comparing me to you! Just like before!"

    show natsumi angry4 at right2
    voice audio.natsumi_vsn11_line11
    n "I’m so sick and tired of being stuck under your shadow, Naoto! Everyone always expects me to be just like you!"

    show natsumi shy1 at right2
    voice audio.natsumi_vsn11_line12
    n "I already know you’re better than me in every way and that I’ll never be as good as you! "

    show naoto sad5 at left2
    voice audio.naoto_vsn11_line12
    na "Natsumi…"

    show natsumi confused2 at right2
    voice audio.natsumi_vsn11_line13
    n "Have you really never thought about what it’s like to be in my shoes…?"

    hide natsumi_camp
    hide natsumi confused2
    show natsumi2_camp at right2
    show natsumi2 shy1 at right2
    voice audio.natsumi_vsn11_line14
    n "I lived most of my life being compared to you... "

    show natsumi2 sad5 at right2
    voice audio.natsumi_vsn11_line15
    n "That’s why I tried so hard to find my own place where people can acknowledge me as I am…"

    show natsumi2 sad6
    voice audio.natsumi_vsn11_line16
    n "And here you are again… taking it all away from me."

    show naoto sad1 at left2
    na "..."

    show natsumi2 sad4 at right2
    voice audio.natsumi_vsn11_line17
    n "Are you happy now…? This is what you wanted, right?"

    show naoto sad5 at left2
    voice audio.naoto_vsn11_line13
    na "No, Natsumi… That’s not my intention at all…"

    show naoto sad6 at left2
    voice audio.naoto_vsn11_line14
    na "All this time, I never thought you felt that way…"

    show naoto talking2 at left2
    voice audio.naoto_vsn11_line15
    na "I did my best around you because I thought you looked up to me and relied on me as your big brother…"

    show naoto worry1 at left2
    voice audio.naoto_vsn11_line16
    na "The reason I came here is because I wanted to spend time with you… and show you how much I care for you…"

    show cg_fade at truecenter
    show fx_natsumi6_1 at fx_pos with dissolve

    voice audio.natsumi_vsn11_line18
    n "Don’t lie to me, Naoto!!!"

    voice audio.natsumi_vsn11_line19
    n "If you really cared for me, you’d know how I’ve always felt around you! "

    voice audio.natsumi_vsn11_line20
    n "You may be my brother, but all you ever thought about was yourself and how you look in front of everyone!"

    show fx_natsumi6_2 at fx_pos with Dissolve(0.25)

    voice audio.naoto_vsn11_line17
    na "How come you get to say that, Natsumi?!"

    voice audio.naoto_vsn11_line18
    na "I know I was wrong for not being sensitive enough around you, but I never would be so selfish that I'd just do this all for attention and make myself look good!"

    voice audio.naoto_vsn11_line19
    na "Believe it or not, that's the truth!"

    show fx_natsumi6_3 at fx_pos with Dissolve(0.25)

    voice audio.naoto_vsn11_line20
    na "If anything, you’re the one who cares the most about what others think!"

    voice audio.naoto_vsn11_line21
    na "As much as I didn’t want to admit it… I guess I was right about you all along!"

    voice audio.naoto_vsn11_line22
    na "You only joined this place and worked hard because you enjoyed how everyone looked up to you, not because you wanted to help!"

    voice audio.naoto_vsn11_line23
    na "This camp, the scoutmasters, and even your friends, they mean nothing to you…! You only used them to feel better about yourself!"

    show fx_natsumi6_4 at fx_pos with Dissolve(0.25)

    n "...!"

    voice audio.naoto_vsn11_line24
    na "And I bet the only reason you’re friends with Keitaro was because everyone liked him, and you saw him as a threat!"

    voice audio.naoto_vsn11_line25
    na "You wanted to be on his good side, hoping everyone would look at you the same way!"

    show fx_natsumi6_5 at fx_pos with Dissolve(0.25)
    voice audio.natsumi_vsn11_line22
    n "Shut up, Naoto!! You don’t know what you’re talking about!"

    show fx_natsumi6_6 at fx_pos with Dissolve(0.25)

    voice audio.naoto_vsn11_line26
    na "Then why don’t you tell me why you’re here in the first place, Natsumi!? I want to hear exactly why you're doing all this!"

    hide cg_fade
    hide fx_natsumi6_1
    hide fx_natsumi6_2
    hide fx_natsumi6_3
    hide fx_natsumi6_4
    hide fx_natsumi6_5
    hide fx_natsumi6_6
    with dissolve

    show naoto_camp2 at p7_6c
    show naoto angry1 at p7_6c
    show natsumi2_camp at p7_7c
    show natsumi2 angry1 at p7_7c
    with move

    show yoichi_camp at p7_1c
    show yoichi surprised1 at p7_1c
    show hiro_camp at p7_2c
    show hiro surprised1 at p7_2c
    show hunter_camp at p7_3c
    show hunter surprised1 at p7_3c
    show keitaro_camp at p7_4c
    show keitaro angry1 at p7_4c
    with dissolve

    voice audio.keitaro_v_stopit2
    k "Naoto! Natsumi! Please stop! This is really getting out of hand!"

    show naoto surprised1 at p7_6c
    na "...!"

    show natsumi2 shy1 at p7_7c
    voice audio.natsumi_v_keitaro5
    n "K-Keitaro…! E-Everyone…"

    hide keitaro_camp
    hide keitaro angry1
    show keitaro2_camp at p7_4c
    show keitaro2 worry1 at p7_4c
    voice audio.keitaro_v_natsumi11
    k "Natsumi…? Are you oka—"

    hide natsumi2_camp
    hide natsumi2 shy1
    with moveoutleft

    show yoichi_camp at p5_1
    show yoichi surprised1 at p5_1
    show hiro_camp at p5_2
    show hiro surprised1 at p5_2
    show hunter_camp at p5_3
    show hunter worry1 at p5_3
    show keitaro2_camp at p5_4
    show keitaro2 worry1 at p5_4
    show naoto_camp2 at p5_5
    show naoto shy1 at p5_5
    with move

    show keitaro2 worry2 at p5_4
    voice audio.keitaro_v_natsumi5
    k "Natsumi…!!"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Natsumi…!!{fast}"
        "What should we do?":
            $ working = True
            $ score_natsumi -= 2
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_worry2b
            k "Oh, no. What should we do…?!"

            show hunter worry2 at p5_3
            voice audio.hunter_v_keitaro4
            hu "You need to go after him, Keitaro. Only you can help him now."

            show keitaro2 sad2 at p5_4
            voice audio.keitaro_v_agree5c
            k "Y-You’re right. I’ll try and find him right away!"
        "I should go after him.":
            $ working = True
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_sigh4
            k "I should go after him…!"

            show hunter worry2 at p5_3
            voice audio.hunter_v_agree4b
            hu "I think that’d be best, Keitaro. Please do!"
        "I have to be there for him!":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_guys1c
            k "Please excuse me, guys! I have to be there for him!"
        "I need to help him get through this.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_guys1d
            k "Please excuse me, guys! I need to help him get through this!"

    hide keitaro2_camp
    hide keitaro2 worry1
    with dissolve

    show yoichi_camp at p4_1
    show yoichi surprised1 at p4_1
    show hiro_camp at p4_2
    show hiro surprised1 at p4_2
    show hunter_camp at p4_3
    show hunter worry2 at p4_3
    show naoto_camp2 at p4_4
    show naoto sad1 at p4_4
    with move

    na "..."

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p4_1
    show yoichi2 angry1 at p4_1
    voice audio.yoichi_v_doubt3a1
    yi "Okay, what the actual fuck just happened here? That was the first time I ever saw Mr. Perfect go nuts like that!"

    show naoto sad2 at p4_4
    voice audio.naoto_v_sigh1b
    na "So, you guys heard everything, huh?"

    show hunter worry2 at p4_3
    voice audio.hunter_v_agree4a1
    hu "We heard you guys shouting from outside and got really worried, Mr. Naoto…"

    hide hiro_camp
    hide hiro surprised1
    show hiro2_camp at p4_2
    show hiro2 sad2 at p4_2
    voice audio.hiro_v_conjunction2a
    hi "I didn’t know things were like this between you two…"

    show naoto sigh2 at p4_4
    voice audio.naoto_v_sigh1a
    na "*sigh* I think I'm gonna have to turn down that scoutmaster offer and leave the camp for good…"
    na "It might be the best way for me to settle things with me and my brother."

    show naoto sad6 at p4_4
    voice audio.naoto_v_apology1c1
    na "I'm sorry... If you guys will excuse me, I think I just need a bit of time to think things through better…"

    hide naoto_camp2
    hide naoto sad6
    with dissolve

    show yoichi2_camp at left
    show yoichi2 thinking2 at left
    show hiro2_camp at center
    show hiro2 sad1 at center
    show hunter_camp at right
    show hunter sad1 at right
    with move

    all "..."

    show hiro2 confused2 at center
    voice audio.hiro_v_thinking1
    hi "G-Guys… Shouldn’t we do something?"

    show yoichi2 thinking1 at left
    voice audio.yoichi_v_conjunction1a2
    yi "It’s not like we can just go chasing any of ‘em after all that."

    hide hunter_camp
    hide hunter sad1
    show hunter2_camp at right
    show hunter2 talking2 at right
    voice audio.hunter_v_agree4a2
    hu "Yoichi has a point. I believe Mr. Naoto is mature enough to handle himself."

    show hiro2 confused1 at center
    voice audio.hiro_v_but1b
    hi "But what about Natsumi…? "

    show hunter2 worry1 at right
    voice audio.hunter_v_sympathy4
    hu "We just have to trust Keitaro to talk to him and help him out of this situation."

    show hunter2 sigh1 at right
    voice audio.hunter_v_confident2
    hu "They’ve gone through a lot of things together. I trust that they can get through this as well…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    $ persistent.gamebeat = True

    if score_natsumi <= 0:
        jump day32_natsumiwe
    elif score_natsumi > 0 and score_natsumi < 50:
        jump day32_natsumibe
    elif score_natsumi > 49 and score_natsumi <90:
        jump day32_natsumige
    elif score_natsumi >= 90:
        jump day32_natsumipe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
