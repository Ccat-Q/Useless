label day21_taiga:
    $ day = timeline_day21
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired2 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro2_sleep at left2
    show keitaro2 tired2 at left2
    with move

    show taiga3_sleep at right2
    show taiga talking4 at right2
    with dissolve

    voice audio.taiga2_v_greeting2a
    t "Oh, hey. Morning, Keitaro."

    show keitaro2 tired3 at left2
    voice audio.keitaro_v_mnn1b
    k "Nnn… You’re up early, Taiga…"

    show taiga talking2 at right2
    voice audio.taiga2_v_disagree1c
    t "Nah, you just wake up late. As always."

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at left2
    show keitaro playful1 at left2
    voice audio.keitaro_v_scheming1b
    k "Hehe, you’re right about that."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, I just noticed. Where are Eduard and Lee?"

    show taiga talking4 at right2
    voice audio.taiga2_v_conjunction1b
    t "They got up over an hour ago. Ever since we started getting along with everyone, they’ve been waking up earlier than usual to hang out."

    show keitaro talking1 at left2
    voice audio.keitaro_v_compliment1b
    k "Aww, that’s great!"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah, they've been stuck to me for so long, so it’s nice to see them making new friends. "
    t "And it's obviously because of you."

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_question6
    k "W-What? Why me?"

    show taiga talking4 at right2
    voice audio.taiga2_v_conjunction3c
    t "Well, you’re the one who got them to start opening up. "
    t "Remember when we were hiking to the beach? That was the first time they really talked with someone else."

    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_aah2
    k "Ack… B-But they talk like that with you too, right?"

    show taiga thinking1 at right2
    voice audio.taiga2_v_thinking2c
    t "Unlike you, my patience’s pretty short. You know how those two can get annoying and obnoxious, so I shut ‘em down when I don’t feel like it."

    show taiga laugh1 at right2
    voice audio.taiga2_v_laugh1b
    t "Hehe. So, kudos to you."

    hide keitaro2_sleep
    hide keitaro2 akward2
    show keitaro_sleep at left2
    show keitaro compassion1 at left2
    voice audio.keitaro_v_taiga6
    k "I-I really don’t wanna take all the credit, Taiga. You helped them too! "
    k "I mean… You were their friend for so long, and even if things weren’t perfect, you three still enjoyed each other’s company! Just like real friends do!"

    show taiga sigh1 at right2
    voice audio.taiga2_v_annoyed1c
    t "Sheesh… You really can’t accept a compliment, can you?"

    show taiga compassion3 at right2
    t "And how can you be so cheesy when you just woke up? Ugh.."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "Well, you started it~ "

    show taiga surprised1 at right2
    voice audio.taiga_v_surprised4b
    t "G-Gah…!"

    show keitaro playful1 at left2
    voice audio.keitaro_v_scheming1b
    k "Ahehe…"

    show taiga talking4 at right2
    voice audio.taiga2_v_conjunction2b
    t "A-Anyway, we should get dressed and figure out what to do for this fundraiser."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, right! Why don’t we go out and see what we can find?"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree2b
    t "Sure."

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
    play music camping_time loop

    show goro_camp at p4_1
    show goro talking3 at p4_1
    show yoshinori_camp at p4_2
    show yoshinori normal1 at p4_2
    show aiden_camp at p4_3
    show aiden normal1 at p4_3
    show yuri_camp_cap at p4_4
    show yuri normal1 at p4_4
    voice audio.goro_v_agree3a
    g "…And lastly, the permits that need to be brought to city hall have already been prepared."
    g "The only thing I need to do is ask the mayor to sign them."

    show goro talking1 at p4_1
    voice audio.goro_v_conjunction2b
    g "Either way, that should give us what we need to go around town posting posters and handing out flyers. "

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at p4_3
    show aiden2 surprised1 at p4_3
    voice audio.aiden_v_amazed3
    a "Whoa! You got in with the mayor that quick?! What kind of connections do you have, Gramps?"

    show yuri laugh1 at p4_4
    voice audio.yuri_v_laugh1c4
    yu "Hehe, Dad has been in this business for a long time~ He knows lots of people!"

    hide goro_camp
    hide goro talking1
    show goro2_camp at p4_1
    show goro2 talking7 at p4_1
    voice audio.goro_v_conjunction1d
    g "*ahem* Anyway, I will be travelling to town today, and—"

    show yuri grin2 at p4_4
    voice audio.yuri_v_request2
    yu "Ah, Dad! Can I ask you to run some errands along the way?"

    hide goro2_camp
    hide goro2 talking7
    show goro_camp at p4_1
    show goro talking2 at p4_1
    voice audio.goro_v_agree4a
    g "Of course. What do you need?"

    show yuri talking1 at p4_4
    voice audio.yuri_v_conjunction5d1
    yu "Mr. Springfield and Mr. Fitzpatrick made great progress on the posters and brochures yesterday. They even finished a first draft!"
    yu "We just need to make samples now, but our printer is running low on ink, so we need more to produce everything!"

    show goro talking3 at p4_1
    voice audio.goro_v_agree3b
    g "Alright, I’ll be sure to pick some up while I’m out. "

    hide aiden2_camp
    hide aiden2 surprised1
    show aiden_camp at p4_3
    show aiden talking2 at p4_3
    voice audio.aiden_v_goro7
    a "Oh, Gramps! Since you’re going to the store, mind grabbing some extra ingredients we need for the bake sale? "

    hide goro_camp
    hide goro talking3
    show goro2_camp at p4_1
    show goro2 confused2 at p4_1
    voice audio.goro_v_confused3a
    g "I thought you already got groceries yesterday?"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at p4_3
    show aiden2 talking1 at p4_3
    voice audio.aiden_v_conjunction5c
    a "W-Well… We kinda added something new to the cookies we're making, so we need a few things!"

    hide goro2_camp
    hide goro2 confused2
    show goro_camp at p4_1
    show goro talking3 at p4_1
    voice audio.goro_v_agree1b
    g "Alright, fine. What do you need?"

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at p4_3
    show aiden playful4 at p4_3
    voice audio.aiden_v_offer1b
    a "Already got ya covered! Here’s a list! "

    show goro surprised2 at p4_1
    voice audio.goro_v_surprised3
    g "This is quite the list…"

    show aiden confident2 at p4_3
    voice audio.aiden_v_compassion3b
    a "Haha, don’t worry, Gramps! I guarantee these cookies will be a hit!"

    show goro annoyed2 at p4_1
    voice audio.goro_v_agree4b
    g "*sigh* Fine."

    show yoshinori confused3 at p4_2
    voice audio.yoshinori_v_goro9b
    yo "U-Umm… I-If I may add something to the list, sir?"

    show goro talking2 at p4_1
    voice audio.goro_v_agree3b
    g "I’m going all out anyway. Might as well, Yoshinori."

    show yoshinori talking1 at p4_2
    voice audio.yoshinori_v_conjunction8b
    yo "The wheels on the wagon we'll use for our door-to-door activity are a little rusted and might need lubrication..."

    hide goro_camp
    hide goro talking2
    show goro2_camp at p4_1
    show goro2 talking5 at p4_1
    voice audio.goro_v_agree2b
    g "Understood. Anything else?"

    show aiden talking4 at p4_3
    voice audio.aiden_v_disagree3b
    a "Nope! That’s all, Gramps! Thanks a bunch!"

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_conjunction6a
    yo "On second thought, Sir Goro… Maybe I should join you."
    yo "I think it would be better if you had someone to help you carry everything around."

    hide goro2_camp
    hide goro2 talking5
    show goro_camp at p4_1
    show goro talking7 at p4_1
    voice audio.goro_v_disagree1a
    g "It's fine, you’re busy too. Just stay on your schedule and continue with your tasks."

    show yoshinori talking5 at p4_2
    voice audio.yoshinori_v_agree6b
    yo "A-Alright… "

    hide aiden_camp
    hide aiden talking4
    show aiden2_camp at p4_3
    show aiden2 talking1 at p4_3
    voice audio.aiden_v_compassion2a
    a "Relax, Yoshi. Check out Gramps’ guns, he can handle it!"

    show yuri talking1 at p4_4
    voice audio.yuri_v_agree1g2
    yu "Yeah, my dad usually does groceries back at home anyway~ Believe it or not, he’s pretty good with chores."

    hide goro_camp
    hide goro talking7
    show goro2_camp at p4_1
    show goro2 talking8 at p4_1
    voice audio.goro_v_ignored2
    g "*ehem* if that’s all, then I think it's best if I head off now. "
    g "All of you should go ahead and continue with your designated activities."

    show yoshinori talking2 at p4_2
    voice audio.yoshinori_v_agree5b1
    yo "Roger that, sir!"

    show aiden2 talking2 at p4_3
    voice audio.aiden_v_goodbye2
    a "Seeya later, Gramps!"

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
    play music red_tiger_casual loop
    play bgsound birds loop

    show taiga3_camp at left2
    show taiga normal1 at left2
    show keitaro_camp_camera at right2
    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "It looks like no one's doing their activities in the campgrounds right now."

    show taiga talking4 at left2
    voice audio.taiga2_v_agree3b
    t "Yeah, let’s look somewhere else to see what we can help with."

    show taiga3_camp at p5_1
    show taiga normal1 at p5_1
    show keitaro_camp_camera at p5_2
    show keitaro normal1 at p5_2
    with move

    show goro_camp at p5_5
    show goro sigh1 at p5_5
    with dissolve

    voice audio.goro_v_sigh3
    g "*sigh* I probably should’ve let Yoshinori join me. This list is long."

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_greeting5c
    k "Oh! Good morning, Sir Goro! "

    show taiga3_camp at left
    show taiga normal1 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show goro_camp at right
    show goro talking3 at right
    with move

    voice audio.goro_v_greeting5
    g "Ah, good morning, Mr. Nagame, Mr. Akatora. Are you two heading for your activity now?"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_conjunction2c
    k "A-Actually, sir, we don’t have a specific activity yet… But we did go around and help everyone with theirs yesterday!"

    show goro talking2 at right
    voice audio.goro_v_agree1a
    g "Hmm… I see."

    show keitaro2 confused1 at center
    voice audio.keitaro_v_goro3
    k "Do you need help with anything, Sir Goro? Taiga and I are available!"

    hide goro_camp
    hide goro talking2
    show goro2_camp at right
    show goro2 talking8 at right
    voice audio.goro_v_conjunction4b
    g "Well, I suppose you two are free and have no obligations today…"
    g "I do have some errands to run, would you boys care to help me out then? "

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at center
    show keitaro talking1 at center
    voice audio.keitaro_v_agree2
    k "Of course, sir! We’d be happy to! "

    show taiga confused1 at left
    voice audio.taiga2_v_thinking1c
    t "What kind of errands are they? "

    show goro2 confused3 at right
    voice audio.goro_v_thinking1b
    g "Well, I need to visit city hall to collect some permits, and make a trip to the grocery store to pick up some supplies for your scoutmasters."
    g "You two can help me finish my shopping faster so I can attend my other appointments in time."

    show taiga excited3 at left
    voice audio.taiga2_v_impressed2a
    t "Oh, so that means we get to go around town? Awesome! "

    show goro2 confused1 at right
    voice audio.goro_v_thinking2a
    g "I assume you two are both ready too, so let’s get going?"

    show keitaro talking1 at center
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show goro2 talking3 at right
    voice audio.goro_v_happy2a
    g "Excellent, now follow me."

    hide goro2_camp
    hide goro2 talking3
    with dissolve

    show taiga3_camp at left2
    show taiga smile1 at left2
    show keitaro_camp_camera at right2
    show keitaro talking2 at right2
    with move

    voice audio.keitaro_v_taiga1
    k "I never expected Sir Goro to ask us for help like this. He really has been softening up the last few days!"

    show taiga talking5 at left2
    voice audio.taiga2_v_agree3b
    t "Heh, yeah – he used to be pretty scary, but lately he’s just been like a chill grandpa!"

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_taiga9
    k "T-Taiga! Shh! "

    voice audio.goro_v_hey1d
    g "You boys coming?"

    hide keitaro2_camp_camera
    hide keiatro2 worry1
    show keitaro_camp_camera at right2
    show keitaro talking1 at right2
    show keitaro_sweat1 at right2
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir!"

    voice audio.keitaro_v_rush1
    k "Let’s go, Taiga!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_alley_day with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop

    show keitaro_camp_camera at left
    show keitaro confused1 at left
    show taiga3_camp at center
    show taiga normal1 at center
    show goro_camp at right
    show goro normal1 at right
    voice audio.keitaro_v_thinking3
    k "U-Umm, sir…? I was just looking at this shopping list and there’s a lot here."

    show taiga talking4 at center
    voice audio.taiga2_v_agree3a
    t "And you said you had stuff to do after too. Good thing we tagged along, huh?"

    show goro talking3 at right
    voice audio.goro_v_agree6
    g "Yes. That's why I asked you boys to join me."

    show goro sigh1 at right
    voice audio.goro_v_sigh3
    g "*sigh* I’ve explained to your scoutmasters multiple times about being prepared and planning ahead, but sometimes the lessons don’t sink in."

    show goro talking3 at right
    voice audio.goro_v_conjunction4a
    g "Oh well, lucky for them, the grocery store is along the way to city hall…"
    g "As long as these errands don’t make me late for my meeting, then it’s fine."

    show keitaro confused2 at left
    voice audio.keitaro_v_goro3
    k "If you don’t mind me asking, what are you going to do in city hall, sir? "

    hide goro_camp
    hide goro talking3
    show goro2_camp at right
    show goro2 talking8 at right
    voice audio.goro_v_surprised3
    g "Oh, the first reason is simple—we are applying for a permit to post information about the camp around town, as well as for door-to-door solicitation."

    show taiga confused1 at center
    voice audio.taiga2_v_doubt1a
    t "Huh? Do you really need permission for all of that?"

    show goro2 talking2 at right
    voice audio.goro_v_agree5
    g "Of course! If you don’t require permits, then just anyone can go around town posting whatever they want, or harassing people in their homes."
    g "We don’t want Camp Buddy to give that impression to our potential recruits."

    show keitaro talking2 at left
    voice audio.keitaro_v_agree4b
    k "That’s true… I guess I never thought of it like that…"

    show taiga talking1 at center
    voice audio.taiga2_v_conjunction1c
    t "Yeah, but it all sounds like a hassle. Shouldn’t this be the kind of thing that’s done online nowadays?"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at right
    show goro talking3 at right
    voice audio.goro_v_agree6
    g "Well, you’re correct that it is a time-consuming task, but it’s an important one. And don’t underestimate the power of doing something in person."

    hide goro_camp
    hide goro talking3
    show goro2_camp at right
    show goro2 talking5 at right
    voice audio.goro_v_conjunction2c
    g "People respect you much more when you’re willing to meet them face to face."
    g "Besides, I need the signature of the mayor anyway, and while I’m meeting him I want to discuss a sponsorship from the city."

    show taiga excited3 at center
    voice audio.taiga2_v_impressed3b
    t "W-Woah, that would be big for the camp, right? Do you think we'll get one?"

    hide goro2_camp
    hide goro2 talking5
    show goro_camp at right
    show goro talking7 at right
    voice audio.goro_v_conjunction4c
    g "There’s no guarantee, but I think it's worth a try. People might surprise you!"

    show goro confused1 at right
    voice audio.goro_v_thinking2a
    g "Besides, this is the least I can do—your scoutmasters are doing an excellent job of making sure you all have a great experience at Camp Buddy."
    g "I don’t want to interrupt their progress, so it’s best that I handle these other responsibilities."

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro2_camp_camera at left
    show keitaro2 confused3 at left
    voice audio.keitaro_v_goro3
    k "Don't you want to do the fun activities too, sir?"

    show goro confused2 at right
    voice audio.goro_v_thinking1a
    g "It’s not that I don’t want to, I just think that your scoutmasters can do a better job interacting with you, the newer generation, than I ever could."
    g "I’m pretty sure most of the scouts still find me intimidating, so I prefer to watch over behind the scenes and provide guidance as needed."

    hide goro_camp
    hide goro confused2
    show goro2_camp at right
    show goro2 talking3 at right

    g "And besides, the role of president has many obligations to fill anyway!"

    show keitaro2 talking2 at left
    voice audio.keitaro_v_isee1
    k "T-That makes sense…"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at left
    show keitaro talking1 at left
    k "Although… I think everyone is thankful for the work you do, and aren’t intimidated anymore, sir!"
    k "After all, you’ve already given us things like the beach and waterfall trip this summer! "

    show keitaro talking2 at left
    voice audio.keitaro_v_conjunction2b
    k "All of us behaving and listening just means that we respect you!"

    hide goro2_camp
    hide goro2 talking3
    show goro_camp at right
    show goro playful1 at right
    voice audio.goro_v_cocky2
    g "Heh, you have a way with words, Mr. Nagame. I can definitely see now what Yoshinori saw in you."

    show taiga talking4 at center
    voice audio.taiga2_v_agree3b
    t "Hehe, you can say that again. He worked his magic on me too."

    show goro talking3 at right
    voice audio.goro_v_encourage2
    g "That’s true, Mr. Akatora. I’m well aware of your situation and developments this term. You had a rough start, but I’m glad to see that things have worked out for you."

    hide taiga3_camp
    hide taiga talking4
    show taiga2_camp at center
    show taiga2 worry1 at center
    voice audio.taiga2_v_apology1c
    t "S-Sorry… I know I’ve been a real pain in the ass…"

    show goro talking2 at right
    voice audio.goro_v_compassion4c
    g "Everyone has low points in life, what’s important is how you grow out of them. It’s part of the journey to becoming a better person."
    g "I know Mr. Nagame and Yoshinori had some contribution to your change, but believe it or not, it’s always been in your own hands. And other people can only guide you to it."

    show taiga2 compassion2 at center
    voice audio.taiga_v_goro5
    t "Sir…"

    show goro talking7 at right
    voice audio.goro_v_thinking1b
    g "If you don’t mind, I’d like to know more details as to how everything unfolded. "
    g "I’ve only been able to judge your situation based on Yoshinori’s account and my own observations. I would very much like to hear your side."

    show taiga2 confused1 at center
    voice audio.taiga2_v_doubt1a
    t "A-Are you sure…?"

    show goro talking3 at right
    voice audio.goro_v_agree6
    g "Most definitely. Don’t worry, we have time. It’s still quite a way ahead."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Seeing Sir Goro open up like this was such a surprise…{/i}"
    k "{i}But now, he’s listening to Taiga with sincerity and understanding… I’m glad to see him becoming so comfortable around us!{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}After talking for a while, we all arrived at the grocery store.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound storedoor

    scene bg_taigafx with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_fast loop

    show cg_fade at truecenter
    show fx taiga12a_1 at fx_pos with dissolve
    voice audio.goro_v_agree3b
    g "Alright, my meeting is soon, and I need us to get through this quickly."
    g "We have quite a few items on the list, so let’s split up and make this a quick trip."

    voice audio.keitaro_v_confident2
    k "I can handle the baking supplies, Sir Goro!"

    voice audio.goro_v_worry1a
    g "Are you sure? They’ll be heavy."

    voice audio.keitaro_v_agree4b
    k "I noticed the list didn’t specify which brands to get, and I’m pretty familiar with the stuff that Sir Aiden and Hiro use in the kitchen. So, I think it’s best that I do it!"

    voice audio.goro_v_agree1c
    g "Alright. Take a cart with you and call me if you need any help."

    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    voice audio.goro_v_taiga1a
    g "Mr. Akatora, you go to the hardware department and get the lube for the cart."

    voice audio.taiga2_v_agree1b
    t "Alright."

    voice audio.goro_v_happy1a
    g "I’ll go and collect the ink and paper. We’ll meet at the cash register in fifteen minutes. "

    voice audio.goro_v_question4
    g "Is that clear?"

    voice audio.keitaro_v_yessir1a
    kta "Yes sir!"

    show fx taiga12a_2 at fx_pos with dissolve
    voice audio.keitaro_v_letssee1
    k "Let’s see… I already have two dozen eggs… three bags of sugar…"
    k "Next on my list… five bags of flour."

    voice audio.keitaro_v_amazed2
    k "Wow... This is a lot for some tiny cookies..."
    k "I guess it makes sense since we're trying to sell a lot of them."

    voice audio.keitaro_v_thinking5a
    k "Now, if I remember correctly from yesterday, Sir Aiden and Hiro used almond flour for their recipe…"

    show fx taiga12a_3 at fx_pos with dissolve
    voice audio.keitaro_v_oh3
    k "Oh! There it is!"

    voice audio.keitaro_v_sad3
    k "Man… Does it really need to be that high up?"

    show fx taiga12a_4 at fx_pos with dissolve
    voice audio.keitaro_v_aah2
    k "Nnngh…! I can’t reach it…!"
    st "...?"

    show fx taiga12a_5 at fx_pos with dissolve
    st "Let me get that for you, sir."

    voice audio.keitaro_v_oh7
    k "O-Oh…!"
    st "How many bags do you need?"

    voice audio.keitaro_v_thinking3
    k "F-Five please!"

    show fx taiga12a_6 at fx_pos with dissolve
    st "Here you go, sir! Five bags of almond flour!"

    voice audio.keitaro_v_gratitude3a
    k "T-Thank you…!"
    st "Let me put them in your cart."

    show fx taiga12a_7 at fx_pos with dissolve
    st "All set! Do you need anything else, sir?"


    k "T-That’d be all…! Thanks… Uhh.. Jungkook!"

    show fx taiga12a_8 at fx_pos with dissolve
    st "Huh? Who’s Jungkook?"

    voice audio.keitaro_v_apology2
    k "O-Oh…! I thought that was your name… It’s on your tag…"

    show fx taiga12a_9 at fx_pos with dissolve
    st "Ah, n-no, that's just a friend of mine! I'm actually filling in for him today!"
    hr "My real name's Haruki - it's nice to meet you!"

    voice audio.keitaro_v_greeting2
    k "Nice to meet you too, Haruki! I'm Keitaro!"
    hr "So, Keitaro, do you work at a bakery or something?"

    voice audio.keitaro_v_conjunction2a
    k "Ah, no, I'm actually buying them for our camp! I'm a scout at Camp Buddy!"
    hr "Oh, boy-scout cookies! No wonder you're dressed in that uniform!"
    hr "Haha, that explains all the badges, and patches and-"

    show fx taiga12a_10 at fx_pos with dissolve
    hr "...Is that a camera?"

    voice audio.keitaro_v_agree4b
    k "O-Oh, yes! "
    hr "Don't tell me... You’re one of them?"

    voice audio.keitaro_v_question6
    k "W-What?"

    show fx taiga12a_11 at fx_pos with dissolve
    hr "Those obnoxious paparazzi people!"
    hr "Or maybe you're from that fan club! I told them to stop stalking me!"

    voice audio.keitaro_v_confused1
    k "I-I'm really confused..."

    show fx taiga12a_12 at fx_pos with dissolve
    hr "Hmm... You're lucky you're cute, unlike the usual stalkers."
    hr "You don't wanna know what I do to 'bad boys' like you."

    voice audio.keitaro_v_denial2
    k "I-I'm not a stalker, I swear! I'm just into photography!"

    show fx taiga12a_13 at fx_pos with dissolve
    hr "Oh! Why didn’t you say so in the first place?"
    hr "Haha, it's great that you have a hobby like that! Stick with it and I'm sure you'll go far!"

    voice audio.keitaro_v_thinking2
    k "U-Umm..."
    hr "Aww, did I scare you? I'm really sorry, Keitaro!"

    show fx taiga12a_14 at fx_pos with dissolve
    voice audio.keitaro_v_compassion11
    k "I-It's alright...! I would probably react the same way if people followed me around."
    hr "You're such an understanding guy, Keitaro! Being undercover can get really stressful…"
    k "{i}(There's something really suspicious about this guy... I'm curious what he means when he says he's undercover, but I probably shouldn't ask...){/i}"

    show fx taiga12a_15 at fx_pos with dissolve
    hr "Anyway, I only ever get to work normal jobs like this during the summer, so I'm trying to make the most out of it!"
    hr "I'm always looking for something new to do, and that camp of yours sounds pretty interesting! Do you guys have a lot of activities there?"

    voice audio.keitaro_v_conjunction2b
    k "O-Oh, yes, definitely! That's actually why we're here today - we're gathering a bunch of supplies for a fundraiser we're running!"
    k "Everyone is participating in different ways, from making cookies and posters, to going door to door!"

    show fx taiga12a_16 at fx_pos with dissolve
    hr "Oh wow, really? That's super cool! I'll have to check it out!"

    voice audio.keitaro_v_doubt3
    k "R-Really?! We're actually looking for recruits next summer, too! You can apply if you want!"
    k "I'm sure you'd have a great time!"
    hr "That sounds great! I'll have to free up my schedule for next summer then!"

    voice audio.keitaro_v_excited4a
    k "Awesome! We'd love to see you at camp!"

    show fx taiga12a_17 at fx_pos with dissolve
    play sound radiobeep
    hr "Oops, that's my cue! I've gotta get back to work, but it was nice meeting you, Keitaro! "
    hr "Good luck with your fundraiser!"
    voice audio.keitaro_v_gratitude1
    k "Thank you again for the help, Haruki!"

    show fx taiga12a_18 at fx_pos with dissolve
    voice audio.keitaro_v_laugh4
    k "Well, that was interesting..."

    show fx taiga12a_19 at fx_pos with dissolve
    voice audio.keitaro_v_aah2
    k "Ack! I almost forgot, there's still flavorings to get too!"
    k "I'd better get the rest of the list before Taiga and Sir Goro finish!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_taigafx with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu

    show cg_fade at truecenter
    show fx taiga12b_1 at fx_pos with dissolve
    voice audio.goro_v_thinking2a
    g "Hmm… that salesperson said the ink should be right here… next to the spray paints…"
    db "..."

    show fx taiga12b_2 at fx_pos with dissolve
    play sound spraypaint
    db "*sprays*"

    show fx taiga12b_3 at fx_pos with dissolve
    voice audio.goro_v_hey1a
    g "Hey! What do you think you’re doing?"

    show fx taiga12b_4 at fx_pos with dissolve
    db "Huh?"

    voice audio.goro_v_insult1b
    g "You can't be spraying that indoors! And are you going to pay for it?"

    show fx taiga12b_5 at fx_pos with dissolve
    db "I-I'm just testing it to see if it's good or not..."

    voice audio.goro_v_disagree1a
    g "That's not an excuse to open sealed goods and vandalize the property!"
    db "B-But then how would I know if it's the color I need?"

    voice audio.goro_v_denial2b
    g "The cans have a color code on them."
    db "Nahhh! It’s usually not the same color as what’s inside!"

    show fx taiga12b_6 at fx_pos with dissolve
    play sound spraypaint
    db "*sprays*"

    voice audio.goro_v_surprised
    g "G-Gah!"
    db "See? This one’s much brighter than the packaging says!"

    show fx taiga12b_7 at fx_pos with dissolve
    play sound spraypaint
    db "*sprays a different can*"

    voice audio.goro_v_hey1c
    g "H-Hey…!"
    db "Now this one’s what I need!"

    show fx taiga12b_8 at fx_pos with dissolve
    play sound spraypaint
    db "*sprays another can*"
    db "Oh and this one too!"

    show fx taiga12b_9 at fx_pos with dissolve
    voice audio.goro_v_annoyed2c
    g "G-Give me that! You’re getting paint everywhere!"
    db "H-Hey!"

    show fx taiga12b_10 at fx_pos with dissolve
    play sound candrop
    g "...!!"
    db "Oh… crap…"

    voice audio.goro_v_angry1c
    g "Don’t tell me you weren’t going to pay for those… "
    db "O-Of course I was… hehe… I just need to get a basket… okayseeyabye—"

    show fx taiga12b_11 at fx_pos with dissolve
    voice audio.goro_v_wait2a
    g "Hold it right there. "
    g "If you’re planning to leave this mess behind, AND not pay for those other cans in your jacket, you’re going to get in a lot of trouble."
    db "H-How did you…"

    voice audio.goro_v_annoyed1c
    g "This place has surveillance. I’m sure a clumsy shoplifter like you won’t get away."

    show fx taiga12b_12 at fx_pos with dissolve
    db "W-Wah! Please don’t tell on me..!!"

    show fx taiga12b_13 at fx_pos with dissolve
    db "T-There’s this piece I’m working on and I only need these colors to finish it up…!"

    voice audio.goro_v_confused3a
    g "A piece? Is that some kind of graffiti?"
    db "Y-Yes!"

    show fx taiga12b_14 at fx_pos with dissolve
    voice audio.goro_v_sigh3
    g "*sigh* You’re not making this any easier for yourself, boy."
    g "Do you realize that painting property without permission is considered vandalism, which is a punishable crime?"
    db "Hey, it’s not vandalism!"
    db "Hmph! An old man like you wouldn’t understand anything about art and passion!"

    show fx taiga12b_15 at fx_pos with dissolve
    voice audio.goro_v_angry1b
    g "Art…? Passion? "
    g "It still doesn’t excuse you for trying to steal. If I hadn’t caught you, you’d find yourself behind bars."

    show fx taiga12b_16 at fx_pos with dissolve
    db "Wah! Alright, alright! There, I returned it now, okay…?! Just please don’t tell on me!"
    g "..."

    show fx taiga12b_17 at fx_pos with dissolve
    db "Man… This sucks… That whole week of work for my cool camping piece will just go to waste…"

    voice audio.goro_v_confused3a
    g "Did you just say camping?"
    db "Uhh… Yeah? "

    show fx taiga12b_18 at fx_pos with dissolve
    db "I’m working on this really cool graffiti on that abandoned building near the park! It’s all about nature and camping!"
    db "I thought it’d be cool to put that contrast on such a gloomy looking place! That’s why I needed a bunch of colors too!"
    no "This is something I’ve never tried before, but I make sure I’m still using my signature Noah Reiner style, hehe~!"

    voice audio.goro_v_question3
    g "I see. That is very interesting."
    no "Huh? Really?"

    show fx taiga12b_19 at fx_pos with dissolve
    voice audio.goro_v_agree6
    g "Here’s some cash. Take the spray paints and pay for them."
    no "W-Wha—? "

    show fx taiga12b_20 at fx_pos with dissolve
    voice audio.goro_v_conjunction4a
    g "I have a daughter that has the same passion for art. And if she were here, she would’ve scolded me for negatively judging your medium."
    g "And I think you are working on a good cause."
    no "W-Wait, I thought you said I was doing something bad-"

    voice audio.goro_v_thinking2a
    g "You did say you were painting on an abandoned building. I'm sure painting a mural there won't cause trouble."

    voice audio.goro_v_conjunction3a
    g "Besides, I’m quite fond of fine art and literature as well."
    no "Huhhh… Are you sure I’m not being pranked here?"

    show fx taiga12b_21 at fx_pos with dissolve
    voice audio.goro_v_confident1
    g "Here’s my business card."

    show fx taiga12b_22 at fx_pos with dissolve
    no "Camp Buddy… PRESIDENT?!"

    voice audio.goro_v_greeting3
    g "If you are interested, we'd love to have a creative scout join next year. Your artistic talents would be welcomed."

    show fx taiga12b_23 at fx_pos with dissolve
    no "R-Really?! No one has ever appreciated my work like this! And you haven't even seen it yet!"

    voice audio.goro_v_compassion4a
    g "It's alright. I can tell from the way you're speaking that your passion is genuine."

    show fx taiga12b_24 at fx_pos with dissolve
    g "But you should know that stealing is unforgivable! Don't ever attempt to do it again."
    no "I-I won’t, I promise!"

    voice audio.goro_v_happy1a
    g "Good."
    no "You're alright after all, mister! Who knew I would run into someone cool like you?"

    voice audio.goro_v_goodbye1a
    g "I-I'm glad to have helped. Now run along."
    no "Right! See you later, old man! And thanks for the spray paints!"

    show fx taiga12b_25 at fx_pos with dissolve
    voice audio.goro_v_sigh3
    g "*sigh* I can’t believe I let myself get distracted by that. I should get the ink and paper now."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_taigafx with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu

    show cg_fade at truecenter
    show fx taiga12c_1 at fx_pos with dissolve
    voice audio.taiga_v_thinking3b
    t "Hmm… That weird clerk said that the lubricants are over here..."

    show fx taiga12c_2 at fx_pos with dissolve
    voice audio.taiga2_v_surprised1c
    t "Here’s the one that I need!"

    show fx taiga12c_3 at fx_pos with dissolve
    voice audio.taiga_v_surprised2b
    t "Huh…? What’s that pink-looking thing…?"

    show fx taiga12c_4 at fx_pos with dissolve
    t "Massage oil…? "
    t "Huh, someone must’ve put it on this aisle on accident."

    show fx taiga12c_5 at fx_pos with dissolve
    voice audio.taiga2_v_relief2a
    t "Ahh~ It's been so long since I've had a massage… "
    t "I used to get them all the time last year from..."

    show fx taiga12c_6 at fx_pos with dissolve
    voice audio.taiga_v_surprised4c
    t "GAH, why am I even thinking about that?! "

    show fx taiga12c_7 at fx_pos with dissolve
    voice audio.taiga2_v_thinking2b
    t "I-I guess it wouldn't hurt to grab it just in case…"
    t "I can buy it before Keitaro and Sir Goro notice."

    show fx taiga12c_8 at fx_pos with dissolve
    t "*looks around*"

    show fx taiga12c_9 at fx_pos with dissolve
    voice audio.taiga2_v_annoyed1a
    t "I better hurry up and pay for this!"

    show fx taiga12c_10 at fx_pos with dissolve
    voice audio.taiga2_v_thinking1f
    t "Uhh… I’d like to buy this please… "
    cs "Hmm? What about that other thing in your basket?"

    voice audio.taiga2_v_conjunction3b
    t "I-I'm waiting on some other people before I buy that."

    show fx taiga12c_11 at fx_pos with dissolve
    cs "Ooooh~ Making a secret purchase now, are we?"
    cs "And wow, nice choice of massage oil~ Looks like someone’s gonna have a good time today~!"

    show fx taiga12c_12 at fx_pos with dissolve
    voice audio.taiga_v_rush1a
    t "JUST SCAN IT ALREADY!!!"
    cs "Wahaha! Customers like you are so fun to tease~"

    voice audio.taiga_v_annoyed3b
    t "Mind your own business, would you?!"

    show fx taiga12c_13 at fx_pos with dissolve
    play sound scanner
    cs "One sensual massage oil! That’ll be ten bucks! "

    voice audio.taiga2_v_annoyed1c
    t "Ugh… Here."

    show fx taiga12c_14 at fx_pos with dissolve
    cs "Hey, there’s nothing to be embarrassed about! Who doesn’t love a nice massage, riiiight?"

    voice audio.taiga2_v_panic1a
    t "G-Gah!! D-Don’t you have anything better to talk about?!"

    show fx taiga12c_15 at fx_pos with dissolve
    voice audio.taiga_v_annoyed2a
    t "Tch…"
    cs "Wahaha, sorry, sorry! I couldn’t help myself!"

    show fx taiga12c_16 at fx_pos with dissolve
    cs "It’s rare to see cute boy scouts like you go in this store."
    cs "Anyway, here’s your oil~ I packaged it discreetly, hehe."

    voice audio.taiga2_v_gratitude1a2
    t "T-Thanks…"

    show fx taiga12c_17 at fx_pos with dissolve
    voice audio.keitaro_v_taiga2
    k "Oh, Taiga! Thanks for holding the line!"

    voice audio.taiga2_v_surprised3a
    t "GAH!!!" with vpunch

    show fx taiga12c_18 at fx_pos with dissolve
    voice audio.goro_v_worry3b
    g "W-What the— Are you okay…? "

    voice audio.taiga2_v_agree3e
    t "Y-Yeah…! I-I just got startled…!"
    cs "Oooh, more boy scouts! Why didn’t you tell me you were with your friends?"

    voice audio.taiga_v_donteventhink1
    t "I-It’s none of your business."

    show fx taiga12c_19 at fx_pos with dissolve
    cs "Haha, anyway. Mr. Love-to-Rub here has been waiting for you two."
    cs "He definitely did not make any other purchases aside from what’s in his basket right now."

    voice audio.taiga_v_worry1c
    t "You’ve gotta be kidding me…"

    voice audio.keitaro_v_laugh6
    k "Looks like you’ve made a friend, huh Taiga?"

    voice audio.taiga2_v_disagree2c
    t "Nah. I don’t even know this guy."

    show fx taiga12c_20 at fx_pos with dissolve
    ch "Name’s Chiaki by the way~! "

    voice audio.goro_v_apology2c
    g "Sorry to interrupt but we are kind of in a hurry. Can you please check our items out now?"
    ch "Ah, of course! Sorry I can be a chatterbox sometimes, haha~!"

    show fx taiga12c_21 at fx_pos with dissolve
    voice audio.taiga_v_heh4
    t "Heh… Serves you right, Chit-chat-ki…."

    play sound scanner
    voice audio.goro_v_thinking2a
    g "The staff in this establishment are really… friendly…"

    voice audio.keitaro_v_agree4b
    k "Yeah… I talked to one a while ago too…"
    ch "Here at CocksCo, we just make our time here a lil’ more exciting and fun with our customers."
    ch "Although cleaning up messes or getting shouted at by Karens isn’t too fun sometimes, haha!"

    voice audio.keitaro_v_sad1
    k "I can imagine how tough that can get."
    ch "It’s part of the job~ "
    ch "How 'bout you guys? You’re part of some boy-scout organization, right?"

    voice audio.goro_v_agree6
    g "Yes, we are from Camp Buddy."

    show fx taiga12c_22 at fx_pos with dissolve
    ch "Camp Buddy… where have I heard that before…?"
    ch "Oh! It’s the place that got in a reeeeally bad scandal last year. "

    voice audio.taiga2_v_sad2a
    t "Yikes."

    voice audio.goro_v_conjunction4a
    g "Well, I do not deny the rumors from the past, but Camp Buddy right now definitely has changed for the better."
    ch "That scandal sure ain’t a small one though… You guys have quite the reputation to rebuild."

    voice audio.goro_v_agree6
    g "Yes. We’re actually hoping to get more recruits next year by doing fundraising and improving our facilities."

    show fx taiga12c_23 at fx_pos with dissolve
    ch "Ooh, you've sparked my interest there~ It might be worth checking out the place then."

    voice audio.keitaro_v_agree4b
    k "You should, we’d love to have you! I-If you’re not too busy working, that is."
    ch "Oh this? Nah, it’s only for this summer. I’d rather be outta here doing my thing, honestly."

    voice audio.taiga2_v_confused1a
    t "What’s your real ‘thing’ then?"
    ch "Trust me, it’s nowhere close to being on the register."
    ch "But your camp sounds like it might just be the place for me to work on my skills~"

    show fx taiga12c_24 at fx_pos with dissolve
    voice audio.goro_v_happy2b
    g "We’d be happy to have you next term. Here’s our business card."

    play sound scanner
    ch "Haha, I like you guys. Thanks!"

    show fx taiga12c_25 at fx_pos with dissolve
    ch "And that’ll be three hundred and eleven bucks!"

    voice audio.goro_v_agree4a
    g "Here you go."

    play sound cashregister
    ch "Thanks for your patronage! Shop with us again!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_alley_day with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show taiga3_camp at left
    show taiga normal1 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show goro_camp at right
    show goro talking2 at right
    voice audio.goro_v_conjunction4a
    g "Well, that took longer than expected. I didn’t think we’d be caught up in the supermarket like that."
    g "Perhaps the two of you can return the groceries to the camp for me? I need to proceed to my meetings right away, and I don’t want the ingredients to spoil. "

    show keitaro talking1 at center
    voice audio.keitaro_v_agree4c
    k "O-Of course, sir! We’d be happy to!"

    show goro confused2 at right
    voice audio.goro_v_worry1c
    g "I know there’s a lot and they’re heavy. Are you two sure you can manage?"

    show taiga talking4 at left
    voice audio.taiga2_v_compassion2c
    t "Yeah, no problem."

    show goro talking2 at right
    voice audio.goro_v_happy2a
    g "Good. I’m trusting you boys to be responsible and return straight to camp, alright? No stops or detours."
    g "Please visit Yoshinori as soon as you get there and let him know that I’m at my meetings – I’ll call him within the hour to confirm that you’re both safe."

    hide goro_camp
    hide goro talking3
    show goro2_camp at right
    show goro2 talking2 at right
    voice audio.goro_v_question4
    g "Is that understood?"

    show keitaro talking1 at center
    show taiga talking5 at left
    voice audio.keitaro_v_yessir1a
    kta "Yes, sir!"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at right
    show goro talking3 at right
    voice audio.goro_v_happy1a
    g "Good. Now, off you go. Let’s not waste any more time. "
    g "I’ll see you boys back at camp soon. Thank you again!"

    hide goro_camp
    hide goro talking3
    with dissolve

    show taiga3_camp at left2
    show taiga smile1 at left2
    show keitaro_camp_camera at right2
    show keitaro smile2 at right2
    with move

    voice audio.keitaro_v_laugh4
    k "Sir Goro sure has mellowed out since the sportsfest, hasn’t he?"

    show taiga talking4 at left2
    voice audio.taiga2_v_agree3a
    t "Yeah, I guess since everything’s been going well, the old man’s had no reason to freak out. "
    t "It kinda surprised me that he wanted us to go back by ourselves, though."

    show taiga confused1 at left2
    t "Guess that meeting is really important, huh? "

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree4a
    k "Yeah, it is! I hope it goes well!"

    show taiga talking4 at left2
    voice audio.taiga2_v_conjunction2b
    t "Anyway, let’s go back to the camp and get these groceries delivered."

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree5a
    k "Right!"

    scene cg black with fade
    k "{i}Taiga and I began making our way back to camp carrying all the groceries, chatting along the way to pass time.{/i}"
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_alley_sunset with fade
    $ location = location_town
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_casual loop

    show taiga3_camp at left2
    show taiga normal1 at left2
    show keitaro_camp_camera at right2
    show keitaro confused1 at right2
    voice audio.keitaro_vst9_line1
    k "Oh, what about your other interests, Taiga?"

    show keitaro talking2 at right2
    voice audio.keitaro_vst9_line2
    k "I know you like crafting, but I haven’t really seen you do any other hobbies."

    show taiga thinking3 at left2
    voice audio.taiga_vst9_line1
    t "Hmm… You’re probably gonna be surprised but I’m actually into writing too."

    show keitaro surprised2 at right2
    show keitaro_sweat1 at right2
    voice audio.keitaro_vst9_line3
    k "O-Oh…!"

    show taiga talking2 at left2
    voice audio.taiga_vst9_line2
    t "It’s really not like creative writing though. It’s kinda like what you usually do with your journal."

    hide keitaro_camp_camera
    hide keitaro surprised2
    hide keitaro_sweat1
    show keitaro2_camp_camera at right2
    show keitaro2 awkward2 at right2
    voice audio.keitaro_vst9_line4
    k "R-Really? T-That’s interesting…! "

    show taiga talking4 at left2
    voice audio.taiga_vst9_line3
    t "Remember that book you found when you first moved into our cabin? "

    show keitaro2 worry1 at right2
    voice audio.keitaro_vst9_line5
    k "Y-Yeah, I remember…! Y-You got a little upset when you saw us holding it…"

    show taiga playful2 at left2
    voice audio.taiga_vst9_line4
    t "Psh, duh. There’s no way I’d let anyone read my journal."

    show keitaro2 worry2 at right2
    voice audio.keitaro_vst9_line6
    k "*gulp*"

    show taiga talking5 at left2
    voice audio.taiga_vst9_line5
    t "Though I have to admit, I was surprised to find out that we had that in common."

    voice audio.taiga_vst9_line6
    t "I know writing a diary is cheesy as hell, but I think it’s a really chill way to kill time and let my thoughts out sometimes."

    hide keitaro2_camp_camera
    hide keitaro2 worry2
    show keitaro_camp_camera at right2
    show keitaro talking2 at right2
    voice audio.keitaro_vst9_line7
    k "Yeah, I get what you mean."

    voice audio.keitaro_vst9_line8
    k "And now that I think about it, it’s something I never would’ve expected you to be interested in."

    show taiga confident4 at left2
    voice audio.taiga_vst9_line7
    t "Heh. Told you."

    show keitaro talking3 at right2
    voice audio.keitaro_vst9_line9
    k "A-Although, I haven’t seen you write at all while we’ve been at camp."

    show taiga talking5 at left2
    voice audio.taiga_vst9_line8
    t "Yeah, I haven’t gotten the chance to sit down and update it for a long time."

    show keitaro compassion3 at right2
    voice audio.keitaro_vst9_line10
    k "That makes sense, camp has been so busy lately!"

    show taiga talking4 at left2
    voice audio.taiga_vst9_line9
    t "Now it’s my turn to ask. What’s your-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    voice audio.kieran_vst9_line1
    mys_kieran "Taiga?!"

    show taiga confused1 at left2
    voice audio.taiga_vst9_line10
    t "Huh?"

    show taiga3_camp at p5_4
    show taiga surprised3 at p5_4
    show keitaro_camp_camera at p5_5
    show keitaro surprised3 at p5_5
    with move

    show kieran_casual at p5_1
    show kieran excited2 at p5_1
    with dissolve

    play music old_friend loop
    voice audio.kieran_vst9_line2
    mys_kieran "T-That is you! I thought I recognized that fiery hair!"
    t "!!!"

    show kieran talking3 at p5_1
    show keitaro awkward1 at p5_5
    voice audio.kieran_vst9_line3
    ki "It’s me, Kieran! D-Don’t you remember?"

    hide keitaro_camp_camera
    hide keitaro awkward1
    show keitaro2_camp_camera at p5_5
    show keitaro2 worry2 at p5_5
    k "{i}(K-Kieran?! So, is he the one Taiga kept talking about in his journal?!){/i}"
    k "{i}(What is he doing here?!){/i}"

    show taiga panic3 at p5_4
    voice audio.taiga_vst9_line11
    t "I-I do! It’s just… seeing you is a surprise… "

    show kieran_casual at left
    show kieran laugh1 at left
    show taiga3_camp at center
    show taiga awkward1 at center
    show keitaro2_camp_camera at right
    show keitaro2 awkward1 at right
    with move

    voice audio.kieran_vst9_line4
    ki "Haha! I sure hope it’s a pleasant one!"

    show kieran talking2 at left
    voice audio.kieran_vst9_line5
    ki "So tell me how you’ve been, Taiga! It’s been over a year since we’ve seen each other, you know."

    hide taiga3_camp
    hide taiga awkward1
    show taiga2_camp at center
    show taiga2 shy9 at center
    voice audio.taiga_vst9_line12
    t "Y-Yeah, I’m doing fine."

    show kieran talking5 at left
    voice audio.kieran_vst9_line6
    ki "Looks like you went back to Camp Buddy for the summer, huh? That uniform looks as good on you as I remember."

    show taiga2 worry1 at center
    voice audio.taiga_vst9_line13
    t "T-Thanks. While you… "

    $ renpy.pause (1.0, hard=True)
    show taiga2 talking2 at center
    voice audio.taiga_vst9_line14
    t "You look… different."

    show kieran awkward11 at left
    voice audio.kieran_vst9_line7
    ki "Hehe, yeah… I guess my look has changed since last year, huh?"

    hide taiga2_camp
    hide taiga2 talking2
    show taiga3_camp at center
    show taiga talking3 at center
    voice audio.taiga_vst9_line15
    t "H-How about you, how have you been…?"

    show kieran talking9 at left
    voice audio.kieran_vst9_line8
    ki "Well, if I’m being honest… it’s been a little lonely since camp last year… "

    voice audio.kieran_vst9_line9
    ki "I haven’t talked to any of my friends since then."

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at center
    show taiga2 worry1 at center
    voice audio.taiga_vst9_line16
    t "Oh…"

    show kieran compassion2 at left
    voice audio.kieran_vst9_line10
    ki "And I’ve stopped going to school too. I’m just working a part-time job now, so I don’t feel like a total bum, hehe…"

    show taiga2 shy2 at center
    voice audio.taiga_vst9_line17
    t "I see…"

    show kieran talking5 at left
    voice audio.kieran_vst9_line11
    ki "Aren’t you gonna introduce me to your friend?"

    hide taiga2_camp
    hide taiga2 shy2
    show taiga3_camp at center
    show taiga talking2 at center
    voice audio.taiga_vst9_line18
    t "A-Ah, right… Uhh… this is Keitaro; he’s one of my camp buddies. "

    voice audio.taiga_vst9_line19
    t "Keitaro, Kieran."

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro_camp_camera at right
    show keitaro talking1 at right
    show keitaro_sweat1 at right
    voice audio.keitaro_vst9_line11
    k "H-Hello! It’s nice to meet you."

    show kieran talking3 at left
    voice audio.kieran_vst9_line12
    ki "Nice to meet you too."

    show kieran confused2 at left
    voice audio.kieran_vst9_line13
    ki "Hmm… I don’t think I remember you from last year though. Are you a new camper?"

    show keitaro talking2 at right
    voice audio.keitaro_vst9_line12
    k "Yeah, I just enrolled this term with a friend."

    show kieran excited2 at left
    voice audio.kieran_vst9_line14
    ki "Oh, what a coincidence! Taiga and I enrolled together last year too! We even—"

    hide taiga3_camp
    hide taiga talking2
    show taiga2_camp at center
    show taiga2 shy5 at center
    t "..."

    show kieran confused2 at left
    voice audio.kieran_vst9_line15
    ki "E-Erm… W-Well, I hope everything’s going well this term…!"

    hide taiga2_camp
    hide taiga2 shy5
    show taiga3_camp at center
    show taiga talking2 at center
    voice audio.taiga_vst9_line20
    t "Yeah, it’s definitely been better."

    show kieran confused2 at left
    voice audio.kieran_vst9_line16
    ki "W-What are you guys doing out here though…? Looks like you bought a lot of stuff."

    hide keitaro_sweat1
    show keitaro talking1 at right
    voice audio.keitaro_vst9_line13
    k "Oh, we were just sent out to get some supplies for a fundraising activity."

    show kieran confused3 at left
    voice audio.kieran_vst9_line17
    ki "Huh? That’s a surprise - last year they never let campers go out without supervision. "

    show keitaro talking2 at right
    voice audio.keitaro_vst9_line14
    k "O-Oh, Sir Goro was with us, but he had a meeting to catch. "

    show kieran surprised4 at left
    voice audio.kieran_vst9_line18
    ki "Whoa, really…? The camp president let you two do that? And… he even ran errands with you?!"

    voice audio.kieran_vst9_line19
    ki "Camp Buddy must’ve changed a lot, huh…?"

    show keitaro awkward1 at right
    voice audio.keitaro_vst9_line15
    k "Y-Yeah, I guess it did…!"

    show kieran confused2 at left
    voice audio.kieran_vst9_line20
    ki "Oh, and you guys mentioned a fundraiser, right? What’s that about?"

    show keitaro talking1 at right
    voice audio.keitaro_vst9_line16
    k "We’re actually running a campaign to get more recruits for next year, as well as donations for the camp!"

    show kieran talking3 at left
    voice audio.kieran_vst9_line21
    ki "Oh, I see! Do you guys need any h—"

    show taiga talking1 at center
    voice audio.taiga_vst9_line21
    t "Kieran, sorry, but we gotta go. The scoutmasters are waiting on us to bring them these supplies. "

    show kieran talking5 at left
    voice audio.kieran_vst9_line22
    ki "O-Of course…! Sorry for delaying you guys. "

    show kieran compassion1 at left
    voice audio.kieran_vst9_line23
    ki "It was nice seeing you again, Taiga…"

    hide taiga3_camp
    hide taiga talking1
    show taiga2_camp at center
    show taiga2 worry1 at center
    voice audio.taiga_vst9_line22
    t "Y-Yeah. You too."

    show kieran talking6 at left
    voice audio.kieran_vst9_line24
    ki "H-Hope we get a chance to talk again!"

    show kieran talking2 at left
    voice audio.kieran_vst9_line25
    ki "Bye, Taiga! And you too, Keitaro. Good luck with the campaign…!"

    show keitaro talking1 at right
    voice audio.keitaro_vst9_line17
    k "B-Bye, Kieran! "

    hide keitaro_camp_camera
    hide keitaro talking1
    hide taiga2_camp
    hide taiga2 worry1
    with dissolve

    show kieran sad3 at left
    voice audio.kieran_vst9_line26
    ki "Taiga…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}I can’t believe we just ran into Kieran… {/i}"
    k "{i}After reading so much about him from Taiga’s journal, I didn’t think I’d ever meet him in person. He’s nothing like I ever imagined.{/i}"
    k "{i}Although, the tension between the two of them was obvious… It seemed like Taiga wanted to end the conversation as quickly as possible…{/i}"
    k "{i}I wanted to ask Taiga about the two of them, but he seemed distant the rest of the way back…{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}After a few minutes, we finally made it back to camp and delivered the supplies to the scoutmasters.{/i}"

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

    show taiga2_sleep at left2
    show taiga2 sad1 at left2
    show keitaro_sleep at right2
    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Whew! That walk felt like it was longer than the hike to the beach thanks to those heavy groceries…!"
    k "I’m glad we were able to deliver everyone the supplies they needed though – it seems like the fundraiser is going well still!"

    show taiga2 worry1 at left2
    voice audio.taiga2_v_agree3c
    t "Yeah…"

    show keitaro confused1 at right2
    k "{i}(Taiga seems lost in thought after meeting Kieran…){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Taiga seems lost in thought after meeting Kieran…){/i}{fast}"
        "Change the topic.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro_sleep
            hide keitaro confused1
            show keitaro2_sleep at right2
            show keitaro2 worry2 at right2
            k "{i}(It might be better if I can distract him from it…){/i}"

            hide keitaro2_sleep
            hide keitaro2 worry2
            show keitaro_sleep at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_conjunction1b
            k "Anyway, Taiga~ I noticed that you bought something at the store today!"

            hide taiga2_sleep
            hide taiga2 worry1
            show taiga3_sleep_blush1 at left2
            show taiga panic3 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_surprised4c
            t "GAH…!!"

            hide taiga3_sleep_blush1
            hide taiga panic3
            hide taiga_sweat1
            show taiga2_sleep at left2
            show taiga2 sigh2 at left2
            voice audio.taiga_v_sigh1
            t "*sigh* You caught me, huh?"
        "Continue talking about trivial stuff.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro_sleep
            hide keitaro confused1
            show keitaro2_sleep at right2
            show keitaro2 worry2 at right2
            k "{i}(I guess I’d better not bring it up… Maybe I can distract him instead.){/i}"

            hide keitaro2_sleep
            hide keitaro2 worry2
            show keitaro_sleep at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_conjunction1a
            k "A-Anyway, I was surprised by some of the items on the list! "
            k "Who would have guessed we’d be getting eggs and machine oil on the same trip?"

            show taiga2 compassion2 at left2
            voice audio.taiga2_v_agree3b
            t "Hehe, yeah…"

            show keitaro talking2 at right2
            voice audio.keitaro_v_oh3
            k "And speaking of the store, I noticed that you bought something today!"

            hide taiga2_sleep
            hide taiga2 compassion2
            show taiga3_sleep_blush1 at left2
            show taiga panic3 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_surprised4c
            t "GAH…!!"

            hide taiga3_sleep_blush1
            hide taiga panic3
            hide taiga_sweat1
            show taiga2_sleep at left2
            show taiga2 sigh2 at left2
            voice audio.taiga_v_sigh1
            t "*sigh* You caught me, huh?"
        "Ask about his history with Kieran.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            hide keitaro_sleep
            hide keitaro confused1
            show keitaro2_sleep at right2
            show keitaro2 worry2 at right2
            voice audio.keitaro_v_taiga7
            k "S-So Taiga… It seems like you and Kieran have a history together?"

            show taiga2 worry1 at left2
            voice audio.taiga2_v_agree3d
            t "Y-Yeah, like he mentioned, we came to Camp Buddy together last year."

            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_isee1
            k "I see… You haven’t mentioned him before, though."

            show taiga2 awkward1 at left2
            voice audio.taiga2_v_conjunction3c
            t "W-Well… There was no reason for me to."

            show keitaro2 talking2 at right2
            voice audio.keitaro_v_agree5e
            k "R-Right…"

            hide keitaro2_sleep
            hide keitaro2 talking2
            show keitaro_sleep at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_conjunction1a
            k "A-Anyway, speaking of groceries! I noticed that you bought something while we were at the store."

            hide taiga2_sleep
            hide taiga2 awkward1
            show taiga3_sleep at left2
            show taiga panic3 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_surprised4c
            t "Gah…! How did you…"
        "Talk about the tension between him and Kieran.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot -= 1
            hide keitaro_sleep
            hide keitaro confused1
            show keitaro2_sleep at right2
            show keitaro2 confused2 at right2
            voice audio.keitaro_v_taiga6
            k "S-So Taiga… It seemed like there was a lot of tension between you and Kieran."

            show taiga2 confused1 at left2
            voice audio.taiga_v_confused3b
            t "W-What do you mean? "

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_well2
            k "W-Well it seemed like the two of you would have been close friends, but you just wanted to get away from the conversation…"

            show taiga2 worry3 at left2
            voice audio.taiga2_v_denial1c
            t "N-No, that’s not it at all! We just had groceries to deliver…"

            show keitaro2 worry3 at right2
            voice audio.keitaro_v_isee2
            k "I-I see…"

            hide keitaro2_sleep
            hide keitaro2 worry3
            show keitaro_sleep at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_conjunction1a
            k "A-Anyway, speaking of groceries! I noticed that you bought something while we were at the store."

            hide taiga2_sleep
            hide taiga2 worry3
            show taiga3_sleep at left2
            show taiga panic3 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_surprised4c
            t "Gah…! How did you…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_well1
    k "Well, I noticed when we were unpacking the groceries. You immediately put something in your pocket."

    hide taiga3_sleep
    hide taiga panic3
    hide taiga_sweat1
    show taiga2_sleep at left2
    show taiga2 talking2 at left2
    voice audio.taiga2_v_conjunction1b
    t "I-I was gonna tell you about it right away, but I got distracted…"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh6
    k "Haha, then what is it?"

    show taiga2 shy5 at left2
    t "..."

    show taiga2 shy10 at left2
    voice audio.taiga2_v_here1a
    t "H-Here…"

    show cg_fade at truecenter
    show fx taiga13 at fx_pos with dissolve

    voice audio.keitaro_v_oh6
    k "Oh… Is this-"

    voice audio.taiga2_v_conjunction3c
    t "It’s massage oil. I found it by accident while I was looking for machine lubricant. "
    t "I managed to grab it while you guys were picking up the other stuff, hehe…"

    voice audio.keitaro_v_laugh4
    k "Oh I didn’t know you liked massages!"

    voice audio.taiga2_v_agree3e
    t "Y-Yeah, I kinda discovered that I liked them last year while I was at camp…"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    voice audio.keitaro_v_taiga6
    k "Wait, Taiga… I just noticed…"

    voice audio.taiga2_v_confused1b
    t "W-What...?"

    voice audio.keitaro_v_thinking3
    k "The bottle says… “Aphrodisiac for Men”… Is that why you were so embarrassed about it?"

    voice audio.taiga_v_question1b
    t "Huh? What does that mean?"

    voice audio.keitaro_v_thinking2
    k "I-I think this has a scent that makes you… well… you know…"
    k "…aroused?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    t "!!!"

    hide cg_fade
    hide fx taiga13
    with dissolve

    play music opposites_attract loop
    hide taiga2_sleep
    hide taiga2 shy6
    show taiga3_sleep_blush1 at left2
    show taiga panic4 at left2
    hide keitaro_sleep
    hide keitaro laugh1
    show keitaro2_sleep at right2
    show keitaro2 compassion1 at right2
    voice audio.taiga2_v_hey1f
    t "H-Hey…!! I didn’t know that!! I just saw this randomly and grabbed it…!"
    t "A-And does it really say that or are you just messing with me?!"

    show keitaro2 talking2 at right2
    voice audio.keitaro_v_well1
    k "T-The fine print here says, \"Guaranteed to enhance libido for your most intimate t-\""

    hide taiga3_sleep_blush1
    hide taiga panic4
    show taiga3_sleep_blush2 at left2
    show taiga angry2 at left2
    voice audio.taiga_v_rage2
    t "FUCK!"
    t "Y-You better not be thinking I grabbed it for that!!"

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_denial4
    k "I-I’m not, I swear…! "

    hide taiga3_sleep_blush2
    hide taiga angry2
    show taiga2_sleep_blush1 at left2
    show taiga2 sigh3 at left2
    voice audio.taiga2_v_annoyed1c
    t "How the hell would I have explained this to Sir Goro if he saw it…"

    hide keitaro_sleep
    hide keitaro panic1
    show keitaro2_sleep at right2
    show keitaro2 compassion1 at right2
    voice audio.keitaro_v_compassion8
    k "I don’t think he would judge. W-Well, I know I don’t mind it…"

    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh1
    t "*sigh* This is so embarrassing."

    $ shuffle_menu()
    $ working = False
    menu:
        t "*sigh* This is so embarrassing.{fast}"
        "Pervert.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 1
            show keitaro2 confident1 at right2
            voice audio.keitaro_v_scheming1b
            k "Hehe… You want me to use it on you, don’t you?"

            hide taiga2_sleep_blush1
            hide taiga2 sigh2
            show taiga_sleep_blush1 at left2
            show taiga annoyed4 at left2
            voice audio.taiga2_v_hey1b
            t "H-Hey!! I just told you I didn’t know about that stupid afro-thing!"

            show keitaro2 playful1 at right2
            voice audio.keitaro_v_laugh4
            k "I-I meant… Use it for a massage…! Hehe~"

            hide taiga_sleep_blush1
            hide taiga annoyed4
            show taiga2_sleep_blush1 at left2
            show taiga2 annoyed4 at left2
            voice audio.taiga_v_annoyed4a
            t "Tch. You’re just trying to tease me now, aren’t you?"

            hide taiga2_sleep_blush1
            hide taiga2 annoyed4
            show taiga3_sleep at left2
            show taiga worry1 at left2
            voice audio.taiga2_v_agree3c
            t "But yeah, it’s why I bought it in the first place. I’d look stupid if I tried to use it on myself."
            t "Though I doubt you know how to give a massage."

            show keitaro2 talking2 at right2
            voice audio.keitaro_v_well2
            k "W-Well, I could try…"

            show taiga talking4 at left2
            voice audio.taiga2_v_agree1c
            t "Alright then."
        "We can test it out if you want.":
            $ working = True
            $ score_taigabot += 1
            show keitaro2 playful1 at right2
            voice audio.keitaro_v_scheming1d
            k "W-We can test it out, if you want…"

            show taiga2 talking2 at left2
            voice audio.taiga2_v_conjunction3b
            t "Well… That’s kinda why I bought it in the first place…"
            t "N-Not because of that afro-thingy scent, okay?!"

            hide keitaro2_sleep
            hide keitaro2 playful1
            show keitaro_sleep at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5e
            k "Haha, alright, alright."
            k "It’s gonna be my first time giving a massage though."

            hide taiga2_sleep_blush1
            hide taiga2 talking2
            show taiga3_sleep at left2
            show taiga talking2 at left2
            voice audio.taiga_v_annoyed3b
            t "That’s better than nothing."
        "Relax...":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at right2
            show keitaro compassion3 at right2
            voice audio.keitaro_v_taiga6
            k "Relax, Taiga."
            k "I know you’re pretty exhausted from carrying all those groceries and the walk back."

            show taiga2 worry1 at left2
            voice audio.taiga2_v_agree3d
            t "Well, yeah…"
            t "My body’s a little sore, so I could really use a massage right now."

            show keitaro confused3 at right2
            voice audio.keitaro_v_taiga6
            k "Do you mind if I give you one?"

            show taiga2 thinking5 at left2
            voice audio.taiga2_v_thinking1d
            t "I did buy it thinking of asking you to… "

            show keitaro talking1 at right2
            voice audio.keitaro_v_well1
            k "Ah, then I’d love to give it a try! It’ll be my first time giving a massage!"

            hide taiga2_sleep_blush1
            hide taiga2 thinking5
            show taiga3_sleep at left2
            show taiga talking4 at left2
            voice audio.taiga2_v_agree1b
            t "Hehe, alright then."
        "I'd love to give you a massage though.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_sleep
            hide keitaro2 compassion1
            show keitaro_sleep at right2
            show keitaro playful1 at right2
            voice audio.keitaro_v_perv1b
            k "I’d love to give you a massage though."
            k "It’d be a waste if we didn’t use it, right?"

            show taiga2 worry1 at left2
            voice audio.taiga2_v_agree3d
            t "Well, yeah…"
            t "My body’s a little sore, so I could really use a massage right now."

            show keitaro talking1 at right2
            voice audio.keitaro_v_rush2
            k "Let’s do it then?"

            hide taiga2_sleep_blush1
            hide taiga2 worry1
            show taiga3_sleep at left2
            show taiga confused1 at left2
            voice audio.taiga2_v_wait2c
            t "Wait, do you know how to?"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh4
            k "Not really, but I could try!"

            show taiga talking4 at left2
            voice audio.taiga2_v_agree2b
            t "Hehe, alright then."

    hide taiga3_sleep
    hide taiga talking4
    hide taiga talking2
    show taiga3_undie at left2
    show taiga normal1 at left2
    with dissolve

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at right2
    show keitaro surprised1 at right2
    voice audio.keitaro_v_surprised1b
    k "Wah! Why did you strip?!"

    show taiga confident4 at left2
    voice audio.taiga2_v_sarcastic1a
    t "Duh. How can you oil me up with all my clothes on?"

    show keitaro talking2 at right2
    show keitaro_sweat1 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah, r-right…!"

    show taiga3_undie at left
    show taiga talking4 at left
    with move

    voice audio.taiga2_v_here1c
    t "I’ll lie down over here."

    show keitaro_sleep at left2
    show keitaro awkward1 at left2
    show keitaro_sweat1 at left2
    with move

    show taiga grin1 at left
    voice audio.taiga2_v_laugh2a
    t "Hehe, this is gonna be sweet."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    show screen location
    show screen timeline
    show screen quick_menu
    if score_taigabot > score_taigatop:
        jump day21_taiga_6a
    elif score_taigatop > score_taigabot:
        jump day21_taiga_6b
    else:
        $ choicet = renpy.random.randint(1,2)
        if choicet == 1:
            jump day21_taiga_6a
        elif choicet == 2:
            jump day21_taiga_6b

label day21_taiga_aftermassage:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Despite my protests, Taiga fell asleep instantly… I hurried to grab a towel, cleaning him up and dressing him before anyone came back to the cabin… {/i}"
    k "{i}Even though it took a lot of work to clean up, it was all worth it to finally spend more quality time with Taiga…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_office_night_lightson with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show goro_camp at center
    show goro normal1 at center
    voice audio.goro_v_thinking2b
    g "Hmm… The permits are prepared for Yoshinori tomorrow…"
    g "Now for the broken cabins... We seem to have all the supplies we need..."

    show goro confused2 at center
    voice audio.goro_v_amazed2a
    g "All reports have been updated too... It looks like the last thing on this checklist is to try and look for volunteers to help with the fundraising..."

    play sound doorknock
    $ renpy.pause (1.0, hard=True)
    show goro talking2 at center
    voice audio.goro_v_comein1
    g "Hmm? Come in!"

    show goro_camp at right2
    show goro normal1 at right2
    with move

    show felix_camp at left2
    show felix talking3 at left2
    with dissolve

    voice audio.felix_v_greeting2a
    f "H-Hello, sir."

    show goro talking3 at right2
    voice audio.goro_v_surprised1
    g "Oh, Felix, correct? What can I do for you?"

    show felix talking1 at left2
    voice audio.felix_v_apology3
    f "S-Sorry for bothering you so late in the evening, but I wanted to ask about something..."

    show goro confused3 at right2
    voice audio.goro_v_confused3a
    g "What is it?"

    show felix talking5 at left2
    voice audio.felix_v_conjunction2c
    f "It's about this whole fundraiser, sir... I’ve been trying to find a way to help, but I just can’t seem to figure out where I would be useful."
    f "Not only that, but I don’t really understand the purpose of it…"

    show goro talking1 at right2
    voice audio.goro_v_thinking1a
    g "Hmm? Haven't the scoutmasters explained everything? We're attempting to raise awareness as well as funds for the camp."

    show felix talking2 at left2
    voice audio.felix_v_conjunction3a2
    f "I-I do understand the part about gathering more recruits, but... in regards to the money, doesn't the camp have investors who could clear up the situation?"

    hide goro_camp
    hide goro talking1
    show goro2_camp at right2
    show goro2 talking4 at right2
    voice audio.goro_v_conjunction4b
    g "At the moment, we don’t, but we are trying to find one. I actually spoke with the city mayor today about a sponsorship, but there's no guarantee it will get approved."
    g "For now, the current activities and promotions will help keep us afloat until I can find a sponsor."

    show felix confused1 at left2
    voice audio.felix_v_thinking1b
    f "S-So what you're saying is... if you found an investor, the camp wouldn't be in trouble anymore, right...?"

    hide goro2_camp
    hide goro2 talking4
    show goro_camp at right2
    show goro talking3 at right2
    voice audio.goro_v_agree6
    g "That's a huge part of it, yes."

    show felix talking4 at left2
    voice audio.felix_v_gratitude1d
    f "I see... Thank you for explaining it to me, sir. I think I have a better grasp of the situation now."

    hide goro_camp
    hide goro talking3
    show goro2_camp at right2
    show goro2 talking3 at right2
    voice audio.goro_v_happy2a
    g "Of course. I'm glad to hear a scout like you taking interest in the welfare of the camp. Do you need anything else?"

    show felix talking2 at left2
    voice audio.felix_v_goodbye1a
    f "T-That would be all, sir...! Sorry again for bothering you, goodnight...!"

    hide felix_camp
    hide felix talking2
    with dissolve

    show goro2_camp at center
    show goro2 talking3 at center
    with move

    hide goro2_camp
    hide goro2 talking3
    show goro_camp at center
    show goro relief6 at center
    voice audio.goro_v_cocky4
    g "What an interesting boy… Now, where was I?"
    g "Oh yes, the reports… Let’s see…"

    play sound phone
    $ renpy.pause (1.0, hard=True)
    show goro confused1 at center
    voice audio.goro_v_thinking2a
    g "A phone call this late? What could this be about?"

    play sound phonebutton
    show goro talking3 at center
    voice audio.goro_v_agree6
    g "Hello? Yes, this is Goro Nomoru with Camp Buddy."

    hide goro_camp
    hide goro talking3
    show goro2_camp at center
    show goro2 talking2 at center
    voice audio.goro_v_surprised1
    g "Ah! Yes, I remember you."
    g "What can I do for you?"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at center
    show goro confused1 at center
    g "..."

    hide goro_camp
    hide goro confused1
    show goro2_camp at center
    show goro2 talking1 at center
    voice audio.goro_v_agree1a
    g "Oh I see...! Where did you hear about the fundraiser?"
    g "Your timing is impeccable, and it's just what we're looking for."

    show goro2 talking3 at center
    voice audio.goro_v_agree6
    g "Yes, you can come by tomorrow."
    g "Excellent! We’ll see you then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day22_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
