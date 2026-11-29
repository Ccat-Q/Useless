label day31_natsumi:
    $ day = timeline_day31
    $ day_num = "Day 31"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_mnn1a
    k "Ugh… What time is it…?"

    hide keitaro2_sleep
    hide keitaro2 tired1
    show keitaro_sleep at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_surprised8
    k "Wah! It’s already 11:00 AM?!"

    show keitaro_sleep at left2
    show keitaro surprised3 at left2
    with move

    show natsumi_sleep at right2
    show natsumi talking1 at right2
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting5a
    k "Oh, good morning, Natsumi!"

    show keitaro sad2 at left2
    voice audio.keitaro_v_apology2
    k "Sorry, I woke up so late… "

    show natsumi smile1 at right2
    voice audio.natsumi_v_itsalright2
    n "Haha, it’s alright, Keitaro. Look around you. Everyone is still fast asleep."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Oh, yeah… Gosh, I thought we were about to have an activity."

    show natsumi talking1 at right2
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, haha! Even the scoutmasters are asleep… Well, Ms. Yuri and Sir Goro, at least."
    n "Sir Aiden and Scoutmaster Yoshi are already awake, but I don’t think they have an activity planned for today."

    show keitaro thinking2 at left2
    voice audio.keitaro_v_isee1
    k "Ah, I see… Then if we don’t have an activity today, what are you doing awake, Natsumi?"

    hide natsumi_sleep
    hide natsumi talking1
    show natsumi2_sleep at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_unsure1
    n "Well, the party last night left a huge mess all over the camp. Scoutmaster Yoshi and Sir Aiden have already started cleaning, but I kinda want to help out too."
    n "After they announced how successful the fundraiser was last night, there’s a real possibility we’re going to have a huge amount of new campers next term."

    show natsumi2 thinking2 at right2
    voice audio.natsumi_v_thinking3a
    n "It reminded me of what you told me last week… About applying as a scoutmaster."

    hide natsumi2_sleep
    hide natsumi2 thinking2
    show natsumi_sleep at right2
    show natsumi confident1 at right2
    n "Knowing the camp term will be ending this week, I’ve decided I should go for it now more than ever!"

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "I think I’ve got a real shot at it if I work even harder for it from now on!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_oh3
    k "Oh, are you gonna ask Scoutmaster Yoshi about it today then?"

    hide natsumi_sleep
    hide natsumi laugh1
    show natsumi2_sleep at right2
    show natsumi2 talking1 at right2
    voice audio.natsumi_v_conjunction2
    n "I've actually been thinking about how to do that lately. And I've decided it's all about finding the right time for it."

    hide natsumi2_sleep
    hide natsumi2 talking1
    show natsumi_sleep at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_unsure1
    n "I was thinking I could just do my chores as usual, and once something pops up that I can really help the scoutmasters with, I'll definitely ask them about the position."

    $ shuffle_menu()
    $ working = False
    menu:
        n "I was thinking I could just do my chores as usual, and once something pops up that I can really help the scoutmasters with, I'll definitely ask them about the position.{fast}"
        "Maybe it's best to tell them upfront.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_sleep
            hide keitaro talking1
            show keitaro2_sleep at left2
            show keitaro2 talking1 at left2
            voice audio.keitaro_v_unsure2
            k "Maybe it’s best if you just told them upfront, Natsumi. No need for all this extra stuff."

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at right2
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_unsure1b
            n "Well… I really don’t want to catch them off guard about it. After all, it’s an important matter to discuss, especially coming from a scout like me."
        "It's nice to see you being so patient about it.":
            $ working = True
            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "It’s nice to see you being so patient about this, Natsumi."

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at right2
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_unsure1b
            n "Well… I really don’t want to catch them off guard about it. After all, it’s an important matter to discuss, especially coming from a scout like me."
        "I'm glad to see you motivated about this.":
            $ working = True
            $ score_natsumi += 1
            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "I’m glad to see you so motivated about this, Natsumi!"

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at right2
            show natsumi2 talking1 at right2
            voice audio.natsumi_v_conjunction4
            n "I really want to be careful, though. It’s an important matter to discuss, especially coming from a scout like me. "
        "You're taking it step by step.":
            $ working = True
            $ score_natsumi += 1
            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "It’s nice to know you’re taking things step by step now, Natsumi!"

            hide natsumi_sleep
            hide natsumi talking1
            show natsumi2_sleep at right2
            show natsumi2 talking1 at right2
            voice audio.natsumi_v_conjunction4
            n "I really want to be careful, though. It’s an important matter to discuss, especially coming from a scout like me. "

    hide natsumi2_sleep
    hide natsumi2 talking1
    hide natsumi2 thinking1
    show natsumi_sleep at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway, I’d better get started on those chores right now!"

    hide keitaro2_sleep
    hide keitaro2 talking1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_rush2
    k "I’ll come and help you out!"

    show natsumi grin1 at right2
    voice audio.natsumi_v_happy2a
    n "Oh! That’d be great, Keitaro!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Let me just get dressed first!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree6a
    n "Okay!"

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
    play music adventure loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_greeting2
    a "Oh, hey guys! "

    show natsumi talking1 at center
    voice audio.natsumi_v_greeting3b
    n "Good morning, Sir Aiden! We were just heading to the mess hall to help you with the cleanup!"

    show aiden surprised2 at right
    voice audio.aiden_v_surprised2a
    a "Oh, that’s already taken care of, dudes! Your brother came in to help me this morning!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at center
    show natsumi2 talking2 at center
    voice audio.natsumi_v_isee2
    n "Ah, I see! Is there anything else we can help with this morning then?"

    show aiden thinking1 at right
    voice audio.aiden_v_thinking1
    a "Hmm… Well, there’s this huge bag of mail I found just sitting by our reception box."

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed3
    k "All of that is mail for the camp…? That looks like a lot, Sir Aiden."

    hide aiden_camp
    hide aiden thinking1
    show aiden2_camp at right
    show aiden2 talking1 at right
    voice audio.aiden_v_happy1
    a "Yeah, it’s been a while since the camp got this much mail! Ever since the campaign we’ve been getting tons of applications!"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at center
    show natsumi laugh2 at center
    voice audio.natsumi_v_impressed2
    n "Oh, that’s great news, Sir Aiden! I guess the campaign really was a success~"

    show aiden2 compassion4 at right
    voice audio.aiden_v_conjunction2a
    a "Well, that’s what the party was for! "

    hide aiden2_camp
    hide aiden2 compassion4
    show aiden_camp at right
    show aiden talking2 at right
    voice audio.aiden_v_conjunction5b
    a "This is actually just a quarter of them all! I heard there’s a ton more applicants on our website! "
    a "Not to mention all that mail from yesterday too! "

    show aiden sigh2 at right
    voice audio.aiden_v_sigh1
    a "*sigh* Thing is we haven’t gone through even half of the mail from then. And now we’ve got another haul…"
    a "Guess I shouldn’t be complaining, though. I’m just a tiny bit scared this place is gonna be way too jampacked the next year!"

    show aiden thinking1 at right
    voice audio.aiden_v_thinking2
    a "We’ll really need all the help we can get by then!"

    show natsumi talking1 at center
    voice audio.natsumi_v_unsure1d
    n "Well, we were actually headed to the office, Sir Aiden. If you want we can help you out sort out this mail!"

    show aiden grin1 at right
    voice audio.aiden_v_amazed1
    a "That’d be great, you guys! Thanks! "

    show aiden talking1 at right
    voice audio.aiden_v_gottawork2
    a "I actually need the help since I have to get to cooking, right now."
    a "The campers are gonna be up soon! And they’re gonna need some fuel after partying all night."

    show natsumi grin1 at center
    voice audio.natsumi_v_agree4a
    n "Of course! We can just bring these to the scoutmaster’s office!"

    show aiden grin1 at right
    voice audio.aiden_v_gratitude2
    a "Thanks again, you two! You guys are really saving my butt, haha!"

    show aiden talking1 at right
    voice audio.aiden_v_goodbye1
    a "I’ll leave the mail sorting to you guys, then! Seeya later!"

    hide aiden_camp
    hide aiden talking1
    with dissolve

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi talking4 at right2
    with move

    voice audio.natsumi_v_comeon1
    n "Come on, Keitaro. Let’s get to the scoutmaster’s office right away!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright!"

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
    play music camping_time loop
    play bgsound birds loop

    show yoshinori_camp at left
    show yoshinori normal1 at left
    show natsumi_camp at center
    show natsumi talking1 at center
    show keitaro_camp at right
    show keitaro normal1 at right
    voice audio.natsumi_v_greeting3b
    n "Good morning, Scoutmaster Yoshi! We’ve got some mail for you! "

    show yoshinori talking2 at left
    voice audio.yoshinori_v_goodmorning1a
    yo "Ah, good morning, you two! And thank you very much! "

    show natsumi grin1 at center
    voice audio.natsumi_v_reportingforduty1
    n "Keitaro and I would like to volunteer in helping sort out all the mail and inquiries that the camp has received so far, sir! Sir Aiden told us there was quite a lot of it."

    show yoshinori talking1 at left
    voice audio.yoshinori_v_amazed3
    yo "Wow, that’s really thoughtful of you two! I’d really appreciate the help right now!"

    show keitaro confused2 at right
    voice audio.keitaro_v_goro3
    k "Where can we start, sir?"

    show yoshinori confused1 at left
    voice audio.yoshinori_v_thinking1
    yo "Before you boys came in, I was responding to some inquiries and compiling the online registration forms on our website. "
    yo "But seeing as we have a lot more physical mail to take care of, I believe my priorities need a little shifting…"

    show natsumi talking1 at center
    voice audio.natsumi_v_idea1
    n "I can help you out with the physical mail, and Keitaro can take care of the online concerns, sir!"

    show yoshinori laugh1 at left
    voice audio.yoshinori_v_compliment1b
    yo "Good idea! I have a set of answers pre-made for every inquiry and a database to store the registration forms! Keitaro can definitely handle that, no problem!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_keitaro5
    yo "Would that be alright with you, Keitaro?"

    show keitaro talking1 at right
    voice audio.keitaro_v_confident2
    k "Of course, sir! You can leave it to me!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_agree6c
    yo "Alright then! You can take over the computer while Natsumi and I will be working over here!"

    show keitaro talking1 at right
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show yoshinori_camp at left2
    show yoshinori normal1 at left2
    show natsumi_camp at right2
    show natsumi talking1 at right2
    with move

    voice audio.natsumi_v_yoshinori2
    n "Here’s all the mail, sir!"

    show yoshinori awkward3 at left2
    voice audio.yoshinori_v_surprised4a
    yo "My goodness… I honestly can’t believe we’re receiving this many applications."

    show natsumi smile1 at right2
    voice audio.natsumi_v_laugh4d
    n "I guess it can’t be helped since the campaign was so successful!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction6a
    yo "As grateful as I am for the camp now getting back on its feet, it’s actually presented a new challenge for us to overcome. "
    yo "The only reason we were able to push through this year’s term despite having such minimal staffing, was because we had fewer recruits to accommodate."

    hide natsumi_camp
    hide natsumi thinking1
    show natsumi2_camp at right2
    show natsumi2 talking2 at right2
    voice audio.natsumi_v_but3
    n "But now, with all these pre-registrations, next year’s summer term will be just as busy and crowded as it was before…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_agree1b
    yo "That’s right. And we’re only talking about pre-registrations. There will be a lot more applying on the very day."
    yo "Next year might mean the largest number of scouts Camp Buddy has ever had."

    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking1
    yo "That’s why the camp has to do all the preparations and provisions necessary to make things possible."

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_whatmatters1
    yo "But most importantly, my biggest concern right now is expanding our workforce!"

    $ shuffle_menu()
    $ working = False
    menu:
        yo "But most importantly, my biggest concern right now is expanding our workforce!{fast}"
        "I'll always be here to help out, sir.":
            $ working = True
            $ score_natsumi += 1
            hide natsumi2_camp
            hide natsumi2 talking2
            show natsumi_camp at right2
            show natsumi laugh1 at right2
            voice audio.natsumi_v_iguaranteeit2
            n "I’ll always be here to help out, sir. Even after this summer term. "

            show yoshinori talking1 at left2
            voice audio.yoshinori_v_gratitude1
            yo "We really appreciate all the help you’ve given the camp! You’re our most outstanding scout here, after all!"

            hide natsumi_camp
            hide natsumi laugh1
            show natsumi2_camp at right2
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_conjunction2
            n "I was actually wondering if I could help the camp as more of a… scoutmaster maybe?"
        "I heard you guys are looking for more scoutmasters.":
            $ working = True
            hide natsumi2_camp
            hide natsumi2 talking2
            show natsumi_camp at right2
            show natsumi talking4 at right2
            voice audio.natsumi_v_surprised1
            n "Oh, I heard you were looking for scoutmasters, sir."

            show yoshinori talking2 at left2
            voice audio.yoshinori_v_conjunction8a
            yo "Well, actually yes, Natsumi. "

            hide natsumi_camp
            hide natsumi talking1
            show natsumi2_camp at right2
            show natsumi2 thinking1 at right2
            voice audio.natsumi_v_doubt3
            n "Maybe… you could consider me for the position then, sir."
        "I'd like to volunteer as a scoutmaster!":
            $ working = True
            hide natsumi2_camp
            hide natsumi2 talking2
            show natsumi_camp at right2
            show natsumi talking4 at right2
            voice audio.natsumi_v_surprised1
            n "Oh, if you’re looking for a scoutmaster, I’d like to volunteer, sir!"
        "I can help much better as a scoutmaster!":
            $ working = True
            $ score_natsumi -= 1
            hide natsumi2_camp
            hide natsumi2 talking2
            show natsumi_camp at right2
            show natsumi serious1 at right2
            voice audio.natsumi_v_i3
            n "I can help much better if I was a scoutmaster, sir!"
    show yoshinori talking2 at left2
    voice audio.yoshinori_v_surprised2c
    yo "Scoutmaster eh? So, you’re interested in a position like ours, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_agree7a
    n "Yes, sir! I’ve really grown fond of Camp Buddy through the years! "

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh1
    yo "Hahaha! I love that enthusiasm, Natsumi! Your passion has always been welcome for any task I gave you!"
    yo "It really restores my hope in the youth today! It’s hard to find a person with your willingness to help the camp."

    show natsumi talking1 at right2
    voice audio.natsumi_v_gratitude2
    n "Thank you, sir! I’m so honored! I’d be glad to help the camp out better next summer term!"
    n "I know it’s a huge and complicated thing to consider, but I can be a part-time helper like Sir Aiden used to be, or an assistant like Ms. Yuri!"

    show natsumi laugh3 at right2
    voice audio.natsumi_v_conjunction8c
    n "But if you believe I'm qualified for the job of scoutmaster, it would mean the world for me to be one!"

    show yoshinori confused2 at left2
    voice audio.yoshinori_v_thinking1
    yo "Hmm… You should know that being a scoutmaster is not just a job. It’s a responsibility."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_natsumi2
    yo "May I ask, what is your idea of the qualities of a good scoutmaster, Natsumi?"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree7a
    n "Of course, sir!"

    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure1d
    n "A scoutmaster needs to have good moral character, patience, and maturity to teach every scout the ideals of the camp."
    n "One should practice leadership skills, adaptability, and a sense of expertise in every activity they engage in."

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction6
    n "And last but not the least, a scoutmaster should be in upstanding mental and physical health to set an example for all his subordinates."

    show yoshinori laugh1 at left2
    voice audio.yoshinori_v_laugh2
    yo "Hahaha! I can’t believe you have memorized the scoutmaster’s pledge of duty word for word!"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_agree3a
    yo "As correct as what you said was, those are only the technical obligations of a scoutmaster."
    yo "I wanted to know what the role truly meant to you, as a scout and more importantly, as an individual. "

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at right2
    show natsumi2 awkward1 at right2
    voice audio.natsumi_v_apology2a
    n "O-Oh…! I-I’m sorry, sir!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_natsumi1
    yo "Don’t misunderstand, Natsumi. I’m very impressed by your dedication as usual. "
    yo "To be honest, if we were talking about just getting things done properly, there’s no question you’ll become a fine scoutmaster."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction3a
    yo "Your availability is not even an issue either. I’m pretty sure I don't have to worry too much about the small details."
    yo "But beyond that, you still need one very important thing. And it's something that binds all of these great qualities together…"

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking2c
    n "I-I’m not sure I know what it is, sir…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction8b
    yo "This exact thing was missing from the staff who left us after last year’s incident and when the other branches of our camp closed down."
    yo "But it is also the reason that the camp is back on its feet now."

    show natsumi2 talking2 at right2
    voice audio.natsumi_v_confused3a
    n "W-What is it, sir…?"

    show yoshinori confused2 at left2
    voice audio.yoshinori_v_thinking1
    yo "It’s something that even I cannot put into words. I believe it’s for you to figure out and learn on your own, Natsumi! "
    yo "I know this must be confusing for you. The camp is in need yet here I am being unpractical and quite strict on you especially."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_but2
    yo "But trust me when I say that it is also for your own good."

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_request1
    yo "Remember our talk from when we got in trouble at the beach? You really have grown so much since then…"
    yo "But there are things you have yet to discover and understand about yourself. And by the time you do, I will gladly welcome you as a full-fledged scoutmaster!"

    show natsumi2 sad1 at right2
    voice audio.natsumi_v_isee3
    n "I… I see…"

    show yoshinori_camp at left
    show yoshinori normal1 at left
    show natsumi2_camp at center
    show natsumi2 thinking1 at center
    with move

    show keitaro_camp at right
    show keitaro talking1 at right
    with dissolve

    voice audio.keitaro_v_greeting2
    k "I’ve finished the digital documentation, sir! Is there anything else I can help w-"

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at right
    show keitaro2 worry1 at right
    voice audio.keitaro_v_natsumi2
    k "A-Are you okay, Natsumi? You don’t look so good…!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at center
    show natsumi surprised1 at center
    voice audio.natsumi_v_surprised1
    n "I-I’m totally fine, Keitaro!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction8a
    yo "Ah, I was just having a talk with Natsumi here about his interest in being a scoutmaster!"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right
    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "Oh! Are you finally taking him in, sir? Natsumi’s been an amazing leader to us this term and he’s always working hard, helping everyone and is a good influence too!"

    show yoshinori laugh2 at left
    voice audio.yoshinori_v_laugh1
    yo "Haha! Indeed! I couldn’t agree more!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction5a
    yo "However, being a scoutmaster isn’t an overnight process! I was just telling Natsumi here about it!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction4a
    yo "In fact, this reminds me of that time I talked to you about the same topic, Keitaro. "

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at center
    show natsumi2 talking2 at center
    voice audio.natsumi_v_confused2a
    n "W-What do you mean, sir?"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction8c
    yo "A few weeks back, I told Keitaro here that he could be a scoutmaster one day."

    show natsumi2 confused2 at center
    voice audio.natsumi_v_keitaro2
    n "H-Huh? Keitaro…? "

    show yoshinori talking1 at left
    voice audio.yoshinori_v_agree3a
    yo "Yes, Natsumi. In fact, if Keitaro hadn’t encouraged me like he did that day, the sportsfest might not have even come to be, and the camp wouldn’t be where it is now!"
    yo "He also showed how much of an example he was as a scout when he chose to deal with his expulsion in the most understanding manner. "

    show yoshinori smile1 at left
    yo "And between you and me, boys… I think Keitaro here even managed to soften Sir Goro’s heart a little more. "

    show yoshinori laugh2 at left
    voice audio.yoshinori_v_laugh1
    yo "Keitaro here has qualities that truly stand out to me. Qualities that define what the camp is all about!"

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at center
    show natsumi thinking1 at center
    voice audio.natsumi_v_question1
    n "How come you didn't tell me you were offered a scoutmaster position sooner, Keitaro?"

    $ shuffle_menu()
    $ working = False
    menu:
        n "How come you didn't tell me you were offered a scoutmaster position sooner, Keitaro?{fast}"
        "It didn't seem like a big deal.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at right
            show keitaro2 talking2 at right
            voice audio.keitaro_v_oh4
            k "O-Oh… Well, it didn’t really seem like a big deal at the time, Natsumi…"

            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at right
            show keitaro talking1 at right
            voice audio.keitaro_v_conjunction2b
            k "And besides, I think you’d be a much better scoutmaster than I will! I really do!"
        "I didn't take up the offer.":
            $ working = True
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at right
            show keitaro2 talking2 at right
            voice audio.keitaro_v_oh4
            k "Oh…! It’s not like I took up the offer, Natsumi."

            hide keitaro2_camp
            hide keitaro2 talking2
            show keitaro_camp at right
            show keitaro talking1 at right
            voice audio.keitaro_v_conjunction2b
            k "And besides, I think you’d be a much better scoutmaster than I will! I really do!"
        "It was only an idea.":
            $ working = True
            $ score_natsumi += 1
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at right
            show keitaro2 thinking1 at right
            voice audio.keitaro_v_oh4
            k "It wasn’t really a decision yet, Natsumi. In fact, it was just an idea Scoutmaster Yoshi had that time."

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at right
            show keitaro talking1 at right
            voice audio.keitaro_v_conjunction2b
            k "And besides, I think you’d be a much better scoutmaster than I will! I really do!"
        "I know I'm not ready to be a scoutmaster.":
            $ working = True
            $ score_natsumi += 2
            hide keitaro_camp
            hide keitaro talking2
            show keitaro2_camp at right
            show keitaro2 thinking1 at right
            voice audio.keitaro_v_well1
            k "I know I’m not ready to be a scoutmaster myself, Natsumi."

            show keitaro2 laugh2 at right
            k "I’m sure that even if I became a scoutmaster right now, I wouldn’t be anywhere near as helpful as you’ve been all this time!"

            hide keitaro2_camp
            hide keitaro2 laugh2
            show keitaro_camp at right
            show keitaro talking1 at right
            voice audio.keitaro_v_thinking1
            k "That’s why I think you’d be a much better scoutmaster than I could ever be, Natsumi!"
    hide natsumi_camp
    hide natsumi thinking1
    show natsumi2_camp at center
    show natsumi2 surprised3 at center
    voice audio.natsumi_v_surprised4b
    n "Ah… "

    show yoshinori laugh1 at left
    voice audio.yoshinori_v_laugh2
    yo "Haha! Keitaro here is truly selfless!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction2
    yo "Anyway, since you’re done on the computer, we’d be glad to have your help organizing the rest of this mail, Keitaro."

    show keitaro talking1 at right
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}As we continued, I wondered what Natsumi was thinking after our talk with Scoutmaster Yoshi. {/i}"
    k "{i}I guess it came as a surprise to him that I was also considered for the position he wanted… but at least he knew I still supported him all the way.{/i}"
    k "{i}It took most of the day, but all three of us were finally able to finish sorting out all the letters. {/i}"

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
    play music time_to_get_some_rest loop

    show yoshinori_camp at left
    show yoshinori normal1 at left
    show natsumi_camp at center
    show natsumi normal1 at center
    show keitaro_camp at right
    show keitaro relief4 at right
    voice audio.keitaro_v_relief4
    k "Whew! That was a lot!"

    show natsumi talking2 at center
    voice audio.natsumi_v_but4
    n "But we actually managed to do it!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_impressed2
    yo "You two worked extra hard today! Thank you so much for all the help!"

    show natsumi confused1 at center
    voice audio.natsumi_v_yoshinori3
    n "Is there anything else we can help with, Scoutmaster Yoshi?"
    n "I could arrange your desk for you or maybe we can sew some new badges like we used to!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_natsumi1
    yo "Ah, that’s alright, Natsumi! You’ve been working so hard the entire day, and I’m sure Keitaro is worn out as well."

    show yoshinori smile1 at left
    yo "Please go ahead and rest for a while, okay? If there’s something I need help with, I’ll call right away!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction2
    yo "Besides, I’ve still got a meeting with—"

    play sound doorknock
    show yoshinori_camp at p4_1
    show yoshinori normal1 at p4_1
    show natsumi_camp at p4_2
    show natsumi surprised1 at p4_2
    show keitaro_camp at p4_3
    show keitaro surprised1 at p4_3
    with move

    show naoto_camp at p4_4
    show naoto talking1 at p4_4
    with dissolve

    voice audio.naoto_v_yoshinori2
    na "I’m here, Yoshi! "

    show naoto talking4 at p4_4
    voice audio.naoto_v_surprised1a2
    na "Oh! Hey there, li’l bro! And Keitaro too! So, this is where you two have been the whole day."

    show naoto confused2 at p4_4
    voice audio.naoto_v_question1d
    na "Are you guys here for the meeting too?"

    show yoshinori surprised1 at p4_1
    voice audio.yoshinori_v_surprised4a
    yo "Oh, they’ve been here since morning helping me sort out all the mail we got from the campaign, Naoto."

    show naoto talking1 at p4_4
    voice audio.naoto_v_agree1b
    na "Oh, I see!"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_gratitude2
    yo "Thank you again for coming on such short notice! Let’s just wait for Sir Goro before we start, alright?"

    show naoto talking2 at p4_4
    voice audio.naoto_v_agree2b
    na "Of course!"

    show yoshinori laugh1 at p4_1
    voice audio.yoshinori_v_goodbye3d
    yo "In the meantime, you two can go ahead, Natsumi and Keitaro! You’re dismissed."

    show natsumi talking4 at p4_2
    voice audio.natsumi_v_agree7b
    n "Yes, sir! "

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_gratitude3d
    k "Thank you for today, Scoutmaster Yoshi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show natsumi2_camp at left2
    show natsumi2 worry1 at left2
    show keitaro_camp at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh1
    k "Haha! It feels great to know we’ve been productive all day, Natsumi!"

    show natsumi2 sigh2 at left2
    voice audio.natsumi_v_sigh2
    n "Yeah… but it makes me wonder, though…"

    show natsumi2 confused2 at left2
    voice audio.natsumi_v_confused1b
    n "What do you think my brother has to discuss with the scoutmasters…?"

    hide keitaro_camp
    hide keitaro laugh2
    show keitaro2_camp at right2
    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking2
    k "I’m not really sure… Maybe it’s about him leaving the camp? "
    k "I mean, the scoutmasters did say Naoto was only gonna stay here as a volunteer until the end of the term, after all. "

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_agree8c
    n "Hmm… Yeah, it’s probably that. "

    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh2
    n "*sigh* I really have to stop doubting my brother’s actions… "
    n "It’s just making me even more worried."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_natsumi4
    k "What exactly are you worried about…? "

    show natsumi2 worry1 at left2
    n "..."

    show keitaro2 worry2 at right2
    voice audio.keitaro_v_natsumi3
    k "You can tell me, Natsumi… "

    show natsumi2 shy2 at left2
    voice audio.natsumi_v_unsure1c
    n "I was just thinking…."
    n "…whether or not I actually have a chance of getting the position of scoutmaster at all."

    show natsumi2 compassion2 at left2
    voice audio.natsumi_v_keitaro5
    n "If I’m being honest here, I think you’ve got a much better chance of taking the spot than I do…"

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_surprised6
    k "What makes you say that…? Everyone knows you’re the best person for the job!"

    show natsumi2 worry1 at left2
    voice audio.natsumi_v_but4
    n "But Scoutmaster Yoshi doesn’t think so. At least not yet, if I understood what he said to me correctly…"
    n "As much as he acknowledged all the things I’ve done and all the potential I had, he didn’t believe I was ready yet."

    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh2
    n "He told me that there was something missing in me that I had to figure out on my own…"

    show natsumi2 sad1 at left2
    voice audio.natsumi_v_thinking2b
    n "But to find out he offered the position to you before really makes me think I didn’t deserve what I was asking for…"

    $ shuffle_menu()
    $ working = False
    menu:
        n "But to find out he offered the position to you before really makes me think I didn’t deserve what I was asking for…{fast}"
        "You have to know why you want to be a scoutmaster.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_natsumi4
            k "You have to know why you want to be a scoutmaster so much in the first place, Natsumi…"
            k "I know you really wanna help the camp, but there has to be a bigger reason than that. "
        "You have to try and see beyond that.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_natsumi4
            k "You have to try and see beyond what Scoutmaster Yoshi tried to tell you."
        "You can't just give up either.":
            $ working = True
            show keitaro2 sad1 at right2
            voice audio.keitaro_v_thinking2
            k "You can’t just give up either, Natsumi…"
        "It won't help if you keep thinking that way.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 sad1 at right2
            voice audio.keitaro_v_thinking2
            k "It won’t help if you keep thinking this way, though…"

    show keitaro2 talking1 at right2
    voice audio.keitaro_v_well1
    k "You’ve come too far and worked too hard to let yourself stop now."
    k "There are still a few days left in camp. I’m sure we’ll find out what that missing thing was!"

    hide keitaro2_camp
    hide keitaro2 talking1
    show keitaro_camp at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_dontworry1
    k "Don’t worry! We’ll convince Scoutmaster Yoshi that you deserve to be a scoutmaster, just like I always thought!"

    show natsumi2 sad2 at left2
    voice audio.natsumi_v_keitaro5
    n "Keitaro…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_natsumi1
    k "We can do this, Natsumi! And you can count on me to be with you the whole way too!"

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at left2
    show natsumi relief1 at left2
    voice audio.natsumi_v_agree3a
    n "Y-You’re right, Keitaro…! I’ll keep trying!"
    n "If you believe in me this much, then it’s not impossible for everyone else to think so too!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Alright then! All that paperwork in the office got me really hungry! I’m sure you are too!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking2a
    n "Ah, y-yeah, kind of."

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "Hehe! I’m sure a nice meal will cheer you up a lot! We can get your favorite this time!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at left2
    show natsumi smile1 at left2
    voice audio.natsumi_v_agree5a
    n "I'd like that, Keitaro."

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Let’s go have dinner, then!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_messhall_night_crowd with fade
    $ location = location_messhall
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop
    play bgsound2 messhall loop

    show hunter_camp at p6_4
    show hunter normal1 at p6_4
    show hiro_camp at p6_5
    show hiro talking1 at p6_5
    show yoichi2_camp at p6_6
    show yoichi2 normal1 at p6_6
    show natsumi_camp at p6_1
    show natsumi normal1 at p6_1
    show keitaro_camp at p6_2
    show keitaro normal1 at p6_2
    voice audio.hiro_v_surprised1a
    hi "Oh! There you are, you two! C’mon and have a seat!"

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show keitaro_camp at p5_2
    show keitaro talking1 at p5_2
    show hunter_camp at p5_3
    show hunter normal1 at p5_3
    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with move

    voice audio.keitaro_v_greeting7a
    k "Good evening, guys!"

    show hunter confused1 at p5_3
    voice audio.hunter_v_confused1
    hu "Where have you two been? We haven’t seen you all day…"

    show yoichi2 confused2 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Psh. Should we be even asking at this point? Or you want me to tell you guys like always?"

    show keitaro laugh1 at p5_2
    voice audio.keitaro_v_laugh2
    k "Haha, it’s not what you’re thinking, Yoichi."

    show keitaro talking1 at p5_2

    k "We were actually at the scoutmaster’s office, sorting out all the pre-registration forms and handling documents and stuff~"

    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed5b1
    yi "It’s the afterparty! You guys need to chill out like me! "

    show hiro laugh1 at p5_4
    voice audio.hiro_v_laugh1
    hi "Haha yeah, we didn’t really do anything but rest today. But I guess we did earn it after all that hard work we did for the fundraising."

    hide hunter_camp
    hide hunter confused1
    show hunter2_camp at p5_3
    show hunter2 thinking1 at p5_3
    voice audio.hunter_v_conjunction4a1
    hu "Well, I guess we can expect Natsumi not to take a day off like us, you two."
    hu "Did you guys really spend the entire day working on all that mail?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree2
    k "Yeah, I was already expecting a lot, but I was still surprised! At this rate, I’m sure next year’s gonna have way more recruits!"

    show hiro confused1 at p5_4
    voice audio.hiro_v_surprised2a
    hi "Yikes! How are the scoutmasters even gonna handle all that next year?"

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_oh3
    k "Oh, that’s actually a part of why we were there, Hiro. We had a little talk about it with Scoutmaster Yoshi. "

    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Pfft. Mr. Perfect’s probably got on his knees for a scoutmaster position or something."

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p5_2
    show keitaro2 confused2 at p5_2
    voice audio.keitaro_v_surprised7
    k "E-Eh? How’d you know that, Yoichi?"

    hide yoichi2_camp
    hide yoichi2 annoyed2
    show yoichi_camp at p5_5
    show yoichi surprised1 at p5_5
    voice audio.yoichi_v_doubt1
    yi "What the… No way! I was just joking!"

    show hiro amazed1 at p5_4
    voice audio.hiro_v_amazed2
    hi "Whoa! Is that for real, Natsumi?! You’re actually gonna be a scoutmaster?!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p5_1
    show natsumi2 surprised3 at p5_1
    voice audio.natsumi_v_surprised4c
    n "A-Ah… Not really, you guys. But it is true that I’m planning to be one. "

    hide yoichi_camp
    hide yoichi surprised1
    show yoichi2_camp at p5_5
    show yoichi2 confused2 at p5_5
    voice audio.yoichi_v_question1a
    yi "You? A scoutmaster? What, am I supposed to be under you now?"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_3
    show hunter smile1 at p5_3
    voice audio.hunter_v_doubt2
    hu "I wouldn’t mind at all if Natsumi became an official scoutmaster for the camp. He’s already like one, after all."

    show hunter laugh1 at p5_3
    voice audio.hunter_v_confident3
    hu "I mean, he’s reliable, hardworking, and really smart too!"

    show yoichi2 tired1 at p5_5
    voice audio.yoichi_v_annoyed1
    yi "Psh, anybody who’s good enough at talking to people could be a scoutmaster! Kissing up to the Sheriff will probably get you the job just like that."

    show natsumi2 angry1 at p5_1
    voice audio.natsumi_v_denial2
    n "That’s not true! You don’t even know what it takes to be a scoutmaster, Yoichi… You need to be responsible and knowledgeable of the camp you’re running."

    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_natsumi4
    yi "Yeah, but you take it way too far and stress yourself out too much."

    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_yoichi5
    k "Natsumi’s not like that anymore, Yoichi…"

    hide yoichi2_camp
    hide yoichi2 talking3
    show yoichi_camp at p5_5
    show yoichi talking1 at p5_5
    voice audio.yoichi_v_conjunction1a2
    yi "Well, I’m just sayin’. If Mr. Perfect here becomes a scoutmaster, the guys under him actually need to like him so that they follow what he says!"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p5_5
    show yoichi2 thinking2 at p5_5
    voice audio.yoichi_v_thinking1
    yi "I’m not telling y’all he can’t make it… But he needs to be a guy who follows his gut instead of the rules all the time. "
    yi "No wants a tense, boring nagger watching over them all the damn time. "

    hide hunter_camp
    hide hunter laugh1
    show hunter2_camp at p5_3
    show hunter2 thinking1 at p5_3
    voice audio.hunter_v_conjunction2c
    hu "A-Ah, I think Yoichi is just trying to tell you what is his opinion of a scoutmaster should really be."

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_3
    show hunter talking2 at p5_3
    voice audio.hunter_v_doubt2
    hu "He means, a scoutmaster should make sure everyone gets along and works together despite their differences."
    hu "I believe a scoutmaster isn't just someone you look up to. They're there to guide and care for you too."

    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_isee4
    n "I see…"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at p5_4
    show hiro2 confused1 at p5_4
    voice audio.hiro_v_confused1
    hi "Are you sure you really wanna do this next year, Natsumi?"
    hi "I’m not saying that I hate it or anything… but don’t you think it’s too early for you to be going for jobs like these?"

    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_unsure1b
    n "W-Well, it’s not a full-time job, Hiro. I’ll only need to come during the summer vacation."

    show hiro2 talking2 at p5_4
    voice audio.hiro_v_agree2a
    hi "That’s my point, dude. Are you sure you even want to use your whole summer vacation on something like this…?"

    show hunter worry1 at p5_3
    voice audio.hunter_v_agree1b
    hu "That is true. If you start working as a scoutmaster next year, will that mean you’ll too be busy to hang out with us?"

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p5_1
    show natsumi talking2 at p5_1
    voice audio.natsumi_v_conjunction2a
    n "Well… I think I can still hang out with you guys even if I’m a scoutmaster. I mean, I’ll still be at camp with all of you, right?"

    hide hiro2_camp
    hide hiro2 talking2
    show hiro_camp at p5_4
    show hiro talking2 at p5_4
    voice audio.hiro_v_natsumi5
    hi "Yeah, we get that and everything, but you’ll have scoutmaster stuff to do. We were hoping we could have more fun with you, you know! "

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p5_1
    show natsumi2 confused1 at p5_1
    voice audio.natsumi_v_conjunction8b
    n "Oh… S-So, you guys think I shouldn't go for it then?"

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at p5_2
    show keitaro compassion1 at p5_2
    voice audio.keitaro_v_guys1d
    k "Of course, you should, Natsumi! It’s what you want!"

    show keitaro thinking2 at p5_2
    voice audio.keitaro_v_thinking1
    k "And guys, I’m sure Natsumi can still find time to hang out with all of us even if he gets the job!"
    k "We should support Natsumi no matter what! It what’s we’re supposed to do as his friends, right? "

    show hiro talking1 at p5_4
    voice audio.hiro_v_conjunction2a
    hi "Well, if Keitaro thinks so, then I’m all for it, Natsumi!"

    show hunter amazed1 at p5_3
    voice audio.hunter_v_confident1
    hu "I think you’ll do great too! Please do your best!"

    hide yoichi2_camp
    hide yoichi2 thinking2
    show yoichi_camp at p5_5
    show yoichi annoyed3 at p5_5
    voice audio.yoichi_v_apology4
    yi "Just don’t let it get to your head. You got that?!"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p5_1
    show natsumi compassion1 at p5_1
    voice audio.natsumi_v_gratitude2
    n "Right…! Thank you, everyone!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day32_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
