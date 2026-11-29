label day32_hunter:
    $ day = timeline_day32
    $ day_num = "Day 32"
    $ time = timeline_timeday
    $ location = location_messhall
    scene bg_messhall_day_crowd with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound messhall loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hunter_camp at p5_2
    show hunter thinking2 at p5_2
    show keitaro_camp at p5_3
    show keitaro awkward1 at p5_3
    show hiro_camp at p5_4
    show hiro craving1 at p5_4
    show yoichi_camp at p5_5
    show yoichi normal1 at p5_5
    voice audio.hiro_v_mmm1
    hi "Mmm~ Lunch is so yummy as always!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_agree3a
    n "I agree, Hiro! I'm glad Hunter's parents were still able to get a taste of Sir Aiden’s cooking before they left last night."

    show yoichi confused1 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "And speaking of Twinkerbell, he barely opened his mouth since last night."

    show yoichi talking1 at p5_5
    voice audio.yoichi_v_rush4d
    yi "Come on and spill already. Did we just waste all that time complimenting him in front of his folks last night or what?"

    hide hunter_camp
    hide hunter thinking2
    show hunter2_camp at p5_2
    show hunter2 thinking1 at p5_2
    voice audio.hunter_v_doubt2
    hu "U-Umm… How should I say this…?"
    k "{i}(Hunter’s been a little quiet since this morning… It looks like he’s still thinking a lot about last night…){/i}"

    hide hunter2_camp
    hide hunter2 thinking1
    show hunter_camp at p5_2
    show hunter talking2 at p5_2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well… I'm honestly not sure, guys. They left right after I told them… "

    hide hiro_camp
    hide hiro craving1
    show hiro2_camp at p5_4
    show hiro2 sad1 at p5_4
    voice audio.hiro_v_thinking3a
    hi "That doesn’t sound good."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_1
    show natsumi2 thinking1 at p5_1
    voice audio.natsumi_v_question1
    n "Did they say no…?"

    show hunter talking3 at p5_2
    voice audio.hunter_v_conjunction2c
    hu "They actually didn’t decide on it just yet… But I don't think they liked the idea of me going to art school at all."
    hu "I should’ve known, though… Ever since I was little, they already had plans for my future and never settled for anything else…"

    show natsumi2 confused2 at p5_1
    voice audio.natsumi_v_but3
    n "But do you think there’s still a slight chance they can send you to art school, Hunter?"

    show hunter talking2 at p5_2
    voice audio.hunter_v_conjunction4e
    hu "Seeing it in their eyes last night… I just know this isn’t what they want for me…"

    show hunter shy2 at p5_2
    voice audio.hunter_v_mnn1b
    hu "I can’t even remember any other time I’ve tried convincing them to do anything like this either… This is the first time I’ve ever asked for something so big..."

    show hiro2 confused2 at p5_4
    voice audio.hiro_v_doubt1
    hi "That’s so weird… Your parents really seemed happy with how things were going for you and your art when we were talking about it with them, Hunter…"

    show hunter talking2 at p5_2
    voice audio.hunter_v_doubt2
    hu "W-Well, they are… It’s just… I think they were caught off guard by what I was asking."

    show hunter worry2 at p5_2
    voice audio.hunter_v_denial4
    hu "But even though they said they’d consider it… I just know that they’re not going to agree to something so big..."

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p5_5
    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology2
    yi "Hmph. Well, if you ask me, they’re just being stubborn and selfish as hell. "

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at p5_1
    show natsumi angry2 at p5_1
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi! You’re not making Hunter’s situation any better!"

    hide yoichi2_camp
    hide yoichi2 angry2
    show yoichi_camp at p5_5
    show yoichi talking1 at p5_5
    voice audio.yoichi_v_hey1
    yi "Hey, I’m just telling it like it is. We all know how much Twinkerbell here wants to go to an art school or something like that."
    yi "I don’t think you even need to ask anyone’s permission for stuff about your own life! "

    show yoichi annoyed1 at p5_5
    voice audio.yoichi_v_hunter6e
    yi "Just do what you gotta do to get what you want, Twinkerbell! "

    hide hiro2_camp
    hide hiro2 sad1
    show hiro_camp at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_rush4
    hi "Oh come on, Wolfboy! They’re his parents! Hunter doesn’t wanna disappoint them!"
    hi "Hunter loves his art as much as he loves his parents. That’s why he wants to make them proud too!"

    show hiro talking3 at p5_4
    voice audio.hiro_v_conjunction2a
    hi "Instead of getting what he ‘wants’, Hunter’s gotta decide what makes him happy first! Whether he follows his parents or not!"

    show natsumi sad2 at p5_1
    voice audio.natsumi_v_but3
    n "But try to think of it this way, guys… Hunter’s parents really are the best people to know what’s right for him. "
    n "Adding to that, Hunter is their only son. So it’s only natural for them to be careful about his future."

    show natsumi talking3 at p5_1
    voice audio.natsumi_v_conjunction8b
    n "From what I see, it is quite thoughtful of Hunter's parents to have worked on a solid path in the future set for him! "

    show hunter sad1 at p5_2
    hu "..."

    show keitaro sad1 at p5_3
    k "{i}(Everyone’s having different advice about this matter... I should say something before he gets too frustrated or confused.){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Everyone’s having different advice about this matter... I should say something before he gets too frustrated or confused.){fast}{/i}"
        "Yoichi has a point.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at p5_3
            show keitaro2 thinking1 at p5_3
            voice audio.keitaro_v_thinking1
            k "You guys... I think Yoichi might have a point."

            show keitaro2 worry1 at p5_3
            voice audio.keitaro_v_well1
            k "Hunter's parents are being a bit selfish. They know what he wants now… but they might know they’re only seeing things their way. "

            show yoichi talking1 at p5_5
            voice audio.yoichi_v_confident5b
            yi "See? Even Frogboy knows I'm right."

            hide hiro_camp
            hide hiro talking3
            show hiro2_camp at p5_4
            show hiro2 confused1 at p5_4
            voice audio.hiro_v_but1a
            hi "I get what you mean, but that doesn’t mean Hunter has to go against his parents."

            hide natsumi_camp
            hide natsumi talking3
            show natsumi2_camp at p5_1
            show natsumi2 sad2 at p5_1
            voice audio.natsumi_v_agree8d
            n "Yeah… Besides, wouldn’t that make things worse? Hunter’s parents might think he’s actually rebelling. "

            show keitaro2 thinking3 at p5_3
            voice audio.keitaro_v_well2
            k "W-Well, I didn’t say I agree with everything Yoichi said…"
            k "I still think Hunter should ask his parents’ permission for his school, of course. "

            hide hiro2_camp
            hide hiro2 confused1
            show hiro_camp at p5_4
            show hiro confused2 at p5_4
            voice audio.hiro_v_thinking3a
            hi "Maybe we can ask Hunter what he thinks about this."

            hide natsumi2_camp
            hide natsumi2 sad2
            show natsumi_camp at p5_1
            show natsumi talking2 at p5_1
            voice audio.natsumi_v_agree3a
            n "That's right! Well, Hunter? Do you agree with Yoichi's suggestion?"

            hide hunter_camp
            hide hunter thinking2
            show hunter2_camp at p5_2
            show hunter2 talking2 at p5_2
            voice audio.hunter_v_conjunction4c2
            hu "O-Oh… Well... I-"
        "Hiro has a point.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at p5_3
            show keitaro2 thinking1 at p5_3
            voice audio.keitaro_v_thinking1
            k "I think Hiro made a good point, guys."

            show keitaro2 worry1 at p5_3
            voice audio.keitaro_v_well1
            k "I think what really matters is that Hunter is happy with whatever decision he makes…"
            k "But at the same time, he can't just go after his art and disappoint his parents. "

            show hiro angry1 at p5_4
            voice audio.hiro_v_conjunction2a
            hi "And he can't just follow his parents forever either. He's gotta understand both sides before he can make that decision on his own."

            show yoichi annoyed1 at p5_5
            voice audio.yoichi_v_whatever1
            yi "Pfft, whatever. Let's just ask Twinkerbell what he thinks already."

            show natsumi talking2 at p5_1
            voice audio.natsumi_v_agree4a
            n "That's right! Well, Hunter? Do you agree with Hiro's suggestion?"

            hide hunter_camp
            hide hunter thinking2
            show hunter2_camp at p5_2
            show hunter2 talking2 at p5_2
            voice audio.hunter_v_conjunction4c2
            hu "O-Oh… Well... I-"
        "Natsumi has a point.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at p5_3
            show keitaro2 talking2 at p5_3
            voice audio.keitaro_v_conjunction2c
            k "Actually, Natsumi... you have a point…"

            show keitaro2 worry1 at p5_3
            k "It's only natural for Hunter's parents to want to take care of their son like this."
            k "And everything they've set for his future really makes me believe he'd be a successful person."

            show keitaro2 sad2 at p5_3
            voice audio.keitaro_v_conjunction1c
            k "At the same time, though... If Hunter decided to follow his parents, he would just lose the future he really wants. "

            show yoichi annoyed4 at p5_5
            voice audio.yoichi_v_annoyed5a1
            yi "Ugh, can't you just cut to the chase, and ask Twinkerbell what he thinks first?"

            show natsumi talking2 at p5_1
            voice audio.natsumi_v_agree8d
            n "Yeah, Hunter! What do you think?"

            hide hunter_camp
            hide hunter thinking2
            show hunter2_camp at p5_2
            show hunter2 talking2 at p5_2
            voice audio.hunter_v_conjunction4b1
            hu "O-Oh… Well... I-"
        "Let's not overwhelm Hunter.":
            $ working = True
            $ score_hunter += 1
            hide keitaro_camp
            hide keitaro sad1
            show keitaro2_camp at p5_3
            show keitaro2 worry1 at p5_3
            voice audio.keitaro_v_guys1a
            k "Guys, I think we should stop for a second. We're overwhelming Hunter with all this."

            show keitaro2 worry2 at p5_3
            voice audio.keitaro_v_well2
            k "Look, I know everyone's got different ideas for what Hunter should do, and how he should feel. And all of them are helpful in their own way, but..."

            show keitaro2 thinking1 at p5_3
            voice audio.keitaro_v_thinking1
            k "I think the best thing we can do right now is give Hunter and his parents time to think about everything. This takes a lot of thought and time, after all."

            show hunter shy1 at p5_2
            voice audio.hunter_v_keitaro6a
            hu "Keitaro..."

            hide hunter_camp
            hide hunter shy1
            show hunter2_camp at p5_2
            show hunter2 talking3 at p5_2
            voice audio.hunter_v_err1a
            hu "But I agree, though... M-Maybe once we’ve had a little space to think about this… it’ll all be clearer."

    show natsumi_camp at p6_2
    show natsumi surprised1 at p6_2
    show hunter2_camp at p6_3
    show hunter2 surprised1 at p6_3
    show keitaro2_camp at p6_4
    show keitaro2 worry1 at p6_4
    show hiro_camp at p6_5
    show hiro surprised1 at p6_5
    show yoichi_camp at p6_6
    show yoichi normal1 at p6_6
    with move

    show yuri_camp at p6_1
    show yuri talking2 at p6_1
    with dissolve

    voice audio.yuri_v_surprised1a
    yu "Ah! There you are, Hunter…! "
    yu "I’m sorry for intruding, boys, but...."

    show yuri confused2 at p6_1
    voice audio.yuri_v_hunter5b
    yu "Hunter, dear, will you come with me to the office for a moment?"

    hide hunter2_camp
    hide hunter2 surprised1
    show hunter_camp at p6_3
    show hunter talking2 at p6_3
    voice audio.hunter_v_agree3d2
    hu "Oh… Me…? Alright…"

    voice audio.hunter_v_goodbye1
    hu "I’ll see you around, guys."

    hide hunter_camp
    hide hunter talking2
    hide yuri_camp
    hide yuri confused2
    with dissolve

    show natsumi_camp at p4_1
    show natsumi confused1 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 confused1 at p4_2
    show hiro_camp at p4_3
    show hiro confused1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    with move

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_4
    show yoichi2 confused1 at p4_4
    voice audio.yoichi_v_conjunction1e
    yi "Well, that was weird."

    hide hiro_camp
    hide hiro confused1
    show hiro2_camp at p4_3
    show hiro2 confused2 at p4_3
    voice audio.hiro_v_thinking3a
    hi "That sounded important. I wonder what's going on.."

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p4_1
    show natsumi2 sigh1 at p4_1
    voice audio.natsumi_v_sigh1
    n "Ms. Yuri did look a bit worried. I hope this has nothing to do with Hunter’s parents…"

    show yoichi2 thinking1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "After what Twinkerbell told us about last night, who else could it be?"

    show hiro2 confused1 at p4_3
    voice audio.hiro_v_keitaro7
    hi "Can't you tell us any more details about how things exactly happened, Keitaro?"

    hide yoichi2_camp
    hide yoichi2 confused1
    show yoichi_camp at p4_4
    show yoichi talking1 at p4_4
    voice audio.yoichi_v_agree9a1
    yi "Yeah! Did Buttcheeks come out in just an apron again? Or maybe Frogboy did something awkward like go lovey-dovey with Twinkerbell in front of ‘em? "

    show keitaro2 worry1 at p4_2
    voice audio.keitaro_v_well2
    k "Well, nothing like that, Yoichi. I mean, Hunter’s parents are nice people, and you all saw that…"
    k "But if you guys really wanna know what happened… "

    show keitaro2 sad2 at p4_2

    k "We actually showed them all the works Hunter’s done so far in camp…"
    k "We were hoping they’d see just how serious Hunter is with his art, and maybe make them see that sending him to art school is worth it."

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_3
    show hiro talking2 at p4_3
    voice audio.hiro_v_doubt1
    hi "Really?! That totally should’ve been enough to convince them! "
    hi "I mean… come on. Hunter’s drawings are super amazing!"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at p4_1
    show natsumi confused1 at p4_1
    voice audio.natsumi_v_question1
    n "What exactly did they say when they saw Hunter’s works, Keitaro?"

    show keitaro2 talking2 at p4_2
    voice audio.keitaro_v_conjunction2b
    k "They were actually really impressed when we first showed them the campaign poster…"
    k "But when Hunter kept showing more and more of his works, they started getting curious why he was doing it."

    show keitaro2 thinking1 at p4_2
    voice audio.keitaro_v_well1
    k "And that’s when Hunter told them he wanted to make his art as a profession by attending an art school…"
    k "After that, they got really quiet. And we felt a lot of hesitation in their eyes..."

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p4_4
    show yoichi2 sigh1 at p4_4
    voice audio.yoichi_v_sigh1
    yi "*sigh* I knew my gut was right about his folks. "

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p4_1
    show natsumi2 talking2 at p4_1
    voice audio.natsumi_v_doubt3
    n "M-Maybe his parents actually gave his plan some thought and will agree to support him in the end…! "
    n "It’s just like Hunter said, maybe they just need more time!"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at p4_3
    show hiro2 talking3 at p4_3
    voice audio.hiro_v_unsure1
    hi "I think that’s just wishful thinking by now, Natsumi… "

    show yoichi2 angry5 at p4_4
    voice audio.yoichi_v_annoyed2
    yi "Even if we did wanna help Twinkerbell, it’s not like we can just butt into their family stuff."

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at p4_1
    show natsumi talking3 at p4_1
    voice audio.natsumi_v_agree3a
    n "I agree, Yoichi, especially after they saw how much we supported Hunter’s passion yesterday. They might mistake that for something else…"

    show keitaro2 talking3 at p4_2
    voice audio.keitaro_v_well1
    k "But you guys do have a point, though… If there’s one thing we have in common with Hunter’s parents, it’s that we just want to see Hunter happy."

    hide keitaro2_camp
    hide keitaro2 talking3
    show keitaro_camp at p4_2
    show keitaro talking2 at p4_2
    voice audio.keitaro_v_confident1
    k "I’m still not giving up on this. I know it sounds crazy, but I’m sure there’s still a way for Hunter to follow both his dream and his parents’ wishes in the end."
    k "For now, let’s just wait until Hunter gets back, so we can all talk to him about it. "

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

    show goro_camp at left
    show goro normal1 at left
    show yuri_camp at center
    show yuri sad1 at center
    show hunter_camp at right
    show hunter confused1 at right
    voice audio.hunter_v_greeting1
    hu "G-Good afternoon, scoutmasters…!"

    hide goro_camp
    hide goro normal1
    show goro2_camp at left
    show goro2 talking2 at left
    voice audio.goro_v_hunter1e
    g "Ah… Welcome, Mr. Springfield."

    show hunter confused2 at right
    voice audio.hunter_v_doubt2
    hu "W-What did you need me for, Ms. Yuri?"

    show yuri worry1 at center
    yu "..."

    show hunter confused1 at right
    voice audio.hunter_v_yuri4
    hu "M-Ms. Yuri?"

    show yuri sad3 at center
    voice audio.yuri_v_conjunction5b
    yu "Well… we just received a phone call from your parents..."

    show hunter surprised3 at right
    voice audio.hunter_v_surprised2
    hu "O-Oh! What was it about?"

    show yuri sad2 at center
    voice audio.yuri_v_hunter2a
    yu "Hunter… Your parents… they… "

    play music winter_wolf_slow loop
    show yuri sigh1 at center
    voice audio.yuri_v_sigh1
    yu "They have informed us that they will be fetching you from the camp early... "

    show hunter surprised2 at right
    voice audio.hunter_v_question3b
    hu "W-What?! B-But why? The term isn’t over yet!"

    show yuri sad1 at center
    voice audio.yuri_v_conjunction5c2
    yu "They’ve told us that what Camp Buddy has been teaching you hasn't really been in line with their plans for you."

    show hunter worry2 at right
    voice audio.hunter_v_denial2
    hu "B-But they said… they were proud of enrolling me here!"

    hide goro2_camp
    hide goro2 talking2
    show goro_camp at left
    show goro sad2 at left
    voice audio.goro_v_apology2b
    g "I'm sorry, Hunter. We did what we could to convince them to at least allow you to finish the few remaining days left for this term."

    show goro worry2 at left
    voice audio.goro_v_conjunction2d
    g "However, your parents told me that their decision is final. And we can't just choose to keep you here, I'm afraid…"

    show yuri worry2 at center
    voice audio.yuri_v_apology3
    yu "I'm so sorry, dear... They told us they'll be here to pick you up, first thing in the morning..."
    yu "I wanted to tell you in private first…"

    show hunter angry4 at right
    voice audio.hunter_v_disagree3
    hu "N-No! I-I don't understand! This isn’t what’s supposed to happen!" with vpunch

    show yuri surprised3 at center
    yu "...!"

    show goro surprised3 at left
    g "..."

    show hunter angry2 at right
    voice audio.hunter_v_angry6a
    hu "T-This is so unfair!"

    hide hunter_camp
    hide hunter angry2
    with dissolve

    show yuri_camp at right2
    show yuri panic1 at right2
    with move

    voice audio.yuri_v_hunter6c
    yu "W-Wait, Hunter—"

    hide goro_camp
    hide goro surprised3
    show goro2_camp at left
    show goro2 worry3 at left
    voice audio.goro_v_yuri6
    g "Yuri."
    g "Maybe it’s best to just let him be for a moment… I’m sure the boy is feeling quite shaken right now."

    show yuri worry2 at right2
    voice audio.yuri_v_goro1c
    yu "Dad…"

    show yuri sad1 at right2
    yu "..."

    show yuri sigh2 at right2
    voice audio.yuri_v_sigh1
    yu "*sigh* The poor boy... I hope he'll be alright..."

    hide goro2_camp
    hide goro2 confused3
    show goro_camp at left
    show goro sigh1 at left
    voice audio.goro_v_conjunction4b
    g "I’m sure Mr. Springfield is mature enough to understand…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_campsite_sunset with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_camp at center
    show keitaro worry1 at center
    k "{i}(Ah… It’s so late already and I still haven’t seen Hunter at all.){/i}"
    k "{i}(I wonder if his talk with Ms. Yuri went alright.){/i}"

    play music spring_bunny_slow loop
    show keitaro_camp at p5_1
    show keitaro surprised1 at p5_1
    with move

    show hunter2_camp at p5_5
    show hunter2 sad1 at p5_5
    with dissolve

    voice audio.hunter_v_sniffcry1b
    hu "*sniff* *sniff*"

    show keitaro confused2 at p5_1
    k "{i}(Is that… Hunter?){/i}"

    hide hunter2_camp
    hide hunter2 sad1
    show hunter_camp at p5_5
    show hunter worry1 at p5_5
    hu "...!!"

    show keitaro surprised3 at p5_1
    k "{i}(Is he… crying?!){/i}"

    hide hunter_camp
    hide hunter worry1
    with moveoutright

    show keitaro panic2 at p5_1
    voice audio.keitaro_v_hunter11
    k "H-Hunter— wait!"

    show keitaro_camp at center
    show keitaro panic2 at center
    with move

    show yuri_camp at right2
    show yuri surprised2 at right2
    with dissolve

    show keitaro_camp at left2
    show keitaro surprised1 at left2
    with move

    voice audio.yuri_v_surprised1a
    yu "A-Ah, Keitaro…!"

    voice audio.keitaro_v_yuri4
    k "M-Ms. Yuri! "

    show yuri talking4 at right2
    voice audio.yuri_v_worry1
    yu "What’s going on, Keitaro? Why are you in such a hurry?"

    show keitaro worry1 at left2
    voice audio.keitaro_v_oh3
    k "I-It’s Hunter…! I just saw him crying and running away…!!"

    show yuri panic1 at right2
    voice audio.yuri_v_ohdear2
    yu "Oh, no…"

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_yuri3
    k "W-What happened, Ms. Yuri? Did something go wrong at the office earlier?"

    show yuri worry3 at right2
    voice audio.yuri_v_conjunction5b
    yu "W-Well… I don’t want to be the one to tell this to you but…"
    yu "We received some bad news from Hunter's parents... "

    show yuri sad1 at right2
    voice audio.yuri_v_thinking2
    yu "It seems they’ve have decided to withdraw him from the camp early…"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_question4
    k "What?! W-Wait! T-That doesn't make any sense!" with vpunch

    show yuri sigh1 at right2
    voice audio.yuri_v_sigh1
    yu "I was informed that he would be fetched from the camp grounds by morning…"

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "W-Why would they do that?!"

    show yuri worry3 at right2
    voice audio.yuri_v_conjunction5b
    yu "Unfortunately, it was a decision neither me nor my father could argue with…"
    yu "I… I do wish there was something I could do, Keitaro, but..."

    $ shuffle_menu()
    $ working = False
    menu:
        yu "I… I do wish there was something I could do, Keitaro, but...{fast}"
        "What will happen to him now?":
            $ working = True
            $ score_hunter -= 2
            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_yuri3
            k "What’s going to happen to Hunter now, Ms. Yuri?"

            show yuri sad4 at right2
            voice audio.yuri_v_keitaro6
            yu "I’m honestly not sure, Keitaro. All I know is that Hunter is going to leave tomorrow and isn’t going to be able to finish the summer term."

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_worry2b
            k "Oh, no…"

            show yuri sigh2 at right2
            voice audio.yuri_v_ohdear1
            yu "Hunter must feel very troubled right now…"
            yu "I think it might be best for you to go after him, Keitaro."

            show keitaro2 confused1 at left2
            voice audio.keitaro_v_surprised6
            k "M-Me?"

            show yuri sad2 at right2
            voice audio.yuri_v_conjunction5a
            yu "If he really is leaving Camp Buddy soon, then he needs someone to convince him that everything will still be alright."
            yu "And there isn’t anyone else who can do that but you, Keitaro…"

            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_agree5e
            k "A-Alright, Ms. Yuri. I’ll try…!"
        "I need to give him time.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_camp
            hide keitaro panic1
            show keitaro2_camp at left2
            show keitaro2 sigh2 at left2
            voice audio.keitaro_v_sigh5
            k "I think Hunter needs some time alone…"

            show yuri sad1 at right2
            voice audio.yuri_v_keitaro6
            yu "I’m not so sure about that Keitaro…"

            show yuri sigh2 at right2
            voice audio.yuri_v_ohdear1
            yu "Hunter must feel very troubled right now…"
            yu "I think it might be best for you to go after him, Keitaro."

            show keitaro2 confused1 at left2
            voice audio.keitaro_v_surprised6
            k "M-Me?"

            show yuri sad2 at right2
            voice audio.yuri_v_conjunction5a
            yu "If he really is leaving Camp Buddy soon, then he needs someone to convince him that everything will still be alright."
            yu "And there isn’t anyone else who can do that but you, Keitaro…"

            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_agree5e
            k "A-Alright, Ms. Yuri. I’ll try…!"
        "I have to make sure he's alright!":
            $ working = True
            $ score_hunter += 1
            show keitaro angry1 at left2
            voice audio.keitaro_v_yuri2
            k "I’ve gotta make sure Hunter is alright…!"
            k "Especially after finding out about his parents' decision. He must be devastated!"

            show yuri surprised1 at right2
            voice audio.yuri_v_surprised1a
            yu "Ah, yes, Keitaro! I think it’s best that you check on him right now…!"

            show yuri sad2 at right2
            voice audio.yuri_v_conjunction5a
            yu "If he really is leaving Camp Buddy soon, then he needs someone to convince him that everything will still be alright."
            yu "And there isn’t anyone else who can do that but you, Keitaro…"

            show yuri angry3 at right2
            voice audio.yuri_v_goodbye2a
            yu "Now, please go follow him, and see if he’s okay. He needs you now more than ever!"

            show keitaro angry1 at left2
            voice audio.keitaro_v_ofcourse1
            k "Of course, Ms. Yuri…! I’ll go to him now!"
        "Hunter needs me!":
            $ working = True
            $ score_hunter += 2
            show keitaro angry1 at left2
            voice audio.keitaro_v_yuri2
            k "I need to follow Hunter, right now! He needs me more than ever…!"
            k "Especially after finding out about his parent’s decision. He must be devastated!"

            show yuri sad2 at right2
            voice audio.yuri_v_agree1d2
            yu "Please do, Keitaro. After everything you two have gone through…"

            show keitaro worry1 at left2
            voice audio.keitaro_v_well2
            k "I know just how much Hunter has enjoyed his time here in Camp Buddy and how much he’s opened up about his art to everyone."

            show keitaro talking2 at left2
            voice audio.keitaro_v_confident1
            k "I’m going to make sure he knows that none of those feelings have gone to waste no matter what happens. "

            show yuri talking1 at right2
            voice audio.yuri_v_goodbye2a
            yu "Now, go after him and please do your best to make him feel better!"

            show keitaro angry1 at left2
            voice audio.keitaro_v_ofcourse1
            k "Of course, Ms. Yuri…! I’ll go to him now!"

    hide keitaro_camp
    hide keitaro talking2
    hide keitaro angry1
    with moveoutright

    $ persistent.gamebeat = True

    if score_hunter <= 0:
        jump day32_hunterwe
    elif score_hunter > 0 and score_hunter < 50:
        jump day32_hunterbe
    elif score_hunter > 49 and score_hunter <90:
        jump day32_hunterge
    elif score_hunter >= 90:
        jump day32_hunterpe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
