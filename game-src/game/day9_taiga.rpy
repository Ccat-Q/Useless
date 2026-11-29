label day9_taiga:
    $ day = timeline_day09
    $ location = location_cabin
    $ time = timeline_timeday
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    voice audio.taiga_v_greeting1d
    t "Hey! Wake up, you dweeb!"

    scene bg_cabin_taiga_day with fade
    play music warm_touch loop
    play bgsound birds loop

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    show taiga3_sleep at right2
    show taiga annoyed1 at right2
    voice audio.keitaro_v_mnn1a
    k "Nnn… What’s going on…? It’s still so early…"

    show taiga talking1 at right2
    voice audio.taiga_v_rush1c
    t "Get your lazy ass out of bed! You have work to do."

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_confused1
    k "Huh…? Do we have an activity today?"

    hide taiga3_sleep
    hide taiga talking1
    show taiga_sleep at right2
    show taiga confident4 at right2
    voice audio.taiga2_v_boastful1b
    t "Heh! See our pile of dirty clothes over there? That’s the activity!"

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_oh2
    k "Oh we’re doing laundry today…? "
    k "That looks like…. a lot…"

    hide taiga_sleep
    hide taiga confident4
    show taiga3_sleep at right2
    show taiga excited1 at right2
    voice audio.taiga_v_agree1b
    t "I know, right? That’s a week's worth of dirty laundry! And as a welcome gift, I’ll let you take care of it!"

    hide keitaro2_sleep
    hide keitaro2 thinking3
    show keitaro_sleep at left2
    show keitaro surprised2 at left2
    voice audio.keitaro_v_question5
    k "W-What? I don’t think I can do all of that, Taiga…"

    show taiga annoyed2 at right2
    voice audio.taiga_v_dumbass4
    t "That’s why you’re up this early, dumbass! You have all morning to do it!"

    hide keitaro_sleep
    hide keitaro surprised2
    show keitaro2_sleep at left2
    show keitaro2 sad3 at left2
    k "..."

    hide taiga3_sleep
    hide taiga annoyed2
    show taiga_sleep at right2
    show taiga angry5 at right2
    voice audio.taiga_v_suspicious2
    t "Stop giving me that damn look! This laundry ain’t gonna wash itself!"

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_worry3b
    k "Can I at least have Eduard and Lee help me out a little?"

    show taiga annoyed2 at right2
    voice audio.taiga_v_disagree3
    t "Shut the fuck up! Would you stop whining and complaining already?!"
    t "I still have a lot of stuff to make you do today, and I’m just getting started!"

    show taiga talking2 at right2
    voice audio.taiga_v_boastful2
    t "So deal with it! Don’t forget you’re in MY cabin now! My turf, my rules!"

    show keitaro2 worry2 at left2
    k "..."

    show taiga talking1 at right2
    voice audio.taiga_v_rush1a
    t "Now what the hell are you doing just standing there? Go and get your fucking ass moving! "

    show keitaro2 sigh1 at left2
    voice audio.keitaro_v_agree5c
    k "O-Okay…"

    hide taiga_sleep
    hide taiga talking1
    show taiga2_sleep at right2
    show taiga2 annoyed2 at right2
    voice audio.taiga_v_idiot5
    t "Tch… Idiot! You better be done with that before lunchtime!"

    hide taiga2_sleep
    hide taiga2 annoyed2
    with dissolve

    show keitaro2_sleep at center
    show keitaro2 sigh1 at center
    with move

    hide keitaro2_sleep
    hide keitaro2 sigh1
    show keitaro_sleep at center
    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh*"
    k "Well, Keitaro… you got yourself into this… You need to get used to this kind of treatment from now on."

    show keitaro worry1 at center
    voice audio.keitaro_v_worry1b
    k "I can’t let little things like this bother me… This is just the first day!"
    k "I know we can be friends, Taiga… I’m sure of it!"

    show keitaro sigh1 at center
    voice audio.keitaro_v_confident1
    k "Better get started washing these clothes."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}As soon as I got dressed, I started doing the laundry... It took me quite a while because not only was it a lot, but it was really dirty too...{/i}"
    k "{i}Eventually, I managed to wash everything, and now I just need to hang it up to dry.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_campfence_day_laundry with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro sigh1 at left
    voice audio.keitaro_v_relief4
    k "Phew… I can’t believe Taiga’s cabin had so much dirty laundry. I just finished the first basket, but now the clothesline is almost full."
    k "It’s totally different from our cabin, Natsumi won’t let the laundry stack up for more than three days…"

    show keitaro_camp at center
    show keitaro pain3 at center
    with move

    voice audio.keitaro_v_aah2
    k "Hnghh…!"

    hide keitaro_camp
    hide keitaro pain3
    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_relief5c
    k "Whew… These laundry baskets are really heavy…"

    show keitaro2_camp at right
    show keitaro2 sigh2 at right
    with move

    show natsumi_camp at left
    show natsumi surprised1 at left
    show hunter_camp_cap at center
    show hunter surprised1 at center
    with dissolve

    voice audio.natsumi_v_keitaro1a
    n "Keitaro! "

    hide keitaro2_camp
    hide keitaro2 sigh2
    show keitaro_camp at right
    show keitaro talking1 at right
    voice audio.keitaro_v_greeting2
    k "Oh! Natsumi, Hunter! Hello, guys~ "

    show hunter worry1 at center
    voice audio.hunter_v_worry3
    hu "We saw you struggling with all that laundry… You shouldn’t be trying to carry it all by yourself!"

    voice audio.natsumi_v_confident1
    n "And it looks like you’ve already washed it too. Let us help you hang it up, at least!"

    show keitaro talking1 at right
    voice audio.keitaro_v_gratitude3a
    k "Aww, sure guys~ Thank you for the help, I appreciate it! "

    show natsumi confused2 at left
    voice audio.natsumi_v_confused1a
    n "This is a lot of clothes, Keitaro. How did you stack up this much laundry in just a week?"

    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "Oh, this isn’t mine. This is Taiga, Eduard, and Lee’s laundry. Well… and I guess I threw in a pair or two of my shorts too."

    show hunter confused1 at center
    voice audio.hunter_v_keitaro4
    hu "Why are you doing their laundry, Keitaro? That’s not your responsibility…"

    show natsumi sad2 at left
    voice audio.natsumi_v_conjunction6
    n "And if you want to take on additional chores, like I always do, have someone help you. I usually get someone like Sir Aiden or Hunter to help me."

    show keitaro confused3 at right
    voice audio.keitaro_v_agree6a
    k "Well… I kinda agreed to do it by myself when Taiga told me to. I guess this is still part of the bet I lost."

    hide natsumi_camp
    hide natsumi sad2
    show natsumi2_camp at left
    show natsumi2 thinking3 at left
    n "..."

    hide hunter_camp_cap
    hide hunter confused1
    show hunter2_camp_cap at center
    show hunter2 thinking2 at center
    hu "..."

    show hunter2 worry2 at center
    voice audio.hunter_v_itsokay2
    hu "Do you really think this is a good idea, Keitaro…? "
    hu "That bet should’ve just been a one-time thing right…?"

    show natsumi2 shy2 at left
    voice audio.natsumi_v_agree8c
    n "Yeah… You shouldn’t let yourself get pushed around by Taiga this much… Why don’t you tell the scoutmasters about this…? "

    show keitaro compassion3 at right
    voice audio.keitaro_v_compassion9
    k "It’s really okay, guys… It’s not like I’m getting hurt or anything."
    k "And besides, I’m really eager to know more about Taiga like I’ve told you guys before."

    show keitaro talking2 at right
    voice audio.keitaro_v_dontworry1
    k "I’m sure Taiga’s attitude will change eventually… It will just take a little bit of time…"

    show natsumi2 sigh1 at left
    voice audio.natsumi_v_sigh3
    n "*sigh* I knew we couldn’t say anything to change your mind… "
    n "Still, I just think you should be more careful with how everything is going… I don’t want you getting hurt, you know? As your friends, we’re worried about you."

    hide hunter2_camp_cap
    hide hunter2 worry2
    show hunter_camp_cap at center
    show hunter talking2 at center
    voice audio.hunter_v_agree1a
    hu "I agree. But whatever you do, Keitaro, we trust you, and I'm sure you will make the right decision."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at right
    show keitaro2 compassion3 at right
    voice audio.keitaro_v_guys1c
    k "You guys…"

    show hunter smile1 at center
    voice audio.hunter_v_conjunction1d3
    hu "Why don’t we talk about something else? We missed chatting with you before bed last night!"

    hide keitaro2_camp
    hide keitaro2 compassion3
    show keitaro_camp at right
    show keitaro talking1 at right
    voice audio.keitaro_v_agree3
    k "Haha, yeah, it was strange not waking up with you guys! But I'm glad you're both here now~"

    hide natsumi2_camp
    hide natsumi2 sigh1
    show natsumi_camp at left
    show natsumi amazed1 at left
    voice audio.natsumi_v_compliment1b
    n "Us too! And Hunter is right, we should use this opportunity to talk about something more positive!"

    show keitaro talking2 at right
    voice audio.keitaro_v_rush2
    k "R-Right! There’s not too much laundry left to hang too, so why don’t we get back to it also?"

    show natsumi_camp at left2
    show natsumi normal1 at left2
    show keitaro_camp at right2
    show keitaro normal2 at right2
    with move

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "I have to say though, Taiga's cabin's laundry is… very uh… colorful. "

    hide hunter_camp_cap
    hide hunter smile1
    show hunter2_camp_cap at center
    show hunter2 shy3 at center
    voice audio.hunter_v_agree4d2
    hu "I-I thought I was the only one that noticed. There’s a lot of unique underwear here… "
    hu "*gulp* And I think some of them might be female garments…. "

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, I think those pink, lacey things are probably Eduard’s... You know how interesting his fashion sense is."

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at left2
    show natsumi laugh3 at left2
    voice audio.natsumi_v_laugh4b
    n "A lot of them have funny quotes on them too… Like this one… it says, “Only a 24-man party can raid my dungeon.”"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at right2
    show keitaro2 laugh2 at right2
    voice audio.keitaro_v_scheming1b
    k "Those… are probably Lee’s pajamas."

    show hunter2 thinking1 at center
    voice audio.hunter_v_doubt3
    hu "Umm… guys? What is this…?"

    show cg_fade
    show fx taiga6 at fx_pos with dissolve
    voice audio.natsumi_v_surprised2
    n "Oh that’s called a jockstrap, Hunter! "
    n "These are probably Taiga’s though. I don’t think Eduard and Lee would wear something like this."

    voice audio.hunter_v_sarcastic2
    hu "It looks so tight and uncomfortable, though… Why would Taiga wear something like this…?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "It looks so tight and uncomfortable, though… Why would Taiga wear something like this…?{fast}"
        "To make his butt comfy!":
            $ working = True
            $ score_taigatop += 2
            voice audio.keitaro_v_laugh6
            k "Haha, they're actually really breezy on your butt! It keeps you nice and cool!"

            voice audio.hunter_v_isee1
            hu "O-Oh..."

            voice audio.keitaro_v_conjunction2b
            k "I actually used to wear jockstraps when I played baseball. It’s a lot more comfy than it looks!"

            voice audio.natsumi_v_doubt4a
            n "Maybe you should wear them too, Hunter—you have a nice butt and I think jockstraps would suit it~!"
        "To support his crotch!":
            $ working = True
            $ score_taigabot += 2
            voice audio.keitaro_v_well1
            k "W-Well, jockstraps are really good at holding your umm... privates in place, hehe... "

            voice audio.hunter_v_isee1
            hu "O-Oh... "

            voice audio.keitaro_v_conjunction2b
            k "I actually used to wear jockstraps when I played baseball. It’s a lot more comfy than it looks!"

            voice audio.natsumi_v_laugh1
            n "I assume you like it when the breeze hits your butt. Maybe you should wear them too, Hunter—you have a nice butt and I think jockstraps would suit it~!"
        "They're for sports!":
            $ working = True
            $ score_taigatop += 1
            voice audio.keitaro_v_conjunction2b
            k "Lots of sports players wear these, Hunter! They're really made for athletes! "

            voice audio.hunter_v_really1
            hu "Really? I can’t see them being used for sports…"

            voice audio.keitaro_v_well1
            k "I actually used to wear jockstraps when I played baseball too. It’s a lot more comfy than it looks!"

            voice audio.natsumi_v_laugh1
            n "I assume you like it when the breeze hits your butt. Maybe you should wear them too, Hunter—you have a nice butt and I think jockstraps would suit it~!"
        "Because it looks good!":
            $ working = True
            $ score_taigabot += 1
            voice audio.keitaro_v_well2
            k "W-Well, a jockstrap looks really good on most people, Hunter... "
            k "It shows off their umm... you know. "

            voice audio.hunter_v_isee1
            hu "O-Oh... "

            voice audio.keitaro_v_conjunction2b
            k "I actually used to wear jockstraps when I played baseball. It’s a lot more comfy than it looks!"

            voice audio.natsumi_v_laugh1
            n "I assume you like it when the breeze hits your butt. Maybe you should wear them too, Hunter—you have a nice butt and I think jockstraps would suit it~!"

    hide cg_fade
    hide fx taiga6
    with dissolve

    hide hunter2_camp_cap
    hide hunter2 thinking1
    show hunter_camp_cap_blush1 at center
    show hunter worry1 at center
    voice audio.hunter_v_natsumi5
    hu "N-Natsumi! T-That’s embarrassing…!"

    show hunter shy2 at center
    hide keitaro2_camp
    hide keitaro2 laugh2
    show keitaro_camp at right2
    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha! I think Natsumi just wants you to be proud of yourself, Hunter. "

    show natsumi_camp at p4_1
    show natsumi surprised1 at p4_1
    show hunter_camp_cap_blush1 at p4_2
    show hunter surprised1 at p4_2
    show keitaro_camp at p4_3
    show keitaro surprised1 at p4_3
    with move

    show eduard_camp at p4_4
    show eduard angry2 at p4_4
    with dissolve

    voice audio.eduard_v_question3
    e "Excuse me?! What are you panty thieves doing sniffing Taiga’s underwear?! "

    show hunter worry2 at p4_2
    voice audio.hunter_v_disagree3
    hu "N-No! W-We’re not doing that…! "

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_well1
    k "Natsumi and Hunter are just helping me hang the laundry, Eduard."

    show eduard talking3 at p4_4
    voice audio.eduard_v_insult2c
    e "Whatever! Who said you could ask them for help?! Taiga ordered you to do the laundry alone, not with your lackeys! "

    show natsumi confused2 at p4_1
    voice audio.natsumi_v_but3
    n "But isn't us helping him better? Keitaro will finish sooner then!"

    show eduard angry1 at p4_4
    voice audio.eduard_v_rush3
    e "Then why is he not done yet, hmm?! Taiga's got like so much more stuff he needs this brunette to do, so hurry up!"

    voice audio.eduard_v_annoyed5b
    e "Ugh! I can’t believe I have to babysit this brat!"

    show keitaro worry1 at p4_3
    voice audio.keitaro_v_but1
    k "But I’m not done yet… I still have one more basket to hang. I can’t just leave this out here."

    show eduard annoyed1 at p4_4
    voice audio.eduard_v_question3
    e "Well, if your friends want to help you so bad, why don't you let them do it?"
    e "Gosh, do I have to draw you a picture every time you do something?!"

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at p4_3
    show keitaro2 sad3 at p4_3
    k "..."

    show eduard confused2 at p4_4
    voice audio.eduard_v_unimpressed3
    e "So…?! Are you gonna keep Taiga waiting? Or do you want him to come drag you away himself? "

    show natsumi compassion1 at p4_1
    voice audio.natsumi_v_compassion6d
    n "It’s okay, Keitaro, we can finish this last basket for you."

    hide hunter_camp_cap_blush1
    hide hunter worry2
    show hunter_camp_cap at p4_2
    show hunter smile1 at p4_2
    voice audio.hunter_v_agree1a
    hu "Y-Yeah, it’s not a problem, you can go ahead."

    show eduard talking3 at p4_4
    voice audio.eduard_v_rush5b
    e "See, they totally get it~ Now move it, brunette!"

    hide keitaro2_camp
    hide keitaro2 sad3
    show keitaro_camp at p4_3
    show keitaro compassion3 at p4_3
    voice audio.keitaro_v_gratitude3d
    k "T-Thank you guys…"

    show eduard_camp at p4_3
    show eduard annoyed1 at p4_3
    with move

    hide eduard_camp
    hide eduard annoyed1
    hide keitaro_camp
    hide keitaro compassion3
    with moveoutright

    show natsumi_camp at left2
    show natsumi sad1 at left2
    show hunter_camp_cap at right2
    show hunter sad3 at right2
    with move

    hide hunter_camp_cap
    hide hunter worry1
    show hunter2_camp_cap at right2
    show hunter2 sad3 at right2
    hu "..."

    show hunter2 talking2 at right2
    voice audio.hunter_v_natsumi2
    hu "Natsumi…"

    hide natsumi_camp
    hide natsumi worry3
    show natsumi2_camp at left2
    show natsumi2 sad2 at left2
    voice audio.natsumi_v_sad2
    n "I know… this is starting to get out of hand… It’s such a shame to see Keitaro being treated like this…"

    show hunter2 worry2 at right2
    voice audio.hunter_v_denial5
    hu "But… Keitaro said not to take any action, so…"

    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show taiga3_camp at p4_3
    show taiga normal1 at p4_3
    show lee_camp at p4_4
    show lee normal2 at p4_4

    show eduard_camp at p4_2
    show eduard normal2 at p4_2
    show keitaro_camp at p4_1
    show keitaro normal1 at p4_1
    with dissolve

    voice audio.taiga_v_impatient1
    t "There you are, you slowpoke! We’re starving, but we waited on you like good friends would!"

    show keitaro confused3 at p4_1
    voice audio.keitaro_v_doubt2
    k "Y-You guys were waiting for me…?"

    show taiga annoyed3 at p4_3
    voice audio.taiga2_v_sarcastic1b
    t "Duh! Can't you see how long the line is, dumbass? I don't feel like waiting, so you go get our food!"

    hide keitaro_camp
    hide keitaro confused3
    show keitaro2_camp at p4_1
    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_oh4
    k "Oh…"

    show lee talking2 at p4_4
    voice audio.lee_v_request1
    l "I’m going to enumerate our detailed orders, so you better order and deliver our food accurately and promptly."
    l "For my daily dose of omega-3 fatty acids, I will be having salmon seared in extra virgin olive oil, with a side of quinoa and beans!"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at p4_1
    show keitaro surprised1 at p4_1
    voice audio.keitaro_v_question5
    k "W-What…?"

    show lee talking1 at p4_4
    voice audio.lee_v_conjunction2b
    l "While Eduard wants his arugula salad with baby carrots and cherry tomatoes, dressed with balsamic vinaigrette! On top of that, he prefers his almond milk tea to have precisely one tablespoon of chia seeds."

    show eduard talking1 at p4_2
    voice audio.eduard_v_impressed2
    e "Ohoho~ Fabulous, isn’t it?"

    show lee confident3 at p4_4
    voice audio.lee_v_confident3a1
    l "Last but not the least, for Taiga! Three orders of double-quarter-pounder cheeseburgers! Two large fries and one large soda!"
    l "Bear in mind that Taiga prefers his burger patties well done, and with specifically three slices of pickles for each! No mayonnaise! Just ketchup and mustard!"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p4_1
    show keitaro2 worry3 at p4_1
    voice audio.keitaro_v_apology2
    k "I’m sorry but I don’t think I caught all of that correctly, Lee... Can you at least come with me to take the order?"

    hide taiga3_camp
    hide taiga annoyed3
    show taiga_camp at p4_3
    show taiga annoyed2 at p4_3
    voice audio.taiga_v_annoyed1c
    t "Are you fucking complaining? First you come here late and now you have the guts to tell us what to do?"

    show keitaro2 worry1 at p4_1
    voice audio.keitaro_v_well2
    k "I-I just think it would be easier if-"

    show taiga talking1 at p4_3
    voice audio.taiga_v_disagree4
    t "Do I look like I give a shit about what you think?"

    show keitaro2 sad1 at p4_1
    k "..."

    hide taiga_camp
    hide taiga talking1
    show taiga3_camp at p4_3
    show taiga annoyed2 at p4_3
    voice audio.taiga_v_rush1c
    t "That’s right. Shut the fuck up and get our food!"

    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_agree5c
    k "…O-Okay."

    hide keitaro2_camp
    hide keitaro2 sad2
    with dissolve

    show eduard laugh6 at p4_2
    voice audio.eduard_v_laugh2
    e "Ohoho~! That’ll show him who’s boss! "

    show lee laugh1 at p4_4
    voice audio.lee_v_amazed2
    l "Your skillful means of asserting dominance is indeed admirable, Taiga! "

    hide taiga3_camp
    hide taiga annoyed2
    show taiga2_camp at p4_3
    show taiga2 angry5 at p4_3
    voice audio.taiga_v_apology1b
    t "Tch… Whatever…"

    hide taiga2_camp
    hide taiga2 angry5
    hide eduard_camp
    hide eduard laugh6
    hide lee_camp
    hide lee laugh1
    with dissolve

    show keitaro2_camp at center
    show keitaro2 sigh3 at center
    with dissolve

    voice audio.keitaro_v_sigh5
    k "*sigh* The line is really long… And I’m afraid I might get their orders wrong."

    show keitaro2_camp at p5_1
    show keitaro2 sigh3 at p5_1
    with move

    show hiro_camp at p5_4
    show hiro normal1 at p5_4
    show yoichi_camp at p5_5
    show yoichi talking1 at p5_5
    with dissolve

    voice audio.yoichi_v_hiro1
    yi "Torch-head, look. That’s Frogboy over there."

    show hiro talking2 at p5_4
    voice audio.hiro_v_agree1
    hi "Oh, you’re right!"

    show hiro talking1 at p5_4
    show keitaro2 normal1 at p5_1
    voice audio.hiro_v_keitaro6
    hi "Keitaroooo! We’re over here!"

    show keitaro2_camp at left
    show keitaro2 normal1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show yoichi_camp at right
    show yoichi smile1 at right
    with move

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at left
    show keitaro talking1 at left
    voice audio.keitaro_v_greeting4a
    k "O-Oh! Hi, guys! You two are already having lunch, I see."

    show hiro talking2 at center
    voice audio.hiro_v_agree2d
    hi "Yup! Why don’t you join us?"

    show yoichi talking1 at right
    voice audio.yoichi_v_unimpressed1
    yi "Stupid, can’t you see he doesn’t have any food yet?"

    show hiro angry3 at center
    voice audio.hiro_v_shush1
    hi "Shut up, Wolfboy. He can share with me!"

    show yoichi annoyed1 at right
    voice audio.yoichi_v_unsure1
    yi "Look at your plate, idiot. You’re offering him scraps of pizza crust."

    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh2
    k "Haha! I’m not surprised Hiro’s done with lunch already."

    show hiro craving1 at center
    voice audio.hiro_v_rush3
    hi "But I can go for seconds though! I’ll come with you, Keitaro, and get some more!"

    show keitaro talking2 at left
    voice audio.keitaro_v_agree4b
    k "Oh yeah, I was just about to. But I can’t share tables with you guys though… "

    show hiro annoyed3 at center
    voice audio.hiro_v_thinking3a
    hi "Let me guess. It’s because of Taiga again, isn’t it?"

    hide yoichi_camp
    hide yoichi annoyed1
    show yoichi2_camp at right
    show yoichi2 playful2 at right
    voice audio.yoichi_v_sarcastic1
    yi "Way to go, Captain Obvious."

    show hiro angry3 at center
    voice audio.hiro_v_shush1
    hi "Shush, Wolfboy."

    show keitaro talking2 at left
    voice audio.keitaro_v_conjunction2a
    k "Well, yeah… I’m actually ordering food for Taiga, Eduard, and Lee."

    show hiro angry1 at center
    voice audio.hiro_v_panic1
    hi "What?! Don’t they have legs to pick up their own food?! That’s so unfair, Keitaro! They’re really treating you like a servant!"

    hide yoichi2_camp
    hide yoichi2 playful2
    show yoichi_camp at right
    show yoichi angry3 at right
    voice audio.yoichi_v_slapem1
    yi "Did they order a knuckle sandwich? 'Cuz I don't mind serving them that!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left
    show keitaro2 worry1 at left
    voice audio.keitaro_v_worry1c
    k "A-Ah, calm down you two… I really don’t mind doing this."

    show hiro pout1 at center
    voice audio.hiro_v_hmph2
    hi "But WE do! We’re your friends!"
    hi "Well… not sure ‘bout Wolfboy here."

    show yoichi angry1 at right
    voice audio.yoichi_v_hey2
    yi "HEY!"

    show keitaro2 talking2 at left
    voice audio.keitaro_v_compassion11
    k "But really, guys… it’s fine!"
    k "They’re probably just saving a table while I get our lunch. You guys know how packed the mess hall can be every lunchtime, haha."

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at right
    show yoichi2 talking4 at right
    voice audio.yoichi_v_rush4c
    yi "Come on, Frogboy, nobody’s buying that. You know they’re just doing it to harass you!"
    yi "If I were you, I’d fight back and kick them in the nuts so hard, they’ll quit camp."

    show keitaro2 sigh2 at left
    voice audio.keitaro_v_sigh4
    k "*sigh* You know I can’t do that, Yoichi…"

    hide yoichi2_camp
    hide yoichi2 talking4
    show yoichi_camp at right
    show yoichi talking2 at right
    voice audio.yoichi_v_unsure3
    yi "Of course, you can! Those three are pretty much sticks. "

    show hiro angry3 at center
    voice audio.hiro_v_insult1
    hi "That’s not what Keitaro means, you stupid Wolfboy."

    show hiro talking1 at center
    voice audio.hiro_v_keitaro10
    hi "Keitaro, what we’re trying to say is, you should at least say no when they ask ridiculous stuff like this…!"
    hi "We’ll keep worrying about you if we see you not enjoying summer camp just because of Taiga and his minions."

    show keitaro2 worry2 at left
    voice audio.keitaro_v_but2
    k "I… I really understand, guys. But-"

    show yoichi talking1 at right
    voice audio.yoichi_v_what1
    yi "But what?! Are you still stuck on that bullshit about how that twerp can change?"

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp at left
    show keitaro talking2 at left
    voice audio.keitaro_v_confident2
    k "I-I know it sounds hard to believe right now, but I really do think it can happen!"
    k "And I’ll make sure you guys won’t need to worry about me. I can handle it!"

    hide hiro_camp
    hide hiro talking1
    show hiro2_camp at center
    show hiro2 compassion2 at center
    voice audio.hiro_v_aww1b
    hi "Aww… You know I can’t say no to you, Keitaro…"

    show keitaro talking1 at left
    voice audio.keitaro_v_goodbye2
    k "A-Anyway! The line’s gotten shorter now! I better grab our meals! I’ll see you guys later!"

    hide keitaro_camp
    hide keitaro talking1
    with dissolve

    show hiro2_camp at left2
    show hiro2 sigh1 at left2
    show yoichi_camp at right2
    show yoichi normal1 at right2
    with move

    voice audio.hiro_v_sigh1
    hi "*sigh* I can’t believe my best friend’s summer is turning out like this… "
    hi "Now I feel guilty for inviting him here in the first place…"

    show yoichi annoyed1 at right2
    voice audio.yoichi_v_insult2
    yi "Stupid. That’s the last thing Frogboy would wanna hear from us."
    yi "Just let him do what he wants. Who knows, maybe he'll knock some sense into that twerp one day."

    show hiro2 sigh1 at left2
    voice audio.hiro_v_sigh3a
    hi "I hope so…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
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
    play music warm_touch loop

    show eduard_camp at p4_1
    show eduard normal1 at p4_1
    show keitaro2_camp at p4_2
    show keitaro2 normal2 at p4_2
    show taiga3_camp at p4_3
    show taiga relief2 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    voice audio.taiga2_v_relief2c
    t "Oh yeahhh…. That hits the spot. This idiot finally did something right!"

    show taiga playful2 at p4_3
    voice audio.taiga_v_heh6
    t "Heh… Too bad there wasn’t much left on the counter for your own meal though."

    show keitaro2 talking2 at p4_2
    voice audio.keitaro_v_compassion10
    k "I-It’s fine, Taiga…! I wasn’t that hungry anyways!"

    show taiga talking2 at p4_3
    voice audio.taiga_v_impatient2c
    t "Well, like I said earlier, if you weren’t so slow maybe you could’ve gotten more than just leftovers."

    show eduard laugh3 at p4_1
    voice audio.eduard_v_laugh2
    e "Ohoho~ I’m sure he didn’t mind eating scraps anyways~"

    show lee talking3 at p4_4
    voice audio.lee_v_insult2a
    l "I’d like to point out that he didn’t actually get my order as accurate as I demanded. "

    show taiga laugh2 at p4_3
    voice audio.taiga_v_laugh1b
    t "You can’t expect much from this dummy, Lee. Hahaha!"

    show keitaro2 sad1 at p4_2
    k "..."

    play sound whistle
    show eduard annoyed1 at p4_1
    voice audio.eduard_v_annoyed5b
    e "Ew. That’s the scoutmaster's call for assembly. I can’t believe we’re gonna have an activity right after that dreaded sportsfest!"

    show taiga confident2 at p4_3
    voice audio.taiga_v_heh1
    t "Heh, perfect! I wanted to move around and do stuff anyways!"
    t "Pretty sure Keitaro here won’t mind. It’s not like he’s still tired and hungry."

    show lee confident1 at p4_4
    voice audio.lee_v_scheming1
    l "Oh, I’m most certain that he can still go on. An average human can survive with that amount of activity and minimal calorie intake after all!"

    show taiga talking4 at p4_3
    voice audio.taiga_v_rush1a
    t "Good. Let’s go then!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_pier_day with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show yoshinori2_camp at left2
    show yoshinori2 talking1 at left2
    show aiden_camp at right2
    show aiden normal1 at right2
    voice audio.yoshinori_v_greeting1
    yo "Good day, scouts! We have an exciting activity for you guys today!"
    yo "As you may have already noticed, Aiden and I have been testing out the waters on Buddy Lake! "

    show aiden talking1 at right2
    voice audio.aiden_v_excited2
    a "We've had some great catches today! The fish are biting like crazy, so don't you guys wanna catch your own too?"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at left2
    show yoshinori talking1 at left2
    voice audio.yoshinori_v_agree4a
    yo "That’s right! We figured that it would be nice to continue our productive streak by doing this fun activity after our successful sportsfest event!"

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at right2
    show aiden2 thinking2 at right2
    voice audio.aiden_v_conjunction2a
    a "We only have a few fishing rods though, so you guys are gonna have to partner up!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at left2
    show yoshinori2 excited1 at left2
    show aiden2 normal1 at right2
    voice audio.yoshinori_v_aimforbest1
    yo "This is a great opportunity! Being in pairs will strengthen your bond with your fellow campers!"
    yo "As soon as you are paired up, come see me for your bait and rods!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    hide aiden2_camp
    hide aiden2 normal1
    with dissolve

    show keitaro_camp at p4_1
    show keitaro excited2 at p4_1
    show taiga3_camp at p4_2
    show taiga annoyed1 at p4_2
    show eduard_camp at p4_3
    show eduard annoyed2 at p4_3
    show lee_camp at p4_4
    show lee normal4 at p4_4
    with dissolve

    voice audio.keitaro_v_amazed2
    k "Oh wow! Going fishing sounds really fun, don’t you guys think?"

    hide taiga3_camp
    hide taiga annoyed2
    show taiga_camp at p4_2
    show taiga annoyed2 at p4_2
    voice audio.taiga_v_thinking1a
    t "Ugh, who asked you? "

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_celebrate2
    e "Yeah, fishing is like the lamest thing. We’ll just be sitting there doing nothing while we wait for a gross, slimy fish to bite. And then what? We let them go. Ugh. "

    show lee talking3 at p4_4
    voice audio.lee_v_agree2b
    l "I agree, it does seem to be a waste of time. It’s just a matter of probability that you get a bite or not. And if there’s one thing I hate, it’s praying to the RNG gods for a success chance."

    hide keitaro_camp
    hide keitaro excited2
    show keitaro2_camp at p4_1
    show keitaro2 sad2 at p4_1
    voice audio.keitaro_v_oh4
    k "Oh… I never thought you guys would hate an activity like this."

    hide taiga_camp
    hide taiga annoyed2
    show taiga2_camp at p4_2
    show taiga2 confused4 at p4_2
    show keitaro2 awkward1 at p4_1
    voice audio.taiga_v_response1c
    t "I never said I hated it, you dumbass. Let’s just pair up and get this activity over with."

    show eduard laugh5 at p4_3
    show taiga2 confused3 at p4_2
    voice audio.eduard_v_celebrate5a
    e "Ohh! I volunteer as a partner for you, Taiga! I’m sure you pretty much got the whole fishing thing handled! My weak noodle arms are nothing compared to your beautiful biceps."

    show lee confident1 at p4_4
    voice audio.lee_v_response3b1
    l "I beg to differ! You are nothing but dead weight to Taiga! I, for one, would be best suited to be Taiga’s companion during this activity!"
    l "With my coaching skill partnered with Taiga’s strength and skill, I'm sure the chances of catching fish will dramatically increase! We will certainly catch the most fish!"

    show eduard annoyed3 at p4_3
    voice audio.eduard_v_doubt2
    e "So basically, what you’re saying is, let Taiga do all the work while you nag him to death?"

    show lee surprised1 at p4_4
    voice audio.lee_v_surprised1a
    l "*gasp* You take that ba—"

    hide taiga2_camp
    hide taiga2 confused4
    show taiga_camp at p4_2
    show taiga angry2 at p4_2
    voice audio.taiga_v_disagree1
    t "Damn, will you two shut up? I don't even wanna team up with either of you now!"
    t "Why don’t you two pair up instead and get this over with? I don’t want to have a headache with you two blabbering the entire time. "

    show taiga annoyed1 at p4_2
    voice audio.taiga_v_conjunction4a1
    t "And besides, you two are too noisy. You’ll just scare the fish away."

    show eduard worry1 at p4_3
    voice audio.eduard_v_taiga3
    e "B-But Taiga! If we pair up, who are you gonna pair up with?"

    show taiga talking3 at p4_2
    voice audio.taiga_v_conjunction2b
    t "I'll pair up with Keitaro. "

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at p4_1
    show keitaro awkward1 at p4_1
    k "…!"

    show eduard surprised2 at p4_3
    voice audio.eduard_v_surprised2c
    e "W-What?"

    show lee surprised2 at p4_4
    voice audio.lee_v_surprised2b
    l "Y-You wish to work with Keitaro...? I-I would have never predicted this... not in any of my simulations!"

    show taiga annoyed4 at p4_2
    voice audio.taiga_v_denial3a
    t "Don’t get the wrong idea. I don’t plan on having fun with this dweeb. I still have a score to settle with him, anyways."

    show eduard talking2 at p4_3
    voice audio.eduard_v_oh3a
    e "Ohhh! Right! Make him do all the work instead, Taiga! You sit back and relax while Keitaro does all the gross parts… like worm handling and stuff!"

    show lee talking1 at p4_4
    voice audio.lee_v_celebrate1
    l "That’s virtually a free pass for today’s activity! You are a genius, Taiga!"

    hide taiga_camp
    hide taiga annoyed4
    show taiga2_camp at p4_2
    show taiga2 thinking5 at p4_2
    voice audio.taiga_v_gratitude1c
    t "Yeah, yeah. Let’s just get started so we can all get this over with."

    show lee talking1 at p4_4
    voice audio.lee_v_agree3c1
    l "Affirmative, Taiga!"

    show eduard annoyed1 at p4_3
    voice audio.eduard_v_disagree2
    e "Aaaaaand since I'm stuck with you, Lee, you go get the worms! Never in a million years will I touch a worm."

    show lee talking3 at p4_4
    voice audio.lee_v_eduard13
    l "There's nothing disgusting about the Annelida species! They are fascinating creatures that I am excited to observe and study up close!"

    show eduard pain1 at p4_3
    voice audio.eduard_v_response1
    e "Ew! You are NOT coming anywhere near me if you touch one of those squirmy things! "

    hide eduard_camp
    hide eduard pain1
    hide lee_camp
    hide lee talking3
    with dissolve

    show keitaro_camp at left2
    show keitaro confused1 at left2
    show taiga2_camp at right2
    show taiga2 normal2 at right2
    with move

    hide keitaro_camp
    hide keitaro confused1
    show keitaro2_camp at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_taiga3
    k "T-Taiga? Do you really want to team up with me…?"

    hide taiga2_camp
    hide taiga2 normal2
    show taiga3_camp at right2
    show taiga annoyed1 at right2
    voice audio.taiga_v_annoyed4a
    t "Tch. I can at least make you be helpful, unlike those two… They give me a headache… "

    show keitaro2 thinking3 at left2
    voice audio.keitaro_v_thinking1
    k "Umm... But I think I should tell you... I've actually never gone fishing on my own before."

    show taiga angry2 at right2
    voice audio.taiga_v_confused3a
    t "What the… You’re even worse!"

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_unsure1
    k "I-I can try to make this activity fun for you, at least! I know some of the basics…!"

    show taiga annoyed1 at right2
    voice audio.taiga_v_surprised2a
    t "Tch… How do you even know if you’ve never done it before?"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction2b
    k "From a TV show! Super Jirou's friend is a pretty good fisherman!"

    show taiga tired1 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* You really are an idiot…"

    hide taiga3_camp
    hide taiga tired1
    show taiga_camp at right2
    show taiga angry2 at right2
    voice audio.taiga_v_rush1a
    t "Just go get the damn bait!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_okay1
    k "A-Ah, right…!"

    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at right2
    show taiga thinking3 at right2
    t "..."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_pier2_day with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop
    play bgsound birds loop

    show keitaro2_camp at left2
    show keitaro2 confused1 at left2
    show taiga2_camp at right2
    show taiga2 thinking4 at right2
    voice audio.taiga2_v_thinking2a
    t "Hmm…"

    voice audio.keitaro_v_thinking2
    k "Umm…"

    hide taiga2_camp
    hide taiga2 thinking4
    show taiga3_camp at right2
    show taiga angry6 at right2
    voice audio.taiga_v_angry3b
    t "Grrr…!"

    hide keitaro2_camp
    hide keitaro2 confused1
    show keitaro_camp at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_taiga7
    k "T-Taiga, are you okay…? Do you need help?"

    show taiga angry2 at right2
    voice audio.taiga_v_angry6a
    t "Shut up. I don’t need your help! I know how to fish. Do I look dumb to you?!"

    show taiga3_camp at right
    show taiga angry1 at right
    with move

    voice audio.taiga_v_annoyed3b
    t "Hmph!"

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_v_unsure4a
    k "A-Are you sure…? W-We are a team after all…"

    show taiga angry3 at right
    voice audio.taiga_v_pain2
    t "It’s just this stupid worm! I can’t tie it without it wiggling too much!"

    hide keitaro2_camp
    hide keitaro2 confused3
    show keitaro_camp at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_unsure3
    k "H-Have you set up the hook…? You can just attach the worm there…"

    show taiga talking3 at right
    voice audio.taiga_v_whatdoyoumean3
    t "W-What? No."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2c
    k "You need to add a hook at the end of the line. You can just put the worm there so that when the fish takes a bite, it will get caught on the hook."

    hide taiga3_camp
    hide taiga talking3
    show taiga_camp at right
    show taiga angry2 at right
    voice audio.taiga_v_angry2a
    t "I-I know that…! Why didn’t you tell me there were hooks provided?!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left2
    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_well2
    k "W-Well, it’s right where you got the rods… I thought you saw it too."

    show taiga annoyed1 at right
    voice audio.taiga_v_annoyed3b
    t "Hmph! Since you know so much about this, why don’t you do it?"

    hide taiga_camp
    hide taiga annoyed1
    show taiga3_camp at right
    show taiga annoyed1 at right
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_agree5b
    k "A-Alright, Taiga."

    show keitaro2_camp at right
    show keitaro2 awkward1 at right
    with move

    show keitaro2_camp at left2
    show keitaro2 awkward1 at left2
    with move

    show taiga awkward1 at right
    k "..."

    show taiga3_camp at right2
    show taiga awkward1 at right2
    with move

    t "..."

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_taiga2
    k "There you go, Taiga! I’ve attached the bobber and the hook along with the worm. "

    hide taiga3_camp
    hide taiga thinking3
    show taiga2_camp at right2
    show taiga2 confused4 at right2
    voice audio.taiga2_v_doubt1b
    t "So is this ready to use now? "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left2
    show keitaro2 talking1 at left2
    voice audio.keitaro_v_agree4b
    k "Yeah, you should be able to cast it now, I think…"

    play sound plop
    show keitaro2 awkward1 at left2
    t "*plop*"

    hide taiga2_camp
    hide taiga2 confused4
    show taiga3_camp at right2
    show taiga awkward1 at right2
    show keitaro2 awkward2 at left2
    t "..."

    show keitaro2 confused1 at left2
    voice audio.keitaro_v_thinking2
    k "Umm…"

    hide taiga3_camp
    hide taiga confused2
    show taiga2_camp at right2
    show taiga2 awkward4 at right2
    voice audio.taiga2_v_thinking1e
    t "So now I just have to wait, right?"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_well2
    k "W-Well… "
    k "Y-You can’t just drop it in front of us, there aren’t many fish in shallow areas."

    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_aah3
    k "You should cast it a little bit further—you’ll have a better chance of getting a bite."

    hide taiga2_camp
    hide taiga2 awkward4
    show taiga3_camp at right2
    show taiga panic4 at right2
    voice audio.taiga2_v_panic1a
    t "Of course, I-I know that!!"

    show keitaro2 confused1 at left2
    k "{i}(Makes me wonder if Taiga really knows how to fish or not…){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Makes me wonder if Taiga really knows how to fish or not…){/i}{fast}"
        "You don't know how to fish, do you?":
            $ working = True
            $ score_taiga -= 1
            show keitaro2 confused3 at left2
            voice audio.keitaro_v_taiga3
            k "Y-You don’t know how to fish, do you, Taiga?"

            hide taiga3_camp
            hide taiga panic4
            show taiga_camp at right2
            show taiga annoyed2 at right2
            voice audio.taiga2_v_denial3b
            t "I-I never said that!! And what about you?!"
            t "You said you’ve never fished before either!"

            hide keitaro2_camp
            hide keitaro2 confused3
            show keitaro_camp at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_apology2
            k "I-I’m sorry! I was just trying to help…"
        "You obviously need my help.":
            $ working = True
            $ score_taiga -= 1
            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro talking3 at left2
            voice audio.keitaro_v_taiga6
            k "Y-You seem like you need help… Why don’t I show you how to cast?"

            hide taiga3_camp
            hide taiga panic4
            show taiga_camp at right2
            show taiga annoyed2 at right2
            voice audio.taiga2_v_denial3b
            t "I-I didn’t say I needed help!! You think I can’t do it?!"

            hide keitaro_camp
            hide keitaro talking3
            show keitaro2_camp at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_denial4
            k "N-No, I-"

            show taiga talking1 at right2
            voice audio.taiga_v_suspicious1
            t "And since when did you know how to fish?! You said you’ve never done it before either!"

            hide keitaro2_camp
            hide keitaro2 worry2
            show keitaro_camp at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_apology2
            k "I-I’m sorry! I was just trying to help…"
        "I can show you how to cast it, if you want?":
            $ working = True
            $ score_taiga +=1
            $ score_taigabot += 1
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_well1
            k "W-Well, I can show you how to cast if you want, Taiga."

            hide taiga3_camp
            hide taiga panic4
            show taiga_camp at right2
            show taiga angry2 at right2
            voice audio.taiga_v_angry3c1
            t "GRAH! When did you become such a know-it-all?! Didn't you say you'd never fished before?!"

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_sigh5
            k "I-I was just trying to help…"
        "Here, let me show you.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro2_camp
            hide keitaro2 confused1
            show keitaro_camp at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_rush3a
            k "Here, let me show you how to cast!"

            hide taiga3_camp
            hide taiga panic4
            show taiga_camp at right2
            show taiga angry2 at right2
            voice audio.taiga_v_angry3c1
            t "GRAH! Get away from me, you loser! Why do you think I can’t do it?!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_v_denial4
            k "N-No, I-"

            show taiga talking1 at right2
            voice audio.taiga_v_suspicious1
            t "And since when did you know how to fish?! You said you’ve never done it either!"

            show keitaro2 worry1 at left2
            voice audio.keitaro_v_sigh5
            k "I-I was just trying to help…"

    show taiga angry6 at right2
    voice audio.taiga_v_angry7a
    t "I don't need your help! I'll show you how to cast this thing!!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    show taiga_camp at right
    show taiga angry6 at right
    with move

    hide taiga_camp
    hide taiga angry6
    show taiga3_camp at right
    show taiga angry6 at right
    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at left2
    show keitaro worry3 at left2
    voice audio.keitaro_v_wait1
    k "T-Taiga, wait—!"

    hide taiga3_camp
    hide taiga angry6
    with moveoutbottom

    voice audio.taiga_v_pain3
    t "A-AGH..!!" with vpunch

    play sound splash
    show taiga3_camp_wet at right2
    show taiga panic5 at right2
    show cg_fade
    show fx taiga1 at fx_pos with flash

    play music foolish_trio loop
    voice audio.keitaro_v_taiga9
    k "T-Taiga, are you okay…?!"

    voice audio.taiga_v_worry1b
    t "Do I look like I’m fucking okay?! I’m soaked in frikking filthy water!"


    k "I-"

    voice audio.taiga_v_angry3c2
    t "GRRRR!! This is all your fault, Keitaro!!! " with vpunch

    voice audio.taiga_v_angry2d
    t "You knew this was gonna happen, so you tricked me to cast my line so hard that I’d fall!"

    voice audio.keitaro_v_question6
    k "W-What? N-No, I didn't mean to make you trip!"

    hide cg_fade
    hide fx taiga1
    with dissolve

    show keitaro_camp at p8_5
    show keitaro worry1 at p8_5
    show taiga3_camp_wet at p8_6
    show taiga panic5 at p8_6
    with move

    show natsumi_camp at p8_1
    show natsumi surprised1 at p8_1
    show hunter_camp_cap at p8_2
    show hunter surprised1 at p8_2
    show yoichi_camp at p8_3
    show yoichi normal1 at p8_3
    show hiro_camp at p8_4
    show hiro surprised1 at p8_4
    show eduard_camp at p8_7
    show eduard worry2 at p8_7
    show lee_camp at p8_8
    show lee surprised1 at p8_8
    with dissolve

    voice audio.eduard_v_taiga2
    e "T-Taiga! What on earth happened to you?!"

    hide taiga3_camp_wet
    hide taiga angry1
    show taiga_camp_wet at p8_6
    show taiga angry2 at p8_6
    voice audio.taiga_v_angry1c
    t "Stupid Keitaro made me fall in the lake on purpose!"

    show hunter worry1 at p8_2
    voice audio.hunter_v_panic1
    hu "Oh no…"

    show yoichi laugh3 at p8_3
    hide taiga_camp_wet
    hide taiga angry2
    show taiga3_camp_wet at p8_6
    show taiga awkward2 at p8_6
    voice audio.yoichi_v_happy1
    yi "Pfft, more like Keitaro cooled down that hot head of yours."

    show hiro laugh1 at p8_4
    voice audio.hiro_v_laugh1
    hi "Wahahahaha!!! Good one, Wolfboy!"

    show yoichi annoyed3 at p8_3
    voice audio.yoichi_v_hiro9
    yi "Shut up, Torch-head."

    hide taiga3_camp_wet
    hide taiga angry2
    show taiga3_camp_wet_blush1 at p8_6
    show taiga awkward3 at p8_6
    voice audio.taiga_v_surprised4a
    t "Kkh!"

    show eduard angry2 at p8_7
    voice audio.eduard_v_rage2
    e "Ugh! The nerve of you people to joke about this! Can’t you see that your oh-so-good friend here intended to hurt Taiga?!"

    show lee angry3 at p8_8
    voice audio.lee_v_ugh1b3
    l "I knew for sure that we shouldn’t have let Taiga pair with this deceitful conspirator in the first place!"

    show natsumi sad2 at p8_1
    voice audio.natsumi_v_worry2b
    n "C-Calm down, everyone… Clearly, this was an accident."

    show eduard annoyed1 at p8_7
    voice audio.eduard_v_thinking1b
    e "Accident my ass! For all we know, Keitaro here pushed him into the lake!"

    show keitaro surprised2 at p8_5
    voice audio.keitaro_v_denial4
    k "W-Wait, no! I didn’t push him!"

    show eduard angry2 at p8_7
    voice audio.eduard_v_suspicious2
    e "Lies! Are you saying Taiga threw himself into the water then?!"

    hide yoichi_camp
    hide yoichi annoyed3
    show yoichi2_camp at p8_3
    show yoichi2 playful3 at p8_3
    voice audio.yoichi_v_nyeh1b2
    yi "Well, this twerp does explode pretty easy... I bet he was throwing a tantrum and fell on his own! Hahaha!"

    show hiro annoyed2 at p8_4
    voice audio.hiro_v_conjunction2
    hi "And besides, Keitaro would never do something like that!"

    show natsumi worry2 at p8_1
    voice audio.natsumi_v_doubt4b
    n "You should go ahead and change into something dry, Taiga…"

    hide taiga3_camp_wet_blush1
    hide taiga awkward3
    show taiga_camp_wet_blush1 at p8_6
    show taiga panic6 at p8_6
    voice audio.taiga_v_youreallthesame2
    t "GRAHHH!! All of you are the fucking worst!!"

    show keitaro_camp at p8_5a
    show keitaro worry1 at p8_5a
    with move

    voice audio.keitaro_v_wait3
    k "T-Taiga, hold on…!"

    show taiga pain1 at p8_6
    voice audio.taiga_v_angry6b
    t "Don’t fucking touch me, you idiot!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show taiga_camp_wet_blush1 at p8_5a
    show taiga angry6 at p8_5a
    with move


    show taiga_camp_wet_blush1 at p8_6
    show taiga angry6 at p8_6
    with move

    hide keitaro_camp
    hide keitaro worry1
    with moveoutbottom

    voice audio.keitaro_v_surprised1b
    k "WAH!" with vpunch

    play sound splash
    hide yoichi2_camp
    hide yoichi2 playful3
    show yoichi_camp at p8_3
    show yoichi angry1 at p8_3
    show hiro panic1 at p8_4
    show natsumi surprised1 at p8_1
    show hunter surprised1 at p8_2
    with flash

    show hiro panic2 at p8_4
    voice audio.hiro_v_keitaro12
    hi "Keitaro!!"

    hide taiga_camp_wet_blush1
    hide taiga angry6
    show taiga3_camp_wet at p8_6
    show taiga panic2 at p8_6
    voice audio.taiga_v_surprised5a
    t "...!"

    hide taiga3_camp_wet
    hide taiga panic2
    with moveoutright

    show eduard worry2 at p8_7
    voice audio.eduard_v_taiga3
    e "W-Wait for us, Taiga!"

    show lee panic1 at p8_8
    voice audio.lee_v_wait1
    l "D-Don’t leave us here…!"

    hide eduard_camp
    hide eduard surprised1
    hide lee_camp
    hide lee panic1
    with moveoutright

    show natsumi_camp at p4_1
    show natsumi worry1 at p4_1
    show hunter_camp_cap at p4_2
    show hunter worry1 at p4_2
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    show hiro_camp at p4_3
    show hiro panic1 at p4_3
    with move

    voice audio.yoichi_v_hey2
    yi "Hey!!! Get back here, you runts!"

    show natsumi_camp at p4_4
    show natsumi angry2 at p4_4
    show yoichi_camp at p4_3
    show yoichi angry2 at p4_3
    show hunter_camp_cap at p4_1
    show hunter worry1 at p4_1
    show hiro_camp at p4_2
    show hiro panic1 at p4_2
    with move

    voice audio.natsumi_v_yoichi7
    n "Yoichi, no!"

    show hiro angry2 at p4_2
    voice audio.hiro_v_angry3
    hi "Grr!!! We can’t let him get away with this!"

    show natsumi angry1 at p4_4
    voice audio.natsumi_v_worry2
    n "Both of you calm down! Instead of charging at them, we should help Keitaro first!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show hiro_camp at p4_1
    show hiro panic1 at p4_1
    show hunter_camp_cap at p4_2
    show hunter worry1 at p4_2
    with move

    voice audio.hunter_v_keitaro1
    hu "H-Here, Keitaro…! Grab my hand…!"

    show natsumi_camp at p5_1
    show natsumi worry1 at p5_1
    show hunter_camp_cap at p5_2
    show hunter worry1 at p5_2
    show hiro_camp at p5_4
    show hiro worry1 at p5_4
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    with move

    show keitaro_camp_wet at p5_3
    show keitaro worry1 at p5_3
    with dissolve

    play music summer_beetle_slow loop
    voice audio.hiro_v_compassion1b
    hi "Keitaro, are you alright?!"

    hide keitaro_camp_wet
    hide keitaro worry1
    show keitaro2_camp_wet at p5_3
    show keitaro2 worry3 at p5_3
    voice audio.keitaro_v_aah2
    k "A-Ahh… I’m fine guys, I’m just wet."

    show natsumi sad2 at p5_1
    voice audio.natsumi_v_here
    n "Here, you can use my handkerchief, Keitaro."

    show yoichi annoyed6 at p5_5
    voice audio.yoichi_v_natsumi2
    yi "Yeah, nice try, Mr. Perfect, as if a handkerchief will be enough to dry him off."

    show natsumi surprised2 at p5_1
    voice audio.natsumi_v_agree3b
    n "Oh, right! Let me go grab you a towel real quick!"

    hide keitaro2_camp_wet
    hide keitaro2 worry3
    show keitaro_camp_wet at p5_3
    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s alright, Natsumi. I’m fine, I can just go to the cabin and dry myself off there, instead. "

    show hunter sigh2 at p5_2
    voice audio.hunter_v_sigh5a1
    hu "This is getting worse… Shouldn’t we tell this to the scoutmasters already? "

    show keitaro worry3 at p5_3
    voice audio.keitaro_v_denial7a
    k "N-No, it's alright Hunter! We don't need to make a fuss after the sportsfest went so well!"

    show hiro angry5 at p5_4
    voice audio.hiro_v_doubt4
    hi "I can't believe you're letting Taiga get away after hurting you like that!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_agree9a1
    yi "Yeah, I'm with Torch-head on this one! That twerp's head is way too far up his own ass today, and it's pissing me off!"

    hide natsumi_camp
    hide natsumi surprised2
    show natsumi2_camp at p5_1
    show natsumi2 sad2 at p5_1
    voice audio.natsumi_v_but3
    n "I get what Keitaro is saying, though. Telling the scoutmasters won’t change anything, it'll just make Taiga hate Keitaro even more…"

    hide hiro_camp
    hide hiro angry1
    show hiro2_camp at p5_4
    show hiro2 angry3 at p5_4
    voice audio.hiro_v_panic1
    hi "What?! You’re letting him off the hook too, Natsumi?!"

    hide natsumi2_camp
    hide natsumi2 sad2
    show natsumi_camp at p5_1
    show natsumi shy1 at p5_1
    voice audio.natsumi_v_denial2
    n "N-No, of course not! But I do see where Keitaro is coming from… I think we should trust his intentions for Taiga."

    show hiro2 worry1 at p5_4
    voice audio.hiro_v_question1
    hi "What are we supposed to do then? We can't just ignore this and let it happen over and over!"

    hide keitaro_camp_wet
    hide keitaro worry3
    show keitaro2_camp_wet at p5_3
    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_guys1e2
    k "G-Guys, I promise it's not a big deal! All of this was really just an accident!"

    show keitaro2 confused3 at p5_3
    k "Taiga must've been really embarrassed, so I get why he reacted like that..."

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at p5_4
    show hiro annoyed1 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph. That still doesn’t give him a free pass to do whatever he wants!"

    show natsumi talking2 at p5_1
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, Keitaro… let’s get you dried off quickly. The scoutmasters will be here in a minute, and if they see you all wet, they will ask what happened."

    hide keitaro2_camp_wet
    hide keitaro2 confused3
    show keitaro_camp_wet at p5_3
    show keitaro compassion3 at p5_3
    voice audio.keitaro_v_compassion9
    k "It’s alright guys, I can clean myself up. The scoutmasters might think it was weird if too many people were missing from the activity."

    show keitaro talking1 at p5_3
    k "Just please cover for us while we’re gone. "

    show hunter talking1 at p5_2
    voice audio.hunter_v_agree3a1
    hu "Of course, Keitaro…"

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_goodbye3
    k "I-I’ll see you guys later then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide keitaro_camp_wet
    hide keitaro talking2
    with dissolve

    show natsumi_camp at p4_1
    show natsumi sad1 at p4_1
    show hunter_camp_cap at p4_2
    show hunter sad1 at p4_2
    show hiro_camp at p4_3
    show hiro annoyed4 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    with move

    voice audio.hiro_v_annoyed2
    hi "Ugh! That Taiga is so annoying! I swear this camp is woulda been rainbows and butterflies without him!"

    hide hunter_camp_cap
    hide hunter worry1
    show hunter2_camp_cap at p4_2
    show hunter2 sad2 at p4_2
    voice audio.hunter_v_conjunction4b1
    hu "W-Well, that would fix our problems with Taiga, but Keitaro wants to help him too… "

    show hunter2 talking2 at p4_2
    hu "I know Taiga has no excuse for his attitude, but it doesn't mean we should want him gone from the camp."

    show natsumi sigh1 at p4_1
    voice audio.natsumi_v_sigh2
    n "I get why Hiro is frustrated though… If only Taiga would play nice, then we’d all have a good time."

    show hunter2 normal2 at p4_2
    voice audio.hunter_v_compassion3a1
    hu "Well, that’s what Keitaro is trying to make Taiga do. Let’s all just be patient for now… "

    show yoichi annoyed2 at p4_4
    voice audio.yoichi_v_insult1
    yi "Ugh this is all so stupid. If Frogboy just wants us to sit back while that twerp harasses him, then so be it. I don’t care anymore at this point."

    show hiro pout3 at p4_3
    voice audio.hiro_v_hmph2
    hi "Hmph! Easy for you to say, Wolfboy! Keitaro is my best friend! I can’t just not care about him!"

    show yoichi pout1 at p4_4
    voice audio.yoichi_v_apology4
    yi "Then give your attention to someone else, you dummy."

    show natsumi talking2 at p4_1
    voice audio.natsumi_v_rush3
    n "Anyway, we should get back to our activity before the scoutmasters see us idling here. We can just get updates from Keitaro when he gets back."

    hide hunter2_camp_cap
    hide hunter2 normal2
    show hunter_camp_cap at p4_2
    show hunter talking2 at p4_2
    voice audio.hunter_v_agree3c1
    hu "R-Right…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music summer_beetle_slow loop

    show keitaro_camp_wet at center
    show keitaro confused1 at center
    voice audio.keitaro_v_thinking5c
    k "That’s strange… Eduard and Lee aren’t here."
    k "I thought they followed Taiga… Maybe he sent them away again?"

    hide keitaro_camp_wet
    hide keitaro thinking2
    show keitaro2_camp_wet at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* I hope it's not because of him getting too angry about what happened earlier…"
    k "I was so close to having a fun activity with him."

    play bgsound shower_low loop
    hide keitaro2_camp_wet
    hide keitaro2 sad2
    show keitaro_camp_wet at center
    show keitaro confused2 at center
    voice audio.keitaro_v_thinking5b
    k "Hmm? "

    show keitaro confused3 at center
    k "That must be Taiga taking a shower… "

    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking2
    k "Do I even dare go in there and apologize?"

    hide keitaro_camp_wet
    hide keitaro thinking2
    show keitaro2_camp_wet at center
    show keitaro2 thinking3 at center
    voice audio.keitaro_v_well1
    k "Well… I do need to take a shower too… But I’m afraid he will just yell at me for barging in there…"

    show keitaro2 thinking2 at center
    voice audio.keitaro_v_but1
    k "But if I don’t clean up and change into something dry, I might get sick. Plus I have to get back there fast and cover for Taiga..."

    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh4
    k "Oh well… Taiga is probably in one of the shower cubicles anyway… Maybe I can just get in and get out without having to interact a lot…"

    hide keitaro2_camp_wet
    hide keitaro2 sigh1
    show keitaro_camp_wet at center
    show keitaro talking2 at center
    k "I guess I should just do that…"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom2_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound sfxloop_shower loop

    show keitaro_camp_wet_blush1 at left2
    show keitaro panic1 at left2
    show taiga3_soap_blush1 at right2
    show taiga surprised1 at right2
    voice audio.keitaro_v_panic2
    k "W-Wah! T-Taiga! You’re naked!!"

    hide taiga3_soap_blush1
    hide taiga surprised1
    show taiga_soap_blush1 at right2
    show taiga surprised1 at right2
    voice audio.taiga_v_whatthe1a
    t "What the hell?! Ever heard of knocking, you idiot?! "

    show keitaro surprised2 at left2
    voice audio.keitaro_v_aah2
    k "Y-Yes, I did. B-But why are you here?!"

    hide taiga_soap_blush1
    hide taiga surprised1
    show taiga3_soap at right2
    show taiga angry2 at right2
    voice audio.taiga_v_dumbass8
    t "Not sure if you’re blind or just really stupid! I’m taking a shower, what else would I be doing in here?!"

    hide keitaro_camp_wet_blush1
    hide keitaro surprised2
    show keitaro2_camp_wet_blush1 at left2
    show keitaro2 shy3 at left2
    voice audio.keitaro_v_denial4
    k "I-I mean, w-why are you out here…?! I thought you’d be in a cubicle at least…!"

    show taiga annoyed1 at right2
    voice audio.taiga_v_annoyed3b
    t "Didn’t I tell you before that the showers in there are busted? And besides, I don’t like taking a shower in there, anyway. Way too cramped for me. "

    show keitaro2 shy1 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh…"
    t "..."

    show keitaro2 awkward1 at left2
    k "..."

    hide taiga3_soap
    hide taiga annoyed1
    show taiga3_soap_blush1 at right2
    show taiga angry6 at right2
    voice audio.taiga_v_conjunction2b
    t "Well? Are you just gonna stand there? You’re here to wash up too, right?"

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_but1
    k "A-Ahh… b-but… a-aren’t you mad about what happened a while ago…?"

    hide taiga3_soap_blush1
    hide taiga angry6
    show taiga3_soap at right2
    show taiga annoyed4 at right2
    voice audio.taiga_v_donteventhink1
    t "Save your breath. I don’t want to talk about it."
    t "I’m here to chill. So don’t even bring that topic up again, you dumbass."

    show keitaro2 thinking2 at left2
    voice audio.keitaro_v_well1
    k "W-Well… either way, I just want to say I’m sorry… But like you said, let’s just leave it at that. "

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, I’ll leave you alone and take a shower later when—"

    hide taiga3_soap
    hide taiga annoyed4
    show taiga_soap at right2
    show taiga annoyed3 at right2
    voice audio.taiga_v_ignored1
    t "Quit being a fucking baby and just do it now."

    voice audio.taiga_v_annoyed4a
    t "This is the problem with you. You always act so selfless. It’s annoying."
    t "If you want to do something, just do it. Don’t adjust for everyone. They won’t care back as much as you think."

    hide keitaro2_camp_wet_blush1
    hide keitaro2 talking2
    show keitaro_camp_wet_blush1 at left2
    show keitaro awkward1 at left2
    voice audio.keitaro_v_isee2
    k "I-I see…"

    show keitaro shy1 at left2
    voice audio.keitaro_v_well1
    k "W-Well, I hope you don’t mind me showering here too then."

    hide taiga_soap
    hide taiga talking1
    show taiga2_soap at right2
    show taiga2 shy8 at right2
    voice audio.taiga_v_apology1a
    t "Whatever. I’m about to get done and rinsed off anyway."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}Awkwardly, I stripped my clothes beside Taiga and turned on the shower next to him…{/i}"

    play sound clotheschanging
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg taiga3_1 with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    play bgsound sfxloop_shower loop
    t "..."

    show cg taiga3_2 with Dissolve(0.25)
    k "{i}(This feels really weird… I can’t believe I’m taking a shower with Taiga…){/i}"
    k "{i}(I mean… I took a shower with my friends the other day, but with Taiga it feels really different…){/i}"
    k "{i}(I have to admit… when I was alone in the shower, I wondered what it would be like to take a shower with Taiga….){/i}"
    k "{i}(I never thought it would actually happen...){/i}"
    k "{i}(Now he’s literally right beside me, completely exposed…){/i}"

    show cg taiga3_3 with Dissolve(0.25)
    k "{i}(With all that water running down his body, the soap is slowly washing away, revealing his lean and chiseled body…){/i}"
    k "{i}(Not to mention the steam that’s barely blocking his-){/i}"

    show cg taiga3_4 with Dissolve(0.25)
    voice audio.taiga_vst2_line1
    t "HEY!"

    voice audio.keitaro_vst2_line1
    k "W-Wha…!"

    voice audio.taiga_vst2_line2
    t "My eyes are up here! What the fuck are you staring at?!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "My eyes are up here! What the fuck are you staring at?!{fast}"
        "...Your chest!":
            show cg taiga3_5a with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 1
            voice audio.keitaro_vst2_line2a
            k "…Y-Your chest!"

            voice audio.taiga_vst2_line3a
            t "What the…"

            voice audio.keitaro_vst2_line3a
            k "I-I mean…! I didn’t realize how firm your chest is…!"
            k "{i}(Why did I even say that in front of him?! This is embarrassing!){/i}"
        "...Your abs!":

            show cg taiga3_5a with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 1
            voice audio.keitaro_vst2_line2b
            k "…Y-Your abs!"

            voice audio.taiga_vst2_line3a
            t "What the…"

            voice audio.keitaro_vst2_line3b
            k "I-I mean…! I didn’t know you had a six-pack…!"
            k "{i}(Why did I even say that in front of him?! This is embarrassing!){/i}"
        "...Your butt!":

            show cg taiga3_5b with Dissolve(0.25)
            $ working = True
            $ score_taigatop += 2
            voice audio.keitaro_vst2_line2c
            k "…Y-Your butt!"

            voice audio.taiga_vst2_line3b
            t "What the…?!"
            k "{i}(Crap! That really slipped out of my mouth! This is bad, Taiga’s gonna think I’m a total pervert…!){/i}"
        "...Your dick!":

            show cg taiga3_5b with Dissolve(0.25)
            $ working = True
            $ score_taigabot += 2
            voice audio.keitaro_vst2_line2d
            k "…Y-Your thing! D-Down there…"

            voice audio.taiga_vst2_line3b
            t "What the…?!"
            k "{i}(Crap! That really slipped out of my mouth! This is bad, Taiga’s gonna think I’m a total pervert…!){/i}"

    show cg taiga3_6 with Dissolve(0.25)
    voice audio.taiga_vst2_line4
    t "Why the hell would you be staring at that, you creep?"

    voice audio.keitaro_vst2_line4
    k "G-Gah! I didn’t mean to! I just got distracted…!"

    show cg taiga3_7 with Dissolve(0.25)
    voice audio.taiga_vst2_line5
    t "You really are an idiot, aren’t you?"

    voice audio.keitaro_vst2_line5
    k "I-I’m sorry… I guess I was just lost in my own thoughts…"

    voice audio.taiga_vst2_line6
    t "If you’re still thinking about that shitshow earlier, I’m gonna smack you!"

    voice audio.keitaro_vst2_line6
    k "N-No, I’m not…! I promise…!"

    voice audio.keitaro_vst2_line7
    k "Actually… I feel relieved that you don’t mind me taking a bath with you. "

    voice audio.taiga_vst2_line7
    t "Tch. It’s not like this is the first time I’ve taken a bath with someone else. So it doesn’t bother me."

    voice audio.keitaro_vst2_line8
    k "But this might be the first time we’ve ever done something relaxing together..."

    show cg taiga3_8 with Dissolve(0.25)
    voice audio.taiga_vst2_line8
    t "Ugh. I swear every time you open your mouth you’re either complaining or saying cheesy shit like that."

    voice audio.keitaro_vst2_line9
    k "I-I’m just saying that it feels nice to spend time with you… Today was a long day after all…"

    voice audio.taiga_vst2_line9
    t "If you thought today was hard, then that's just a small taste of what you'll have to do for the rest of the summer!"

    voice audio.taiga_vst2_line10
    t "And don’t think you can go mushy with me just because I let you stay here with me. I’m not one of your shitty little friends!"

    voice audio.keitaro_vst2_line10
    k "I… I know… I’m sorry…"

    show cg taiga3_9 with Dissolve(0.25)
    voice audio.taiga_vst2_line11
    t "ARGH! Why are you even apologizing, you dumbass?!"
    k "..."

    voice audio.taiga_vst2_line12
    t "Tch, you’re so annoying!"

    voice audio.keitaro_vst2_line11
    k "I-I’m really confused, Taiga… I don’t know what to say…"

    voice audio.taiga_vst2_line13
    t "Don’t ask me! How should I know?!"

    show cg taiga3_10 with Dissolve(0.25)
    voice audio.taiga_vst2_line14
    t "GRRH! Screw this! I don’t know why I’m even dealing with you in the first place!"

    voice audio.taiga_vst2_line15
    t "I’m outta here!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_bathroom2_day with fade
    $ location = location_bathroom
    show screen location
    show screen timeline
    show screen quick_menu

    show keitaro_naked_blush1 at left2
    show keitaro worry1 at left2
    show taiga_naked_blush1 at right2
    show taiga panic4 at right2
    voice audio.taiga_v_insult4c
    t "I shouldn’t have let you take a shower with me after all!"

    hide taiga_naked_blush1
    hide taiga angry1
    with dissolve

    show keitaro_naked_blush1 at center
    show keitaro sad1 at center
    with move

    hide keitaro_naked_blush1
    hide keitaro sad1
    show keitaro_naked at center
    show keitaro sad1 at center
    voice audio.keitaro_v_annoyed3c
    k "Ugh… way to go, Keitaro…"

    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh4
    k "Just when I thought I was gonna have a decent conversation with Taiga…"

    show keitaro worry1 at center
    k "And not only that… he even caught me staring at him that way…"

    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* What got into me back there…? "
    k "I don’t even know if I should talk to him or just let him be after that…"

    show keitaro thinking2 at center
    k "Although… He’s right… Every time we talk, it’s always about me apologizing. I get how annoying that must be for him."

    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh4
    k "*sigh*"

    scene cg black with fade
    k "{i}After Taiga left, I finished my shower and got dressed.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show taiga3_camp at p5_1
    show taiga annoyed1 at p5_1
    show eduard_camp at p5_2
    show eduard normal1 at p5_2
    show lee_camp at p5_3
    show lee normal1 at p5_3
    show keitaro_camp at p5_5
    show keitaro talking2 at p5_5
    voice audio.keitaro_v_greeting4b
    k "Hey guys, I just finished-"

    show eduard talking3 at p5_2
    voice audio.eduard_v_taiga1
    e "A-Aren’t you hungry though, Taiga? You know you can always finish ‘that’ when you get back! We won’t bother you~"

    hide taiga3_camp
    hide taiga annoyed1
    show taiga_camp at p5_1
    show taiga talking1 at p5_1
    voice audio.taiga_v_disagree3
    t "Would you just leave me alone for five minutes? And quit fucking staring at what I’m doing!"

    show keitaro confused2 at p5_5
    k "{i}(Huh? What are they talking about?){/i}"

    show lee worry2 at p5_3
    voice audio.lee_v_taiga8
    l "Perhaps you can consider completing that task later after your meal. You need to refill your energy from today’s activities."

    hide taiga_camp
    hide taiga talking1
    show taiga3_camp at p5_1
    show taiga talking1 at p5_1
    voice audio.taiga_v_agree3b
    t "Ugh, you two just won’t quit! Fine, if it’ll shut you both up!"

    show lee tired2 at p5_3
    voice audio.lee_v_ugh1a1
    l "*ahem* Before we go though, it appears that our indentured guest has rejoined us."

    show taiga angry4 at p5_1
    voice audio.taiga_v_annoyed2b
    t "Tch. That’s a good enough reason to leave."

    show keitaro_camp at p5_4
    show keitaro talking2 at p5_4
    with move

    voice audio.keitaro_v_oh3
    k "O-Oh, are you guys about to get dinner? Can I come-"

    show eduard_camp at p5_3
    show eduard angry1 at p5_3
    show lee_camp at p5_2
    show lee normal1 at p5_2
    with move

    voice audio.eduard_v_scared2
    e "Uh, nope. Did you hear us invite you? We said WE’RE going to dinner, not you!"

    show lee talking2 at p5_2
    voice audio.lee_v_agree1c
    l "Indeed! You have already caused enough trouble for Taiga today! We don’t wish for you to accompany us any further!"

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at p5_4
    show keitaro2 sad2 at p5_4
    voice audio.keitaro_v_agree5c
    k "A-Ah… Alright then…"

    show eduard playful5 at p5_3
    voice audio.eduard_v_itmustbesad3
    e "Why don’t you make yourself useful and straighten up the sheets at least? I like to be in a fresh bed when I sleep at night, you know!"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at p5_4
    show keitaro talking2 at p5_4
    voice audio.keitaro_v_agree4b
    k "O-Oh, sure thing! I can do that now!"

    show eduard talking1 at p5_3
    voice audio.eduard_v_conjunction1c
    e "Good! And I want you to make sure that my fitted sheet is tucked in tightly, unlike last night! The whole thing came apart from your shoddy cleanup!"

    show taiga annoyed2 at p5_1
    voice audio.taiga2_v_rush2c
    t "Ugh, come on Eduard. Didn’t you say you were starving? Let’s just fucking go!"

    show eduard laugh3 at p5_3
    voice audio.eduard_v_agree5b
    e "Oh, right! Coming, Taiga~!"

    hide eduard_camp
    hide eduard laugh2
    hide lee_camp
    hide lee talking2
    hide taiga3_camp
    hide taiga annoyed2
    with dissolve

    show keitaro_camp at center
    show keitaro normal2 at center
    with move

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* Taiga’s definitely annoyed from earlier. I guess it’d be best to leave him alone for now and do as they say…"
    k "I can at least make sure his bed is tidy when he gets back… Maybe that will make him feel better."

    play sound bookdrop
    show keitaro2_camp at left
    show keitaro2 confused3 at left
    with move

    voice audio.keitaro_v_surprised6
    k "H-Huh? What was that?"

    show cg_fade
    show fx_taigajournal at fx_pos with dissolve

    voice audio.keitaro_v_oh3
    k "Oh… It’s the book Taiga got so angry about yesterday."

    voice audio.keitaro_v_mnn1b
    k "I’ll get in trouble if he sees me holding this…"

    voice audio.keitaro_v_but1
    k "But I really wanna know what’s in it…"
    k "They did say they were going to dinner… So I probably have a little while before they get back…"

    voice audio.keitaro_v_unsure2
    k "Maybe I can take a quick peek and see what’s inside…"

    hide cg_fade
    hide fx_taigajournal
    with dissolve

    jump day9_taiga_jmg1

label day9_taiga_afterjrnl:

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro_camp at center
    show keitaro surprised1 at center
    voice audio.taiga2_v_annoyed1b
    t "Why the hell do we have to come back just for your freaking makeup?!"

    voice audio.eduard_v_request1a
    e "I promise I won’t take that long, Taiga! I just need to apply my moisturizer, stat!"

    show keitaro_camp at left
    show keitaro panic1 at left
    with move

    voice audio.keitaro_v_worry2a
    k "O-Oh no, they’re almost back…! I’d better hide this thing quick, before they catch me…!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}Luckily, I managed to hide the journal back before they came back inside… I barely avoided getting caught…{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}I can’t help but wonder about the things I read though… Who was this Kieran guy who Taiga came to camp with, and why isn’t he here now if they were such good friends?{/i}"
    k "{i}And also, why did Taiga’s attitude sound so different back then? It seems like there was a whole different side of him I never knew about…{/i}"
    k "{i}I’ll need to read this journal more if I get the chance… Maybe then I can really start to understand Taiga’s past more…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day15_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
