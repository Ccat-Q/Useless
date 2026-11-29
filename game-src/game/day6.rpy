label day6:
    $ day = timeline_day06
    $ day_num = "Day 6"
    $ time = timeline_timeday
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_cabin_day with fade
    play music outdoors loop
    play bgsound birds loop

    show yoshinori_camp at p6_1
    show yoshinori talking2 at p6_1
    voice audio.yoshinori_v_rush1
    yo "Wake up, everyone! Get up, get up!"

    play sound whistle

    show keitaro_sleep at p6_2
    show keitaro surprised2 at p6_2
    with dissolve

    voice audio.keitaro_v_surprised8
    k "Huh?!"

    show keitaro awkward1 at p6_2

    show hiro2_sleep at p6_3
    show hiro2 tired1 at p6_3
    with dissolve

    voice audio.hiro_v_sigh1
    hi "*yawn* I’m still sleepy..."

    show hunter2_sleep at p6_4
    show hunter2 tired1 at p6_4
    with dissolve

    voice audio.hunter_v_sad3
    hu "Mnn… What’s going on...?"

    show natsumi_sleep at p6_5
    show natsumi talking1 at p6_5
    with dissolve

    voice audio.natsumi_v_yoshinori1
    n "Scoutmaster Yoshi! You’re back!"

    show natsumi confused1 at p6_5
    voice audio.natsumi_v_worry1c
    n "What did you do yesterday, Scoutmaster Yoshi?"

    show yoshinori laugh1 at p6_1
    voice audio.yoshinori_v_laugh1
    yo "I was busy preparing a special surprise for all of you!"

    hide yoshinori_camp
    hide yoshinori laugh1
    show yoshinori2_camp at p6_1
    show yoshinori2 talking6 at p6_1
    voice audio.yoshinori_v_countonme2
    yo "As your scoutmaster, I vowed to provide you all with endless amount of “fun” activities where you’ll also learn plenty of important things!"

    show yoshinori2 talking3 at p6_1
    voice audio.yoshinori_v_happy2
    yo "I am a leader that supports recreation and entertainment amongst all my campers! You’ll never have a dull day with me around!"
    yo "And it’s my job as a scoutmaster—"

    show yoichi_sleep at p6_6
    show yoichi tired3 at p6_6
    with dissolve

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p6_1
    show yoshinori awkward1 at p6_1

    voice audio.yoichi_v_rage1
    yi "Would you keep it down?! I’m trying to sleep here!"

    hide yoichi_sleep
    hide yoichi tired3
    show yoichi2_sleep at p6_6
    show yoichi2 tired2 at p6_6
    voice audio.yoichi_v_grr3
    yi "Don’t you have to be annoying somewhere else?"

    show yoshinori laugh1 at p6_1
    voice audio.yoshinori_v_laugh3
    yo "Hahaha! A grump in the morning as always, Yoichi!"

    hide yoshinori_camp
    hide yoshinori laugh1
    show yoshinori2_camp at p6_1
    show yoshinori2 talking1 at p6_1
    voice audio.Yoshinori_v_conjunction1b
    yo "I want you all to get changed into your uniforms in preparation for our exciting activity!"
    yo "I’ll see all of you outside for our morning assembly!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    with dissolve

    show keitaro_sleep at p5_1
    show keitaro awkward1 at p5_1
    show hiro2_sleep at p5_2
    show hiro2 tired1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 tired1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi confused2 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 tired2 at p5_5
    with MoveTransition(0.3)

    show natsumi excited1 at p5_4
    voice audio.natsumi_v_impatient3
    n "You heard the scoutmaster! Everyone, let’s get dressed up!"

    show hiro2 talking1 at p5_2
    voice audio.hiro_v_surprised1a
    hi "Oooh, I wonder what we’ll be doing today?"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_excited3
    k "I’m really curious too, Hiro!"

    show yoichi2 pout1 at p5_5
    voice audio.yoichi_v_apology6
    yi "Hmph! Don’t expect too much. I’m sure it’ll be something lame again!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ location = location_campsite
    scene bg_campsiteday with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show yoshinori_camp at p6_1
    show yoshinori talking2 at p6_1
    show hiro_camp at p6_2
    show hiro normal1 at p6_2
    show natsumi_camp at p6_3
    show natsumi normal1 at p6_3
    show keitaro_camp at p6_4
    show keitaro normal1 at p6_4
    show yoichi_camp at p6_5
    show yoichi normal1 at p6_5
    show hunter_camp_cap at p6_6
    show hunter normal1 at p6_6
    voice audio.yoshinori_v_assemble1
    yo "Alright! Looks like everyone’s here!"

    voice audio.yoshinori_v_confident1
    yo "Follow me, campers! This way!"

    hide yoshinori_camp
    hide yoshinori talking2
    with dissolve

    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show natsumi_camp at p5_2
    show natsumi normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show hunter_camp_cap at p5_5
    show hunter normal1 at p5_5
    with MoveTransition(0.3)

    show keitaro excited2 at p5_3
    voice audio.keitaro_v_celebrate2
    k "Scoutmaster Yoshi looked so excited! This surprise must be huge!"

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_idea1
    n "I think I have an idea of what he’s going to show us!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_4
    show yoichi2 playful2 at p5_4
    voice audio.yoichi_v_unimpressed3
    yi "Don’t get your hopes up."

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p5_1
    show hiro2 angry3 at p5_1
    voice audio.hiro_v_rush4
    hi "Come on, Yoichi! Don’t be such a killjoy so early in the morning."

    hide hunter_camp_cap
    hide hunter normal1
    show hunter2_camp_cap at p5_5
    show hunter2 worry2 at p5_5
    voice audio.hunter_v_rush2
    hu "I think we need to hurry up. We’re getting left behind by everyone else…"

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_rush1
    k "Ah, right! Let’s follow them!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ location = location_training
    scene bg_obstacle_gloom with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show yoshinori2_camp at center
    show yoshinori2 excited1 at center
    voice audio.yoshinori_v_laugh1
    yo "Tada!!"

    voice audio.yoshinori_v_excited1
    yo "Our very own obstacle course! Isn’t this exciting?!"

    show yoshinori2_camp at p6_6
    show yoshinori2 excited1 at p6_6
    with MoveTransition(0.3)

    show hiro_camp at p6_1
    show hiro excited1 at p6_1
    show natsumi_camp at p6_2
    show natsumi amazed1 at p6_2
    show keitaro_camp at p6_3
    show keitaro excited2 at p6_3
    show yoichi_camp at p6_4
    show yoichi normal1 at p6_4
    show hunter_camp_cap at p6_5
    show hunter surprised3 at p6_5
    with dissolve

    voice audio.keitaro_v_happy3
    k "Wah! Amazing!!!"

    voice audio.hiro_v_amazed2
    hi "Oh wow! It’s exactly like the ones from those game shows!"

    voice audio.natsumi_v_yoshinori3
    n "Scoutmaster Yoshi, just how long did it take you to finish this?!"

    show yoshinori2 grin1 at p6_6
    voice audio.yoshinori_v_conjunction4a
    yo "I’ve been working on this since the start of this year’s summer! I was able to finish this up thanks to the extra help I got yesterday!"

    show yoshinori2 laugh1 at p6_6
    voice audio.Yoshinori_v_conjunction1a
    yo "I have arranged a series of activities for all of you to do today! This is going to be so much fun!"

    show yoshinori2 talking1 at p6_6
    yo "First off, we’ll be starting with track and field as scheduled and then—"

    hide hiro_camp
    hide hiro excited1
    show hiro2_camp at p6_1
    show hiro2 surprised2 at p6_1
    show keitaro awkward1 at p6_3
    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p6_6
    show yoshinori surprised2 at p6_6
    show yoichi angry5 at p6_4
    voice audio.yoichi_v_lame3
    yi "LAME! This is probably going to be a mess just like last time!"

    show natsumi angry4 at p6_2
    voice audio.natsumi_v_angry2b
    n "Yoichi! Stop that!"
    n "Scoutmaster Yoshi is doing his best for all of us! "

    hide natsumi_camp
    hide natsumi angry4
    show natsumi2_camp at p6_2
    show natsumi2 angry5 at p6_2
    voice audio.natsumi_v_comeon3
    n "Can’t you see how much effort Scoutmaster Yoshi has put into all of us having an activity together?"

    hide yoichi_camp
    hide yoichi angry5
    show yoichi2_camp at p6_4
    show yoichi2 confused3 at p6_4
    voice audio.yoichi_v_whatever3
    yi "Hate to burst your bubble, Mr. Perfect, but it’s going to rain anyway."

    hide hunter_camp_cap
    hide hunter surprised3
    show hunter2_camp_cap at p6_5
    show hunter2 normal2 at p6_5
    voice audio.hunter_v_thinking1
    hu "Hmmm… The sky does look really gloomy…"

    show natsumi2 confused4 at p6_2
    voice audio.natsumi_v_unsure3
    n "What? Are you sure it’s not just because we’re having cloudy weather today?"

    show yoichi2 playful2 at p6_4
    voice audio.yoichi_v_sarcastic3
    yi "Duh! None of you can tell it’s gonna pour down just from the smell?"

    voice audio.yoichi_v_goodbye2
    yi "I’m outta here!"

    hide yoichi2_camp
    hide yoichi2 playful2
    with dissolve

    show yoshinori_camp at p5_5
    show yoshinori talking1 at p5_5
    show hiro2_camp at p5_1
    show hiro2 surprised2 at p5_1
    show natsumi2_camp at p5_2
    show natsumi2 confused4 at p5_2
    show keitaro_camp at p5_3
    show keitaro awkward1 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 normal2 at p5_4
    with MoveTransition(0.3)

    hide natsumi2_camp
    hide natsumi2 confused4
    show natsumi_camp at p5_2
    show natsumi angry4 at p5_2
    voice audio.natsumi_v_yoichi7
    n "Yoichi! Come back here!"

    show natsumi sad1 at p5_2
    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_natsumi3
    yo "Leave him be, Natsumi!"

    hide yoshinori_camp
    hide yoshinori talking2
    show yoshinori2_camp at p5_5
    show yoshinori2 talking6 at p5_5
    yo "A buddy shall never force another to do something against his will!"

    show yoshinori2 talking2 at p5_5
    voice audio.yoshinori_v_ignored1
    yo "Now, let’s begin our activities! Nothing can possibly ruin this day!"
    play sound thunder1

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at p5_5
    show yoshinori surprised4 at p5_5
    show natsumi sad2 at p5_2
    hide hunter2_camp_cap
    hide hunter2 normal2
    show hunter_camp_cap at p5_4
    show hunter surprised4 at p5_4
    with flash

    voice audio.natsumi_v_panic1
    n "Oh no…"


    play sound thunder2
    show bg_obstacle_rain
    play bgsound rain loop

    hide yoshinori surprised4
    hide natsumi sad2
    hide hunter surprised4
    hide hiro2_camp
    hide hiro2 surprised2
    hide keitaro awkward1
    hide keitaro_camp
    hide yoshinori_camp
    hide hunter_camp_cap
    hide natsumi_camp
    show yoshinori_camp_wet at p5_5
    show yoshinori surprised4 at p5_5
    show hiro_camp_wet at p5_1
    show hiro panic2 at p5_1
    show hunter_camp_wet_cap at p5_4
    show hunter surprised4 at p5_4
    show natsumi_camp_wet at p5_2
    show natsumi shy1 at p5_2
    show keitaro_camp_wet at p5_3
    show keitaro awkward1 at p5_3
    with flash

    voice audio.keitaro_v_worry2b
    k "Yoichi was right! It was going to rain!"

    voice audio.hiro_v_worry2e
    hi "And it’s pouring really hard!"

    show hunter worry1 at p5_4
    voice audio.hunter_v_panic2
    hu "We might catch a cold!"

    hide yoshinori_camp_wet
    hide yoshinori surprised4
    show yoshinori2_camp_wet at p5_5
    show yoshinori2 tired3 at p5_5
    voice audio.yoshinori_v_goodbye1
    yo "We’ll cancel today’s activities for now! Everyone please head back to the cabin in an orderly fashion!"

    hide keitaro_camp_wet
    hide keitaro awkward1
    hide hiro_camp_wet
    hide hiro panic2
    hide hunter_camp_wet_cap
    hide hunter worry1
    with dissolve

    show yoshinori2_camp_wet at right2
    show yoshinori2 tired3 at right2
    show natsumi_camp_wet at left2
    show natsumi shy1 at left2
    with MoveTransition(0.3)

    yo "..."
    voice audio.natsumi_v_yoshinori4
    n "S-Scoutmaster Yoshi? A-Are you alright?"

    hide yoshinori2_camp_wet
    hide yoshinori2 tired1
    show yoshinori_camp_wet at right2
    show yoshinori awkward3 at right2
    voice audio.yoshinori_v_agree2b
    yo "I’m fine, Natsumi… Please join the others back in the cabin."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_cabin
    scene bg_cabin_day_rain with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound rain loop
    play music warm_touch

    show hiro2_camp_wet at p4_1
    show hiro2 tired2 at p4_1
    show hunter_camp_wet at p4_2
    show hunter sigh3 at p4_2
    show natsumi_camp_wet at p4_3
    show natsumi worry2 at p4_3
    show keitaro2_camp_wet at p4_4
    show keitaro2 tired3 at p4_4
    voice audio.hiro_v_thatsucks2
    hi "Oh man! I’m soaking wet!"

    voice audio.keitaro_v_sigh2
    k "Me too…"

    hide natsumi_camp_wet
    hide natsumi worry2
    show natsumi2_camp_wet at p4_3
    show natsumi2 sad2 at p4_3
    voice audio.natsumi_v_sigh1
    n "Wow, it’s really pouring outside…"

    hide hunter_camp_wet
    hide hunter sigh3
    show hunter2_camp_wet at p4_2
    show hunter2 compassion1 at p4_2
    voice audio.hunter_v_unsure5
    hu "Looks like a storm…"

    voice audio.natsumi_v_thinking1
    n "If that’s the case, then it’ll probably be raining for the whole day…"

    show hiro2_camp_wet at p5_1
    show hiro2 tired2 at p5_1
    show hunter2_camp_wet at p5_2
    show hunter2 compassion1 at p5_2
    show natsumi2_camp_wet at p5_3
    show natsumi2 sad2 at p5_3
    show keitaro2_camp_wet at p5_4
    show keitaro2 tired3 at p5_4
    with MoveTransition(0.3)

    show yoichi_camp at p5_5
    show yoichi playful1 at p5_5
    with dissolve

    voice audio.yoichi_v_hah2
    yi "I hate to say “I told you so” but… I TOLD YOU SO!"

    hide hiro2_camp_wet
    hide hiro2 tired2
    show hiro_camp_wet at p5_1
    show hiro annoyed3 at p5_1
    voice audio.hiro_v_annoyed2
    hi "Ugh... You don’t have to rub it in everyone’s faces!"

    hide natsumi2_camp_wet
    hide natsumi2 sad2
    show natsumi_camp_wet at p5_3
    show natsumi talking2 at p5_3
    voice audio.natsumi_v_conjunction2
    n "I’m actually impressed, Yoichi."

    hide keitaro2_camp_wet
    hide keitaro2 tired3
    show keitaro_camp_wet at p5_4
    show keitaro awkward2 at p5_4
    voice audio.keitaro_v_agree1
    k "Yeah… He knew it was going to rain just because of the smell in the air."

    hide yoichi2_camp
    hide yoichi2 sigh2
    show yoichi_camp at p5_5
    show yoichi laugh2 at p5_5
    voice audio.yoichi_v_confident4
    yi "Hahaha! I really am awesome, aren’t I?"

    hide hiro_camp_wet
    hide hiro annoyed3
    show hiro2_camp_wet at p5_1
    show hiro2 annoyed2 at p5_1
    voice audio.hiro_v_yoichi1
    hi "Talk about animal instinct."

    show yoichi annoyed3 at p5_5
    voice audio.yoichi_v_hiro9
    yi "Shut up, Torch-head!"

    hide keitaro_camp_wet
    hide keitaro awkward2
    show keitaro2_camp_wet at p5_4
    show keitaro2 confused1 at p5_4
    voice audio.keitaro_v_thinking1
    k "What are we supposed to do now, Natsumi?"

    hide natsumi_camp_wet
    hide natsumi talking2
    show natsumi2_camp_wet at p5_3
    show natsumi2 thinking1 at p5_3
    voice audio.natsumi_v_scared2
    n "I don’t know… I still haven’t received orders from Scoutmaster Yoshi."

    show natsumi2 shy2 at p5_3
    voice audio.natsumi_v_yoshinori4
    n "Speaking of which, he looked quite disappointed… "

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hehe3
    yi "Heh. It literally rained on his parade."

    show keitaro2 sad2 at p5_4
    voice audio.keitaro_v_sympathy3
    k "I feel bad for him… He’s been working so hard on that obstacle course during the past few days."

    hide natsumi2_camp_wet
    hide natsumi2 shy2
    show natsumi_camp_wet at p5_3
    show natsumi compassion5 at p5_3
    voice audio.natsumi_v_dontworry1
    n "Oh don’t worry, Keitaro! I’m sure we’ll get to have some fun with the obstacle course as soon as the weather gets better!"

    hide hunter2_camp_wet
    hide hunter2 compassion1
    show hunter_camp_wet at p5_2
    show hunter pain2 at p5_2
    voice audio.hunter_v_cold1b2
    hu "Ah-choo!" with vpunch

    hide keitaro2_camp_wet
    hide keitaro2 sad2
    show keitaro_camp_wet at p5_4
    show keitaro surprised1 at p5_4
    voice audio.keitaro_v_hunter4
    k "Oh! Hunter, are you feeling alright...?"

    show hunter sad2 at p5_2
    voice audio.hunter_v_colds1e
    hu "I... I’m okay... My nose is just feeling runny…"

    show natsumi surprised3 at p5_3
    voice audio.natsumi_v_surprised1
    n "Oh! We should take a bath as soon as possible!"
    n "We’ll get sick if we let ourselves dry out here."

    show keitaro talking1 at p5_4
    show keitaro_sweat1 at p5_4
    voice audio.keitaro_v_okay1
    k "Okay… Y-You guys can go first!"

    hide natsumi_camp_wet
    hide natsumi surprised3
    show natsumi2_camp_wet at p5_3
    show natsumi2 confused2 at p5_3
    voice audio.natsumi_v_question1
    n "Hmm? The bathroom is big enough to accommodate us all, Keitaro."
    n "We can all take a bath at the same time."

    show keitaro panic1 at p5_4
    voice audio.keitaro_v_question6
    k "W-What...? Y-you mean like together?!"

    show natsumi2 laugh1 at p5_3
    voice audio.natsumi_v_agree4a
    n "Of course! We can’t let you stay here with wet clothes on any longer."

    show natsumi2 compassion2 at p5_3
    n "You’ll catch a cold."

    hide keitaro_camp_wet
    hide keitaro panic1
    hide keitaro_sweat1
    show keitaro2_camp_wet at p5_4
    show keitaro2 thinking3 at p5_4
    show keitaro_sweat2 at p5_4
    voice audio.keitaro_v_thinking3
    k "Umm..."

    hide yoichi_camp
    hide yoichi playful1
    show yoichi2_camp at p5_5
    show yoichi2 confused3 at p5_5
    voice audio.yoichi_v_confused1
    yi "What’s the matter? Afraid I’m gonna attack you?"

    show hiro2 confused1 at p5_1
    voice audio.hiro_v_unimpressed2
    hi "Huh? You’re gonna join us too? You’re perfectly dry, Yoichi."

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_rage1
    yi "You can’t tell me what to do!"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p5_5
    show yoichi2 talking4 at p5_5
    yi "Besides, I haven’t taken a bath in three days straight!"

    show natsumi2 panic2 at p5_3
    voice audio.natsumi_v_angry1b
    n "That’s disgusting, Yoichi!"

    hide natsumi2_camp_wet
    hide natsumi2 panic2
    show natsumi_camp_wet at p5_3
    show natsumi talking3 at p5_3
    n "I take at least two baths a day to maintain my hygiene!"

    hide hiro2_camp_wet
    hide hir2o confused1
    show hiro_camp_wet at p5_1
    show hiro grin1 at p5_1
    voice audio.hiro_v_keitaro9
    hi "Keitaro, think of it like how we used to take a bath together! But this time with more people!"

    show keitaro2 shy1 at p5_4
    voice audio.keitaro_v_hiro7
    k "T-That really doesn’t help, Hiro…"

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_conjunction1
    n "Anyway, we all need to go take a shower now. I’ve already brought out some towels."

    show keitaro2 tired3 at p5_4
    voice audio.keitaro_v_okay1
    k "O-Okay…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    $ location = location_bathroom
    scene cg shower1 with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound drizzle loop
    play bgsound2 sfxloop_shower loop
    play music opposites_attract

    voice audio.hiro_vs14_line1
    hi "Fwah~! Nothing like a hot bath in a cold day!"

    voice audio.hiro_vs14_line2
    hi "Thank goodness, this place has a heater!"

    show cg shower2 with Dissolve(0.25)
    voice audio.natsumi_vs14_line1
    n "Haha! We usually open it during cold days like this! Summer weather can be quite unpredictable."

    show cg shower3 with Dissolve(0.25)
    voice audio.natsumi_vs14_line2
    n "Scoutmaster told me not to open it on a regular basis though."

    show cg shower4 with Dissolve(0.25)
    voice audio.yoichi_vs14_line1
    yi "Pst. Just between you and me Torch-head, I always turn it on whenever I take a bath."

    show cg shower5 with Dissolve(0.25)
    voice audio.natsumi_vs14_line3
    n "I heard that, Yoichi!"

    voice audio.natsumi_vs14_line4
    n "So that’s why the camp electricity bill was way off the budget these past months!"

    show cg shower6 with Dissolve(0.25)
    voice audio.yoichi_vs14_line2
    yi "Psh! What are YOU gonna do about it?"

    show cg shower7 with Dissolve(0.25)
    voice audio.natsumi_vs14_line5
    n "*sigh*"

    voice audio.keitaro_vs14_line1
    k "{i}(Everyone’s really taking a bath together...!){/i}"

    voice audio.keitaro_vs14_line2
    k "{i}(They really don’t mind seeing each other… naked…){/i}"

    show cg shower8 with Dissolve(0.25)
    voice audio.hiro_vs14_line3
    hi "Hey! I just noticed! How come you’re so full of muscles, Yoichi?!"

    show cg shower9 with Dissolve(0.25)
    voice audio.natsumi_vs14_line6
    n "Oh... it makes me wonder as well. I never see you work out or lift weights at all."

    show cg shower10 with Dissolve(0.25)
    voice audio.yoichi_vs14_line3
    yi "Heh! It’s all natural! "

    show cg shower11 with Dissolve(0.25)
    voice audio.yoichi_vs14_line4
    yi "This is what you get if you keep moving around rather than staying in the cabin all day long doing lame and boring stuff!"

    show cg shower12 with Dissolve(0.25)
    voice audio.hunter_vs14_line1
    hu "I wish I had a bigger body too…"

    show cg shower13 with Dissolve(0.25)
    voice audio.natsumi_vs14_line7
    n "I don’t think it would suit you, Hunter! You already look adorable in your current shape!"

    show cg shower14 with Dissolve(0.25)
    voice audio.hunter_vs14_line2
    hu "A-Adorable…?"

    show cg shower15 with Dissolve(0.25)
    voice audio.hiro_vs14_line4
    hi "Hmph! I have muscles too! See?! See?!"

    show cg shower16 with Dissolve(0.25)
    voice audio.hiro_vs14_line5
    hi "Me and Keitaro almost have the same build!"

    voice audio.keitaro_vs14_line3
    k "{i}(How can they be so casual about this?!){/i}"

    scene bg_bathroom_rain_lightson with fade
    show hiro_soap at p5_1
    show hiro surprised2 at p5_1
    show natsumi_soap at p5_2
    show natsumi confused1 at p5_2
    show yoichi_soap at p5_3
    show yoichi smile1 at p5_3
    show hunter_soap at p5_4
    show hunter talking2 at p5_4
    show keitaro2_soap_blush1 at p5_5
    show keitaro2 awkward1 at p5_5
    voice audio.hunter_v_conjunction2c
    hu "Speaking of Keitaro, he’s right over there…"

    show natsumi confused1 at p5_2
    voice audio.natsumi_v_keitaro4
    n "Oh, Keitaro? Why are you just standing there?"

    show keitaro2 shy1 at p5_5
    voice audio.keitaro_v_aah3
    k "I-I uhh…"

    hide natsumi_soap
    hide natsumi confused2
    show natsumi2_soap at p5_2
    show natsumi2 compassion1 at p5_2
    voice audio.natsumi_v_aww1
    n "Aww, he’s shy!"

    hide hiro_soap
    hide hiro surprised2
    show hiro2_soap at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_keitaro1
    hi "Eh? Come over here, Keitaro! I’ll wash your back! You’re not shy with me, are you?"

    show hiro2_soap at p5_1
    show hiro2 confused1 at p5_1
    show natsumi2_soap at p5_2
    show natsumi2 compassion1 at p5_2
    show yoichi_soap at p5_4
    show yoichi smile1 at p5_4
    show hunter_soap at p5_5
    show hunter talking2 at p5_5
    show keitaro2_soap_blush1 at p5_3
    show keitaro2 shy1 at p5_3
    with MoveTransition(0.3)

    show hiro2 talking2 at p5_1
    voice audio.hiro_v_conjunction3
    hi "Say, Keitaro! We were just talking about who’s got the best bod here!"

    show yoichi confident3 at p5_4
    voice audio.yoichi_v_confident3
    yi "Don’t even bother asking! We all know I’ve got the best muscles around!"

    hide hiro2_soap
    hide hiro2 talking2
    show hiro_soap at p5_1
    show hiro annoyed3 at p5_1
    voice audio.hiro_v_yoichi1
    hi "Shush, Wolfboy! Not everyone likes bulky bodies like yours."

    hide natsumi2_soap
    hide natsumi2 compassion1
    show natsumi_soap at p5_2
    show natsumi talking1 at p5_2
    voice audio.natsumi_v_agree3a
    n "That is true. Everyone has different preferences!"

    hide hunter_soap
    hide hunter talking2
    show hunter2_soap at p5_5
    show hunter2 shy4 at p5_5
    voice audio.hunter_v_i1
    hu "I don’t feel confident with this topic…"

    show hiro grin2 at p5_1
    voice audio.hiro_v_confused1
    hi "What about you, Keitaro? What kind of body do you prefer?"

    $ shuffle_menu()
    $ working = False
    menu:
        hi "What about you, Keitaro? What kind of body do you prefer?{fast}"
        "Slim and petite.":
            $ score_hunter += 1
            $ working = True
            show keitaro2 awkward2 at p5_3
            voice audio.keitaro_v_thinking1
            k "I think it’s pretty nice having a slim and petite body…"

            hide hunter2_soap
            hide hunter2 shy4
            show hunter_soap_blush1 at p5_5
            show hunter surprised4 at p5_5
            voice audio.hunter_v_really1
            hu "Really...?"

            hide keitaro2_soap_blush1
            hide keitaro2 awkward3
            show keitaro2_soap_blush2 at p5_3
            show keitaro2 shy1 at p5_3
            voice audio.keitaro_v_sigh1
            k "Y-Yeah…"

            hide natsumi_soap
            hide natsumi talking1
            show natsumi2_soap at p5_2
            show natsumi2 talking1 at p5_2
            voice audio.natsumi_v_isntitgreat1
            n "See? I told you guys people have different tastes!"

            hide yoichi_soap
            hide yoichi smile1
            show yoichi2_soap at p5_4
            show yoichi2 annoyed1 at p5_4
            voice audio.yoichi_v_annoyed2
            yi "Pssh! What’s so great about a small build?"

            show keitaro2 awkward2 at p5_3
            voice audio.keitaro_v_aah2
            k "I… I think it’s… cute?"

            show hunter shy1 at p5_5
            voice audio.hunter_v_isee1
            hu "I guess, I take back what I said about wishing for a bigger body."

            hide hiro_soap
            hide hiro grin2
            show hiro2_soap at p5_1
            show hiro2 confused2 at p5_1
            voice audio.hiro_v_keitaro10
            hi "Keitaro is all red."

            show natsumi2 surprised2 at p5_2
            voice audio.natsumi_v_keitaroalright4
            n "Oh my… Are you alright, Keitaro?"
        "Lean and firm.":
            $ score_hiro += 1
            $ working = True
            show keitaro2 awkward2 at p5_3
            voice audio.keitaro_v_thinking1
            k "I really prefer a lean and firm body."

            show natsumi confused1 at p5_2
            voice audio.natsumi_v_question1
            n "Just like your body now?"

            voice audio.keitaro_v_sigh1
            k "Y-Yeah…"

            show hiro talking1 at p5_1
            voice audio.hiro_v_boastful1
            hi "My body’s about the same as Keitaro’s!"

            show natsumi laugh1 at p5_2
            voice audio.natsumi_v_agree4a
            n "Ah, you’re right! Your bodies are neither too thin nor thick! They’re quite balanced!"

            hide hiro_soap
            hide hiro talking1
            show hiro_soap_blush1 at p5_1
            show hiro playful2 at p5_1
            voice audio.hiro_v_mykeitaro1
            hi "See, Yoichi? Keitaro thinks I got the best body!"

            hide yoichi_soap
            hide yoichi smile1
            show yoichi2_soap at p5_4
            show yoichi2 annoyed1 at p5_4
            voice audio.yoichi_v_whatever2
            yi "Whatever. Don’t come crawling to me the next time you need my awesome muscles."

            hide keitaro2_soap_blush1
            hide keitaro2 shy1
            show keitaro2_soap_blush2 at p5_3
            show keitaro2 shy3 at p5_3
            voice audio.keitaro_v_aah1
            k "Waahhh…."

            voice audio.hunter_v_worry2
            hu "Keitaro is all red."

            hide natsumi_soap
            hide natsumi laugh1
            show natsumi2_soap at p5_2
            show natsumi2 surprised2 at p5_2
            voice audio.natsumi_v_keitaroalright4
            n "Oh my… Are you alright, Keitaro?"
        "Thick and muscular.":
            $ score_yoichi += 1
            $ working = True
            show keitaro2 awkward2 at p5_3
            voice audio.keitaro_v_thinking1
            k "I think I like thick and muscular bodies…"

            show keitaro2 pain2 at p5_3
            k "{i}(Wah! Why did I say that in front of everyone?!){/i}"

            show yoichi laugh2 at p5_4
            voice audio.yoichi_v_happy3
            yi "Hahaha! I told you! Everyone likes muscles!"

            voice audio.keitaro_v_sigh1
            k "Y-Yeah..."

            hide hiro_soap
            hide hiro grin2
            show hiro2_soap at p5_1
            show hiro2 sigh3 at p5_1
            voice audio.hiro_v_sigh1
            hi "*sigh* I guess it can’t be helped. Even I want to get a litte bit more ripped."

            hide yoichi_soap
            hide yoichi laugh2
            show yoichi2_soap_blush1 at p5_4
            show yoichi2 grin1 at p5_4
            voice audio.yoichi_v_howbout2
            yi "Wanna touch my abs, Keitaro?"

            hide keitaro2_soap_blush1
            hide keitaro2 pain2
            show keitaro2_soap_blush2 at p5_3
            show keitaro2 panic1 at p5_3
            voice audio.keitaro_v_question5
            k "Wh… What?"

            hide hiro2_soap
            hide hiro2 sigh3
            show hiro_soap at p5_1
            show hiro annoyed3 at p5_1
            hide yoichi2_soap_blush1
            hide yoichi2 grin1
            show yoichi_soap_blush1 at p5_4
            show yoichi playful1 at p5_4
            voice audio.yoichi_v_wanttodoit1
            yi "Oh. Come on! I know you want to do it…"

            show keitaro2 shy3 at p5_3
            voice audio.keitaro_v_aah1
            k "Waahhh…."

            hide hunter2_soap
            hide hunter2 shy4
            show hunter_soap at p5_5
            show hunter confused1 at p5_5
            voice audio.hunter_v_worry2
            hu "Keitaro is all red."

            hide natsumi_soap
            hide natsumi talking1
            show natsumi2_soap at p5_2
            show natsumi2 surprised2 at p5_2
            voice audio.natsumi_v_keitaroalright4
            n "Oh my… Are you alright, Keitaro?"
        "Slender but well-built.":
            $ score_natsumi += 1
            $ working = True
            show keitaro2 awkward2 at p5_3
            voice audio.keitaro_v_thinking1
            k "I… I’d prefer a slender but well-built body."

            hide hiro_soap
            hide hiro grin2
            show hiro2_soap at p5_1
            show hiro2 confused1 at p5_1
            voice audio.hiro_v_question2
            hi "That sounds like Natsumi’s body."

            voice audio.keitaro_v_sigh1
            k "Y-Yeah…"

            hide yoichi_soap
            hide yoichi smile1
            show yoichi2_soap at p5_4
            show yoichi2 confused1 at p5_4
            voice audio.yoichi_v_confused1
            yi "Huhhh? That’s boring!"

            hide natsumi_soap
            hide natsumi talking1
            show natsumi2_soap at p5_2
            show natsumi2 relief1 at p5_2
            voice audio.natsumi_v_yoichi6
            n "I’m right here, Yoichi."

            hide natsumi2_soap
            hide natsumi2 relief1
            show natsumi2_soap_blush1 at p5_2
            show natsumi2 thinking2 at p5_2
            voice audio.natsumi_v_but3
            n "Though, it’s flattering that Keitaro thinks that my body is well-built!"

            show yoichi2 annoyed1 at p5_4

            yi "Well… I hate to admit it, but you have abs too. But you’re way too thin!"

            hide natsumi2_soap_blush1
            hide natsumi2 thinking2
            show natsumi2_soap at p5_2
            show natsumi2 thinking1 at p5_2
            voice audio.natsumi_v_thinking1
            n "Hmm... I guess my height has something to do with my metabolism."

            hide natsumi2_soap
            hide natsumi2 thinking1
            show natsumi_soap_blush1 at p5_2
            show natsumi compassion5 at p5_2
            voice audio.natsumi_v_conjunction2
            n "I tried gaining more weight, but I just couldn’t."

            hide keitaro2_soap_blush1
            hide keitaro2 awkward2
            show keitaro2_soap_blush2 at p5_3
            show keitaro2 awkward1 at p5_3

            hide natsumi_soap_blush1
            hide natsumi compassion5
            show natsumi2_soap at p5_2
            show natsumi2 confused2 at p5_2
            voice audio.natsumi_v_keitaroalright4
            n "A-Are you alright, Keitaro?"

            hide hunter2_soap
            hide hunter2 shy4
            show hunter_soap at p5_5
            show hunter confused1 at p5_5
            voice audio.hunter_v_worry2
            hu "Keitaro is all red."

    hide keitaro2_soap_blush2
    hide keitaro2 awkward1
    hide keitaro2 shy3
    hide keitaro2 awkward2
    hide hiro_soap
    hide hiro_soap_blush1
    hide hiro playful2
    hide hiro2 confused2
    hide hiro annoyed3
    hide yoichi2_soap
    hide yoichi2 annoyed1
    hide yoichi_soap_blush1
    hide yoichi playful1
    hide hunter2_soap
    hide hunter2 shy4
    hide hunter_soap_blush1
    hide hunter shy1
    show hiro2_soap at p5_1
    show hiro2 confused1 at p5_1
    show natsumi2_soap at p5_2
    show natsumi2 compassion1 at p5_2
    show yoichi_soap at p5_4
    show yoichi smile1 at p5_4
    show hunter_soap at p5_5
    show hunter talking2 at p5_5
    show keitaro2_soap_blush1 at p5_3
    show keitaro2 sigh3 at p5_3
    voice audio.keitaro_v_sigh4
    k "I... I just still can’t believe we’re all taking a bath together…"

    show keitaro2 awkward1 at p5_3
    hide natsumi2_soap
    hide natsumi2 compassion1
    show natsumi_soap at p5_2
    show natsumi laugh1 at p5_2
    voice audio.natsumi_vs14_line8
    n "You don’t have to be shy around us, Keitaro! You’re like a brother to us now!"

    show natsumi laugh2 at p5_2
    voice audio.natsumi_vs14_line9
    n "Just take a look at Yoichi, for example. He’s already shameless to show his... thing in front of us!"

    show yoichi excited1 at p5_4
    voice audio.yoichi_vs14_line5
    yi "Hey! I can swing my dick wherever I want to! We’re all guys here!"

    hide hiro2_soap
    hide hiro2 confused1
    show hiro_soap at p5_1
    show hiro laugh3 at p5_1
    voice audio.hiro_v_ignored3
    hi "I can do the helicopter too! Look! Look!"

    hide keitaro2_soap_blush1
    hide keitaro2 awkward1
    show keitaro2_soap_blush2 at p5_3
    show keitaro2 shy3 at p5_3
    voice audio.keitaro_v_aah1
    k "Wah… Wahhh…"

    hide yoichi_soap
    hide yoichi excited1
    show yoichi2_soap at p5_4
    show yoichi2 playful3 at p5_4
    voice audio.yoichi_v_hehe1
    yi "Pfft! Why is yours so small, Hiro?"

    show hiro annoyed4 at p5_1
    voice audio.hiro_v_hey4
    hi "Hey! It’s a lot bigger than you think! It just hasn’t woken up yet!"

    hide yoichi2_soap
    hide yoichi2 playful3
    show yoichi_soap at p5_4
    show yoichi relief2 at p5_4
    voice audio.yoichi_v_happy4
    yi "Hahaha! That’s almost as small as Hunter’s!"

    hide hunter_soap
    hide hunter talking2
    show hunter_soap_blush1 at p5_5
    show hunter angry4 at p5_5
    voice audio.hunter_v_denial3
    hu "E-Eh...?! But N-Natsumi’s longer than yours...!"

    show hunter worry2 at p5_5
    show hiro angry1 at p5_1
    voice audio.hiro_v_thatsucks2
    hi "That’s not fair! You guys are cheating!"

    show natsumi grin3 at p5_2
    voice audio.natsumi_v_excited1
    n "See, Keitaro? Everyone’s really casual about this!"

    voice audio.natsumi_v_confident2
    n "Here, let me show you mine too!"

    show keitaro2 panic1 at p5_3
    voice audio.keitaro_v_panic2
    k "Wh-Whaaa?!"

    hide hiro_soap
    hide hiro angry1
    show hiro2_soap at p5_1
    show hiro2 confused2 at p5_1
    hide natsumi_soap
    hide natsumi grin3
    show natsumi2_soap at p5_2
    show natsumi2 confused1 at p5_2
    voice audio.natsumi_v_keitaro4
    n "Keitaro?"

    hide keitaro2_soap_blush2
    hide keitaro2 panic1
    show keitaro_soap_blush2 at p5_3
    show keitaro pain3 at p5_3
    voice audio.keitaro_v_pain2
    k "I think I’ll go rinse in the shower now!"

    hide keitaro_soap_blush2
    hide keitaro pain3
    with dissolve

    show natsumi2 relief1 at p5_2
    voice audio.natsumi_v_laugh2
    n "Maybe we went too far."

    show hiro2 awkward1 at p5_1
    voice audio.hiro_v_laugh1
    hi "Hahaha! He looked so flustered!"

    hide natsumi2_soap
    hide natsumi2 relief1
    show natsumi_soap at p5_2
    show natsumi talking1 at p5_2
    voice audio.natsumi_v_comeon1
    n "Let’s go wash up too, I guess?"

    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    k "{i}It's not that I was embarrassed, taking a shower with everyone…{/i}"
    k "{i}It’s just that… I could see… everything from there…{/i}"
    k "{i}And it made me feel so weird!{/i}"
    $ renpy.pause (1.0, hard=True)

    play music opposites_attract loop
    play bgsound rain loop
    play bgsound2 sfxloop_shower loop
    jump Keitarou_1

label After_Shower:
    scene cg black with fade
    k "{i}For some reason, when I was doing that…{/i}"
    k "{i}There was only one person on my mind…{/i}"
    k "{i}I don’t know why, but I couldn’t help but think about ‘him’ that way…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound2', fadeout = 5.0)
    $ renpy.music.stop(channel='music', fadeout = 5.0)
    $ renpy.pause (2.0, hard=True)

    show screen location
    show screen timeline
    show screen quick_menu
    k "After I finished taking a bath, I headed straight to the mess hall, hoping that I could act like nothing happened."
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (1.0, hard=True)


    scene bg_messhall_rain_crowd with fade
    $ time = timeline_timeday
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound rain loop
    play bgsound2 messhall loop

    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show natsumi_camp at p5_2
    show natsumi normal1 at p5_2
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    $ renpy.pause (1.0, hard=True)

    show keitaro2_camp at p5_3
    show keitaro_sweat2 at p5_3
    show keitaro2 talking1 at p5_3
    voice audio.keitaro_v_greeting1
    k "Hello, everyone!"

    show natsumi surprised2 at p5_2
    voice audio.natsumi_v_surprised1
    n "Oh! There you are, Keitaro!"

    hide hiro_camp
    hide hiro normal1
    show hiro2_camp at p5_1
    show hiro2 confused1 at p5_1
    voice audio.hiro_v_impatient1
    hi "What took you so long? We were waiting for you!"

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah1
    yi "Hah! I bet he was doing naughty stuff inside the shower!"

    hide keitaro2_camp
    hide keitaro_sweat2
    hide keitaro2 talking1
    show keitaro_camp at p5_3
    show keitaro panic2 at p5_3
    show keitaro_sweat1 at p5_3
    voice audio.keitaro_v_disagree2
    k "No, no! I wasn’t...!"

    show hiro2 confused2 at p5_1
    voice audio.hiro_v_suspicious1
    hi "Hmmm… You’ve been acting weird this morning…"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_5
    show hunter2 normal2 at p5_5
    voice audio.hunter_v_worry3
    hu "Is something on your mind, Keitaro?"

    hide keitaro_camp
    hide keitaro_sweat1
    hide keitaro panic2
    show keitaro2_camp at p5_3
    show keitaro_sweat2 at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_conjunction2c
    k "I... I was thinking about…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "I... I was thinking about…{fast}"
        "The activities.":
            $ score_natsumi += 1
            $ working = True
            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_agree3
            k "I was thinking about what activity we were gonna have today!"

            show natsumi surprised1 at p5_2
            voice audio.natsumi_v_surprised1
            n "Oh, you don’t have to worry about that!"

            hide natsumi_camp
            hide natsumi surprised1
            show natsumi2_camp at p5_2
            show natsumi2 compassion1 at p5_2
            voice audio.natsumi_v_dontworry1
            n "I’m sure the scoutmasters have prepared something else we can do even in this kind of weather."
            n "For now, how about we start eating our lunch?"
        "Food.":
            $ score_hiro += 1
            $ working = True
            show keitaro2 talking1 at p5_3
            voice audio.keitaro_v_agree3
            k "Food! Boy, am I hungry!"

            hide keitaro2_camp
            hide keitaro2 talking1
            hide keiataro_sweat2
            show keitaro_camp at p5_3
            show keitaro_sweat1 at p5_3
            show keitaro laugh2 at p5_3
            voice audio.keitaro_v_laugh2
            k "I feel like I could eat as much as Hiro! Hahaha!"

            show hiro2 confused2 at p5_1
            voice audio.hiro_v_worry4
            hi "Why are you acting so awkward today, Keitaro?"

            show natsumi thinking1 at p5_2
            voice audio.natsumi_v_isee2
            n "No wonder you seem to be lacking energy this morning."

            hide natsumi_camp
            hide natsumi thinking1
            show natsumi2_camp at p5_2
            show natsumi2 compassion1 at p5_2
            voice audio.natsumi_v_unsure2
            n "Maybe you need to start eating now, Keitaro."

            hide hiro2_camp
            hide hiro2 confused2
            show hiro_camp at p5_1
            show hiro playful3 at p5_1
            voice audio.hiro_v_mmm3
            hi "What are we waiting for then? Let’s dig in!"
        "My journal.":
            $ score_hunter += 1
            $ working = True
            hide keitaro2_camp
            hide keitaro2 thinking1
            hide keitaro_sweat2
            show keitaro_camp at p5_3
            show keitaro_sweat1 at p5_3
            show keitaro talking1 at p5_3
            voice audio.keitaro_v_agree3
            k "I was thinking about what to write on my journal later."

            show hunter2 confused2 at p5_5
            voice audio.hunter_v_thinking2
            hu "You seem to be taking your journal-writing very seriously."

            hide natsumi_camp
            hide natsumi surprised2
            show natsumi2_camp at p5_2
            show natsumi2 compassion1 at p5_2
            voice audio.natsumi_v_agree3a
            n "Hunter’s right, Keitaro! You’ll have plenty of time to update it later."
            n "For now, how about we start eating our lunch?"

            hide natsumi2_camp
            hide natsumi2 compassion1
            show natsumi_camp at p5_2
            show natsumi relief1 at p5_2
            voice audio.natsumi_v_laugh1
            n "You won’t be able to do your tasks with an empty stomach!"
        "Sleep.":
            $ score_yoichi += 1
            $ working = True
            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_agree3
            k "I was thinking about getting more sleep!"

            show yoichi angry3 at p5_4
            voice audio.yoichi_v_yeah1
            yi "Oh, don’t even get me started!"

            hide yoichi_camp
            hide yoichi angry3
            show yoichi2_camp at p5_4
            show yoichi2 thinking1 at p5_4
            voice audio.yoichi_v_thinking1
            yi "I really don’t get why we have to wake up so early just to see a sorry excuse for a camp activity."

            hide natsumi_camp
            hide natsumi surprised2
            show natsumi2_camp at p5_2
            show natsumi2 compassion1 at p5_2
            voice audio.natsumi_v_isee2
            n "No wonder Keitaro seems to be lacking energy this morning."
            n "For now, how about we start eating our lunch so Keitaro can get an energy boost!"

            hide natsumi2_camp
            hide natsumi2 compassion1
            show natsumi_camp at p5_2
            show natsumi relief1 at p5_2
            voice audio.natsumi_v_laugh1
            n "We can all rest if we don’t have any activities left for today!"


    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    k "{i}Whew… that was close!{/i}"
    k "{i}For a second there, I thought I was a goner.{/i}"
    k "{i}It would be embarrassing if they found out about what I did back there…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black

    scene bg_messhall_rain_lightson with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound rain loop

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro craving2 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    voice audio.hiro_v_sigh1
    hi "Fwah! I’m so full!"
    hi "Now I’m feeling really sleepy…"

    show natsumi relief1 at p5_1
    voice audio.natsumi_v_hiro4
    n "Hiro, you might get nightmares if you sleep right after you eat."
    n "Rest your tummy for about one to two hours before taking a nap."

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p5_4
    show yoichi2 annoyed2 at p5_4
    voice audio.yoichi_v_annoyed4
    yi "Psh. I do that all the time! Nightmares don’t scare me."

    show hunter surprised3 at p5_5
    voice audio.hunter_v_surprised1
    hu "Everyone, the scoutmasters are coming…!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    hide natsumi_camp
    hide natsumi relief1
    hide hiro_camp
    hide hiro craving2
    hide keitaro_camp
    hide keitaro normal1
    hide yoichi2_camp
    hide yoichi2 annoyed2
    hide hunter_camp
    hide hunter surprised3
    with dissolve

    show yoshinori_camp2 at center
    show yoshinori talking2 at center
    show aiden_camp at left
    show aiden normal1 at left
    show yuri_camp at right
    show yuri normal1 at right
    with dissolve

    voice audio.yoshinori_v_greeting2
    yo "Attention, scouts!"

    play music camping_time
    voice audio.yoshinori_v_request2
    yo "Due to unforeseen weather conditions, we were forced to cancel our outdoor activities today for everyone’s safety."

    hide aiden_camp
    hide aiden normal1
    show aiden2_camp at left
    show aiden2 sigh1 at left
    voice audio.aiden_v_sigh1
    a "*sigh* It’s too bad we didn’t get to use that course… We stayed up all night to get it done in time for today, you know."

    show yuri worry4 at right
    voice audio.yuri_v_sympathy1
    yu "There, there, you two…"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_idea2
    yo "But fear not! For we, your diligent scoutmasters, have decided to let you all have indoor activities instead!"

    show yoshinori grin1 at center
    voice audio.yoshinori_v_happy1
    yo "Isn’t this fun?!"
    yo "I have tons of indoor activities for you all to enjoy!"
    yo "Come on! Let’s turn those frowns upside down!"

    show yoshinori laugh1 at center
    voice audio.yoshinori_v_laugh1
    yo "Who’s up for arts and crafts?"

    hide yoshinori_camp2
    hide yoshinori laugh1
    hide aiden2_camp
    hide aiden2 sigh1
    hide yuri_camp
    hide yuri worry4
    with dissolve

    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    show hiro_camp at p5_2
    show hiro normal1 at p5_2
    show keitaro_camp at p5_3
    show keitaro normal1 at p5_3
    show yoichi_camp at p5_4
    show yoichi angry6 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    with dissolve

    voice audio.yoichi_v_omg1
    yi "Oh my god! This day could not get any worse!"

    $ renpy.music.stop(channel='music', fadeout = 0.0)
    play sound thunder1
    show bg_messhall_rain_gloom


    hide natsumi_camp
    hide natsumi normal1
    hide hiro_camp
    hide hiro normal1
    hide keitaro_camp
    hide keitaro normal1
    hide yoichi_camp
    hide yoichi angry6
    hide hunter_camp
    hide hunter normal1
    show natsumi_camp at p5_1
    show natsumi surprised1 at p5_1
    show hiro_camp at p5_2
    show hiro surprised1 at p5_2
    show keitaro_camp at p5_3
    show keitaro panic1 at p5_3
    show yoichi_camp at p5_4
    show yoichi surprised1 at p5_4
    show hunter_camp at p5_5
    show hunter surprised4 at p5_5
    with flash

    $ renpy.pause (1.0, hard=True)
    play sound powerdown
    $ renpy.pause (1.0, hard=True)

    play bgsound rain loop
    voice audio.keitaro_v_question4
    k "W-What...?!"

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at p5_1
    show natsumi2 sigh1 at p5_1
    voice audio.natsumi_v_sigh1
    n "You just had to say it, Yoichi…"

    hide natsumi2_camp
    hide natsumi2 sigh1
    hide hiro_camp
    hide hiro surprised1
    hide keitaro_camp
    hide keitaro panic1
    hide yoichi_camp
    hide yoichi surprised1
    hide hunter_camp
    hide hunter surprised4
    with dissolve

    show yoshinori_camp2 at center
    show yoshinori surprised2 at center
    show aiden_camp at left
    show aiden surprised4 at left
    show yuri_camp at right
    show yuri worry3 at right
    with dissolve

    voice audio.yuri_v_ohdear2
    yu "Oh no… A power outage?"

    voice audio.aiden_v_surprised1a
    a "Did we forget to pay the bills again?"

    show yoshinori confused4 at center
    voice audio.yoshinori_v_confused1
    yo "No, I’m pretty sure that’s not the case."

    show yoshinori confused2 at center
    voice audio.yoshinori_v_thinking1
    yo "Lightning probably hit one of the circuits outside…"
    yo "Do you mind checking it out for us, Aiden?"

    show aiden smile1 at left
    voice audio.aiden_v_agree2b
    a "Sure thing!"

    show yoshinori surprised1 at center
    voice audio.yoshinori_v_aiden3
    yo "Oh. Aiden, one more thing."

    show aiden surprised4 at left
    voice audio.aiden_v_confused1a
    a "Yes, Yoshi?"

    show yoshinori compassion2 at center
    voice audio.yoshinori_v_compassion1b
    yo "Be careful, alright?"

    show aiden laugh1 at left
    voice audio.aiden_v_laugh1
    a "Haha! You don’t have to tell me that!"

    hide aiden_camp
    hide aiden laugh1
    with dissolve

    show yoshinori_camp2 at left2
    show yoshinori tired1 at left2
    show yuri_camp at right2
    show yuri worry3 at right2
    with MoveTransition(0.3)

    voice audio.yuri_v_yoshinori5
    yu "What should we do now, Yoshi?"

    voice audio.yoshinori_v_doubt2
    yo "I don’t know… all of my plans today are ruined… I can’t even think straight anymore."

    show yoshinori sigh1 at left2
    voice audio.yoshinori_v_sigh2
    yo "Maybe your dad was right... maybe I’m no good at this job at all…"

    show yuri worry4 at right2
    voice audio.yuri_v_annoyed2
    yu "Come on! Don’t say that! The campers can hear you! "
    yu "It's not your fault the weather's so awful today."

    show yuri compassion2 at right2
    voice audio.yuri_v_idea1
    yu "How about we just call it a day and rest up for now? I’m sure this storm won’t last forever!"

    show yoshinori compassion2 at left2
    voice audio.yoshinori_v_isee1
    yo "I guess you’re right…"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_greeting1
    yo "Okay, everyone! I’m sorry to say this, but we’ll have to postpone all activities until the power comes back! "

    voice audio.yoshinori_v_rush2
    yo "Please head back to your cabins for the time being!"

    hide yoshinori_camp2
    hide yoshinori talking2
    hide yuri_camp
    hide yuri compassion2
    with dissolve

    show natsumi_camp at p5_1
    show natsumi talking2 at p5_1
    show hiro_camp at p5_2
    show hiro serious1 at p5_2
    show keitaro_camp at p5_3
    show keitaro awkward1 at p5_3
    show yoichi_camp at p5_4
    show yoichi normal1 at p5_4
    show hunter_camp at p5_5
    show hunter normal1 at p5_5
    with dissolve

    voice audio.natsumi_v_agree5a
    n "Alright, everyone! Let’s go!"

    hide natsumi_camp
    hide natsumi talking2
    hide hiro_camp
    hide hiro serious1
    hide keitaro_camp
    hide keitaro awkward1
    hide yoichi_camp
    hide yoichi normal1
    hide hunter_camp
    hide hunter normal1
    with dissolve

    show yoshinori_camp2 at left2
    show yoshinori sigh2 at left2
    show yuri_camp at right2
    show yuri compassion1 at right2
    with dissolve

    voice audio.yoshinori_v_sigh1
    yo "*sigh* Am I having the worst luck or what?"

    voice audio.yuri_v_counsel2a
    yu "Come on! Cheer up, big guy!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_cabin_night_lightsoff with fade
    $ time = timeline_timenight
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play sound rain loop

    show natsumi_sleep at p5_1
    show natsumi normal1 at p5_1
    show hiro_sleep at p5_2
    show hiro normal1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro awkward1 at p5_3
    show yoichi2_sleep at p5_4
    show yoichi2 tired3 at p5_4
    show hunter_sleep at p5_5
    show hunter normal1 at p5_5
    voice audio.yoichi_v_sigh1
    yi "Ughh… I’m sooo… booored!"

    show natsumi talking1 at p5_1
    voice audio.natsumi_v_comeon2
    n "Come on, Yoichi! There are plenty of things we can do before we sleep!"

    show yoichi2 tired2 at p5_4

    yi "I really hate when the weather’s like this! I have no choice but to be stuck here! In this stupid, boring, damp room!"

    hide keitaro_sleep
    hide keiatro awkward1
    show keitaro2_sleep at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_conjunction2a
    k "Hmm… I like how the rain sounds! It’s relaxing to me."

    show keitaro2 sigh1 at p5_3
    voice audio.keitaro_v_sigh5
    k "Too bad our activities got cancelled again, though."

    show hiro talking2 at p5_2
    voice audio.hiro_v_cheer2
    hi "Cheer up, everyone! Since we’ve all still got some energy, we should do something interesting!"

    show yoichi2 confused1 at p5_4
    voice audio.yoichi_v_confused1
    yi "Like what?"

    show keitaro2 awkward1 at p5_3
    voice audio.keitaro_v_thinking2
    k "Umm… How about we tell spooky stories to each other?"

    show hiro amazed1 at p5_2
    voice audio.hiro_v_agree1
    hi "Oh! That’s a good idea, Keitaro!"

    hide yoichi2_sleep
    hide yoichi2 confused1
    show yoichi_sleep at p5_4
    show yoichi confident2 at p5_4
    voice audio.yoichi_v_annoyed1
    yi "Psh! Nothing can scare me!"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_5
    show hunter2 worry2 at p5_5
    voice audio.hunter_v_wait3
    hu "A…Are you guys sure about this...?"

    show natsumi confident1 at p5_1
    voice audio.natsumi_v_idea1
    n "Sounds fun! I know a couple of scary stories! I’ll go first!"

    show yoichi talking2 at p5_4
    voice audio.yoichi_v_celebrate2
    yi "Yeah! This is gonna be exciting!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade

    scene bg_cabin_night_lightsoff with fade
    $ time = timeline_timenight
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music where_am_i loop
    play bgsound rain loop

    show cg_fade at truecenter
    show fx_lamestory1 at fx_pos with Dissolve(0.25)

    voice audio.natsumi_vs16_line1
    n "Once upon a time, there was a young boy named Toshu."

    voice audio.natsumi_vs16_line2
    n "Toshu was a young and carefree boy. He liked to play outside and play video games!"

    show fx_lamestory2 at fx_pos with Dissolve(0.25)
    voice audio.natsumi_vs16_line3
    n "Then one day… one dreadful day…"

    voice audio.keitaro_vs16_line1
    k "Oh no…."

    voice audio.natsumi_vs16_line4
    n "He went back home… and his mother called his name…"

    voice audio.natsumi_vs16_line5
    n "Toshuu… Toshuu…"

    voice audio.natsumi_vs16_line6
    n "Chills ran down to his spine as he saw his mother holding a…."

    voice audio.keitaro_vs16_line2
    k "Wahhh…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show fx_lamestory3 at fx_pos
    voice audio.natsumi_vs16_line7
    n "FAILED REPORT CARD!!" with vpunch

    voice audio.keitaro_vs16_line3
    k "A… what?"


    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_night_lightsoff
    show screen location
    show screen timeline
    show screen quick_menu
    play music autumn_racoon loop
    play bgsound rain loop

    show natsumi2_sleep at p5_1
    show natsumi2 confused1 at p5_1
    show hiro2_sleep at p5_2
    show hiro2 compassion4 at p5_2
    show hiro_sweat2 at p5_2
    show keitaro2_sleep at p5_3
    show keitaro2 awkward1 at p5_3
    show keitaro_sweat2 at p5_3
    show yoichi_sleep at p5_4
    show yoichi relief1 at p5_4
    show hunter2_sleep at p5_5
    show hunter2 shy2 at p5_5

    voice audio.yoichi_vs16_line1
    yi "Oh my god, Natsumi! That was SO LAME!!!"

    hide natsumi2_sleep
    hide natsumi2 confused1
    show natsumi_sleep at p5_1
    show natsumi angry5 at p5_1
    voice audio.natsumi_vs16_line8
    n "Hey! Nothing is scarier than failing a test which eventually leads you to an unemployed future!"

    hide natsumi_sleep
    hide natsumi angry5
    show natsumi2_sleep at p5_1
    show natsumi2 worry3 at p5_1
    voice audio.natsumi_vs16_line9
    n "Just thinking about it gives me the chills…"

    hide yoichi_sleep
    hide yoichi relief1
    show yoichi2_sleep at p5_4
    show yoichi2 annoyed4 at p5_4
    voice audio.yoichi_vs16_line2
    yi "I am disappointed in myself for even letting you speak!"

    show natsumi2 compassion1 at p5_1
    voice audio.natsumi_vs16_line10
    n "Did you like it, Keitaro?"

    show keitaro2 compassion2 at p5_3
    voice audio.keitaro_vs16_line4
    k "Umm… It was okay, I guess?"

    hide hiro2_sleep
    hide hiro2 compassion4
    hide hiro_sweat2
    show hiro_sleep at p5_2
    show hiro excited1 at p5_2
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    voice audio.hiro_vs16_line1
    hi "My turn, my turn! I know this creepy story that will surely knock all your socks off."

    show yoichi2 thinking2 at p5_4
    voice audio.yoichi_vs16_line3
    yi "You better not tell us another story about a failed report card."

    show hiro grin1 at p5_2
    voice audio.hiro_vs16_line2
    hi "I swear this one’s good!"

    show hiro talking3 at p5_2
    voice audio.hiro_vs16_line3
    hi "So, it goes like this…"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    scene cg scarystory1 with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound horror loop
    play bgsound2 rain loop

    voice audio.hiro_vs16_line4
    hi "{cps=10}One quiet night in a camp just like this..."

    voice audio.hiro_vs16_line5
    hi "{cps=15}Two best friends, Ichiru and Masaru, went out past their bedtime to check out an abandoned cabin down by the lake..."

    show cg scarystory2 with Dissolve(0.25)
    voice audio.hiro_vs16_line6
    hi "{cps=15}It was rumored that many of the campers who once stayed there… vanished mysteriously…"

    voice audio.hiro_vs16_line7
    hi "{cps=15}The two reached the front door only to find out it was locked. Masaru suggested that it was a bad idea and insisted that they should just go back…"

    show cg scarystory3 with Dissolve(0.25)
    voice audio.hiro_vs16_line8
    hi "{cps=15}But then, Ichiru found a cellar door in the backyard... Ichiru was so curious that he dragged Masaru down to that basement."

    voice audio.hiro_vs16_line9
    hi "{cps=10}It was cold and dark inside... and all they had was a dim flashlight to light up their path."

    show cg scarystory4 with Dissolve(0.25)
    voice audio.hiro_vs16_line10
    hi "{cps=15}As they slowly walked further, they suddenly heard a creaking sound… "

    voice audio.hiro_vs16_line11
    hi "{cps=15}Ichiru pointed his flashlight towards the source of the sound, revealing a slightly open door just a few steps away from them."

    show cg scarystory5 with Dissolve(0.25)
    voice audio.hiro_vs16_line12
    hi "{cps=10}Masaru was shaking in fear as he begged Ichiru to turn back…"

    voice audio.hiro_vs16_line13
    hi "{cps=15}Ichiru was still up for it, so he pushed that door completely open…"

    show cg scarystory6 with Dissolve(0.25)
    voice audio.hiro_vs16_line14
    hi "{cps=15}Both of their skin turned pale... and their bodies became numb because of fear…"

    show cg scarystory7
    voice audio.hiro_vs16_line15
    hi "{cps=15}Ichiru dropped his flashlight when he saw..."

    show cg scarystory8
    voice audio.hiro_vs16_line16
    play sound thunder2
    $ renpy.music.stop(channel='bgsound2', fadeout = 5.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 5.0)
    with flash
    hi "THE HEADLESS CAMPERS WHO WERE MURDERED BY THEIR SCOUTMASTER!!!" with vpunch

    show cg_fade at truecenter
    show fx_scarystory at fx_pos
    voice audio.all_vs16_scream
    all "*screams*" with vpunch

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade

    scene bg_cabin_night_lightsoff with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound rain loop

    show yoichi_sleep at p5_1
    show yoichi panic2 at p5_1
    show hunter_sleep at p5_2
    show hunter pain2 at p5_2
    show hiro_sleep at p5_3
    show hiro laugh3 at p5_3
    show keitaro2_sleep at p5_4
    show keitaro2 pain2 at p5_4
    show natsumi2_sleep at p5_5
    show natsumi2 shy1 at p5_5
    voice audio.hiro_v_laugh1
    hi "Hahaha! I got you all!"

    hide yoichi_sleep
    hide yoichi panic2
    show yoichi2_sleep at p5_1
    show yoichi2 tired1 at p5_1
    show yoichi_sweat2 at p5_1
    voice audio.yoichi_v_scared1
    yi "Hmph! I wasn’t scared at all!"

    hide hunter_sleep
    hide hunter pain2
    show hunter2_sleep at p5_2
    show hunter2 compassion1 at p5_2
    voice audio.hunter_v_yoichi1
    hu "You screamed like a little girl, Yoichi."

    hide yoichi2_sleep
    hide yoichi2 tired1
    hide yoichi_sweat2
    show yoichi_sleep at p5_1
    show yoichi panic2 at p5_1
    show yoichi_sweat1 at p5_1
    voice audio.yoichi_v_what3
    yi "W-What?! Did not!"

    show keitaro2 compassion1 at p5_4
    show keitaro_sweat2 at p5_4
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, it was just a story…"

    show keitaro2 compassion3 at p5_4
    k "None of it was real… right?"

    show natsumi_sweat2 at p5_5
    show natsumi2 laugh3 at p5_5
    voice audio.natsumi_v_laugh3
    n "I-I’m sure it was just made up by Hiro…"

    show hiro playful2 at p5_3
    hide natsumi_sweat2
    hide natsumi2_sleep
    hide natsumi2 laugh3
    show natsumi_sleep at p5_5
    show natsumi_sweat1 at p5_5
    show natsumi worry2 at p5_5
    voice audio.hiro_v_scheming2
    hi "Oh, it’s as real as it gets!"

    show hiro angry3 at p5_3
    hi "Speaking of which, there’s a cabin beyond that lake nearby the campgrounds, right?"

    hide hiro_sleep
    hide hiro angry3
    show hiro2_sleep at p5_3
    show hiro2 talking3 at p5_3
    voice audio.hiro_v_sooo3
    hi "You never know… Scoutmaster Yoshi might not be who you think he is…"

    show natsumi shy1 at p5_5
    voice audio.natsumi_v_hiro6
    n "D-Don’t say that, Hiro! Scoutmaster Yoshi is a dependable and honorable man!"

    show natsumi shy3 at p5_5
    voice audio.natsumi_v_panic2
    n "I’m sure… he won’t… slaughter us all…"

    show keitaro2 shy1 at p5_4
    voice audio.keitaro_v_worry2c
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    k "Now I’m kinda scared of Scoutmaster Yoshi…"

    play sound doorclose
    $ renpy.pause (2.0, hard=True)

    show yoichi shy1 at p5_1
    hide hunter2_sleep
    hide hunter2 compassion1
    show hunter_sleep at p5_2
    show hunter shy3 at p5_2
    show hiro2 surprised2 at p5_3
    show natsumi awkward1 at p5_5
    voice audio.hiro_v_panic2
    hi "Did anyone hear that?"

    play music where_am_i

    voice audio.hunter_v_panic1
    hu "W-What was that...?"
    $ shuffle_menu()
    $ working = False
    menu:
        hu "W-What was that...?{fast}"
        "It's just the wind.":
            $ score_yoichi += 1
            $ working = True
            show keitaro2 compassion2 at p5_4
            voice audio.keitaro_v_unsure1
            k "It’s probably just the wind blowing on the door…"

            show yoichi shy2 at p5_1
            voice audio.yoichi_v_yeah3
            yi "T-That’s right! Y-you know, because of the storm or something!"

            show keitaro2 sad2 at p5_4
            voice audio.keitaro_v_yoichi5
            k "Yoichi, are you scared too…?"

            show yoichi panic3 at p5_1
            voice audio.yoichi_v_scared2
            yi "W-What?! Of course not!!!"
        "Probably the murderer.":
            $ score_hiro += 1
            $ working = True
            voice audio.keitaro_v_unsure1
            k "M-Maybe i-it’s the…"

            hide hiro2_sleep
            hide hiro2 surprised2
            show hiro_sleep at p5_3
            show hiro panic1 at p5_3
            voice audio.hiro_v_disagree1
            hi "It’s the MURDERER!!!"

            hide keitaro2_sleep
            hide keitaro_sweat2
            hide keitaro2 shy1
            show keitaro_sleep at p5_4
            show keitaro_sweat1 at p5_4
            show keitaro panic2 at p5_4
            voice audio.keitaro_v_hiro5
            k "Hiro!! Don’t startle me like that!"
            k "You made that all up just now, didn’t you?"
        "I didn't hear anything.":
            $ score_hunter += 1
            $ working = True
            voice audio.keitaro_v_disagree2
            k "I didn’t hear anything… There’s no way all of that would be true!"

            voice audio.hunter_v_doubt4
            hu "R-Really?"
        "It's probably one of the scoutmasters!":
            $ score_natsumi += 1
            $ working = True
            show keitaro2 compassion2 at p5_4
            voice audio.keitaro_v_idea1
            k "It’s probably one of the scoutmasters!"

            show natsumi compassion1 at p5_5
            voice audio.natsumi_v_agree3a
            n "T-That’s right! They’re probably just patrolling the camp grounds…"

    hide yoichi panic3
    hide hiro_sleep
    hide hiro panic1
    hide keitaro2 compassion2
    hide keitaro_sleep
    hide keitaro_sweat1
    hide keitaro panic2
    hide keitaro2 sad2
    hide hunter_sleep
    hide hunter shy3
    hide natsumi compassion1
    show yoichi_sleep at p5_1
    show yoichi panic2 at p5_1
    show hunter2_sleep at p5_2
    show hunter_sweat2 at p5_2
    show hunter2 shy4 at p5_2
    show hiro2_sleep at p5_3
    show hiro2 surprised2 at p5_3
    show keitaro2_sleep at p5_4
    show keitaro2 sad2 at p5_4
    show natsumi_sleep at p5_5
    show natsumi shy3 at p5_5
    voice audio.hunter_v_boastful2
    hu "I-I’ve actually read about a story similar to H-Hiro’s…"

    show hunter2 sad2 at p5_2
    voice audio.hunter_v_confident3
    hu "A-And… I can confirm that it was real… I read it on a newspaper a few years ago…"

    hide hunter2_sleep
    hide hunter2 sad2
    hide hunter_sweat2
    show hunter_sleep at p5_2
    show hunter_sweat1 at p5_2
    show hunter worry1 at p5_2
    voice audio.hunter_v_scared3
    hu "T-The whole camp was slaughtered by a scoutmaster!"

    show natsumi panic2 at p5_5
    voice audio.natsumi_v_angry2b
    n "H-Hunter! That isn’t really helping our situation!"

    show hiro2 panic2 at p5_3
    show hiro_sweat2 at p5_3
    voice audio.hiro_v_panic3
    hi "W-What? You can’t be serious! I seriously just made it all up!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)

    play bgsound2 windy loop
    play sound footsteps1

    $ renpy.pause (1.0, hard=True)

    hide keitaro2_sleep
    hide keitaro_sweat2
    hide keitaro2 sad2
    show keitaro_sleep at p5_4
    show keitaro_sweat1 at p5_4
    show keitaro panic2 at p5_4
    voice audio.keitaro_v_question7
    k "What was that?! I-I hear footsteps!"

    voice audio.yoichi_v_sad3
    yi "I can smell someone too! B-But… I can’t tell who it is!"

    voice audio.natsumi_v_hiro5
    n "H-Hiro, this isn’t funny anymore… Drop the tricks!"

    voice audio.hiro_v_denial4
    hi "It’s not me, I swear!"

    show hunter worry2 at p5_2
    voice audio.hunter_v_annoyed1
    hu "Can s-someone g-go check it out?"

    show yoichi panic3 at p5_1
    voice audio.yoichi_v_natsumi8
    yi "Mr. Perfect, you’re in charge, right?! Go check it out!"

    hide natsumi_sleep
    hide natsumi panic2
    show natsumi2_sleep at p5_5
    show natsumi2 panic2 at p5_5
    show natsumi_sweat2 at p5_5
    voice audio.natsumi_v_annoyed2
    n "H-Hey! I’m not sure I want to!"

    show natsumi2_sleep at p7_7c
    show natsumi2 panic2 at p7_7c
    show natsumi_sweat2 at p7_7c
    show natsumi_sweat2 at p7_7c
    show yoichi_sleep at p7_3c
    show yoichi panic2 at p7_3c
    show yoichi_sweat1 at p7_3c
    show hunter_sleep at p7_4c
    show hunter_sweat1 at p7_4c
    show hunter worry2 at p7_4c
    show hiro2_sleep at p7_5c
    show hiro2 panic2 at p7_5c
    show hiro_sweat2 at p7_5c
    show keitaro_sleep at p7_6c
    show keitaro panic2 at p7_6c
    show keitaro_sweat1 at p7_6c
    with MoveTransition(0.3)

    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    show goro2_casual at p4_1
    show goro2 angry5 at p4_1
    voice audio.goro_v_question4d
    g "What’s going on here?! I heard screaming!" with vpunch

    show hunter surprised2 at p7_4c
    hide natsumi2_sleep
    hide natsumi2 panic2
    hide natsumi_sweat2
    show natsumi_sleep at p7_7c
    show natsumi panic1 at p7_7c
    show yoichi panic1 at p7_3c
    hide hiro2_sleep
    hide hiro_sweat2
    hide hiro2 panic2
    show hiro_sleep at p7_5c
    show hiro panic1 at p7_5c
    show keitaro panic1 at p7_6c
    play sound scream
    all "WAHHH!!!" with vpunch

    show goro2 confused2 at p4_1
    voice audio.goro_v_confused3b
    g "W-What the…?!"

    show natsumi shy1 at p7_7c
    voice audio.natsumi_v_goro6
    n "S-Sir Goro!"

    play music where_am_i
    show goro2 annoyed2 at p4_1
    voice audio.goro_v_worry3b
    g "What’s the matter with all of you? You all look like you’ve seen a ghost!"

    hide natsumi_sleep
    hide natsumi_sweat1
    hide natsumi shy1
    show natsumi2_sleep at p7_7c
    show natsumi_sweat2 at p7_7c
    show natsumi2 shy2 at p7_7c
    voice audio.natsumi_v_apology2a
    n "I apologize, Sir Goro… We were just telling scary stories and…"

    voice audio.goro_v_question1
    g "Scary stories, huh? And who is responsible for this?"

    hide keitaro_sleep
    hide keitaro_sweat1
    hide keitaro panic1
    show keitaro2_sleep at p7_6c
    show keitaro2 worry3 at p7_6c
    voice audio.keitaro_v_goro1
    k "It was my idea, sir."

    hide goro2_casual
    hide goro2 annoyed2
    show goro_casual at p4_1
    show goro confused3 at p4_1
    voice audio.goro_v_insult4a
    g "You thought that it was a great idea to tell those kinds of stories at this time of the night?"

    show goro angry8 at p4_1
    voice audio.goro_v_insult3c
    g "What if the other scouts think that someone got hurt here?!"

    show keitaro2 worry1 at p7_6c
    voice audio.keitaro_v_apology2
    k "I… it was all just for fun, sir… "

    show goro angry1 at p4_1
    g "..."

    show natsumi2 worry2 at p7_7c
    voice audio.natsumi_v_apology2
    n "I promise we weren’t doing anything bad, sir."

    hide hunter_sleep
    hide hunter surprised2
    hide hunter_sweat1
    show hunter2_sleep at p7_4c
    show hunter2 shy3 at p7_4c
    voice audio.hunter_v_request1
    hu "We were just trying to have fun since we didn’t have any activities today…"

    hide yoichi_sleep
    hide yoichi_sweat1
    hide yoichi panic1
    show yoichi2_sleep at p7_3c
    show yoichi2 confused3 at p7_3c
    voice audio.yoichi_v_sarcastic3
    yi "Yeah, and it was better than measly arts and crafts, too."

    hide hiro_sleep
    hide hiro panic1
    show hiro2_sleep at p7_5c
    show hiro2 worry1 at p7_5c
    voice audio.hiro_v_conjunction2c
    hi "Keitaro was just trying to have a great time with everyone!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show goro annoyed1 at p4_1
    g "..."

    show goro angry7 at p4_1
    voice audio.goro_v_hmph1
    g "Hmph. Very well then…"

    hide goro_casual
    hide goro talking9
    show goro2_casual at p4_1
    show goro2 angry2 at p4_1
    voice audio.goro_v_suspicious2
    g "Just don’t scream like that again! I don’t want any more false alarms! And please, go to bed already! It’s late!"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at p7_6c
    show keitaro talking2 at p7_6c
    voice audio.keitaro_v_goro2
    k "Y-Yes, sir!"

    hide goro2_casual
    hide goro2 angry2
    with dissolve

    show natsumi2_sleep at p5_5
    show natsumi_sweat2 at p5_5
    show natsumi2 worry2 at p5_5
    show hunter2_sleep at p5_2
    show hunter2 shy3 at p5_2
    show hiro2_sleep at p5_3
    show hiro2 worry1 at p5_3
    show yoichi2_sleep at p5_1
    show yoichi2 confused3 at p5_1
    show keitaro_sleep at p5_4
    show keitaro talking2 at p5_4
    with MoveTransition(0.3)

    play music summer_beetle_slow
    show hiro2 sigh3 at p5_3
    voice audio.hiro_v_relief5
    hi "Whew, that takes care of that."

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at p5_4
    show keitaro2 compassion1 at p5_4
    voice audio.keitaro_v_gratitude1
    k "Thanks… everyone."

    show yoichi2 confident1 at p5_1
    voice audio.yoichi_v_hehe6
    yi "Don’t worry, we got your back."

    show hunter2 sigh1 at p5_2
    voice audio.hunter_v_relief1
    hu "Sir Goro is really scary…"

    show hiro2 awkward3 at p5_3
    voice audio.hiro_v_agree1
    hi "I know, right? He’s nothing like his daughter."

    hide natsumi2_sleep
    hide natsumi2 worry2
    hide natsumi_sweat2
    show natsumi_sleep at p5_5
    show natsumi shy1 at p5_5
    voice audio.natsumi_v_hiro4
    n "Shh…. Hiro, be quiet! Sir Goro might hear you!"

    hide natsumi_sleep
    hide natsumi shy1
    show natsumi2_sleep at p5_5
    show natsumi2 thinking1 at p5_5
    voice audio.natsumi_v_scared2
    n "I don’t know why he hasn’t left Camp Buddy, though… "
    n "He usually just visits for a day and then leaves…"

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p5_5
    show natsumi compassion5 at p5_5
    voice audio.natsumi_v_conjunction1
    n "Anyway, we should all go to sleep before he finds out we’re still awake…"

    voice audio.hiro_v_agree2a
    hi "Yup! That’s enough stories for one night."

    hide keitaro2_sleep
    hide keitaro2 compassion1
    show keitaro_sleep at p5_4
    show keitaro compassion3 at p5_4
    voice audio.keitaro_v_conjunction1c
    k "Let’s head to bed!"

    show keitaro smile1 at p5_4
    voice audio.keitaro_v_greeting6c3
    k "Good night, everyone!"

    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    play sound sleeping_time
    $ time_transition_night_to_day()


    jump day7
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
