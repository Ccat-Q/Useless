label day341_yoichibe:
    $ day = timeline_day62
    $ day_num = "Day 62"
    $ time = timeline_timeday
    $ location = location_office
    scene bg_office_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show yoshinori_casual at left2
    show yoshinori talking1 at left2
    show aiden_casual at right2
    show aiden normal1 at right2
    voice audio.yoshinori_v_gratitude1
    yo "Thanks for helping me file these papers, Aiden."

    show aiden talking1 at right2
    voice audio.aiden_v_response1
    a "No problem, Yoshi! There’s way too many applications for you to handle by yourself, after all."

    show aiden talking2 at right2
    voice audio.aiden_v_conjunction2b
    a "I gotta say though, I’m not used to this place being so quiet… I miss the old days..."
    a "Usually, Yoichi would be real loud and running all around the camp grounds, but…"

    show aiden thinking1 at right2
    voice audio.aiden_v_thinking1
    a "Is he really gonna be alright?"

    show yoshinori talking6 at left2
    voice audio.yoshinori_v_sigh2
    yo "He’s still grieving for Yuki… We have to give him more time… "

    hide aiden_casual
    hide aiden thinking2
    show aiden2_casual at right2
    show aiden2 thinking3 at right2
    voice audio.aiden_v_yoshinori2
    a "It has been a month already, Yoshi… Don’t you think he’s been too sad for too long?"

    show yoshinori talking6 at left2
    voice audio.yoshinori_v_aiden2
    yo "It won’t help if we force him to move on, Aiden… Let him take his time, and we’ll be there anytime he needs us."

    show aiden2 sigh1 at right2

    a "*sigh* Oh, well. At least he’s starting to take care of the puppies. That’s good progress."

    show yoshinori talking4 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "A-Anyway, how are the upgrades to the cabins going? Did you finish installing the new bunk beds? "

    show aiden2 talking2 at right2
    voice audio.aiden_v_surprised2b
    a "Oh, right! I was on my way over there before we started doing the paperwork! Let me head over and finish that up~"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_gratitude1
    yo "Thank you! I really appreciate all the help, Aiden."

    show aiden2 talking1 at right2
    voice audio.aiden_v_response2
    a "Of course, Yoshi~ Just call me if you need me!"

    show yoshinori talking3 at left2
    voice audio.yoshinori_v_agree6a
    yo "Alright!"

    hide aiden2_casual
    hide aiden2 talking1
    with dissolve

    show yoshinori_casual at center
    show yoshinori talking3 at center
    with move

    play sound phone
    show yoshinori surprised1 at center
    voice audio.yoshinori_v_surprised4a
    yo "Oh, who could that be…?"

    show yoshinori thinking1 at center
    voice audio.yoshinori_v_thinking2
    yo "Hello?"

    voice audio.keitaro_v_yoshinori3
    k "Hello, Scoutmaster Yoshi! It’s me, Keitaro!"

    show yoshinori talking2 at center
    voice audio.yoshinori_v_keitaro2
    yo "Oh, Keitaro! It’s only been a month since you last called! You must be calling to check up on Yoichi…"

    voice audio.keitaro_v_agree2
    k "Yeah, Scoutmaster Yoshi… I’ve been really worried about him since camp ended…"
    k "Is he doing any better…?"

    show yoshinori talking6 at center
    voice audio.yoshinori_v_sigh2
    yo "I hate to keep giving you bad news, but Yoichi is still mourning for Yuki… He still won’t talk to anyone…"

    voice audio.keitaro_v_worry2a
    k "Oh, no…"

    show yoshinori talking3 at center
    voice audio.yoshinori_v_thinking1
    yo "But there is some good news! He’s started to take care of the puppies now, so I’m sure he’s starting to recover!"
    k "Wow! That’s great news, Scoutmaster Yoshi…!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree4a
    yo "Yes, so please try not to worry too much, alright? The scoutmasters and I really are doing everything we can for him, after all."
    k "Ah… I’m glad to hear that! Although, I actually called to ask a favor, if that’s okay…"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree2b
    yo "Sure, Keitaro – what is it?"

    voice audio.keitaro_v_well2
    k "W-Well, tomorrow is the start of the weekend, and I don’t have any plans…"
    k "I was wondering if I could come by the camp to visit Yoichi and try to cheer him up...?"

    show yoshinori excited1 at center
    voice audio.yoshinori_v_surprised4a
    yo "Oh, that’s a great idea, Keitaro! Maybe seeing you would be just what he needs to cheer up!"

    voice audio.keitaro_v_agree5a
    k "Alright, sir! I’ll head over first thing in the morning! Thank you so much, Scoutmaster Yoshi!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree2a
    yo "Of course, Keitaro! See you soon! "

    play sound phonebutton
    show yoshinori smile1 at center
    voice audio.yoshinori_v_laugh2
    yo "I’m sure Yoichi will be so excited to know that Keitaro is coming to visit! I should go tell him."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop

    show yoichi2_sleep at center
    show yoichi2 sad1 at center
    play sound doorknock
    yi "..."

    show yoichi2_sleep at right2
    show yoichi2 sad1 at right2
    with move

    show yoshinori_casual at left2
    show yoshinori talking4 at left2
    with dissolve

    voice audio.yoshinori_v_yoichi3
    yo "H-Hello, Yoichi…"
    yo "How are you feeling…?"

    show yoichi2 sad3 at right2
    yi "..."

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway! I have great news for you, Yoichi."
    yo "Keitaro called today! He said that he’s coming to visit tomorrow! Isn’t that great?"

    show yoichi2 worry1 at right2
    voice audio.yoichi_v_what3
    yi "What?! "

    show yoichi2 sad3 at right2
    yi "..."

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_thinking1
    yo "D-Do you not want to see him, Yoichi?"

    show yoichi2 worry1 at right2
    voice audio.yoichi_v_sad4
    yi "I…"
    yi "I don’t think I’m ready yet…"

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh3
    yi "I don’t want him seeing me like this…"

    show yoshinori sad2 at left2
    voice audio.yoshinori_v_thinking2
    yo "But Yoichi… Maybe Keitaro can help you—"

    show yoichi2 sad2 at right2
    voice audio.yoichi_v_annoyed2
    yi "Please… Just tell Keitaro not to come. "
    yo "..."

    show yoshinori sad1 at left2
    voice audio.yoshinori_v_agree6b
    yo "Okay… I understand, Yoichi."
    yo "I’m sorry for inviting him without asking you first. I should have talked to you beforehand."

    show yoshinori talking4 at left2
    voice audio.yoshinori_v_thinking1
    yo "Is there anything I can get you to cheer you up?"

    show yoichi2 sad3 at right2
    voice audio.yoichi_v_disagree2
    yi "No… I just need some time alone."

    show yoshinori sad1 at left2

    yo "Alright… "

    show yoshinori_casual at left
    show yoshinori talking2 at left
    with move

    voice audio.yoshinori_v_yoichi3
    yo "Oh, and Yoichi… "

    show yoshinori compassion1 at left

    yo "Don’t forget how much we care about you, alright?"

    show yoshinori talking6 at left
    voice audio.yoshinori_v_sigh2
    yo "Especially Keitaro… He cares about you. You’re not alone."

    show yoichi2 sad1 at right2
    yi "..."

    hide yoshinori_casual
    hide yoshinori talking6
    with dissolve

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh2
    yi "Just a little more time…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop

    show yoshinori_casual at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_agree6c
    yo "Okay, this should be a good spot to play, boys!"

    dog "*bark*"

    show yoshinori laugh2 at center
    voice audio.yoshinori_v_laugh1
    yo "Hehe… You guys are growing up awfully fast, huh? I wish Yoichi would spend more time with all of you…"

    dog "*bark**bark*"

    show yoshinori confused3 at center
    voice audio.yoshinori_v_thinking2
    yo "Speaking of which… How am I going to tell Keitaro not to come? He’ll be so upset to know that Yoichi doesn’t want to see him…"
    yo "I’ll have to call him and let him know today…"

    play sound busdoor
    show yoshinori surprised1 at center
    voice audio.yoshinori_v_confused4a
    yo "Huh…?"

    show yoshinori_casual at right2
    show yoshinori talking1 at right2
    with move

    show keitaro_school at left2
    show keitaro smile1 at left2
    with dissolve

    voice audio.yoshinori_v_keitaro1
    yo "K-Keitaro!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting2
    k "Hi, Scoutmaster Yoshi! Wow, are those the puppies?! They’ve gotten so big!"

    show yoshinori surprised1 at right2
    voice audio.yoshinori_v_surprised1a
    yo "W-What are you doing here, Keitaro?! I thought you weren’t supposed to show up until tomorrow!"

    show keitaro awkward1 at left2
    voice audio.keitaro_v_well1
    k "Ah well, the bus I was riding on drives by here during the afternoons, so I thought I’d stop in and say hi!"
    k "I’ve been really excited to see you guys, especially now that I heard Yoichi has been taking care of the puppies! I really couldn’t wait!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha! I’ll still come tomorrow, though. Don’t worry!"

    show yoshinori sad1 at right2
    yo "..."

    show keitaro confused3 at left2
    voice audio.keitaro_v_surprised6
    k "Is something wrong, sir…?"

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "W-Well… I talked to Yoichi about your visit…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh! What did he say?"

    show yoshinori sigh2 at right2
    voice audio.yoshinori_v_sigh1
    yo "*sigh* He’s not ready to see you, or anyone else for that matter… I was planning on calling to tell you shortly…"

    show keitaro sad2 at left2
    voice audio.keitaro_v_oh4
    k "O-Oh…"

    show yoshinori sad2 at right2

    yo "I’m sorry, Keitaro… Had I known you were on the way, I would have called you sooner…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_compassion1
    k "I-It’s alright, Scoutmaster Yoshi! Don’t worry about it."

    show keitaro talking1 at left2
    voice audio.keitaro_v_thinking5a
    k "It’s probably for the best that I give Yoichi the time he needs to grieve… I should have waited on him to contact me in the first place."

    show yoshinori sad1 at right2
    yo "..."

    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! I almost forgot!"

    show keitaro smile1 at left2
    voice audio.keitaro_v_laugh4
    k "I bought Yoichi some marshmallows! C-Could you please give them to him?"
    k "I’ve been eating them a lot since camp ended, since they remind me of Yoichi…"

    show yoshinori compassion2 at right2
    voice audio.yoshinori_v_keitaro6
    yo "K-Keitaro…"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I guess I’ll head back home, sir!"

    show yoshinori thinking1 at right2
    voice audio.yoshinori_v_thinking2
    yo "C-Can I at least offer you a ride? I know you came all this way, and I’d hate to make you walk all the way back…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_compassion9
    k "No, it’s alright, sir! It’s really not too far away, and I don’t mind the walk!"

    show yoshinori talking4 at right2
    voice audio.yoshinori_v_agree6b
    yo "I see… A-Alright, please be safe."

    show keitaro talking2 at left2
    voice audio.keitaro_v_yessir1a
    k "I will! …And please tell Yoichi that I still care about him…"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree6a
    yo "Don’t worry, Keitaro… I will…"

    scene cg black with fade
    k "{i}I understood that Yoichi wasn’t ready yet…{/i}"
    k "{i}But I’d never give up on him… I knew he’d be able to move on someday…{/i}"
    k "{i}I couldn’t wait for that time to come… To see him again with a bright smile on his face…{/i}"

    $ persistent.routes_completed.append("yoichi")
    $ renpy.save_persistent()


    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    show screen gameover_screen with dissolve
    $ renpy.pause (5.0, hard=True)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
