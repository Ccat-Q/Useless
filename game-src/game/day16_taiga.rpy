label day16_taiga:
    $ day = timeline_day16
    $ location = location_cabin
    $ time = timeline_timeday
    scene cg taiga4_11 with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound sfxloop_wavesindoor loop

    voice audio.keitaro_vst3_line3
    k "Hhh…"

    show cg taiga4_12 with Dissolve(0.25)
    voice audio.taiga_vst3_line2
    t "Mmhh…"

    show cg taiga4_13 with Dissolve(0.25)
    voice audio.taiga_vst3_line3
    t "Hngh… What….?"

    show cg taiga4_14 with Dissolve(0.25)
    voice audio.taiga_vst3_line4
    t "Why is it so warm…?"

    show cg taiga4_15 with Dissolve(0.25)
    voice audio.taiga_vst3_line5
    t "H-Huh…?"

    show cg taiga4_16 with Dissolve(0.25)
    voice audio.taiga_vst3_line6
    t "Ghh! K-Keitaro…?!"

    voice audio.taiga_vst3_line7
    t "W-Wha… What’s the big idea…?! H-Hey…! "

    voice audio.keitaro_vst3_line4
    k "Mmhh…"

    show cg taiga4_17 with Dissolve(0.25)
    voice audio.taiga_vst3_line8
    t "W-What the hell was that…?!"

    voice audio.taiga_vst3_line9
    t "Something’s poking down there…"

    show cg taiga4_18 with Dissolve(0.25)
    voice audio.taiga_vst3_line10
    t "Kkhh…"

    show cg taiga4_19 with Dissolve(0.25)
    voice audio.keitaro_vst3_line5
    k "*groans*"

    voice audio.taiga_vst3_line11
    t "S-Shit, he’s waking up…! I gotta get out of here…!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesindoor loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* "

    show keitaro2 confused1 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh…? "
    k "W-Where is…"

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_taiga9
    k "G-Gah! T-Taiga! "
    k "D-Did… I pass out last night cuddling him?"

    show keitaro worry1 at center
    voice audio.keitaro_v_worry2c
    k "Oh no! What was I thinking?! I didn’t think he’d wake up before me!"

    hide keitaro_sleep
    hide keitaro worry1
    show keitaro2_sleep at center
    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* He was probably creeped out… "
    k "I-I’d better get changed and find him quickly… I’m sure I can explain to him that it was just an accident…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music beachside_day loop

    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Alright… Where did he go?"
    k "..."
    k "T-That’s weird… I could’ve sworn I saw him from inside the tent…"

    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* I really hope Taiga’s not upset with me..."
    k "I feel like we were getting along so well before bed... but I guess that's ruined now."

    play sound grassrustle
    show keitaro2 confused1 at center
    voice audio.keitaro_v_surprised1
    k "H-Huh…? "

    play sound grassrustle
    voice audio.keitaro_v_question5
    k "W-What was that? "
    k "W-Wait… Is that…?"

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at center
    show keitaro surprised2 at center
    voice audio.keitaro_v_taiga9
    k "T-Taiga…?!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene cg black with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music opposites_attract loop

    jump day16_taiga_1

label day16_taiga_afterfap:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music beachside_day loop

    show keitaro_sleep at center
    show keitaro surprised3 at center
    voice audio.keitaro_v_amazed4
    k "I-I can't believe what I just saw...!"
    k "I never thought I'd see someone else do that... let alone Taiga...!"

    show keitaro worry2 at center
    voice audio.keitaro_v_worry2b
    k "And not only that… He was calling my name right before he came…"
    k "Is it because he’s blaming me for it… or me cuddling him turned him on…?"

    show keitaro talking2 at center
    voice audio.keitaro_v_but2
    k "But that’s not important right now! I have to get out of here before Taiga-"

    show keitaro_sleep at right2
    show keitaro surprised1 at right2
    with move

    show taiga_sleep2 at left2
    show taiga angry2 at left2
    voice audio.taiga2_v_hey1h
    t "HEY!" with vpunch

    voice audio.keitaro_v_surprised1d
    k "W-Wah! T-Taiga!"

    show taiga annoyed2 at left2
    voice audio.taiga_v_wtf3
    t "What the hell are you doing out here?!"

    $ shuffle_menu()
    $ working = False
    menu:
        t "What the hell are you doing out here?!{fast}"
        "I was looking for you!":
            $ working = True
            $ score_taiga += 2
            show keitaro talking2 at right2
            voice audio.keitaro_v_taiga2
            k "I-I was looking for you…!"

            hide taiga_sleep2
            hide taiga annoyed2
            show taiga_sleep2_blush1 at left2
            show taiga panic1 at left2
            voice audio.taiga_v_surprised4b
            t "Kkh! F-For what…?!"

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro2_sleep at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_well2
            k "W-Well, I woke up and you weren’t there… So I thought you-"

            show taiga annoyed2 at left2
            voice audio.taiga_v_idiot5
            t "How many times do I have to tell you to stop following around, you idiot?!"

            hide taiga_sleep2_blush1
            hide taiga annoyed2
            show taiga3_sleep2 at left2
            show taiga confused1 at left2
            show taiga_sweat1 at left2
            t "And… h-how long have you been sitting out here…?"
        "I was gonna grab some breakfast!":
            $ working = True
            $ score_taiga += 1
            show keitaro talking1 at right2
            voice audio.keitaro_v_conjunction2c
            k "I-I was gonna grab some breakfast…!"

            hide keitaro_sleep
            hide keitaro talking1
            show keitaro2_sleep at right2
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_rush3b
            k "Y-You wanna come with– I mean, come along with me?! "

            hide taiga_sleep2
            hide taiga annoyed2
            show taiga2_sleep2_blush1 at left2
            show taiga2 annoyed4 at left2
            voice audio.taiga_v_whatthe9
            t "W-What the…"

            hide taiga2_sleep2_blush1
            hide taiga2 confused1
            show taiga3_sleep2 at left2
            show taiga annoyed2 at left2
            voice audio.taiga_v_idiot4
            t "It’s too early for breakfast, you idiot!"

            show taiga confused1 at left2
            show taiga_sweat1 at left2
            t "And… h-how long have you been sitting out here…?"
        "I needed to go to the bathroom!":
            $ working = True
            $ score_taiga -= 1
            show keitaro talking2 at right2
            voice audio.keitaro_v_conjunction2c
            k "I just went to the toilet…!"

            hide taiga_sleep2
            hide taiga annoyed2
            show taiga2_sleep2 at left2
            show taiga_sweat2 at left2
            show taiga2 talking2 at left2
            voice audio.taiga_v_conjunction2b
            t "W-Well, I just went too…!"

            hide keitaro_sleep
            hide keitaro talking2
            show keitaro2_sleep at right2
            show keitaro2 talking2 at right2
            voice audio.keitaro_v_isee2
            k "I-I see…"

            hide taiga2_sleep2
            hide taiga_sweat2
            hide taiga2 talking2
            show taiga_sleep2 at left2
            show taiga annoyed2 at left2
            voice audio.taiga_v_insult4b
            t "You better not be following me around like a fucking stalker!"

            hide keitaro2_sleep
            hide keitaro2 talking2
            show keitaro_sleep at right2
            show keitaro worry1 at right2
            voice audio.keitaro_v_denial7c2
            k "N-No, I wasn’t, Taiga!"

            show taiga confused1 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_angry1c
            t "Just how long have you been sitting out here?!"
        "I should be asking you!":
            $ working = True
            $ score_taiga -= 2
            show keitaro talking2 at right2
            voice audio.keitaro_v_taiga10
            k "Wait, I should be asking you! What are you doing out here so early?"

            show taiga panic1 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_surprised4b
            t "Kkh…!"

            show taiga angry2 at left2
            voice audio.taiga_v_insult3a
            t "F-Fuck you…! I’m the one asking the question here!"

            show taiga annoyed2 at left2
            voice audio.taiga_v_insult4b
            t "You better not be following me around like a fucking stalker!"

            hide keitaro2_sleep
            hide keitaro2 talking2
            show keitaro_sleep at right2
            show keitaro worry1 at right2
            voice audio.keitaro_v_denial7c2
            k "N-No, I wasn’t, Taiga!"

            show taiga confused1 at left2
            show taiga_sweat1 at left2
            voice audio.taiga_v_angry1c
            t "Just how long have you been sitting out here?!"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    hide keitaro2 talking2
    show keitaro_sleep at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_conjunction2c
    k "I-I just got out of the tent…! "

    hide taiga_sweat1
    hide taiga_sweat2
    hide taiga_sleep2
    hide taiga confused1
    hide taiga3_sleep2
    show taiga2_sleep2 at left2
    show taiga2 talking2 at left2
    t "…Oh."

    show taiga2 shy7 at left2
    voice audio.taiga_v_conjunction1b
    t "W-Well, I-I was just getting some fresh air out here ‘cause it’s too fucking cramped in that tent."

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_oh4
    k "Ah, about that, Taiga, I-"

    hide taiga2_sleep2
    hide taiga2 shy7
    show taiga3_sleep2 at left2
    show taiga talking2 at left2
    voice audio.taiga_v_goodbye2b
    t "Save it. I don’t wanna hear your stupid excuse. I’m going back inside!"

    show taiga3_sleep2 at left
    show taiga talking2 at left
    with move

    hide taiga3_sleep2
    hide taiga talking2
    show taiga3_sleep2_blush1 at left
    show taiga angry1 at left
    voice audio.taiga_v_annoyed3b
    t "Oh... And get a freaking pillow next time you sleep beside me!"

    hide taiga3_sleep2_blush1
    hide taiga angry1
    with dissolve

    show keitaro2_sleep at center
    show keitaro2 normal2 at center
    with move

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at center
    show keitaro sigh3 at center
    voice audio.keitaro_v_relief4
    k "Phew… that was close…"
    k "I thought he knew that I was watching just now…"

    show keitaro sigh1 at center
    voice audio.keitaro_v_sigh5
    k "*sigh* This is bad, though… I’ll be dead for sure if he finds out…."
    k "But then… I can’t help but wonder why he said my name… "

    show keitaro annoyed1 at center
    voice audio.keitaro_v_annoyed3a
    k "T-This is so frustrating! I can’t get him fapping out of my mind! " with vpunch

    play sound whistle
    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "…That’s the scoutmaster’s whistle!"

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at center
    show keitaro2 confused1 at center
    voice audio.keitaro_v_surprised6
    k "Huh? I thought there wouldn’t be any activities on this trip…?"
    k "I guess I’ll find out in the assembly… "

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}I immediately went back to our tent and told everyone to get prepared for an assembly.{/i}"
    k "{i}I have to admit, it was awkward seeing Taiga after this morning…{/i}"
    k "{i}And he’s acting different too, he didn’t glare or yell at me even when I told him to get changed.{/i}"
    k "{i}Maybe he does know that I saw him…?{/i}"
    k "{i}Either way, I have to try my best to act as natural as I can today. I can’t let my progress with Taiga go to waste!{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_platform_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music coastal_groove loop

    show eduard_swim3 at p4_1
    show eduard annoyed1 at p4_1
    show lee_swim at p4_2
    show lee normal1 at p4_2
    show taiga3_swim at p4_3
    show taiga normal2 at p4_3
    show keitaro_swim at p4_4
    show keitaro normal2 at p4_4
    voice audio.eduard_v_omg1
    e "Isn’t this like, supposed to be a vacation? Why are we being forced into some activity?!"

    show lee talking2 at p4_2
    voice audio.lee_v_thinking1
    l "And I can see they even set up a platform… Perhaps this is where we will perform some sort of theatrical endeavor?"

    show eduard laugh1 at p4_1
    voice audio.eduard_v_impressed2
    e "Ooh~! Did you just say theatre~? Don’t mind if I own that stage with my charisma, uniqueness, nerve, and talent!"

    show lee talking3 at p4_2
    voice audio.lee_v_idea2
    l "I wouldn’t be too sure, Ed. There’s a possibility that is a setting to host a mathematics quiz bee."

    show keitaro laugh2 at p4_4
    voice audio.keitaro_v_laugh6
    k "Hahaha, I don’t think it will be either of those, Eduard and Lee."

    show keitaro confused3 at p4_4
    voice audio.keitaro_v_taiga3
    k "What do you think it might be, Taiga?"

    show taiga thinking1 at p4_3
    t "..."

    show eduard_swim3 at p8_1a
    show eduard normal1 at p8_1a
    show lee_swim at p8_2a
    show lee normal1 at p8_2a
    show taiga3_swim at p8_3a
    show taiga thinking1 at p8_3a
    show keitaro_swim at p8_4a
    show keitaro normal1 at p8_4a
    with move

    show hiro_swim at p8_5a
    show hiro normal1 at p8_5a
    show yoichi_swim at p8_6a
    show yoichi normal1 at p8_6a
    show hunter_swim at p8_7a
    show hunter normal1 at p8_7a
    show natsumi_swim at p8_8a
    show natsumi talking1 at p8_8a
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro and company!"

    show eduard angry4 at p8_1a
    voice audio.eduard_v_question3
    e "\"And company?!\" We have names, you know!"

    show lee talking2 at p8_2a
    voice audio.lee_v_agree1b
    l "Indeed, and you could’ve said, ‘Taiga and company,’ instead! "

    show hiro annoyed3 at p8_5a
    voice audio.hiro_v_hmph2
    hi "Hmph! We only came here for Keitaro anyway!"
    hi "You’re wasting your breath greeting them, Natsumi!"

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at p8_8a
    show natsumi2 sigh1 at p8_8a
    voice audio.natsumi_v_sigh2
    n "*sigh*"

    show keitaro talking1 at p8_4a
    voice audio.keitaro_v_greeting5c
    k "Hehe… Good morning, everyone!"

    show hunter laugh2 at p8_7a
    voice audio.hunter_v_laugh3
    hu "You look like you’re in a good mood today, Keitaro."

    show keitaro excited1 at p8_4a
    voice audio.keitaro_v_agree3
    k "Yeah! I’m pretty excited for today’s activity! Do you know what it's about, Natsumi?"

    show natsumi2 thinking1 at p8_8a
    voice audio.natsumi_v_thinking3a
    n "Hmm… Not really. The scoutmasters didn’t inform me beforehand about this one."

    show yoichi sigh1 at p8_6a
    voice audio.yoichi_v_sigh2
    yi "Ugh… I knew this vacation was just a big prank."

    show hunter talking4 at p8_7a
    voice audio.hunter_v_sympathy2
    hu "It can’t be that bad, Yoichi… Maybe it’s something beach related. "

    hide yoichi_swim
    hide yoichi sigh1
    show yoichi2_swim at p8_6a
    show yoichi2 playful2 at p8_6a
    voice audio.yoichi_v_sarcastic2
    yi "Duh! Of course it’s beach related. Look around you, Twinkerbell."
    yi "And this is Sheriff Brokeback we’re talking about. I’m sure whatever he’s planning is gonna be lame again."

    hide yoichi2_swim
    hide yoichi2 playful2
    show yoichi_swim at p8_6a
    show yoichi annoyed1 at p8_6a
    voice audio.yoichi_v_worry1a
    yi "Anyway, what’s up with the red-headed twerp over there?"

    hide taiga3_swim
    hide taiga thinking1
    show taiga2_swim at p8_3a
    show taiga2 annoyed2 at p8_3a
    voice audio.taiga_v_what6
    t "W-What…? "
    t "I’m minding my own business here, so don’t bother me."

    show yoichi annoyed2 at p8_6a
    voice audio.yoichi_v_insult1
    yi "That’s the point. "

    show hiro angry1 at p8_5a
    voice audio.hiro_v_agree4e
    hi "Yeah, shouldn’t you be calling us names or exploding like a firecracker?"

    hide taiga2_swim
    hide taiga2 annoyed2
    show taiga_swim at p8_3a
    show taiga angry2 at p8_3a
    voice audio.taiga_v_wtf3
    t "What the fuck is wrong with you guys? "

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p8_8a
    show natsumi angry2 at p8_8a
    voice audio.natsumi_v_angry2b
    n "Ugh… Hiro, Yoichi… You didn’t have to provoke him you know… "

    show yoichi annoyed3 at p8_6a
    voice audio.yoichi_v_apology4
    yi "Hmph, I bet he’s scheming something. He hasn’t said a word since we got here."

    show taiga annoyed1 at p8_3a
    voice audio.taiga_v_angry6c
    t "Back off. I’m not in the mood."

    show hiro playful1 at p8_5a
    voice audio.hiro_v_boastful3a
    hi "I wish you weren’t in the mood the last few days, too. You’re a lot less annoying like this."

    show taiga angry3 at p8_3a
    voice audio.taiga_v_angry3c1
    t "You guys are really asking for it, huh?!"

    show yoichi angry1 at p8_6a
    voice audio.yoichi_v_impatient2
    yi "Bring it, you twerp!"

    show keitaro angry1 at p8_4a
    voice audio.keitaro_v_guys1b
    k "G-Guys, that’s enough! The scoutmasters are on their way here."

    hide natsumi_swim
    hide natsumi angry2
    show natsumi2_swim at p8_8a
    show natsumi2 talking4 at p8_8a
    voice audio.natsumi_v_agree3a
    n "Keitaro is right, let’s not cause any trouble, okay? Especially you, Yoichi."

    hide yoichi_swim
    hide yoichi angry1
    show yoichi2_swim at p8_6a
    show yoichi2 angry2 at p8_6a
    voice audio.yoichi_v_apology3
    yi "Hmph."

    show hiro playful2 at p8_5a
    voice audio.hiro_v_natsumi2
    hi "Want me to put him on a leash, Natsumi?"

    hide natsumi2_swim
    hide natsumi2 talking4
    show natsumi_swim at p8_8a
    show natsumi angry2 at p8_8a
    voice audio.natsumi_v_hiro5
    n "You too, Hiro. Shush!"

    hide taiga_swim
    hide taiga angry3
    show taiga2_swim at p8_3a
    show taiga2 angry4 at p8_3a
    t "..."

    hide keitaro_swim
    hide keitaro angry1
    show keitaro2_swim at p8_4a
    show keitaro2 thinking1 at p8_4a
    k "{i}(That was unexpected… I was so sure Taiga would’ve reacted more to Hiro and Yoichi’s taunting… I guess he really isn’t in the mood like he said…){/i}"
    k "{i}(Anyway, I shouldn’t really think about this for now… The scoutmasters are about to make an announcement.){/i}"

    hide eduard_swim3
    hide eduard angry4
    hide lee_swim
    hide lee talking3
    hide taiga2_swim
    hide taiga2 angry4
    hide keitaro2_swim
    hide keitaro2 thinking1
    hide hiro_swim
    hide hiro playful2
    hide yoichi2_swim
    hide yoichi2 angry2
    hide hunter_swim
    hide hunter talking4
    hide natsumi_swim
    hide natsumi angry2
    with dissolve

    show goro_swim at p4_1
    show goro normal1 at p4_1
    show yuri_swim at p4_2
    show yuri normal1 at p4_2
    show yoshinori_swim at p4_3
    show yoshinori normal1 at p4_3
    show aiden2_swim at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_assemble1
    yo "Alright! Listen up!"

    hide yoshinori_swim
    hide yoshinori normal1
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_request2
    yo "I have an announcement for all of you!"

    hide yuri_swim
    hide yuri normal1
    show yuri2_swim at p4_2
    show yuri2 fangirl13 at p4_2
    voice audio.yuri_v_kyaa3
    yu "Kyaa~!!! I still can’t get over the fact that everyone’s almost naked right in front of me~"
    yu "I like big boys, itty-bitty boys, skinny-skinny boys, super-beefy boys!"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    show yoshinori_swim at p4_3
    show yoshinori awkward2 at p4_3
    voice audio.yoshinori_v_yuri2
    yo "Yuri…"

    show yuri2 fangirl15 at p4_2
    voice audio.yuri_v_yesplease1a
    yu "I don’t discriminate, come and give me a taste-"

    show yoshinori annoyed2 at p4_3
    voice audio.yoshinori_v_yuri5b
    yo "OKAY! I think we’ve heard enough, Yuri!"

    show aiden2 confused1 at p4_4
    voice audio.aiden_v_thinking2
    a "Did she forget to eat her breakfast again?"

    hide yoshinori_swim
    hide yoshinori annoyed2
    show yoshinori2_swim at p4_3
    show yoshinori2 talking3 at p4_3
    voice audio.Yoshinori_v_conjunction1b
    yo "As I was saying! I’ve gathered you all this morning for a surprise activity!"
    yo "I know we told you guys that this trip was supposed to be a vacation but I guarantee that this activity is fun and filled with excitement!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_excited1
    yo "We’re going to have a badge-earning activity!"
    yo "I have here a list of possible badges you can earn! Each of the badges corresponds to certain tasks or good deeds you have to do in order for you to earn them!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_excited2
    a "Yoshi has been working on these extra-special badges just for you guys!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_right1
    yo "Ah, yes! These badges are carefully hand-crafted, definitely one of a kind!"
    yo "You campers don’t have to worry about the category of the tasks since I’ve made sure we’ve got a badge for each of your varying interests!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "There’s no failing in this activity! I just want you all to discover yourselves better and be rewarded for the effort you exert!"
    yo "What’s amazing is you get to keep the badges that you earn even after your program here in Camp Buddy!"

    hide goro_swim
    hide goro normal1
    show goro2_swim at p4_1
    show goro2 talking2 at p4_1
    voice audio.goro_v_assemble1b
    g "I want to make a small announcement too before we proceed with the activity!"
    g "Scoutmaster Yoshinori is doing his best to give all of you the greatest possible experience from this summer camp program! "

    show goro2 angry2 at p4_1
    voice audio.goro_v_request4
    g "Don’t you dare let him down and give it your best shot!"

    voice audio.yoshinori_v_goro3
    yo "Sir...!"

    show aiden2 surprised4 at p4_4
    voice audio.aiden_v_impressed2
    a "Wow, Gramps! That was probably the nicest thing you’ve ever said to Yoshi.."

    hide goro2_swim
    hide goro2 angry2
    show goro_swim at p4_1
    show goro angry9 at p4_1
    voice audio.goro_v_annoyed2b
    g "I told you. Stop calling me Gramps!"
    g "I-I’m not that old…"

    hide yoshinori_swim
    hide yoshinori surprised2
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_campers1c
    yo "Campers! Take your time deciding which of these special badges you want to earn! Your choices have to be based on what individually defines you!"
    yo "Your scoutmasters will be waiting for each of you!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_goodbye3a
    yo "Dismissed!"

    hide goro_swim
    hide goro angry9
    hide yuri2_swim
    hide yuri2 fangirl15
    hide yoshinori2_swim
    hide yoshinori2 grin1
    hide aiden2_swim
    hide aiden2 surprised4
    with dissolve

    show eduard_swim3 at p8_1a
    show eduard normal1 at p8_1a
    show lee_swim at p8_2a
    show lee normal1 at p8_2a
    show taiga3_swim at p8_3a
    show taiga normal1 at p8_3a
    show keitaro_swim at p8_4a
    show keitaro amazed2 at p8_4a
    show hiro_swim at p8_5a
    show hiro amazed1 at p8_5a
    show yoichi_swim at p8_6a
    show yoichi normal1 at p8_6a
    show hunter_swim at p8_7a
    show hunter smile1 at p8_7a
    show natsumi_swim at p8_8a
    show natsumi excited1 at p8_8a
    with dissolve

    voice audio.keitaro_v_amazed1
    k "Oh, wow! A badge-earning activity sounds really fun! I haven’t earned a badge before!"

    show hiro talking2 at p8_5a
    voice audio.hiro_v_agree4c
    hi "Me either! I wonder if there’s a cooking badge I can get…"

    show natsumi excited1 at p8_8a
    voice audio.natsumi_v_iguaranteeit2
    n "Haha, I’m sure there is, Hiro! Scoutmaster Yoshi said that we can have any special badge that we want made for us."
    n "I think he has something like that for a common activity like cooking."

    show yoichi playful3 at p8_6a
    voice audio.yoichi_v_hah1
    yi "Maybe there's a kiss-ass badge for you, Mr. Perfect."
    yi "You'll earn it without even trying."

    hide natsumi_swim
    hide natsumi excited1
    show natsumi2_swim at p8_8a
    show natsumi2 talking2 at p8_8a
    voice audio.natsumi_v_disagree3a
    n "I don't think smooching butts is a common activity, Yoichi. Unless you-"

    show yoichi panic1 at p8_6a
    voice audio.yoichi_v_omg1
    yi "OH GOD, don't even go there."

    show yoichi sigh1 at p8_6a
    voice audio.yoichi_v_sigh3
    yi "Ugh… I knew this was gonna be lame. I had my hopes up for nothing."

    hide natsumi2_swim
    hide natsumi2 talking2
    show natsumi_swim at p8_8a
    show natsumi talking1 at p8_8a
    voice audio.natsumi_v_dontworry1
    n "I’m sure you can find something that you will like! "

    show hunter talking4 at p8_7a
    voice audio.hunter_v_yoichi2
    hu "There’s a muscle badge here that you may be interested in, Yoichi."

    show yoichi grin1 at p8_6a
    voice audio.yoichi_v_agree8c2
    yi "Getting a badge for flexing? Now you’re talking."

    show keitaro talking2 at p8_4a
    voice audio.keitaro_v_hunter10
    k "What about you, Hunter? What kind of badge were you thinking of getting?"

    show hunter thinking2 at p8_7a
    voice audio.hunter_v_thinking3
    hu "Hmmm… I think I’ll get an art badge. I’ve been wanting to draw some beach scenery anyways, so this is a good opportunity too."

    show hunter confused1 at p8_7a
    hu "What about you, Keitaro? Do you have anything in mind?"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_swim at p8_4a
    show keitaro2 confused2 at p8_4a
    voice audio.keitaro_v_conjunction2c
    k "Hmm… I’m not sure yet, actually…"

    show natsumi talking2 at p8_8a
    voice audio.natsumi_v_unsure1d
    n "Well, if you can’t decide, Keitaro, you can work in pairs earning a badge."
    n "But you only have to do one kind of activity though, and both of you would get the same badge."

    show taiga surprised4 at p8_3a
    show hiro talking2 at p8_5a
    voice audio.hiro_v_rush3
    hi "Oh, then come do the cooking activity with me, Keitaro! I know how much you like my cooking!"

    show taiga_sweat1 at p8_3a
    show hunter talking4 at p8_7a
    voice audio.hunter_v_idea1a3
    hu "Well, it does get kinda lonely drawing alone, if you want, you can join me too, Keitaro."

    show taiga panic2 at p8_3a
    show yoichi playful1 at p8_6a
    voice audio.yoichi_v_lame1
    yi "Screw your sissy activities! This is why Frogboy keeps getting treated like a maid! He should join a workout session with me!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show keitaro2 confused2 at p8_4a
    voice audio.keitaro_v_but1
    k "That sounds fun guys but—"

    hide taiga3_swim
    hide taiga_sweat1
    hide taiga panic2
    show taiga_swim at p8_3a
    show taiga annoyed2 at p8_3a
    show eduard sad1 at p8_1a
    show lee surprised3 at p8_2a
    show hiro surprised2 at p8_5a
    show hunter surprised4 at p8_7a
    show yoichi awkward1 at p8_6a
    voice audio.taiga_v_felseto1
    t "You idiots never learn, do you?! Keitaro is part of my cabin!" with vpunch

    show taiga angry2 at p8_3a

    t "He’s not gonna join in your stupid activities, so back off!"

    play music where_am_i loop
    show yoichi confused3 at p8_6a
    voice audio.yoichi_v_doubt3a1
    yi "What the fuck…?"

    hide hunter_swim
    hide hunter surprised4
    show hunter2_swim at p8_7a
    show hunter2 worry1 at p8_7a
    voice audio.hunter_v_taiga4f1
    hu "T-Taiga… that’s not very nice… You should at least give Keitaro a little bit of freedom…"
    hu "Keitaro already moved into your cabin and did all your chores for you… He's even going out of his way for you now while we're on vacation."

    show natsumi angry2 at p8_8a
    voice audio.natsumi_v_agree3a
    n "I agree… It’s very toxic of you to constrain Keitaro all the time, Taiga… "

    voice audio.natsumi_v_denial3b
    n "I mean, I know that you won fair and square in the sportsfest and he’s fulfilling his end of his bet but… you have no authority to own anyone like this."

    show hiro angry3 at p8_5a
    voice audio.hiro_v_agree4e
    hi "Yeah! This is the last straw! Why are you treating Keitaro like he’s your pet or something?!"

    voice audio.hiro_v_ugh2
    hi "Can’t you tell he hates being around you?!"
    hi "If I knew Keitaro’s gonna be treated like this all summer, I wouldn’t have invited him here in the first place! "

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at p8_4a
    show keitaro angry1 at p8_4a
    voice audio.keitaro_v_hiro4
    k "H-Hiro…!"

    show hiro angry1 at p8_5a
    voice audio.hiro_v_thatsucks3
    hi "I’m sorry, Keitaro, but you’re my best friend, and seeing you get pushed around like this is the worst!"
    hi "Just say it to Taiga’s face that he’s a shitty person and nobody will like him with this shit attitude. "

    hide taiga_swim
    hide taiga angry2
    show taiga3_swim at p8_3a
    show taiga surprised4 at p8_3a
    t "...!!!"

    hide yoichi_swim
    hide yoichi confused3
    show yoichi2_swim at p8_6a
    show yoichi2 annoyed1 at p8_6a
    voice audio.yoichi_v_annoyed5b2
    yi "*rolls eyes* Ugh… I’m with Torch-head on this one."
    yi "Why don’t you stop being a douche and just admit that you don't want Frogboy to leave you?"

    show taiga annoyed2 at p8_3a
    voice audio.taiga_v_wtf1
    t "What the fuck are you trying to say?!"

    hide yoichi2_swim
    hide yoichi2 annoyed1
    show yoichi_swim at p8_6a
    show yoichi angry3 at p8_6a
    voice audio.yoichi_v_rush4c
    yi "Come on, you think we’re stupid enough to not notice your sick obsession with Frogboy?!"

    hide taiga3_swim
    hide taiga annoyed2
    show taiga2_swim at p8_3a
    show taiga2 worry4 at p8_3a
    voice audio.taiga_v_sad1
    t "T-That’s not what it is!!"

    show yoichi angry1 at p8_6a
    voice audio.yoichi_v_unsure3
    yi "Oh yeah? Then why do you hate it so much whenever Frogboy’s trying to hang out with us, huh?! "

    show taiga2 worry1 at p8_3a
    voice audio.taiga_v_i1
    t "I-"

    show keitaro worry1 at p8_4a
    k "{i}(Oh no… They’re really cornering Taiga… I need to defuse this situation!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(Oh no… They’re really cornering Taiga… I need to defuse this situation!){/i}{fast}"
        "Why does everyone have to argue like this?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot += 1
            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at p8_4a
            show keitaro2 worry3 at p8_4a
            voice audio.keitaro_v_guys1c
            k "Why do you guys always have to argue like this…?"

            show yoichi talking1 at p8_6a
            voice audio.yoichi_v_conjunction1d
            yi "Well, this twerp started it!"

            show hiro talking1 at p8_5a
            voice audio.hiro_v_rush4
            hi "Just come with us, Keitaro…! You don’t have to put up with Taiga all the time!"

            show keitaro2 worry2 at p8_4a
            voice audio.keitaro_v_denial7c2
            k "No… I’ll just do the activity by myself…"
        "All of you, that's enough!":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 1
            show keitaro angry1 at p8_4a
            voice audio.keitaro_v_stopit4
            k "All of you, that’s enough!"
            k "What is wrong with you, guys?!"

            show keitaro angry4 at p8_4a
            voice audio.keitaro_v_guys1b
            k "Didn’t we talk about this already?!"
            k "If you’re all gonna argue about who I should go with, then I’ll do the activity by myself!"
        "I've made my decision.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot +=1
            show keitaro worry1 at p8_4a
            voice audio.keitaro_v_stopit1
            k "Stop it, you guys! I’ve already made my decision!"

            show yoichi talking1 at p8_6a
            voice audio.yoichi_v_conjunction1d
            yi "Well, this twerp started it!"

            hide hiro_swim
            hide hiro annoyed2
            show hiro2_swim at p8_5a
            show hiro2 talking1 at p8_5a
            voice audio.hiro_v_wait2a
            hi "Wait, Keitaro. Does this mean you’re coming with us?"

            show keitaro worry3 at p8_4a
            voice audio.keitaro_v_denial7c2
            k "No. I’m doing this activity by myself…"
        "Seriously?! Over a badge activity?!":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show keitaro angry4 at p8_4a
            voice audio.keitaro_v_guys1b
            k "Seriously, you guys?! Over a badge activity?!"

            hide hiro_swim
            hide hiro annoyed2
            show hiro2_swim at p8_5a
            show hiro2 angry1 at p8_5a
            voice audio.hiro_v_keitaro12
            hi "B-But Taiga started it, Keitaro…!"

            show keitaro angry1 at p8_4a
            voice audio.keitaro_v_stopit2
            k "That’s still no reason to call anyone a shitty person!"
            k "If you’re all going to be this mean, then I’m doing this activity by myself!"

    hide keitaro_swim
    hide keitaro2_swim
    hide keitaro angry1
    hide keitaro worry3
    hide keitaro2 worry2
    hide keitaro angry4
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide hiro_swim
    hide hiro talking1
    hide hiro annoyed2
    show hiro2_swim at p8_5a
    show hiro2 worry1 at p8_5a
    voice audio.hiro_v_keitaro10
    hi "Keitaro, wait-"

    show natsumi_swim at p8_6a
    show natsumi sad2 at p8_6a
    show yoichi_swim at p8_7a
    show yoichi angry1 at p8_7a
    show hunter2_swim at p8_8a
    show hunter2 worry1 at p8_8a
    with move

    voice audio.natsumi_v_hiro4
    n "No, Hiro…! Just let Keitaro be for now!"

    show hiro2 angry3 at p8_5a
    voice audio.hiro_v_ugh2
    hi "Great, now I think Keitaro hates us too… "

    hide taiga2_swim
    hide taiga2 worry1
    show taiga3_swim at p8_3a
    show taiga angry4 at p8_3a
    voice audio.taiga_v_annoyed2b
    t "Tch…"

    hide taiga3_swim
    hide taiga angry4
    with dissolve

    show eduard_swim3 at p6_1
    show eduard angry1 at p6_1
    show lee_swim at p6_2
    show lee normal2 at p6_2
    show hiro2_swim at p6_3
    show hiro2 angry1 at p6_3
    show natsumi_swim at p6_4
    show natsumi serious1 at p6_4
    show yoichi_swim at p6_5
    show yoichi annoyed1 at p6_5
    show hunter2_swim at p6_6
    show hunter2 worry1 at p6_6
    with move

    play music spring_bunny loop
    hide hunter2_swim
    hide hunter2 worry1
    show hunter_swim at p6_6
    show hunter thinking2 at p6_6
    voice audio.hunter_v_doubt3
    hu "Guys… Taiga just left also…"

    show eduard angry2 at p6_1
    voice audio.eduard_v_annoyed5b
    e "Ugh… I can’t believe this happened again."

    show lee talking2 at p6_2
    voice audio.lee_v_unimpressed1
    l "You imbeciles never really learn when to stop pressing buttons, do you? Even your own friend can’t put up with your aggressions!"

    show yoichi angry1 at p6_5
    voice audio.yoichi_v_rage1
    yi "Shut up, Four-eyes! No one asked you!"

    show natsumi angry2 at p6_4
    voice audio.natsumi_v_yoichi7
    n "Enough, Yoichi! We don’t need to make this any worse than it is!"

    show eduard annoyed1 at p6_1
    voice audio.eduard_v_rush5b
    e "Come on, Lee! Let’s just go earn our badges. I’m pretty sure Taiga went ahead to do his anyway!"

    show lee talking3 at p6_2
    voice audio.lee_v_agree1a
    l "Agreed. We’re just wasting daylight with these belligerents!"

    hide eduard_swim3
    hide eduard annoyed1
    hide lee_swim
    hide lee talking3
    with dissolve

    show hiro2_swim at p4_1
    show hiro2 angry1 at p4_1
    show natsumi_swim at p4_2
    show natsumi serious1 at p4_2
    show yoichi_swim at p4_3
    show yoichi angry1 at p4_3
    show hunter_swim at p4_4
    show hunter thinking2 at p4_4
    with move

    hide hunter_swim
    hide hunter thinking2
    show hunter2_swim at p4_4
    show hunter2 sigh1 at p4_4
    voice audio.hunter_v_sigh5a1
    hu "*sigh* That didn’t end well…"

    show yoichi angry5 at p4_3
    voice audio.yoichi_v_annoyed5a2
    yi "I swear I would have beaten those idiots up if it wasn’t for Frogboy and Mr. Perfect!"

    show natsumi angry4 at p4_2
    voice audio.natsumi_v_angry1a
    n "You and Hiro have got to stop acting so violently all the time! Look how upset Keitaro got because of you!"

    show hiro2 sad2 at p4_1
    voice audio.hiro_v_sad3
    hi "Aww… "

    hide yoichi_swim
    hide yoichi angry5
    show yoichi2_swim at p4_3
    show yoichi2 talking1 at p4_3
    voice audio.yoichi_v_question1b3
    yi "How is this our fault? Go blame that stupid redhead! He’s the one who couldn’t keep his jealous mouth shut!"

    hide hiro2_swim
    hide hiro2 sad2
    show hiro_swim at p4_1
    show hiro confused1 at p4_1
    voice audio.hiro_v_question2
    hi "Huh, jealous? What do you mean, Wolfboy? Isn’t it obvious Taiga is just a big bully?"

    hide yoichi2_swim
    hide yoichi2 talking1
    show yoichi_swim at p4_3
    show yoichi talking4 at p4_3
    voice audio.yoichi_v_unimpressed3
    yi "Jeez, just how dumb can you be, Torch-head?!"

    show hunter2 talking2 at p4_4
    voice audio.hunter_v_conjunction4b1
    hu "Taiga seemed a little bit off just now too… He was a lot more subdued than usual..."

    voice audio.hunter_v_unsure2
    hu "Maybe he actually wanted to spend time with Keitaro..."
    hu "Which… I didn’t think was possible."

    hide natsumi_swim
    hide natsumi angry4
    show natsumi2_swim at p4_2
    show natsumi2 talking2 at p4_2
    voice audio.natsumi_v_conjunction2
    n "Keitaro did say that he noticed Taiga changing… "
    n "Even though what just happened makes it seem like he’s the same, what you guys are saying could be true… "

    show natsumi2 talking3 at p4_2
    voice audio.natsumi_v_doubt3
    n "Taiga does seem really possessive of Keitaro, so maybe he is getting softer on him..."

    show hiro talking1 at p4_1
    voice audio.hiro_v_wait2a
    hi "W-Wait… are you guys saying that… Taiga is acting like this because he wants Keitaro all to himself?"

    show yoichi talking1 at p4_3
    voice audio.yoichi_v_agree9c
    yi "It’s either that or that twerp is just as dumb as he is mean and can’t come up with a better ‘revenge plan!’"

    show hiro angry1 at p4_1
    voice audio.hiro_v_disagree1
    hi "You guys are way off! If that were true, Taiga wouldn't be so mean to Keitaro!"

    hide natsumi2_swim
    hide natsumi2 talking3
    show natsumi_swim at p4_2
    show natsumi sad2 at p4_2
    voice audio.natsumi_v_unsure1b
    n "Well, whatever it is, we should go apologize to Keitaro at least for behaving that way…"
    n "I’m sure he’s pretty upset about what happened before…"

    show hunter2 talking1 at p4_4
    voice audio.hunter_v_agree4c1
    hu "Yeah… he did tell us over and over to trust him with how he handles these things."

    hide yoichi_swim
    hide yoichi talking1
    show yoichi2_swim at p4_3
    show yoichi2 annoyed1 at p4_3
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh, I wouldn’t have said anything if Torch-head here hadn’t gone apeshit on that twerp."

    show hiro angry5 at p4_1
    voice audio.hiro_v_hey2
    hi "Hey! I really couldn’t help it, okay?! "

    show hiro angry3 at p4_1
    voice audio.hiro_v_annoyed4
    hi "This whole thing is just so frustrating! We’re just watching our friend get tossed around by that stupid Taiga all the time! "

    hide natsumi_swim
    hide natsumi sad2
    show natsumi2_swim at p4_2
    show natsumi2 sad1 at p4_2
    voice audio.natsumi_v_hiro4
    n "We understand, Hiro… Honestly, I’ve been wanting to tell Scoutmaster Yoshi about this…"
    n "I know Keitaro said not to tell him but… I agree that it’s hard not being able to do anything… "

    show natsumi2 confused2 at p4_2
    voice audio.natsumi_v_doubt3
    n "M-Maybe it would be alright to just ask for advice? He’s usually good at handling situations like these…"

    hide hunter2_swim
    hide hunter2 talking1
    show hunter_swim at p4_4
    show hunter sad1 at p4_4
    voice audio.hunter_v_agree4a2
    hu "Yeah... And he would get in trouble with Sir Goro if this gets worse, so I doubt he'd mention it to him."

    show hiro talking1 at p4_1
    voice audio.hiro_v_rush3
    hi "Then what are we waiting for? Let’s go! "

    hide yoichi2_swim
    hide yoichi2 annoyed1
    show yoichi_swim at p4_3
    show yoichi angry1 at p4_3
    voice audio.yoichi_v_unimpressed1
    yi "This is a bad idea. What do you idiots plan on asking him? This is Sheriff Brokeback we’re talking about."
    yi "He probably won’t be any help at all. Or he’ll just make things worse."

    hide natsumi2_swim
    hide natsumi2 confused2
    show natsumi_swim at p4_2
    show natsumi talking2 at p4_2
    voice audio.natsumi_v_unsure1
    n "I think if we explain it carefully, we might be able to get a solution. He is our leader after all."

    show yoichi annoyed1 at p4_3
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… I really have a bad feeling about this…"

    show hiro angry3 at p4_1
    voice audio.hiro_v_rush4
    hi "Come on, Wolfboy! You said it yourself, this whole thing is so dumb right? It’s happening over and over! "
    hi "Don’t you want all this drama to end?!"

    hide yoichi_swim
    hide yoichi annoyed1
    show yoichi2_swim at p4_3
    show yoichi2 talking4 at p4_3
    voice audio.yoichi_v_whatever1
    yi "You guys are missing my point, but whatever. I’m not gonna stop you."

    show hiro_swim at p5_1
    show hiro surprised1 at p5_1
    show natsumi_swim at p5_2
    show natsumi surprised1 at p5_2
    show yoichi2_swim at p5_3
    show yoichi2 normal1 at p5_3
    show hunter_swim at p5_4
    show hunter surprised1 at p5_4
    with move

    show yoshinori_swim at p5_5
    show yoshinori talking1 at p5_5
    with dissolve

    voice audio.yoshinori_v_greeting3b
    yo "Hello, boys!"

    show natsumi talking4 at p5_2
    voice audio.natsumi_v_yoshinori1
    n "A-Ah! Scoutmaster Yoshi…!"

    show yoshinori confused3 at p5_5
    voice audio.yoshinori_v_compassion3a
    yo "I noticed you haven’t started your activity yet! Do you all need some clarification?"

    hide natsumi_swim
    hide natsumi talking4
    show natsumi2_swim at p5_2
    show natsumi2 sad2 at p5_2
    voice audio.natsumi_v_unsure1c
    n "Well, sir…"

    hide yoshinori_swim
    hide yoshinori confused3
    show yoshinori2_swim at p5_5
    show yoshinori2 talking2 at p5_5
    voice audio.yoshinori_v_compassion1a
    yo "Is there something I can do for you all? As your scoutmaster, it’s my responsibility to help you guys out!"

    show yoichi2 annoyed1 at p5_3
    voice audio.yoichi_v_rush4c
    yi "Ugh, not another speech! We don’t have time for that!"
    yi "Mr. Perfect here wanted to ask you something."

    hide natsumi2_swim
    hide natsumi2 sad2
    show natsumi_swim at p5_2
    show natsumi awkward4 at p5_2
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi!! That’s too straightforward!"

    hide yoshinori2_swim
    hide yoshinori2 talking2
    show yoshinori_swim at p5_5
    show yoshinori confused3 at p5_5
    voice audio.yoshinori_v_confused4a
    yo "What is it, boys?"

    hide natsumi_swim
    hide natsumi awkward4
    show natsumi2_swim at p5_2
    show natsumi2 shy2 at p5_2
    voice audio.natsumi_v_unsure1a
    n "W-Well, we didn’t want to concern you with it, sir, but it’s about Taiga…"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_taiga3
    yo "Oh, Taiga, huh…? "

    hide natsumi2_swim
    hide natsumi2 shy2
    show natsumi_swim at p5_2
    show natsumi sad1 at p5_2
    voice audio.natsumi_v_thinking2a
    n "We wanted to ask if—"

    show yoshinori talking3 at p5_5
    voice audio.yoshinori_v_suspicious2
    yo "Don’t worry, Natsumi! I know exactly what you boys are worried about!"

    hide natsumi_swim
    hide natsumi sad1
    show natsumi2_swim at p5_2
    show natsumi2 talking4 at p5_2
    voice audio.natsumi_v_question3b
    n "Y-You do…?"

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_conjunction8a
    yo "Well, ever since the sportsfest, I’ve noticed that Keitaro has been spending a great deal of time around Taiga…"
    yo "I was hoping that meant the two might have been developing a friendship!"

    show yoshinori talking1 at p5_5
    voice audio.yoshinori_v_conjunction4a
    yo "And to be honest, Taiga has been very responsible with his tasks lately! He is doing his chores and generally being a well-mannered scout!"
    yo "Looks like that bet they have engaged in has ended well after all!"

    show hunter confused1 at p5_4
    voice audio.hunter_v_confused2
    hu "Y-You know about the bet, sir…?"

    show hiro panic2 at p5_1
    voice audio.hiro_v_wait2c1
    hi "Wait! You got it all wrong, Scoutmaster Yoshi!! Taiga hasn’t been a good scout at all! All he’s done is take advantage of Keitaro!"

    show yoshinori panic2 at p5_5
    voice audio.yoshinori_v_surprised3a
    yo "W-What?! How?!"

    show hiro angry4 at p5_1
    voice audio.hiro_v_angry3
    hi "Taiga’s been making Keitaro do all his chores, yelling at him, and forcing him to do things he doesn’t want to—like sleep in their tent last night and not letting him hang out with us!"
    hi "Those good deeds you think he did, he didn’t do at all! "

    hide hunter_swim
    hide hunter talking3
    show hunter2_swim at p5_4
    show hunter2 worry1 at p5_4
    voice audio.hunter_v_hiro5
    hu "H-Hiro… S-Shouldn’t we explain this a bit more calmly?"

    hide natsumi2_swim
    hide natsumi2 talking4
    show natsumi_swim at p5_2
    show natsumi sad2 at p5_2
    voice audio.natsumi_v_apology2a
    n "A-Ahh, we apologize, Scoutmaster Yoshi… but can you please keep this a secret between us…? "
    n "Keitaro doesn't want us to escalate this problem... We just wanted to let you know what was happening, and get some advice..."

    show yoshinori confused3 at p5_5
    voice audio.yoshinori_v_confused1
    yo "T-That can’t be right… All this time I thought they were getting along just fine…"

    show yoshinori thinking1 at p5_5
    voice audio.yoshinori_v_thinking1
    yo "This must have something to do with the bet then?"

    show hiro angry1 at p5_1
    voice audio.hiro_v_agree4e
    hi "Yeah! Taiga uses it to make Keitaro do his bidding all the time now!"
    hi "We’re worried Keitaro’s given up and just decided to do everything Taiga says, too! He doesn’t say no or try to fight back!"

    show yoshinori sad1 at p5_5
    voice audio.yoshinori_v_sad2
    yo "Hmm… This is concerning… I was thinking it was the other way around and Taiga was the one who had been influenced positively…"

    show yoichi2 annoyed2 at p5_3
    voice audio.yoichi_v_annoyed4
    yi "Figures. You’re just as clueless as always, Sheriff Brokeback."

    show natsumi angry2 at p5_2
    voice audio.natsumi_v_yoichi2
    n "Yoichi, you can’t say that to Scoutmaster Yoshi…!"

    show yoshinori sad1 at p5_5
    voice audio.yoshinori_v_natsumi1
    yo "But he’s right, Natsumi. It is my failure as a scoutmaster to not notice that this is happening. "

    hide hunter2_swim
    hide hunter2 worry1
    show hunter_swim at p5_4
    show hunter worry1 at p5_4
    voice audio.hunter_v_denial4
    hu "But we were really trying to hide it, sir. Keitaro kept reassuring us that everything would be fine."

    show hiro talking1 at p5_1
    voice audio.hiro_v_conjunction2a
    hi "Yeah, Keitaro has been pushing us away and saying that we should try and understand Taiga… "

    show yoshinori talking6 at p5_5
    voice audio.yoshinori_v_isee1
    yo "I see… If that is Keitaro’s wish, then you boys should trust him as his friends, at least for now… "

    show yoshinori talking2 at p5_5
    voice audio.yoshinori_v_idea2
    yo "As for my end, I have an idea that could fix this scenario! "
    yo "Thank you for telling me this! And don’t worry, I won’t tell a soul. I do understand the risk involved."

    hide yoshinori_swim
    hide yoshinori talking2
    show yoshinori2_swim at p5_5
    show yoshinori2 talking1 at p5_5
    voice audio.yoshinori_v_compassion2a
    yo "You boys can leave it to me from here on out!"
    yo "And feel free to get started with the badge activity! I don’t want you boys missing out on the fun!"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    with dissolve

    show hiro_swim at p4_1
    show hiro serious1 at p4_1
    show yoichi2_swim at p4_3
    show yoichi2 angry3 at p4_3
    show natsumi_swim at p4_2
    show natsumi serious1 at p4_2
    show hunter_swim at p4_4
    show hunter normal1 at p4_4
    with move

    hide yoichi2_swim
    hide yoichi2 angry3
    show yoichi_swim at p4_3
    show yoichi angry3 at p4_3
    voice audio.yoichi_v_conjunction1d
    yi "Well, that wasn’t helpful."
    yi "You just got him involved in something he shouldn’t be."

    show hiro angry3 at p4_1
    voice audio.hiro_v_hey4
    hi "Hey, at least we did something now!"
    hi "I can’t stand another day of seeing Keitaro like this!"

    show hunter talking4 at p4_4
    voice audio.hunter_v_sympathy2
    hu "For now, let’s try to distract ourselves with today’s activity… Scoutmaster Yoshi did say to leave it to him now."

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_agree3a
    n "Right! Come on everyone, let’s go figure out our badges!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach4_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music beachside_day loop

    show keitaro2_swim at center
    show keitaro2 sigh2 at center
    voice audio.keitaro_v_sigh5
    k "*sigh*"
    k "Why can’t everybody just get along..."

    show keitaro2 worry1 at center
    k "And I had to walk out in front of all of them too… They must’ve been worried about me…"
    k "Taiga even got dragged into an argument again… Just when I thought we might be able to have fun today…"

    show keitaro2_swim at right2
    show keitaro2 worry1 at right2
    with move

    show taiga3_swim at left2
    show taiga worry3 at left2
    with dissolve

    voice audio.taiga2_v_hey1d
    t "Hey."

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at right2
    show keitaro surprised2 at right2
    voice audio.keitaro_v_oh3
    k "O-Oh, Taiga…?!"

    hide taiga3_swim
    hide taiga worry3
    show taiga2_swim at left2
    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh1
    t "Thought I’d find you here."

    hide keitaro_swim
    hide keitaro surprised2
    show keitaro2_swim at right2
    show keitaro2 worry3 at right2
    voice audio.keitaro_v_apology2
    k "S-Sorry for walking away earlier, I just panicked…"
    k "I’m sorry about my friends too… They were saying so many mean things to you…"

    hide taiga2_swim
    hide taiga2 sigh2
    show taiga3_swim at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_compassion2c
    t "It’s fine. I don’t really care what they say about me."
    t "So don’t apologize for it."

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_agree5c
    k "Ah, r-right… "

    $ renpy.pause (2.0, hard=True)
    hide taiga3_swim
    hide taiga talking2
    show taiga2_swim at left2
    show taiga2 shy2 at left2
    voice audio.taiga2_v_thinking1d
    t "So… uhh… about back there…"

    show keitaro2 confused2 at right2
    voice audio.keitaro_v_question1
    k "Y-Yeah?"

    hide taiga2_swim
    hide taiga2 shy2
    show taiga3_swim at left2
    show taiga talking4 at left2
    voice audio.taiga2_v_compliment2c
    t "That was a ballsy move you did, walking out like that."
    t "You really showed everyone who’s boss."

    show keitaro2 shy1 at right2
    voice audio.keitaro_v_oh1
    k "O-Oh…"
    k "{i}(Wait… What’s going on?){/i}"
    k "{i}(What is this… soft tone I hear from Taiga…?){/i}"

    show taiga confident1 at left2
    voice audio.taiga_v_annoyed3b
    t "But those idiots got you really worked up, huh?"
    t "Guess I didn’t have to butt in and say stupid things either."
    k "{i}(He’s acting like he’s… trying to make me feel better about what happened earlier…){/i}"
    k "{i}(And did he just apologize to me too?){/i}"

    hide taiga3_swim
    hide taiga confident1
    show taiga_swim at left2
    show taiga annoyed2 at left2
    voice audio.taiga2_v_hey1b
    t "Hey! Are you even listening to me?"

    hide keitaro2_swim
    hide keitaro2 shy4
    show keitaro_swim at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_aah2
    k "A-Ah…! Y-Yes I am, Taiga!"

    hide taiga_swim
    hide taiga annoyed2
    show taiga2_swim at left2
    show taiga2 sigh2 at left2
    voice audio.taiga_v_sigh2
    t "*sigh* Sometimes I wonder why I put up with you… You’re such an airhead."

    voice audio.taiga2_v_conjunction1b
    t "I was asking if you were really gonna do the badge activity on your own."

    hide taiga2_swim
    hide taiga2 sigh2
    show taiga3_swim at left2
    show taiga talking2 at left2
    voice audio.taiga2_v_conjunction3c
    t "‘Cause I’ve got nothing better to do, so maybe I’ll tag along with whatever you were planning.."

    hide keitaro_swim
    hide keitaro panic1
    show keitaro2_swim at right2
    show keitaro2 worry2 at right2
    voice audio.keitaro_v_question4
    k "W-What?! "

    show taiga annoyed4 at left2
    voice audio.taiga_v_dumbass2
    t "Don’t make me repeat myself, you dumbass."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_unsure4a
    k "W-With me?! A-Are you sure?"

    show taiga annoyed2 at left2
    voice audio.taiga_v_worry1b
    t "Are you deaf or something? Ask me one more time and I’m out of here."

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at right2
    show keitaro excited1 at right2
    voice audio.keitaro_v_agree4c
    k "Haha well, I’d love to do the activity with you, Taiga!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction2b
    k "I actually had planned to do it with you before my friends invited me to go with them."

    show taiga annoyed4 at left2
    voice audio.taiga_v_whatthe2a
    t "What the… Then why didn’t you say that sooner?! We could’ve avoided that whole drama!"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_well2
    k "W-Well… I didn’t know how to tell them politely… And I wasn’t sure if you’d agree yet…."

    show taiga talking2 at left2
    voice audio.taiga_v_conjunction1b
    t "You gotta learn how to say no and to speak up when you want something. Everything’s easier that way."

    show keitaro2 talking1 at right2
    voice audio.keitaro_v_agree4b
    k "R-Right…"

    show taiga confused1 at left2
    voice audio.taiga2_v_conjunction2a
    t "Anyway, what badge are you going for?"

    hide keitaro2_swim
    hide keitaro2 talking1
    show keitaro_swim at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_well2
    k "W-Well, I was thinking about using my camera…"

    show taiga thinking3 at left2
    t "Huh… Like a photography badge or something?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree3
    k "Yeah, exactly!"

    show taiga thinking2 at left2
    voice audio.taiga2_v_thinking2a
    t "Got any idea what to take pictures of?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Got any idea what to take pictures of?{fast}"
        "...You!":
            $ working = True
            $ sidequest_yoshinori = True
            show keitaro talking1 at right2
            voice audio.keitaro_v_well1
            k "I do need a model for my photos! Maybe you can pose some!"

            show taiga annoyed2 at left2
            voice audio.taiga_v_thefuck1
            t "Ugh, are you just trying to creep me out again like you did in the showers?"

            show keitaro panic1 at right2
            voice audio.keitaro_v_denial7c2
            k "N-No! I wasn’t thinking of anything like that!"

            show taiga annoyed4 at left2
            voice audio.taiga2_v_annoyed1e
            t "Ugh, somehow you always manage to annoy me."

            show taiga talking1 at left2
            voice audio.taiga2_v_conjunction2c
            t "Anyway, let’s get going before I change my mind."

            hide keitaro_swim
            hide keitaro panic1
            show keitaro2_swim at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_v_surprised6
            k "G-Go where?"

            hide taiga3_swim
            hide taiga talking1
            show taiga_swim at left2
            show taiga talking2 at left2
            voice audio.taiga_v_dummy4
            t "To our tent to get your camera, dummy! How do you expect to take pictures without it?!"

            hide keitaro2_swim
            hide keitaro2 confused3
            show keitaro_swim at right2
            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh6
            k "Ahaha… Oops!"

            hide taiga_swim
            hide taiga talking2
            show taiga3_swim at left2
            show taiga sigh3 at left2
            voice audio.taiga_v_sigh2
            t "*sigh*"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_tent_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesindoor loop
            play music beachside_day loop

            show taiga3_swim at left2
            show taiga normal1 at left2
            show keitaro_swim at right
            show keitaro awkward1 at right
            voice audio.keitaro_v_thinking5a
            k "Okay, let me just get my camera over here and…"

            show keitaro_swim at right2
            show keitaro awkward1 at right2
            with move

            hide keitaro_swim
            hide keitaro awkward1
            show keitaro_swim at right2
            show keitaro awkward1 at right2
            show keitaro_camera1 at right2
            with dissolve

            voice audio.keitaro_v_agree5e
            k "There, I’m all set!"
            k "So… how do you want to do this? You could do a cool action pose or a serious one! "

            show taiga surprised3 at left2
            voice audio.taiga_v_whatthe3a
            t "What the... How many times do I have to tell you I’m not letting you take pictures of me?!"

            show keitaro panic1 at right2
            voice audio.keitaro_v_surprised1b
            k "Ack…! I keep forgetting, I’m sorry…!"

            show keitaro talking2 at right2
            voice audio.keitaro_v_letssee1
            k "Maybe we should go outside and look for a subject then? I’m sure we’ll get a good-quality picture since it’s a really sunny day."

            show taiga tired1 at left2
            voice audio.taiga_v_sigh2
            t "*sigh* I kinda don’t wanna go out now that we’re in here."
            t "The sun’s way too hot and I can feel my skin burning a little."

            show keitaro talking2 at right2
            voice audio.keitaro_v_agree5a
            k "I-I guess we can stay here and chill for a while."

            show taiga annoyed2 at left2
            voice audio.taiga2_v_annoyed1d
            t "Why did that stupid scoutmaster have to make us do an activity now, anyway?"

            show keitaro confused3 at right2
            voice audio.keitaro_v_unsure2
            k "Maybe this is just his way of hanging out and having fun with us?"

            show taiga confused1 at left2
            voice audio.taiga2_v_doubt1a
            t "Really? What makes you think so?"

            show keitaro talking1 at right2
            voice audio.keitaro_v_well1
            k "Well, I kinda had the chance to talk with him last week and he did say he wanted to get more connected with his scouts."
            k "He said he had a lot to make up for, and the first step was to get closer with us!"

            hide taiga3_swim
            hide taiga confused1
            show taiga2_swim at left2
            show taiga2 talking2 at left2
            voice audio.taiga_v_whatthe2a
            t "What the… He said all that?"

            show keitaro talking2 at right2
            voice audio.keitaro_v_agree4b
            k "Yeah…! That’s actually why we had the sportsfest last week! "
            k "I’m just glad it went so well!"

            hide taiga2_swim
            hide taiga2 talking2
            show taiga3_swim at left2
            show taiga talking3 at left2
            voice audio.taiga2_v_thinking2a
            t "By that you mean you lost. And look where that got you."

            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh6
            k "Ahehe…"

            show taiga annoyed4 at left2
            voice audio.taiga_v_dummy4
            t "You weren’t supposed to laugh, you dummy."

            show taiga talking2 at left2
            voice audio.taiga_v_conjunction3a
            t "He's probably just trying to keep up his streak with this activity."

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree3
            k "Yeah! I do appreciate Scoutmaster Yoshi’s efforts too! You can tell he’s really trying to give us the best time here at camp."

            show taiga sigh1 at left2
            voice audio.taiga_v_sigh2
            t "*sigh* That Yoshinori has always been persistent when it comes to this camp."
            t "Guess I shouldn’t be surprised either that he’d talk to you ‘bout all that stuff. You two are basically just duplicates of each other."

            show keitaro smile2 at right2
            voice audio.keitaro_v_laugh4
            k "I’ll take that as a compliment!"

            show taiga annoyed2 at left2
            voice audio.taiga_v_insult4b
            t "Why do I even bother talking with you if you're always gonna pull some mushy, annoying shit…"

            show keitaro talking2 at right2
            voice audio.keitaro_v_well1
            k "Well, we could just go back to doing the activity, if you want?"
            k "I can put some sunscreen on you if you’re worried about getting burnt!"

            show taiga_sweat1 at left2
            show taiga talking1 at left2
            voice audio.taiga2_v_disagree1c
            t "N-No thanks!"

            show taiga annoyed2 at left2
            voice audio.taiga_v_rush2a
            t "L-Let’s just get your stupid activity over with…!"

            hide taiga3_swim
            hide taiga talking1
            hide taiga_sweat1
            with dissolve

            show keitaro smile1 at right2
            k "{i}(It’s nice being able to chat with Taiga normally now.){/i}"
            k "{i}(Although his relationship with Scoutmaster Yoshi is interesting… I guess in a way, he looks up to him.){/i}"

            voice audio.taiga_v_rush1c
            t "Are you coming or what?!"

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree5a
            k "B-Be right there!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day_tent with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesday loop
            play music beachside_day loop

            show keitaro_swim at left2
            show keitaro normal1 at left2
            show keitaro_camera1 at left2
            show taiga3_swim at right2
            show taiga confused3 at right2
            voice audio.taiga_v_nowwhat1c
            t "Now what?"

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm…"

            show taiga annoyed3 at right2
            voice audio.taiga_v_donteventhink1
            t "I swear, if you ask me to model again, I’m going to smack you."

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro thinking2
            show keitaro2_swim at left2
            show keitaro_camera2 at left2
            show keitaro2 awkward2 at left2
            voice audio.keitaro_v_well2
            k "Ahehe, well… Maybe we should walk around and see if we find anything interesting?"

            show taiga talking2 at right2
            voice audio.taiga_v_conjunction2c
            t "Make up your mind first. I don’t wanna wander around forever trying to find something."
        "Nature would be nice.":
            $ working = True
            $ sidequest_goro = True
            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking5a
            k "Taking a photo of something in nature would be nice…!"

            show taiga talking2 at left2
            voice audio.taiga_v_apology1b
            t "Sure, whatever. Let’s go back to the tent then."

            hide keitaro_swim
            hide keitaro thinking2
            show keitaro2_swim at right2
            show keitaro2 confused2 at right2
            voice audio.keitaro_v_surprised6
            k "H-Huh? Why?"

            hide taiga3_swim
            hide taiga talking2
            show taiga_swim at left2
            show taiga annoyed2 at left2
            voice audio.taiga_v_dummy4
            t "To get your camera, dummy! How do you expect to take pictures without it?!"

            hide keitaro2_swim
            hide keitaro2 confused2
            show keitaro_swim at right2
            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh6
            k "Ahaha… Oops!"

            hide taiga_swim
            hide taiga annoyed2
            show taiga3_swim at left2
            show taiga sigh3 at left2
            voice audio.taiga_v_sigh2
            t "*sigh*"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_forestday with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound birds loop
            play music outdoors loop

            show taiga3_swim at left2
            show taiga confused3 at left2
            show keitaro_swim at right2
            show keitaro normal1 at right2
            show keitaro_camera1 at right2
            voice audio.taiga_v_nowwhat1c
            t "So… what now?"

            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I don’t see a good subject yet…"

            show taiga angry5 at left2
            voice audio.taiga_v_rush2c
            t "There’s nature everywhere. Just take pictures of the trees or whatever."

            show keitaro talking2 at right2
            voice audio.keitaro_v_well1
            k "Well…"

            show taiga talking1 at left2
            voice audio.taiga2_v_wait1a
            t "Wait…! I see someone over there."

            show taiga3_swim at p5_1
            show taiga normal1 at p5_1
            show keitaro_swim at p5_2
            show keitaro confused1 at p5_2
            show keitaro_camera1 at p5_2
            with move

            show goro_swim3 at p5_5
            show goro sigh2 at p5_5
            with dissolve

            voice audio.goro_v_sigh3
            g "*sigh* I can’t believe I have to sneak around for this…"
            g "I’d better hurry before anyone notices…"

            show keitaro talking2 at p5_2
            voice audio.keitaro_v_oh3
            k "O-Oh! That’s Sir Goro! He looks a little bothered."

            show taiga confused2 at p5_1
            voice audio.taiga2_v_thinking2b
            t "More like suspicious. He looks like he’s looking for something… or someone."

            show keitaro confused1 at p5_2
            voice audio.keitaro_v_thinking5a
            k "D-Do you think someone got in trouble again?"

            show taiga annoyed2 at p5_1
            voice audio.taiga2_v_annoyed1a
            t "Ugh, who knows with that old man. It’s better to stay away from him or you’ll just get screamed at."

            show keitaro talking2 at p5_2
            voice audio.keitaro_v_oh3
            k "Oh…! He just searched the bushes! He’s definitely looking for something… Maybe I can help!"

            show keitaro_swim at p5_4
            show keitaro normal1 at p5_4
            show keitaro_camera1 at p5_4
            with move

            show taiga talking1 at p5_1
            voice audio.taiga2_v_wait1c
            t "W-Wait, stupid-"

            show keitaro talking1 at p5_4
            voice audio.keitaro_v_greeting3
            k "Hello, sir!"

            show taiga3_swim at left
            show taiga awkward1 at left
            show keitaro_swim at center
            show keitaro normal1 at center
            show keitaro_camera1 at center
            show goro_swim3 at right
            show goro surprised1 at right
            with move

            hide goro_swim3
            hide goro surprised1
            show goro2_swim3 at right
            show goro2 panic1 at right
            voice audio.goro_v_angry1c
            g "Ghh! W-What are you two scouts doing here?!"
            g "Shouldn’t you be occupied with your activity?!"

            show keitaro talking2 at center
            voice audio.keitaro_v_yessir1b
            k "We are, sir! "

            show goro2 confused3 at right
            voice audio.goro_v_surprised2
            g "Then what are you doing in the woods? Are you trying to start some trouble?"

            show keitaro talking1 at center
            voice audio.keitaro_v_conjunction2b
            k "O-Oh! We’re actually looking for a subject for our photography badge, sir!"
            k "But we happened to notice you looking for something and thought we could help!"

            show goro2 talking4 at right
            voice audio.goro_v_disagree1c
            g "I don’t need any help. Now resume your activities the both of you."

            show taiga talking2 at left
            voice audio.taiga2_v_thinking1c
            t "Wait… Are those flowers?"

            show keitaro talking1 at center
            voice audio.keitaro_v_oh3
            k "Oh! What are you picking flowers for, sir? "

            show goro2 surprised2 at right
            voice audio.goro_v_surprised
            g "T-That doesn’t concern you…!"
            g "I’m off to the campsite! You two had better not end up lost in here!"

            hide goro2_swim3
            hide goro2 surprised2
            with dissolve

            show taiga3_swim at left2
            show taiga normal1 at left2
            show keitaro_swim at right2
            show keitaro surprised1 at right2
            show keitaro_camera1 at right2
            with move

            voice audio.keitaro_v_surprised2
            k "Ack… Sir Goro sure was in a hurry."

            show taiga confused2 at left2
            voice audio.taiga2_v_confused1c
            t "Huh… And he dropped something."

            show taiga3_swim at center
            show taiga confused2 at center
            with move

            show cg_fade
            show fx taiga_sq_goro1a at fx_pos with dissolve

            voice audio.keitaro_v_oh3
            k "Oh, that looks familiar…"

            voice audio.taiga2_v_idea1c
            t "It’s the flower garland the old man has been wearing with his swimsuit."

            voice audio.keitaro_v_agree2
            k "Oh yeah! It’s broken though…"

            voice audio.taiga2_v_thinking2b
            t "Huh, I guess that’s why he was looking for flowers then."

            hide cg_fade
            hide fx taiga_sq_goro1a
            with dissolve

            show keitaro_swim at right3
            show keitaro_camera1 at right3
            show keitaro talking1 at right3
            with move

            voice audio.keitaro_v_rush2
            k "Let’s give this back to him then! He won’t be able to fix it if it’s lost."

            show taiga surprised2 at center
            voice audio.taiga2_v_wait1a
            t "Wait, what about-"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking1
            with moveoutright

            show taiga sigh1 at center
            voice audio.taiga_v_sigh1
            t "Ugh…"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesday loop
            play music coastal_groove loop

            show taiga3_swim at p5_1
            show taiga normal1 at p5_1
            show keitaro_swim at p5_2
            show keitaro_camera1 at p5_2
            show keitaro talking2 at p5_2
            show goro_swim3 at p5_5
            show goro surprised3 at p5_5
            voice audio.keitaro_v_goro2
            k "Sir Goro, wait…!"

            show goro confused3 at p5_5
            voice audio.goro_v_confused3b
            g "Huh?"

            show taiga3_swim at left
            show taiga normal1 at left
            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro normal1 at center
            show goro_swim3 at right
            show goro annoyed3 at right
            with move

            g "What? Didn’t I tell you two to resume to your activities?"

            show keitaro worry1 at center
            voice audio.keitaro_v_but1
            k "But sir, you dropped this…!"

            hide goro_swim3
            hide goro annoyed3
            show goro2_swim3 at right
            show goro2 surprised6 at right
            g "...!"

            show goro2 angry7 at right
            voice audio.goro_v_hmph1
            g "G-Give me that…!"

            show goro2_swim3 at center
            show goro2 angry7 at center
            with move

            show goro2_swim3 at right
            show goro2 angry7 at right
            with move

            show keitaro worry3 at center
            voice audio.keitaro_v_apology2
            k "I don’t mean to be nosy, sir, but w-we noticed your necklace was broken when we found it. "

            hide goro2_swim3
            hide goro2 angry7
            show goro_swim3 at right
            show goro angry8 at right
            voice audio.goro_v_disagree2b
            g "T-This isn’t mine! I-It was just given to me by my daughter…!"

            show keitaro talking1 at center
            voice audio.keitaro_v_oh3
            k "Oh! That’s so sweet, Ms. Yuri must have made this herself!"

            g "N-Not exactly…."

            show goro talking2 at right
            voice audio.goro_v_conjunction4b
            g "In fact, this was crafted by Yoshinori."

            show keitaro amazed2 at center
            voice audio.keitaro_v_amazed2
            k "Oh wow! Scoutmaster Yoshi is really crafty! He must’ve put a lot of effort into it then!"

            voice audio.goro_v_agree6
            g "Y-Yes… That’s why I’m trying to fix it. It would be disrespectful if I let him see it broken."

            show keitaro talking1 at center
            voice audio.keitaro_v_idea1
            k "We can help you, sir!"

            show goro talking1 at right
            voice audio.goro_v_disagree1d
            g "I-I don’t need help. I am perfectly capable of handling-"

            show goro surprised3 at right
            g "*snaps cord*"

            show goro angry7 at right
            g "-this…"

            show goro sigh1 at right
            voice audio.goro_v_sigh3
            g "*sigh* I suppose I could use a little bit of help. Crafting delicate accessories has never been my strong point."

            show taiga talking2 at left
            voice audio.taiga_v_goro6
            t "I can try if you’ll let me."

            show goro talking1 at right
            voice audio.goro_v_agree4b
            g "Uhh… Sure. "

            show taiga3_swim at center
            show taiga thinking1 at center
            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro normal1 at left
            with move

            voice audio.taiga2_v_thinking2a
            t "Hmm…"
            t "Can I have some of the flowers you picked?"

            show goro talking2 at right
            voice audio.goro_v_agree3b
            g "Here."

            show goro_swim3 at center
            show goro talking2 at center
            with move

            show goro_swim3 at right
            show goro normal1 at right
            with move

            show taiga thinking2 at center
            t "..."

            show taiga talking5 at center
            voice audio.taiga2_v_here1a
            t "It’s done."

            show cg_fade
            show fx taiga_sq_goro1b at fx_pos with dissolve

            voice audio.keitaro_v_impressed1
            k "W-Whoa, you fixed it so fast….!"

            voice audio.goro_v_impressed2b
            g "Impressive. I didn’t know you were gifted at crafting, Mr. Akatora."

            voice audio.taiga2_v_conjunction3a
            t "W-Well, I've always been good at making stuff with my hands, I guess..."
            t "And it wasn’t hard at all… I just had to add some flowers and make a tiny knot…"

            voice audio.keitaro_v_amazed1
            k "Wow! It looks really pretty too!"

            voice audio.taiga2_v_here1b
            t "H-Here, you can have it back."

            hide cg_fade
            hide fx taiga_sq_goro1b
            with dissolve

            hide goro_swim3
            hide goro normal1
            show goro_swim at right
            show goro talking7 at right
            voice audio.goro_v_gratitude4
            g "Thank you. I apologize for acting hostile at first. I was attempting to fix this without anyone noticing, especially my daughter and Yoshinori."
            g "They would have both been upset to notice it was broken. "

            show keitaro talking2 at left
            voice audio.keitaro_v_compassion7
            k "O-Of course, sir! We understand!"

            show taiga talking4 at center
            voice audio.taiga2_v_agree3b
            t "Yeah, not like it was a big deal anyway."

            show goro talking2 at right
            voice audio.goro_v_goodbye1a
            g "*ahem* I will be on my way then. Let me know if there’s anything I can help with."

            show keitaro talking1 at left
            voice audio.keitaro_v_yessir1a
            k "Yes, sir!"

            hide goro_swim
            hide goro talking2
            with dissolve

            show taiga3_swim at right2
            show taiga normal1 at right2
            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro talking1 at left2
            with move

            voice audio.keitaro_v_taiga1
            k "That was really nice of you to help Sir Goro, Taiga!"

            show taiga talking2 at right2
            voice audio.taiga2_v_conjunction3c
            t "Meh, it wasn’t a big deal. "

            voice audio.taiga_v_conjunction4a1
            t "Plus, I knew he couldn’t make the knot he needed with his huge old hands."

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh6
            k "Haha, I guess he’s lucky you were here, then! He looked really relieved too~"
            k "For once, I didn’t feel Sir Goro was scary at all!"

            hide taiga3_swim
            hide taiga talking2
            show taiga2_swim at right2
            show taiga2 talking3 at right2
            voice audio.taiga_v_agree5b
            t "Yeah, I guess…"
            t "So were you able to take a pic of that flower necklace at least?"

            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "Ack…!"

            hide taiga2_swim
            hide taiga2 talking3
            show taiga3_swim at right2
            show taiga annoyed2 at right2
            voice audio.taiga2_v_annoyed1a
            t "You forgot to, didn’t you?"

            show keitaro worry3 at left2
            voice audio.keitaro_v_apology2
            k "Wah, I’m sorry! I got distracted watching you fix that necklace!"

            show taiga sigh1 at right2
            voice audio.taiga_v_sigh2
            t "*sigh* What did I expect…?"

            show taiga annoyed4 at right2
            voice audio.taiga_v_nowwhat1c
            t "What are we supposed to show that scoutmaster for our badge then?"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro worry3
            show keitaro2_swim at left2
            show keitaro_camera2 at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_well2
            k "W-Well… we could go back to the forest and-"
        "How about some wildlife?":
            $ working = True
            $ sidequest_lee = True
            show keitaro talking2 at right2
            voice audio.keitaro_v_idea1
            k "How about some wildlife?"
            k "I’m sure a nice photo of marine life would be the perfect subject."

            show taiga annoyed4 at left2
            voice audio.taiga2_v_annoyed1a
            t "Ugh… You sound like Lee."

            show keitaro compassion3 at right2
            show keitaro_sweat1 at right2
            voice audio.keitaro_v_laugh6
            k "Ahehe…"

            show taiga talking2 at left2
            voice audio.taiga2_v_conjunction2b
            t "Anyway, let’s get going before I change my mind."

            show keitaro confused3 at right2
            voice audio.keitaro_v_surprised6
            k "G-Go where?"

            hide taiga3_swim
            hide taiga talking2
            show taiga_swim at left2
            show taiga annoyed4 at left2
            voice audio.taiga_v_dummy4
            t "To our tent to get your camera, dummy! How do you expect to take pictures without it?!"

            show keitaro laugh2 at right2
            voice audio.keitaro_v_laugh6
            k "Ahaha… Oops!"

            hide taiga_swim
            hide taiga annoyed4
            show taiga3_swim at left2
            show taiga sigh3 at left2
            voice audio.taiga_v_sigh1
            t "*sigh*"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_beach2_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesday loop
            play music coastal_groove loop

            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro normal1 at left2
            show taiga3_swim at right2
            show taiga thinking2 at right2
            voice audio.taiga_v_nowwhat1c
            t "So… what now?"

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… There’s only dried-up seashells around the shore…"
            k "Maybe we could go back to the rocky area and try to look for crabs?"

            show keitaro_swim at p5_1
            show keitaro_camera1 at p5_1
            show keitaro normal1 at p5_1
            show taiga3_swim at p5_2
            show taiga talking2 at p5_2
            with move

            show lee_swim at p5_5
            show lee normal1 at p5_5
            with dissolve

            voice audio.taiga2_v_wait1a
            t "Wait… Isn’t that Lee over there?"

            show keitaro talking1 at p5_1
            voice audio.keitaro_v_agree4b
            k "Oh yeah, it is… Do you think he finished his badge activity already?"

            show taiga confused1 at p5_2
            voice audio.taiga2_v_unsure1a
            t "I dunno. But he looks like he’s busy with something. Probably with his beach safari or whatever. "

            show keitaro talking2 at p5_1
            voice audio.keitaro_v_oh3
            k "Oh! Just what we need! Maybe he already found some that we could take a picture of?"

            show keitaro talking1 at p5_1
            voice audio.keitaro_v_rush2
            k "Let’s go ask him!"

            show taiga thinking1 at p5_2
            voice audio.taiga_v_apology1a
            t "Sure, whatever."

            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro normal1 at left
            show taiga3_swim at center
            show taiga normal1 at center
            show lee_swim at right
            show lee angry1 at right
            with move

            play sound stickrub
            voice audio.lee_v_surprised1b
            l "Hngh….!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro normal1
            show keitaro2_swim at left
            show keitaro_camera2 at left
            show keitaro2 confused3 at left
            voice audio.keitaro_v_lee3
            k "Umm… Lee?"

            play sound stickrub
            show lee angry2 at right
            voice audio.lee_v_ugh1b2
            l "Ugh! Curses, not again!" with vpunch

            show taiga annoyed2 at center
            voice audio.taiga2_v_hey1b
            t "HEY! LEE!" with vpunch

            show lee surprised1 at right
            voice audio.lee_v_taiga4
            l "W-Wah, Taiga?!"

            show lee talking2 at right
            voice audio.lee_v_keitaro1
            l "And… Keitaro! I didn’t expect you two would be accompanying each other!"
            l "But I suppose you have completed your activity already, Taiga."

            show taiga talking2 at center
            voice audio.taiga2_v_disagree1b
            t "Nah, not yet. I’m just tagging along ‘cause I’ve got nothing better to do."

            show lee surprised2 at right
            voice audio.lee_v_surprised1c
            l "*gasp* "

            show taiga annoyed4 at center
            voice audio.taiga_v_what7
            t "What…"

            show lee surprised1 at right

            l "N-Nothing…! Your presence with Keitaro just startled me, that’s all!"

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 confused3
            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro thinking2 at left
            voice audio.keitaro_v_thinking2
            k "H-Have you finished with yours, Lee? "

            show lee talking2 at right
            voice audio.lee_v_conjunction2c
            l "No. As you can see, I’m still undertaking an experiment here for my badge activity! "

            show taiga sigh1 at center
            voice audio.taiga_v_ugh3
            t "Ugh… I don’t really wanna be the one to ask this, but…."

            show taiga confused3 at center
            voice audio.taiga_v_thefuck7
            t "In what world would they give you a badge for squatting here playing with sticks?"

            show lee talking1 at right
            voice audio.lee_v_amazed3
            l "Ah, wonderful! This is the first time you’ve taken an interest in my endeavors, Taiga!"
            l "And you came at a fortuitous time!"

            show lee confident1 at right
            voice audio.lee_v_scheming2
            l "What you’re about to witness here is an imminent scientific achievement!"

            show lee confident4 at right
            voice audio.lee_v_scheming3a
            l "Prepare to be astonished by the cleanest, purest water your taste buds will ever experience!"

            play sound stickrub
            show lee angry1 at right
            l "T-That is, if I can just get this infuriating fire to start!"

            show taiga angry2 at center
            voice audio.taiga_v_annoyed1a
            t "Okay, since you didn’t answer the first time – what the hell are you doing here?!"

            show lee talking2 at right
            voice audio.lee_v_conjunction2b
            l "To explain in better detail, I am currently desalinating ocean water as part of my pursuit of providing a potable drinking source for the duration of this trip! "
            l "It will surely be a breakthrough! But I appear to lack the strength to ignite these fragments of trees."

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro thinking2
            show keitaro2_swim at left
            show keitaro_camera2 at left
            show keitaro2 confused3 at left
            voice audio.keitaro_v_question3
            k "Fragments… of trees…?"

            show lee talking1 at right
            voice audio.lee_v_agree1c
            l "Yes! "

            show taiga talking2 at center
            voice audio.taiga2_v_conjunction1b
            t "He’s trying to light a fire with sticks and somehow use it to make drinking water…."

            show lee talking2 at right
            voice audio.lee_v_agree2b
            l "Accurate deduction, Taiga!"

            show taiga confused2 at center
            voice audio.taiga2_v_unsure1b
            t "I still don’t get how this gives you water, but why the hell aren’t you using a match?"

            show lee talking1 at right
            voice audio.lee_v_conjunction2c
            l "Well, we are in a primitive area, so we have to use a primitive approach to tackle this experiment."

            show taiga confused2 at center
            voice audio.taiga_v_question2c
            t "What’s the point anyway? We have tons of clean water back at the camp."

            voice audio.lee_v_conjunction3a1
            l "Well, I am pursuing this objective for the sole purpose of getting the Camp Buddy equivalent of a No-ball prize! Or that’s how the scoutmasters have described it."

            show taiga annoyed2 at center
            voice audio.taiga_v_worry1d
            t "Ugh… you’ve got to be kidding me…"

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 confused3
            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro talking1 at left
            voice audio.keitaro_v_well1
            k "Well… I have a flint here, is this primitive enough for you?"
            k "Natsumi gave it to me when we first went out camping, and maybe it can help you!"

            show lee thinking2 at right
            voice audio.lee_v_thinking2b
            l "Hmm… I suppose prehistoric men did achieve combustion with the aid of a sedimentary cryptocrystalline form of the mineral quartz."
            l "Either that or with a simple lightning strike, which is highly unlikely with the current weather conditions—"

            hide taiga3_swim
            hide taiga annoyed2
            show taiga_swim at center
            show taiga annoyed2 at center
            voice audio.taiga_v_rush2b
            t "Just use the freaking flint, Lee!"

            show lee surprised2 at right
            voice audio.lee_v_surprised1a
            l "G-Gah! W-Well…"
            l "I see one problem with this scenario…"

            hide taiga_swim
            hide taiga annoyed2
            show taiga3_swim at center
            show taiga annoyed3 at center
            voice audio.taiga_v_what5
            t "What?"

            show lee worry2 at right
            voice audio.lee_v_conjunction2c
            l "Although I am educated with the methods to apply when using a flint… I have never actually used one before. Therefore, I am uncertain of my ability to use it."

            show taiga tired1 at center
            voice audio.taiga_v_sigh1
            t "*sigh* You always say such complicated things, but you can’t do anything yourself."
            t "Give me that flint, Keitaro."

            show taiga3_swim at left
            show taiga tired1 at left
            with move

            show taiga3_swim at center
            show taiga thinking1 at center
            with move

            play sound flint
            t "..."

            show keitaro compassion1 at left
            k "{i}(Taiga usually seems harsh towards Lee, but I think he’s trying to help him in his own way…){/i}"
            k "{i}(It’s nice seeing this side of Taiga, and getting to interact with him and his friends like normal!){/i}"

            play sound flame
            show taiga confused3 at center
            voice audio.taiga2_v_boastful2b
            t "There, see? Was that really so fucking hard?"

            show lee talking1 at right
            voice audio.lee_v_amazed2
            l "Brilliant, Taiga! You never cease to amaze me with your pragmatism and physical prowess!"

            show taiga sigh1 at center
            voice audio.taiga2_v_annoyed1a
            t "Ugh, it’s not that big of a deal… "

            show keitaro talking1 at left
            voice audio.keitaro_v_lee3
            k "Now that you have the fire, will you be able to complete your experiment?"

            show lee talking1 at right
            voice audio.lee_v_agree1a
            l "Indeed! I just need to condensate the water so that it will accumulate on this leaf before falling into this cup! "

            show taiga confused2 at center
            voice audio.taiga2_v_thinking2b
            t "And how long would that take?"

            show lee talking1 at right
            voice audio.lee_v_thinking1
            l "Five hours at the very least."

            show taiga angry2 at center
            voice audio.taiga_v_what11
            t "What?! Five hours for one cup of water?!"

            show keitaro talking2 at left
            voice audio.keitaro_v_agree4b
            k "Yeah… Isn’t this whole thing a little impractical, Lee…? "

            show lee talking2 at right
            voice audio.lee_v_conjunction2c
            l "It’s not about the practicality! It’s about whether it works or not!"
            l "Why don’t I lecture you on how this whole thing works? We have plenty of time after all!"

            hide taiga3_swim
            hide taiga angry2
            show taiga_swim at center
            show taiga angry3 at center
            voice audio.taiga_v_lee1
            t "Can it, Lee. We’re not gonna watch water drip into a cup just to dry out right away."

            show lee surprised2 at right
            voice audio.lee_v_surprised2b
            l "*gasp* You are a genius, Taiga! I had not considered the environmental conditions in this experiment at all!"
            l "I shall erect a temporary structure to shelter my workspace from the heat of the sun!"

            hide taiga_swim
            hide taiga angry3
            show taiga3_swim at center
            show taiga talking2 at center
            voice audio.taiga2_v_compassion3a
            t "You know you don’t have to make things complicated all the time, for your own sake."
            t "Just show those scoutmasters what you did, I’m sure they’ll give you the badge."

            show lee talking1 at right
            voice audio.lee_v_gratitude4
            l "I am in gratitude for your counsel, Taiga!"
            l "Now let me just gather my materials for my makeshift canopy before I continue with this experiment!"

            hide lee_swim
            hide lee talking1
            with dissolve

            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro normal1 at left2
            show taiga3_swim at right2
            show taiga sigh1 at right2
            with move

            voice audio.taiga_v_sigh3
            t "Ugh… He completely missed the point…"
            t "For a smart guy, Lee sure can be stupid."

            show keitaro compassion1 at left2
            k "..."

            show taiga confused1 at right2
            voice audio.taiga_v_what7
            t "Why the hell are you looking at me like that?"
            t "If you’re about to say something cheesy, I’m going to throw you into that fire we just started!"

            show keitaro compassion3 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, no! It’s nothing at all!"

            show taiga talking5 at right2
            voice audio.taiga2_v_agree1b
            t "Good."

            show keitaro panic1 at left2
            voice audio.keitaro_v_worry2c
            k "Ack…! Oh no!" with vpunch

            show taiga surprised1 at right2
            voice audio.taiga_v_what9
            t "W-What? You startled me!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro panic1
            show keitaro2_swim at left2
            show keitaro_camera2 at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_well2
            k "I-I forgot we were supposed to take a picture!"
            k "I got so distracted by Lee’s experiment that I completely forgot about our activity."

            show taiga sigh3 at right2
            voice audio.taiga2_v_sad3b
            t "Ah crap… We just wasted a bunch of time…"

            show taiga talking3 at right2
            voice audio.taiga_v_conjunction3a
            t "Well, it’s not like there were any animals around for you to take pics of either."
            t "Let’s just check the rocks like you said earlier."
        "Maybe something fun!":
            $ working = True
            $ sidequest_eduard = True
            show keitaro talking2 at right2
            voice audio.keitaro_v_thinking3
            k "Maybe something fun…?"

            show taiga annoyed4 at left2
            voice audio.taiga2_v_annoyed1a
            t "Ugh… Can you be more specific?"

            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I’m not sure yet what subject I’m looking for. Maybe we could walk around first and look?"

            show taiga talking2 at left2
            voice audio.taiga2_v_swear1b
            t "I swear if this is just one of your delaying tactics, I’m tapping out."

            show keitaro talking2 at right2
            voice audio.keitaro_v_denial7c2
            k "N-No, Taiga! I promise I’ll find something! Let me just get my camera back from our tent…!"

            show taiga talking3 at left2
            voice audio.taiga_v_agree2b
            t "Ugh… Fine."

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesday loop
            play music coastal_groove loop

            show taiga3_swim at left2
            show taiga talking2 at left2
            show keitaro_swim at right2
            show keitaro_camera1 at right2
            show keitaro normal1 at right2
            voice audio.taiga_v_nowwhat1c
            t "So… what now?"

            show keitaro thinking2 at right2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I don’t see a good subject yet…"

            show taiga talking2 at left2
            voice audio.taiga2_v_conjunction2b
            t "Well, doesn’t this look fun enough to you? Just go and take pictures of the waves or whatever."

            show keitaro confused1 at right2
            voice audio.keitaro_v_thinking2
            k "Well…"

            show taiga3_swim at p5_1
            show taiga talking2 at p5_1
            show keitaro_swim at p5_2
            show keitaro_camera1 at p5_2
            show keitaro normal1 at p5_2
            with move

            show eduard_swim3 at p5_5
            show eduard normal1 at p5_5
            with dissolve

            voice audio.taiga2_v_hey1e
            t "Wait… Isn’t that Eduard over there?"

            show keitaro talking1 at p5_2
            voice audio.keitaro_v_agree4b
            k "Oh yeah, it is… Do you think he finished his badge activity already?"

            show taiga talking2 at p5_1
            voice audio.taiga2_v_unsure1b
            t "I dunno. But he looks like he’s busy with something. Probably with his beauty stuff or whatever."

            show keitaro talking2 at p5_2
            voice audio.keitaro_v_rush3b
            k "Wanna go and see what he’s up to? Maybe he needs some help with something."
            k "He might even give us the fun shots we’re looking for!"

            show taiga talking3 at p5_1
            voice audio.taiga_v_apology1a
            t "Sure, whatever."

            show keitaro normal1 at p5_2
            k "{i}(Taiga seems to be playing along well today.){/i}"
            k "{i}(I just have to be careful… I don’t want to make him explode again.){/i}"

            show taiga3_swim at left
            show taiga normal1 at left
            show keitaro_swim at center
            show keitaro talking1 at center
            show keitaro_camera1 at center
            show eduard_swim3 at right
            show eduard normal1 at right
            with move

            voice audio.keitaro_v_greeting3
            k "Hello, Eduard! What are you doing over here?"

            show eduard talking2 at right
            voice audio.eduard_v_oh1c
            e "Oh, it’s you-"

            show eduard surprised2 at right
            voice audio.eduard_v_taiga2
            e "And Taiga?! I’m shook!"

            show taiga talking5 at left
            voice audio.taiga2_v_greeting2a
            t "Earned your badge already, Ed? "

            show eduard compassion2 at right
            voice audio.eduard_v_compassion1b
            e "Awww, you’re so sweet to check up on me, Taiga! "

            show taiga annoyed4 at left
            voice audio.taiga_v_sigh2
            t "Just answer the question."

            show eduard laugh1 at right
            voice audio.eduard_v_celebrate8a
            e "Well, of course~ I came for the fashion badge. I slayed. I conquered!"
            e "When I explained to that scoutmaster lady the intricacies of my bea-u-ti-ful swimsuit, she basically handed me the badge!"

            show taiga thinking1 at left
            voice audio.taiga2_v_annoyed1a
            t "More like she just wanted you to go away."

            show eduard confused3 at right
            voice audio.eduard_v_taiga1
            e "What about you, Taiga? Surely you’ve already earned a badge! "
            e "Wait! Let me guess – you’re helping this brunette earn his, since he can’t do it himself, right?"

            show keitaro talking2 at center
            voice audio.keitaro_v_conjunction2c
            k "A-Actually, we’re trying to earn one together… We’re going for the photography badge."

            show eduard confused4 at right
            voice audio.eduard_v_doubt3
            e "Together? You two? Seriously?"
            e "I never thought I’d see the day you would willingly work as a team!"

            show eduard talking1 at right
            voice audio.eduard_v_conjunction1d
            e "Guess times are changing, huh?"

            show taiga shy1 at left
            voice audio.taiga_v_disagree2
            t "Shut it, Ed. Let’s just get this activity over with."

            show eduard laugh1 at right
            voice audio.eduard_v_celebrate10c
            e "Sooo… You guys are doing photography, huh? You came to the perfect place, then~! "
            e "Since I just finished my activity, I was planning on setting up an aesthetic summer lounge. Brunette here still owes me a photoshoot, after all~"

            show taiga talking2 at left
            voice audio.taiga2_v_conjunction1a
            t "We’re looking for something fun, Ed. We’re not taking photos of you posing around."

            show keitaro confused3 at center
            voice audio.keitaro_v_thinking2
            k "I’m curious though, how are you planning to set up something like that, Eduard?"

            show eduard talking2 at right
            voice audio.eduard_v_conjunction1b
            e "For starters, I’ll be lying on my super glamourous float! "
            e "Then I’ll have a fruit tart and tropical smoothie at my side, while I bathe in the sun wearing my designer sunglasses and Loose Butt-on Sunday hat~!"

            show keitaro amazed1 at center
            voice audio.keitaro_v_amazed2
            k "W-Wow! Did you really bring all of those?"

            show eduard talking1 at right
            voice audio.eduard_v_scared2
            e "Well, no… Just the float."

            show eduard laugh1 at right
            voice audio.eduard_v_boastful1
            e "But hey! I can dream of being the queen I deserve to be!"

            show taiga thinking2 at left
            voice audio.taiga2_v_thinking2b
            t "Is that the pink vinyl thing I saw you pack up the other day?"
            t "I thought that was one of your runway costumes or something."

            show eduard talking1 at right
            voice audio.eduard_v_celebrate10b
            e "Yeah! That’s the one~! Aww, you notice even the little things I do, Taiga!"

            show taiga talking2 at left
            voice audio.taiga_v_conjunction2b
            t "Well, you make it hard not to."

            show eduard shy4 at right
            voice audio.eduard_v_conjunction3b
            e "I have a problem though…"

            show eduard angry1 at right
            voice audio.eduard_v_annoyed6b
            e "It’s still deflated and like, a total pain too… I’ve been trying to blow it up for the past twenty minutes, and it just won’t inflate!"

            show taiga sigh2 at left
            voice audio.taiga_v_sigh1
            t "*sigh* I can’t believe you brought that big of a float and didn’t bring an air pump."

            show eduard talking2 at right
            voice audio.eduard_v_agree1d
            e "I know, but like, there wasn’t any room left once I filled up my makeup bag!"

            show keitaro talking1 at center
            voice audio.keitaro_v_oh3
            k "Oh, maybe I can help? Want me to try and blow it up for you, Eduard?"

            show eduard talking1 at right
            voice audio.eduard_v_agree3a
            e "Hmm, alright, but be careful! I know you can’t afford to replace it!"

            show eduard_swim3 at center
            show eduard normal1 at center
            with move

            show eduard_swim3 at right
            show eduard normal1 at right
            with move

            show keitaro talking2 at center
            k "*inhales*"

            show keitaro pout1 at center

            k "Pffftttt…!"

            show keitaro sigh4 at center

            k "*takes a deep breath*"

            show keitaro pout2 at center

            k "Pfffttttttttttt…!"

            show eduard angry2 at right
            voice audio.eduard_v_omg1
            e "Oh. My. God. STOP! You’re just spraying spit everywhere! Eww, that is DISGUSTING!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro pout2
            show keitaro2_swim at center
            show keitaro_camera2 at center
            show keitaro2 confused3 at center
            voice audio.keitaro_v_surprised6
            k "H-Huh? Why isn’t it filling up?"

            show eduard angry4 at right
            voice audio.eduard_v_annoyed5a
            e "Ugh. You’re so bad at this, I can’t even. "

            show taiga annoyed2 at left
            voice audio.taiga_v_worry1c
            t "I can’t believe you two idiots don’t know how to blow up a freaking float."
            t "You have to squeeze the nozzle to let the air in. Then you just blow it as big as you can."

            show keitaro2 awkward1 at center
            voice audio.keitaro_v_oh4
            k "O-Oh… I was doing it wrong then, hehe…"

            show taiga sigh1 at left
            voice audio.taiga2_v_annoyed1c
            t "You two are helpless. Give me that."

            show taiga3_swim at center
            show taiga normal1 at center
            show keitaro2_swim at left
            show keitaro_camera2 at left
            show keitaro2 awkward1 at left
            with move

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 awkward1
            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro surprised1 at left
            voice audio.keitaro_v_surprised1b
            k "W-Wah! Taiga!"

            show cg_fade
            show fx taiga_sq_eduard1 at fx_pos with dissolve

            voice audio.taiga_v_blowfloat1
            t "Ffffffppp…"

            voice audio.keitaro_v_oh3
            k "Oh, I guess it does sound different from how I was doing it."

            voice audio.eduard_v_surprised1b
            e "*gasp* Taiga, my savior! It’ll be perfect!"

            show fx taiga_sq_eduard2 at fx_pos with dissolve

            voice audio.taiga_v_blowfloat3
            t "Pfffffff…..!"

            voice audio.eduard_v_celebrate10a
            e "Bless, Taiga, you’re an expert at this!"

            voice audio.keitaro_v_amazed2
            k "Oh wow, it’s filling up!"

            voice audio.taiga_v_blowfloat6
            t "Pfffffff…..!"

            show fx taiga_sq_eduard3 at fx_pos with dissolve

            voice audio.eduard_v_laugh2
            e "Looking good so far, Taiga~! Keep it up!"

            voice audio.taiga_v_blowfloat6
            t "Pffff…!"

            voice audio.keitaro_v_thinking2
            k "U-Umm…"

            show fx taiga_sq_eduard4 at fx_pos with dissolve

            voice audio.taiga_v_blowfloat7
            t "Fffffffff!!!"

            voice audio.eduard_v_celebrate1
            e "My gosh! Look at my fabulous flamingo really coming to life thanks to Taiga’s lungs!"

            voice audio.keitaro_v_aah2
            k "A-Aah… Maybe you should slow down a little, Taiga? "

            voice audio.taiga_v_blowfloat4
            t "Ffffffppppppppppp…"

            show fx taiga_sq_eduard5 at fx_pos with dissolve

            voice audio.eduard_v_celebrate9d
            e "Fwah, don’t listen to brunette! Keep on blowing, Taiga~! Make it as bloated as you can~!"

            voice audio.taiga_v_blowfloat7
            t "F-Ffffffppppppppppp…!!"

            voice audio.keitaro_v_surprised1b
            k "Wah! I think that’s enough, Taiga! If you keep going, it’s gonna pop!!"

            show fx taiga_sq_eduard6 at fx_pos with dissolve

            voice audio.taiga2_v_relief2b
            t "Fwahhh! *gasps for air*"

            voice audio.keitaro_v_compassion4
            k "A-Are you okay, Taiga?! "

            voice audio.taiga_v_pant1
            t "Hah… Haa… T-That was nothing…"

            voice audio.keitaro_v_well2
            k "Are you sure? You really look out of breath."

            voice audio.taiga2_v_agree3a
            t "Nah. I’m fine."

            voice audio.eduard_v_celebrate6b
            e "It was all worth it, Taiga~! You can seal it up now!"

            show fx taiga_sq_eduard7 at fx_pos with dissolve

            voice audio.taiga2_v_agree1c
            t "There. That should be good for your dumb photoshoot, Ed!"

            voice audio.eduard_v_agree2b
            e "Yes, it’s perfect, Taiga~! I can’t wait to ride it and get my glam shots!"

            voice audio.eduard_v_celebrate10c
            e "Yasss~ Now I know where I can find a strong pair of lungs on a handsome bod too~"

            voice audio.taiga2_v_impressed3a
            t "Just bring it back later and I’ll blow it up some more. I don’t want you whining if it gets soft."
            scene cg black with fade

            k "{i}(It was nice getting to interact with Taiga and Eduard with no trouble for once.){/i}"
            k "{i}(Plus, seeing Taiga willing to help Eduard even with the silliest of things shows how good of friends they are.){/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play bgsound sfxloop_wavesday loop
            play music coastal_groove loop

            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro normal1 at left
            show taiga3_swim at center
            show taiga normal1 at center
            show eduard_swim at right
            show eduard laugh1 at right
            voice audio.eduard_v_celebrate8a
            e "Slaaayyy~! Look how it fits me perfectly! I’m so fabulous!"

            show taiga playful2 at center
            voice audio.taiga2_v_boastful1a
            t "Heh… He looks kinda lame, doesn’t he?"

            show keitaro talking2 at left
            voice audio.keitaro_v_taiga2
            k "T-Taiga…!"

            show eduard confused3 at right
            voice audio.eduard_v_confused4a
            e "What was that, Taiga?"

            show taiga laugh1 at center
            voice audio.taiga2_v_laugh2a
            t "Nothing, hehe…"

            show eduard talking1 at right
            voice audio.eduard_v_conjunction2c
            e "Alright, then I’m off to take my fabulous dip~! "

            show eduard talking1 at right
            voice audio.eduard_v_goodbye1b
            e "Tootle-loo~~~"

            hide eduard_swim
            hide eduard talking1
            with moveoutright

            play sound splash
            show keitaro_swim at left2
            show keitaro laugh1 at left2
            show keitaro_camera1 at left2
            show taiga3_swim at right2
            show taiga normal1 at right2
            with move

            voice audio.keitaro_v_laugh6
            k "And there he goes. Haha."

            show taiga talking4 at right2
            voice audio.taiga2_v_conjunction3b
            t "Well, at least you got your ‘fun’ photo, right? Eduard in a float was pretty much what you needed."

            show keitaro panic1 at left2
            voice audio.keitaro_v_surprised1b
            k "Ack…!"

            show taiga confused3 at right2
            voice audio.taiga2_v_confused1a
            t "What…?"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro panic1
            show keitaro2_swim at left2
            show keitaro_camera2 at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_worry2b
            k "I-I forgot to take a picture!"

            hide taiga3_swim
            hide taiga confused3
            show taiga_swim at right2
            show taiga talking1 at right2
            voice audio.taiga_v_what8
            t "You what…?!"

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 worry1
            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro worry3 at left2
            voice audio.keitaro_v_apology2
            k "Wah, I’m sorry! I got distracted watching you inflate that float and with Eduard being quirky!"

            show taiga annoyed2 at right2
            voice audio.taiga_v_worry1b
            t "So I blew that big-ass float up for nothing?!"

            show keitaro panic2 at left2
            voice audio.keitaro_v_taiga9
            k "Hngh, I’m really sorry! It looks like Eduard completely forgot about it too…"

            hide taiga_swim
            hide taiga annoyed2
            show taiga3_swim at right2
            show taiga sigh2 at right2
            voice audio.taiga_v_sigh1
            t "*sigh* Why am I surrounded by idiots…?"
            t "What are we supposed to show that scoutmaster for our badge then?"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro panic2
            show keitaro2_swim at left2
            show keitaro_camera2 at left2
            show keitaro2 sad5 at left2
            voice audio.keitaro_v_well2
            k "W-Well… I could go and chase Eduard and-"

            show taiga sigh1 at right2
            voice audio.taiga2_v_annoyed1b
            t "Forget it. You’ll just get your camera wet."
            t "Let’s just walk around and find something else. "

    show keitaro2_swim at center
    show keitaro_camera2 at center
    show keitaro2 normal1 at center
    show taiga3_swim at right
    show taiga normal1 at right
    with move

    show yoshinori_swim at left
    show yoshinori talking2 at left
    with dissolve

    voice audio.yoshinori_v_thereyouare1
    yo "Ah, there you are! I’ve been looking everywhere for you two!"

    hide keitaro2_swim
    hide keitaro_camera2
    hide keitaro2 normal1
    show keitaro_swim at center
    show keitaro_camera1 at center
    show keitaro talking1 at center
    voice audio.keitaro_v_yoshinori2
    k "S-Scoutmaster Yoshi! Did you need us for something?"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction8e
    yo "Oh, well I figured you two would need my help on deciding on an activity!"

    show taiga talking2 at right
    voice audio.taiga2_v_disagree1b
    t "No, we’re fine-"

    show yoshinori confident1 at left
    voice audio.yoshinori_v_compassion2b
    yo "It’s alright, there’s no need to be embarrassed, Taiga! Plenty of the other scouts needed help deciding as well!"
    yo "And since I see you two have paired up, I’ve got just the perfect thing prepared for you to earn your badges!"

    show keitaro surprised1 at center
    voice audio.keitaro_v_surprised7
    k "E-Eh? A special activity for both of us?"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_agree4a
    yo "That’s right! An activity offered exclusively just for the two of you! It comes with a limited-edition badge I made specifically for this task!"

    show keitaro excited2 at center
    voice audio.keitaro_v_excited4a
    k "O-Oh, that sounds cool! But why us, Scoutmaster Yoshi…?"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction8c
    yo "Well, I’ve been watching you both closely since last week, and I’ve determined that you two are the best fit for this activity, based on how you interact!"

    show taiga confused1 at right
    voice audio.taiga_v_whatthe2a
    t "What the… What are you trying to say?"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction4a
    yo "This activity has been specifically designed for the two of you to help strengthen your teamwork and bond as fellow campers with this teamwork badge!"

    show taiga talking2 at right
    voice audio.taiga2_v_disagree2b
    t "Look, I don’t know what you’re trying to pull here, but no thanks."
    t "And like I said, we’re already working on something. "

    show yoshinori confused3 at left
    voice audio.yoshinori_v_worry1b
    yo "Oh? What activity did you two choose?"

    show keitaro talking2 at center
    voice audio.keitaro_v_conjunction2a
    k "We’re actually trying to earn a photography badge together, sir! "

    show yoshinori excited1 at left
    voice audio.yoshinori_v_surprised4a
    yo "What a coincidence! The activity I’ve prepared will also use your camera, Keitaro!"

    show keitaro amazed1 at center
    voice audio.keitaro_v_amazed2
    k "Oh, wow...! How does it work, sir?"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_encourage3
    yo "I’m glad you’re interested, Keitaro!"

    show taiga3_swim at right2
    show taiga talking1 at right2
    with move

    voice audio.taiga2_v_wait1a
    t "Wait… You don’t wanna go along with this, do you?"

    show keitaro talking1 at center
    voice audio.keitaro_v_well1
    k "Well… We haven’t figured out a subject yet anyway. Won’t this make it easier for us?"

    show taiga sigh2 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* Fine… I don’t think Yoshinori’s gonna give us a choice either way."

    show taiga3_swim at right
    show taiga normal1 at right
    with move

    hide yoshinori_swim
    hide yoshinori talking1
    show yoshinori2_swim at left
    show yoshinori2 talking3 at left
    voice audio.yoshinori_v_request1
    yo "For this activity, you’ll both have to work together to earn your badge! If either of you doesn’t participate or quits, the other person won’t succeed!"

    hide yoshinori2_swim
    hide yoshinori2 talking3
    show yoshinori_swim at left
    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction3a
    yo "You’ll have to pass a test created by your scoutmasters, Yuri and Aiden, and then come back to me once you’ve received both of their ‘Scoutmaster Seals of Approval.’"

    show taiga annoyed3 at right
    voice audio.taiga_v_annoyed2b
    t "Tch, sounds like it has nothing to do with the camera… And isn’t this a lot of work for one stupid badge?"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_conjunction8e
    yo "Well, we’re talking about a limited-edition badge after all~!"

    show keitaro confused1 at center
    voice audio.keitaro_v_thinking2
    k "What kind of tests are they going to be, sir?"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_conjunction4a
    yo "That will depend on the scoutmaster! Although I will give you a hint—one will be a test of strength, while the other is a test of knowledge!"
    yo "Once you’ve completed both of these, then you’ll come to me for one final mystery challenge!"

    hide taiga3_swim
    hide taiga annoyed3
    show taiga_swim at right
    show taiga annoyed4 at right
    voice audio.taiga_v_what9
    t "How the hell does this have anything to do with teamwork?! It just sounds like some random game!"
    t "Count me out of this one."

    $ shuffle_menu()
    $ working = False
    menu:
        t "Count me out of this one.{fast}"
        "We have no choice.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot += 1
            show keitaro worry1 at center
            voice audio.keitaro_v_taiga6
            k "You said it yourself a while ago, Taiga. We don’t have any other choice…"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_agree4a
            yo "That’s right! It’s mandatory that you two work on this together!"
            yo "And if either of you opt out, neither of you will earn the badge!"

            hide taiga_swim
            hide taiga annoyed4
            show taiga3_swim at right
            show taiga annoyed2 at right
            voice audio.taiga2_v_annoyed1a
            t "Ugh! Fine, fine! I’ll do these stupid tests!"
        "I'm sure it will be fun.":
            $ working = True
            $ score_taigatop += 1
            show keitaro talking1 at center
            voice audio.keitaro_v_rush3a
            k "Come on, Taiga, it'll be fun! We should at least give it a chance!"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_agree2b
            yo "Yes! I guarantee you'll both enjoy it! "

            hide taiga_swim
            hide taiga annoyed4
            show taiga3_swim at right
            show taiga annoyed2 at right
            voice audio.taiga_v_agree3b
            t "Fine, fine! I'll do the stupid tests!"
        "I wanted us to earn the badge.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro sad1 at center
            voice audio.keitaro_v_aww1
            k "Aww... I wanted to earn the badge with you, Taiga... "

            hide taiga_swim
            hide taiga annoyed4
            show taiga3_swim at right
            show taiga annoyed4 at right
            voice audio.taiga_v_annoyed2b
            t "Tch... You really aren't gonna give up either, are you? "

            show keitaro playful1 at center
            voice audio.keitaro_v_laugh4
            k "Ehehe... I just think it will be fun! "

            show taiga sigh3 at right
            voice audio.taiga_v_sigh1
            t "*sigh* Fine... I'll do the stupid tests with you."
        "I wanted to do this activity with you.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro talking2 at center
            voice audio.keitaro_v_taiga1
            k "I really wanted to do this activity with you, though!"

            hide taiga_swim
            hide taiga annoyed4
            show taiga3_swim at right
            show taiga annoyed4 at right
            voice audio.taiga_v_annoyed2b
            t "Tch... You really aren't gonna give up either, are you? "

            show keitaro playful1 at center
            voice audio.keitaro_v_laugh4
            k "Ehehe... I just think it will be fun! "

            show taiga sigh3 at right
            voice audio.taiga_v_sigh1
            t "*sigh* Fine... I'll do the stupid tests with you."

    show keitaro normal1 at center
    show taiga normal1 at right
    show yoshinori talking1 at left
    voice audio.yoshinori_v_agree6e
    yo "Excellent! Now that I’ve explained the rules, which test would you two like to perform first? "

    $ shuffle_menu()
    $ working = False
    menu:
        yo "Excellent! Now that I’ve explained the rules, which test would you two like to perform first? {fast}"
        "We'll go for the strength test.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 2
            show keitaro talking1 at center
            voice audio.keitaro_v_rush2
            k "We’ll go for the strength test first!"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_impressed5c
            yo "Great choice! Aiden is already expecting you two!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_rush2
            yo "You can go and meet him by the rocky shore!"

            show keitaro excited1 at center
            voice audio.keitaro_v_agree5d
            k "Alright! Thank you, sir!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro excited1
            hide taiga3_swim
            hide taiga normal1
            with dissolve

            show yoshinori confused1 at left
            voice audio.yoshinori_v_thinking1
            yo "Hmm… They seem to be getting along fine…"
            yo "Although Taiga is still a little hostile…"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_whatmatters1
            yo "Either way, I think this activity will be good for the both of them!"

            $ taigakno = False
            $ taigastr = True
            jump day16_taigastr
        "I can't decide.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot += 1
            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro normal1
            show keitaro2_swim at center
            show keitaro2 thinking2 at center
            show keitaro_camera2 at center
            voice audio.keitaro_v_thinking5a
            k "Hmm… I can’t decide…"

            show taiga annoyed2 at right
            voice audio.taiga_v_worry1d
            t "Ugh. Seriously? There’s literally only two choices, how hard is that for you?"

            hide keitaro2_swim
            hide keitaro2 thinking2
            hide keitaro_camera2
            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro surprised2 at center
            voice audio.keitaro_v_surprised8
            k "Ack…! I don’t know which one is better."

            show taiga talking2 at right
            voice audio.taiga2_v_conjunction4a
            t "Does it matter? We’ll do the other after the first one anyway!"

            show keitaro panic1 at center
            voice audio.keitaro_v_aah2
            k "A-Ahh… "

            show taiga sigh3 at right
            voice audio.taiga_v_sigh1
            t "*sigh* Fine. Let’s start with the strength one then."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_impressed5c
            yo "Great choice! Aiden is already expecting you two!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_rush2
            yo "You can go and meet him by the rocky shore!"

            show keitaro excited1 at center
            voice audio.keitaro_v_agree5d
            k "Alright! Thank you, sir!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro excited1
            hide taiga3_swim
            hide taiga sigh3
            with dissolve

            show yoshinori smile1 at left
            voice audio.yoshinori_v_thinking1
            yo "Hmm… They seem to be getting along fine…"
            yo "Although Taiga is still a little hostile…"

            show yoshinori confused1 at left
            voice audio.yoshinori_v_whatmatters1
            yo "Either way, I think this activity will be good for the both of them!"

            $ taigakno = False
            $ taigastr = True
            jump day16_taigastr
        "How about the knowledge test?":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 2
            show keitaro talking1 at center
            voice audio.keitaro_v_idea1
            k "How about we do the knowledge test first?"

            show taiga angry5 at right
            voice audio.taiga_v_apology1a
            t "Yeah, sure. I really don’t care either way."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_impressed5c
            yo "Great choice! Yuri is already expecting you two!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_rush2
            yo "You can go and meet her in the scoutmaster’s tent!"

            show keitaro excited1 at center
            voice audio.keitaro_v_agree5d
            k "Alright! Thank you, sir!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro excited1
            hide taiga3_swim
            hide taiga angry5
            with dissolve

            show yoshinori confused1 at left
            voice audio.yoshinori_v_thinking1
            yo "Hmm… They seem to be getting along fine…"
            yo "Although Taiga is still a little hostile…"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_whatmatters1
            yo "Either way, I think this activity will be good for the both of them!"

            $ taigastr = False
            $ taigakno = True
            jump day16_taigakno
        "Do you wanna choose, Taiga?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop += 1
            show keitaro talking2 at center
            voice audio.keitaro_v_taiga3
            k "Do you wanna choose, Taiga?"

            show taiga talking3 at right
            voice audio.taiga2_v_disagree1b
            t "No, you do it. I really don’t care either way."

            show keitaro confused1 at center
            voice audio.keitaro_v_unsure4b
            k "Hmm… Are you sure? Maybe you’d prefer one over the other."

            show taiga annoyed2 at right
            voice audio.taiga_v_worry1d
            t "Ugh. Seriously? Which part of ‘I don’t care’ did you miss?"

            show keitaro surprised2 at center
            voice audio.keitaro_v_surprised8
            k "Ack…!"

            show taiga talking2 at right
            voice audio.taiga2_v_conjunction4a
            t "And does it even matter? We’ll do the other after the first one anyway."

            show keitaro talking1 at center
            voice audio.keitaro_v_agree5a
            k "A-Ahh, you’re right. I guess let’s go with the knowledge test first."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_impressed5c
            yo "Great choice! Yuri is already expecting you two!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_rush2
            yo "You can go and meet her in the scoutmaster’s tent!"

            show keitaro excited1 at center
            voice audio.keitaro_v_agree5d
            k "Alright! Thank you, sir!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro excited1
            hide taiga3_swim
            hide taiga talking2
            with dissolve

            show yoshinori confused1 at left
            voice audio.yoshinori_v_thinking1
            yo "Hmm… They seem to be getting along fine…"
            yo "Although Taiga is still a little hostile…"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_whatmatters1
            yo "Either way, I think this activity will be good for the both of them!"

            $ taigastr = False
            $ taigakno = True
            jump day16_taigakno

label day16_taigakno:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_tent_scoutmaster_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music coastal_groove loop

    show yuri_swim at left
    show yuri normal1 at left
    show taiga3_swim at center
    show taiga normal2 at center
    show keitaro_swim at right
    show keitaro_camera1 at right
    show keitaro talking1 at right
    voice audio.keitaro_v_greeting2
    k "Hello, Ms. Yuri! We’re here for our teamwork badge activity!"

    show yuri talking1 at left
    voice audio.yuri_v_greeting2
    yu "Oh, hello boys! Yes, Yoshi told me you’d be coming here! "
    yu "Hehe, I have a very special activity planned for the two of you~"

    show taiga annoyed4 at center
    voice audio.taiga_v_response1c
    t "Yeah, yeah. Let’s just get this over with."

    show yuri confident2 at left
    voice audio.yuri_v_insult3
    yu "Now, now, that’s not the right way to start earning this badge!"
    yu "You two should be friendlier with each other if you want to succeed as a couple!"

    hide taiga3_swim
    hide taiga annoyed4
    show taiga_swim_blush1 at center
    show taiga panic2 at center
    voice audio.taiga_v_whatthe4
    t "W-What the hell are you even talking about…?!"

    hide yuri_swim
    hide yuri confident2
    show yuri2_swim at left
    show yuri2 fangirl4 at left
    voice audio.yuri_v_toocute1
    yu "Ahh~ Truly the world of romance is magical. You never know who will end up compatible! The two of you are such an unexpected turn!"

    show taiga awkward2 at center
    yu "It all started with a deep-seated angst, and eventually overcoming each other’s differences! I can’t wait to see how the rest of this story unfolds~!"

    show yuri2 fangirl9 at left
    voice audio.yuri_v_kyaa3
    yu "And to have a role in this is such a privilege! KYAAAA!!!"

    hide taiga_swim_blush1
    hide taiga awkward2
    show taiga2_swim_blush2 at center
    show taiga2 worry3 at center
    voice audio.taiga_v_rush1c
    t "Q-Quit it…!! Are we gonna do this stupid test or what?!"

    hide yuri2_swim
    hide yuri2 fangirl9
    show yuri_swim at left
    show yuri talking2 at left
    voice audio.yuri_v_agree3d1
    yu "Ah yes of course! The first step in getting to know a person better is to learn how to ‘Be in Someone Else’s Shoes’, which is what this exercise is called!"
    yu "And what better way to interpret our theme than to take it literally?"

    show keitaro confused1 at right
    voice audio.keitaro_v_thinking2
    k "Umm… What do we need to do exactly, Ms. Yuri?"

    show yuri talking1 at left
    voice audio.yuri_v_excited2
    yu "Exchange clothes with each other!!!" with vpunch

    show keitaro surprised1 at right
    voice audio.keitaro_v_question5
    k "W-What?!"

    hide taiga2_swim_blush2
    hide taiga2 worry3
    show taiga3_swim at center
    show taiga surprised2 at center
    voice audio.taiga_v_thefuck4
    t "The fuck?!"

    show yuri talking3 at left
    voice audio.yuri_v_conjunction5d2
    yu "Swapping clothes will show you both exactly what it feels like to be in the other’s shoes! Or in this case, swimsuits!"
    yu "Keitaro here will experience the tight, wild side that my dear Taiga over here is displaying!"

    hide yuri_swim
    hide yuri talking3
    show yuri2_swim at left
    show yuri2 fangirl8 at left
    voice audio.yuri_v_kyaa1
    yu "While Taiga will get to feel the cool, calming freedom that cutie Keitaro here has cultivated as his vibe! Kyahhh, it’s just so perfect!"

    hide taiga3_swim
    hide taiga surprised2
    show taiga_swim at center
    show taiga confused3 at center
    voice audio.taiga_v_confused1a
    t "How is this a freaking knowledge test?!"

    show taiga thinking1 at center
    voice audio.taiga2_v_disagree2a
    t "I should have known this was gonna be weird as fuck! I’m outta here!"

    show keitaro talking2 at right
    voice audio.keitaro_v_wait3
    k "W-Wait, Taiga! If we don’t do this, we won’t be able to get our badge!"

    show taiga annoyed2 at center
    voice audio.taiga2_v_denial3a
    t "No fucking way am I doing that for a stupid badge!"

    voice audio.taiga2_v_annoyed1a
    t "Jeez! Can’t we have a normal activity for once?!"

    hide yuri2_swim
    hide yuri2 fangirl8
    show yuri_swim at left
    show yuri talking2 at left
    voice audio.yuri_v_disagree1a
    yu "This is perfectly normal! It’s an activity to build trust with each other!"
    yu "By living in someone else's shoes and trying to look at things from their perspective!"

    show yuri talking1 at left
    voice audio.yuri_v_conjunction5d1
    yu "You and Keitaro are polar opposites, so doing this activity is perfect to bring balance to a pair like you!"

    hide taiga_swim
    hide taiga annoyed2
    show taiga2_swim at center
    show taiga2 annoyed3 at center
    voice audio.taiga_v_annoyed4a
    t "Tch…"

    show keitaro talking1 at right
    voice audio.keitaro_v_compassion9
    k "I-It’s fine, Ms. Yuri. If Taiga doesn’t want to, maybe we can try something else to get your approval…?"

    show yuri talking1 at left
    voice audio.yuri_v_disagree3a2
    yu "No can do! I’m just following instruc— Err… I mean, there’s no other way to do this activity! "

    hide taiga2_swim
    hide taiga2 annoyed3
    show taiga3_swim at center
    show taiga angry2 at center
    voice audio.taiga_v_agree3a
    t "ARGH! FINE! Let’s get this fucking over with!!" with vpunch

    hide yuri_swim
    hide yuri talking1
    show yuri2_swim at left
    show yuri2 fangirl4 at left
    voice audio.yuri_v_kyaa3
    yu "Kyaaa! Then you’ll do it?! "

    hide keitaro_swim
    hide keitaro_camera1
    hide keitaro talking1
    show keitaro2_swim at right
    show keitaro_camera2 at right
    show keitaro_sweat2 at right
    show keitaro2 compassion3 at right
    voice audio.keitaro_v_agree4b
    k "I guess so… "

    hide yuri2_swim
    hide yuri2 fangirl4
    show yuri_swim at left
    show yuri talking1 at left
    voice audio.yuri_v_agree3a3
    yu "Alright! Everything’s settled then! Please get changed now!"

    show yuri talking4 at left
    voice audio.yuri_v_surprised1b
    yu "Oh! And you can leave your camera here with me Keitaro! I’ll keep it safe! "

    show keitaro2_swim at center
    show keitaro2 compassion3 at center
    show keitaro_camera2 at center
    hide keitaro_sweat2
    show taiga3_swim at right
    show taiga angry2 at right
    with move

    hide keitaro2_swim
    hide keitaro2 compassion3
    hide keitaro_camera2
    show keitaro_swim at center
    show keitaro talking1 at center
    with dissolve

    voice audio.keitaro_v_agree5a
    k "H-Here, Ms. Yuri."

    show yuri fangirl8 at left
    voice audio.yuri_v_scheming2
    yu "I’ll be waiting outside~! Have fuuunnnnn~"

    hide yuri_swim
    hide yuri fangirl8
    with dissolve

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show taiga3_swim at right2
    show taiga annoyed4 at right2
    with move

    voice audio.taiga2_v_annoyed1a
    t "Ughhh…. I’m surrounded by perverted idiots…."

    show keitaro talking1 at left2
    voice audio.keitaro_v_compassion9
    k "It’s okay, Taiga. Think of it this way, when we finally earn the badge, we’re the only ones who’ll have it!"
    k "So technically, we’ll be better than everybody else."

    show taiga playful2 at right2
    voice audio.taiga_v_heh1
    t "PFFT!"
    t "Since when did you start thinking like that, huh?"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ahh.. err… well, I just thought you would say that. Hehe…"

    show taiga annoyed4 at right2
    voice audio.taiga_v_response1b
    t "W-Whatever… Let’s just go change."
    t "Give me your shorts and goggles."

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised6
    k "R-Right now?"

    show taiga talking2 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah. Do you want that badge or not? "

    hide keitaro2_swim
    hide keitaro2 confused3
    show keitaro_swim at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5a
    k "A-Ahh… Okay, okay…!"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_naked at left2
    show keitaro2 awkward1 at left2
    with dissolve

    k "H-Here you go, Taiga…"

    show keitaro2_naked at right2
    show keitaro2 awkward1 at right2
    with move

    show keitaro2_naked at left2
    show keitaro2 awkward1 at left2
    with move

    hide taiga3_swim
    hide taiga talking2
    show taiga3_naked at right2
    show taiga shy1 at right2
    with dissolve

    hide keitaro2_naked
    hide keitaro2 smile1
    show keitaro_naked_blush1 at left2
    show keitaro shy1 at left2
    k "...!"
    k "{i}(He really doesn’t mind being naked in front of me…){/i}"
    k "{i}(I don’t know when I’ll get used to this…){/i}"

    show taiga3_naked at left2
    show taiga talking2 at left2
    with move

    show taiga3_naked at right2
    show taiga talking2 at right2
    with move

    voice audio.taiga2_v_here1a
    t "Here’s mine."

    hide taiga3_naked
    hide taiga talking2
    show taiga_naked at right2
    show taiga talking1 at right2
    voice audio.taiga2_v_hey1e
    t "Don’t rip it, alright?! I paid good money for that."

    hide keitaro_naked_blush1
    hide keitaro surprised3
    show keitaro2_naked_blush1 at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_okay1
    k "O-Okay…!"
    k "{i}(I’m trying so hard not to look down there…){/i}"
    k "{i}(This is so frustrating…! If I try and peek, I know he’ll catch me!){/i}"

    hide taiga_naked
    hide taiga talking2
    show taiga3_naked at right2
    show taiga talking3 at right2
    voice audio.taiga_v_nowwhat2a
    t "So? Are we gonna do this or what?"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah, right..! I’ll take this corner over here…!"

    show keitaro2_naked_blush1 at left
    show keitaro2 normal2 at left
    with move

    show taiga sigh2 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* This is stupid…."

    show taiga3_naked at right
    show taiga normal1 at right
    with move

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    if taigakno == True:

        show keitaro2 worry1 at left
        k "...!"

        play music opposites_attract loop
        show cg_fade at truecenter
        show fx taiga5_1 at fx_pos with dissolve
        k "{i}(I-I’m holding… Taiga’s swimsuit…){/i}"
        k "{i}(This is the same one that he had on this morning when he-){/i}"

        voice audio.keitaro_vst4a_line1
        k "*gulp*"
        k "{i}(It doesn’t help that he’s been wearing it all day too…){/i}"
        k "{i}(I don’t know what’s more distracting, that I’m supposed to wear this or that he’s naked right behind me.){/i}"
        k "{i}(Maybe I should…){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(Maybe I should…){/i}{fast}"
            "Change immediately.":
                $ working = True
                $ score_taigabot -= 1
                show fx taiga5_2a at fx_pos with dissolve
                k "{i}(…I should just get changed.){/i}"
                k "{i}(Taiga will get so mad at me if he catches me fooling around with his underwear.){/i}"

                show fx taiga5_3a at fx_pos with dissolve
                voice audio.taiga_vst4a_line1
                t "Hey, I’m done over here. Let’s go?"
            "Do nothing.":
                $ working = True
                $ score_taigatop -= 1
                voice audio.keitaro_vst4a_line2b
                k "*sigh*"
                k "{i}(What was I thinking?){/i}"
                k "{i}(I shouldn’t try anything funny or Taiga will think I’m a creep…){/i}"

                show fx taiga5_3a at fx_pos with dissolve
                voice audio.taiga_vst4a_line1
                t "Hey, I’m done over here. Let’s go?"
            "Sniff his underwear.":
                $ working = True
                $ score_taigabot += 2
                show fx taiga5_2c at fx_pos with dissolve
                voice audio.keitaro_vst4a_line2c
                k "*sniffffffff*"

                show fx taiga5_3c at fx_pos with dissolve
                k "{i}(Oh my goddd… Taiga smells so manly…){/i}"
                k "{i}(This is probably the creepiest thing I’ve ever done, but it’s so worth it…){/i}"

                show fx taiga5_4c at fx_pos with dissolve
                voice audio.taiga_vst4a_line1
                t "Hey, I’m done over here. Let’s go?"
            "Peek at Taiga.":
                $ working = True
                $ score_taigatop += 1
                show fx taiga5_2d at fx_pos with dissolve
                voice audio.keitaro_vst4a_line2d
                k "...!"
                k "{i}(Oh my god… His back looks so sexy…){/i}"
                k "{i}(This is definitely a much clearer view than from last night…!){/i}"

                show fx taiga5_3d at fx_pos with dissolve
                k "{i}(Hngh! Now his butt is pointing right at me!){/i}"
                k "{i}(I’ve never touched it before… I wonder how it would feel against my-){/i}"

                show fx taiga5_4d at fx_pos with dissolve
                voice audio.taiga_vst4a_line1
                t "Hey, I’m done over here. Let’s go?"

        show fx taiga5_4a at fx_pos with dissolve
        voice audio.keitaro_vst4a_line3
        k "A-Ah! I’m getting dressed too! Hold on!"

        voice audio.taiga_vst4a_line2
        t "Hurry up, you dummy!"

        voice audio.keitaro_vst4a_line4
        k "R-Right…!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_scoutmaster_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music coastal_groove loop

    show yuri_swim at center
    show yuri talking4 at center
    voice audio.yuri_v_agree3b2
    yu "Alright, come on out, boys~ Don’t keep me waiting!"

    show taiga2_swim2 at right
    show taiga2 angry4 at right
    with dissolve

    t "..."

    hide yuri_swim
    hide yuri talking4
    show yuri2_swim at center
    show yuri2 fangirl1 at center
    voice audio.yuri_v_sad2b
    yu "Aww, Taiga, my dear! You look so cute in those shorts~ It’s almost like you’ve transformed into Keitaro!"
    yu "His innocent and playful charm is quite the contrast against your lean, chiseled, and sturdy body!"

    show yuri2 fangirl4 at center
    voice audio.yuri_v_keitaro4
    yu "And speaking of Keitaro… Don’t keep us waiting!"

    voice audio.keitaro_v_agree5c
    k "A-Alright…"
    k "T-Taiga… How do you breathe in this swimsuit? It’s so tight…"

    show keitaro_swim3 at left
    show keitaro worry2 at left
    with dissolve

    hide taiga2_swim2
    hide taiga2 angry4
    show taiga3_swim2 at right
    show taiga shy1 at right
    show yuri2 fangirl10 at center
    voice audio.yuri_v_kyaa3
    yu "KYAAAAA! WHAT A SIGHT!! LOOK AT HOW THAT TINY SWIMSUIT ACCENTUATES YOUR SLENDER FRAME!"
    yu "YOU ARE OOZING WITH CONFIDENCE AND POWER—JUST LIKE TAIGA!!"

    hide taiga3_swim2
    hide taiga shy1
    show taiga2_swim2_blush1 at right
    show taiga2 shy5 at right
    t "..."
    k "{i}(This is embarrassing… But Taiga keeps glancing at me, especially towards my crotch…){/i}"
    k "{i}(I guess seeing me like this has him more interested after this morning…){/i}"

    hide yuri2_swim
    hide yuri2 fangirl10
    show yuri_swim at center
    show yuri talking1 at center
    voice audio.yuri_v_impressed3b
    yu "Now you two know how it feels to be INSIDE one another~!"
    yu "Keitaro feels the tightness of Taiga wrapped around him, while Taiga feels Keitaro brushing up against him with the breeze!"

    show yuri laugh1 at center
    voice audio.yuri_v_excited3
    yu "It’s the perfect metaphor for teamwork! The true essence of this knowledge test!"

    hide taiga2_swim2_blush1
    hide taiga2 shy5
    show taiga3_swim2 at right
    show taiga sigh2 at right
    voice audio.taiga_v_sigh3
    t "I knew this was just gonna be a creep show... Why did I agree to this…?"

    show yuri laugh2 at center
    voice audio.yuri_v_laugh1c4
    yu "We should cherish this memory forever, and you can look back at how well you two cooperated today!"

    show yuri compassion1 at center
    voice audio.yuri_v_compassion1a
    yu "And on that note, let us commemorate this momentous day of your youthful lives with-"

    play sound camerashot
    hide taiga3_swim2
    hide taiga sigh2
    show taiga_swim2 at right
    show taiga surprised1 at right
    voice audio.taiga_v_surprised4c
    t "G-GAH..!! Did you just-!" with flash

    show yuri talking1 at center
    voice audio.yuri_v_agree3a1
    yu "I hereby award you two with the ‘Scoutmaster Seal of Approval’! Just show this to Yoshi as proof that you passed my test~!"

    show yuri_swim at left
    show yuri talking2 at left
    with move

    show yuri_swim at center
    show yuri talking2 at center
    with move

    voice audio.yuri_v_keitaro12d
    yu "Here you go, Keitaro, dear~! And your camera too!"

    show keitaro compassion2 at left
    voice audio.keitaro_v_gratitude3b
    k "T-Thanks, Ms. Yuri… I guess…"

    show taiga_swim2 at center
    show taiga angry3 at center
    show yuri_swim at right
    show yuri surprised1 at right
    with move

    voice audio.taiga_v_angry3a
    t "G-Give me that…! I’m not letting anyone else see that picture! I’m gonna tear it to pieces!"

    show keitaro worry3 at left
    voice audio.keitaro_v_taiga9
    k "Wah! No, Taiga! We won’t get our badge without it!"

    show keitaro compassion1 at left
    k "A-And besides… we kinda look good in this shot, don’t we?"

    show taiga annoyed2 at center
    voice audio.taiga_v_worry1c
    t "Kkh! Don’t tell me you’re into this too?!"

    hide keitaro_swim3
    hide keitaro compassion1
    show keitaro2_swim3 at left
    show keitaro2 compassion2 at left
    voice audio.keitaro_v_laugh4
    k "Ahehe…"

    if taigastr == True:
        show yuri talking2 at right
        voice audio.yuri_v_conjunction5d1
        yu "Well, isn’t this the perfect conclusion of today’s activities?"

        show yuri compassion3 at right
        voice audio.yuri_v_celebrate1
        yu "You’re now ready for Yoshi’s final ‘mystery challenge.’ You can even complete it in each other’s suits if you want!"

        hide taiga_swim2
        hide taiga annoyed2
        show taiga3_swim2 at center
        show taiga angry2 at center
        voice audio.taiga2_v_denial3c
        t "No way! These shorts are too baggy for me, it makes me uncomfortable."

        show keitaro2 worry1 at left
        voice audio.keitaro_v_conjunction2c
        k "Actually, this is way too tight for me… I can barely breathe…"

        show yuri talking2 at right
        voice audio.yuri_v_compassion3a
        yu "Hihihi~ It’s alright! You can swap back into your clothes… "

        hide yuri_swim
        hide yuri talking2
        show yuri2_swim at right
        show yuri2 fangirl7 at right
        yu "…Together… Alone!!! "

        hide keitaro2_swim3
        hide keitaro2 worry1
        show keitaro_swim3 at left
        show keitaro panic1 at left
        voice audio.keitaro_v_aah2
        k "A-Aah… I guess we’ll go ahead now, Ms. Yuri."

        show yuri2 fangirl4 at right
        voice audio.yuri_v_scheming1
        yu "Goodbye, boys~! Thank you for providing me new material for my fanfiction~!"

        jump day16_taigabadge
    else:
        show yuri talking2 at right
        voice audio.yuri_v_conjunction5d1
        yu "Now that you two have passed the first test, you will have to take on the next challenge from Aiden!"

        show yuri compassion4 at right
        voice audio.yuri_v_celebrate1
        yu "You’re now ready for the strength test! You can even complete it in each other’s suits if you want!"

        hide taiga_swim2
        hide taiga annoyed2
        show taiga3_swim2 at center
        show taiga angry2 at center
        voice audio.taiga2_v_denial3c
        t "No way! These shorts are too baggy for me, it makes me uncomfortable."

        show keitaro2 worry1 at left
        voice audio.keitaro_v_conjunction2c
        k "Actually, this is way too tight for me… I can barely breathe…"

        show yuri talking2 at right
        voice audio.yuri_v_compassion3a
        yu "Hihihi~ It’s alright! You can swap back into your clothes… "

        hide yuri_swim
        hide yuri talking2
        show yuri2_swim at right
        show yuri2 fangirl7 at right
        yu "…Together… Alone!!! "

        hide keitaro2_swim3
        hide keitaro2 worry1
        show keitaro_swim3 at left
        show keitaro panic1 at left
        voice audio.keitaro_v_aah2
        k "A-Aah… I guess we’ll go ahead now, Ms. Yuri."

        show yuri2 fangirl4 at right
        voice audio.yuri_v_scheming1
        yu "Goodbye, boys~! Thank you for providing me new material for my fanfiction~!"

        jump day16_taigastr

label day16_taigastr:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach4_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music coastal_groove loop

    show aiden2_swim at left
    show aiden2 talking1 at left
    show taiga3_swim at center
    show taiga normal2 at center
    show keitaro_swim at right
    show keitaro_camera1 at right
    show keitaro normal1 at right
    voice audio.aiden_v_impressed3a
    a "Oho, look what we have here~! Yoshi told me you two would be coming by!"

    show keitaro talking1 at right
    voice audio.keitaro_v_greeting2
    k "Hello, Sir Aiden! We’re here for the teamwork badge activity!"

    show aiden2 talking3 at left
    voice audio.aiden_v_agree6c
    a "Yup, that’s my job! I’m going to be testing your physical endurance with some group exercises!"

    show taiga confused1 at center
    voice audio.taiga2_v_confused1a
    t "Exercises…? "

    show aiden2 talking1 at left
    voice audio.aiden_v_agree1a
    a "Yep! It’s a strength test after all! "

    show taiga confused2 at center
    voice audio.taiga2_v_thinking2c
    t "So why are doing it here by the rocks then?"

    hide aiden2_swim
    hide aiden2 talking1
    show aiden_swim at left
    show aiden talking2 at left
    voice audio.aiden_v_conjunction5a
    a "It’s the perfect ambience to represent the toughness of your physical prowess! …At least that’s what Yoshi said to tell you, haha!"

    show taiga annoyed4 at center
    voice audio.taiga2_v_swear1a
    t "I swear these activities are getting weirder and weirder each year. "

    show aiden laugh2 at left
    voice audio.aiden_v_laugh2
    a "Hehehe! You’ll thank me later for your gains after this session, though!"
    a "Everybody loves a man with a healthy body after all~"

    hide aiden_swim
    hide aiden laugh2
    show aiden2_swim at left
    show aiden2 playful4 at left
    voice audio.aiden_v_scheming2
    a "You never know, maybe you wanna impress someone with a sexy body~"

    hide taiga3_swim
    hide taiga annoyed4
    show taiga2_swim at center
    show taiga2 confused6 at center
    voice audio.taiga_v_what9
    t "W-What?! W-Why would I want something like that?!"

    voice audio.taiga2_v_annoyed1e
    t "Ugh… This circus camp is full of perverts and weirdos…"

    hide aiden2_swim
    hide aiden2 playful4
    show aiden_swim at left
    show aiden talking1 at left
    voice audio.aiden_v_conjunction1b
    a "Anyway! Since you guys are a pair, we’ll be focusing on group workouts! "
    a "They’ll require coordination from both of you! Exercises such as sit-ups, wheelbarrow push-ups, partner pistol squats, and more!"

    show aiden playful4 at left
    voice audio.aiden_v_point1c
    a "We’ll start with the three of those! I expect you two to spot each other through all the sets!"
    a "This is a teamwork activity after all!"

    show taiga2 awkward4 at center
    t "..."

    show keitaro confused3 at right
    voice audio.keitaro_v_aiden6
    k "W-Which one should we do first, sir?"

    show aiden thinking1 at left
    voice audio.aiden_v_thinking1
    a "Hmm… Let’s start with the sit-ups! They’re the simplest! "

    show aiden talking1 at left
    voice audio.aiden_v_needtodo2
    a "All you need to do is hold your partner’s ankles still while they do their reps and keep count of their total!"
    a "The two of you should make sure to complete at least fifty each! No time limit!"

    show keitaro surprised1 at right
    voice audio.keitaro_v_question5
    k "F-Fifty?!"

    hide taiga2_swim
    hide taiga2 awkward4
    show taiga3_swim at center
    show taiga confident1 at center
    voice audio.taiga_v_annoyed3c
    t "Hmph. That’s child’s play."

    show aiden talking1 at left
    voice audio.aiden_v_agree3b
    a "Why don’t you go first then? Keitaro can hold you in place!"

    hide taiga3_swim
    hide taiga confident1
    show taiga2_swim at center
    show taiga2 confused1 at center
    voice audio.taiga_v_confused3a
    t "What… W-Why me?"

    show aiden talking4 at left
    voice audio.aiden_v_conjunction2a
    a "Well, you did say you were gonna have an easy time with this one. And I agree, considering your build! "

    show aiden laugh1 at left
    voice audio.aiden_v_laugh1
    a "Think of it as a way to show Keitaro the proper way of doing it too, haha!"

    hide taiga2_swim
    hide taiga2 confused1
    show taiga3_swim at center
    show taiga sigh1 at center
    voice audio.taiga_v_sigh4
    t "*sigh* Fine, I guess…"

    show aiden grin1 at left
    voice audio.aiden_v_playful1
    a "Make sure you flex hard, alright?"
    a "And Keitaro, make sure to pay special attention to how he moves his body!"

    show aiden talking1 at left
    voice audio.aiden_v_encourage3
    a "Remember our keyword here, ‘SPOT!’"

    show keitaro talking1 at right
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir…!"

    voice audio.aiden_v_confident2
    a "And I’ll be taking your camera for a while, okay?"

    show aiden_swim at right
    show aiden talking1 at right
    with move

    hide keitaro_camera1
    with dissolve

    show aiden_swim at left
    show aiden talking2 at left
    with move

    voice audio.aiden_v_rush3c
    a "Now come on you two, get close!"

    show keitaro_swim at right2
    show keitaro awkward1 at right2
    show taiga3_swim at right4
    show taiga shy1 at right4
    with move

    hide aiden_swim
    hide aiden talking2
    show aiden2_swim at left
    show aiden2 grin1 at left
    voice audio.aiden_v_gottawork2
    a "Great! Now let’s get to work!"

    if taigastr == True:
        show cg_fade at truecenter
        show fx taiga4_1 at fx_pos with dissolve
        voice audio.taiga_vst4b_line1
        t "Better grab tight, or else I’ll kick your face!"

        voice audio.keitaro_vst4b_line1
        k "R-Right…!"

        voice audio.keitaro_vst4b_line2
        k "*gulp*"
        k "{i}(Wah… What’s with this angle…?){/i}"

        voice audio.aiden_v_agree3b
        a "Alright, Keitaro! Now hold that position and keep count!"

        voice audio.keitaro_vst4b_line3
        k "Y-Yes, sir!"

        voice audio.aiden_v_ready1a
        a "Ready…"

        voice audio.aiden_v_go1
        a "…Go!"

        show fx taiga4_2 at fx_pos
        voice audio.taiga_vst4b_line2
        t "Ergh!"

        show fx taiga4_3 at fx_pos
        voice audio.taiga_vst4b_line3
        t "Whew…!"
        k "{i}(Wow… When Taiga is working out like this, the way his abs flex is really hot…){/i}"
        k "{i}(The view here is the best I could ask for too…){/i}"
        k "{i}(Plus, his grunting is really hot…){/i}"

        show fx taiga4_2 at fx_pos
        voice audio.taiga_vst4b_line4
        t "E-Ergh…!"

        show fx taiga4_4 at fx_pos
        voice audio.taiga_vst4b_line5
        t "Haaaa…!"
        k "{i}(Ah it looks like he’s struggling a little…! Am I doing something wrong? Maybe I should-){/i}"

        $ shuffle_menu()
        $ working = False
        menu:
            k "{i}(Ah it looks like he’s struggling a little…! Am I doing something wrong? Maybe I should-){/i}{fast}"
            "Keep watching.":
                $ working = True
                $ score_taigatop -= 1
                show fx taiga4_5a at fx_pos
                voice audio.taiga_vst4b_line6a
                t "Grhh!!"
                k "{i}(Taiga is really working up a sweat…){/i}"
                k "{i}(I can see the little droplets pooling around his abs…){/i}"
                k "{i}(They’re sliding down towards his…){/i}"
            "Ease him with a compliment.":
                $ working = True
                $ score_taigabot -= 1
                show fx taiga4_5b at fx_pos
                voice audio.keitaro_vst4b_line4b
                k "Y-You’re doing good so far, Taiga…!"

                voice audio.taiga_vst4b_line6b
                t "You don’t need to tell me that, you dummy…!"

                show fx taiga4_5a at fx_pos
                k "{i}(Taiga is really working up a sweat…){/i}"
                k "{i}(I can see the little droplets pooling around his abs…){/i}"
                k "{i}(They’re sliding down towards his…){/i}"
            "Push his legs closer.":
                $ working = True
                $ score_taigabot +=1
                show fx taiga4_5c at fx_pos
                voice audio.taiga_vst4b_line6c
                t "K-KKHH!!!"

                show fx taiga4_6c at fx_pos
                voice audio.taiga_vst4b_line7c
                t "Dumbass, that fucking hurts!"

                voice audio.keitaro_vst4b_line4c
                k "W-Wah! I’m sorry, Taiga!!"

                voice audio.keitaro_vst4b_line5c
                k "I thought it would help…!"

                voice audio.taiga_vst4b_line8c
                t "How is crushing my balls any fucking help, you idiot?!"

                show fx taiga4_7 at fx_pos
                voice audio.keitaro_vst4b_line6c
                k "T-There…. Better?"

                voice audio.taiga_vst4b_line9c
                t "Hah… It was fine in the first place, you dummy!"
                k "{i}(Oh my god… I can’t unsee that… The way his balls were squished between his thighs…){/i}"
            "Spread Taiga's legs.":
                $ working = True
                $ score_taigatop += 2
                show fx taiga4_5d at fx_pos
                voice audio.taiga_vst4b_line6c
                t "G-GAAHH!!!"

                show fx taiga4_6d at fx_pos
                voice audio.taiga_vst4b_line7d
                t "What the fuck did you do that for?!"

                voice audio.keitaro_vst4b_line4c
                k "W-Wah! I’m sorry, Taiga!!"

                voice audio.keitaro_vst4b_line5c
                k "I thought it would help…!"

                voice audio.taiga_vst4b_line8d
                t "How is splitting me in half any fucking help, you idiot?!"

                show fx taiga4_7 at fx_pos
                voice audio.keitaro_vst4b_line6c
                k "T-There…. Better?"

                voice audio.taiga_vst4b_line9c
                t "Hah… It was fine in the first place, you dummy!"
                k "{i}(Oh my god… I can’t unsee that… The way his balls bulged in his swimsuit… I felt like if I spread him wider, they would’ve popped out…){/i}"

        k "{i}(Ahh… This is really bad… I’m thinking about all kinds of weird things when I’m supposed to be focused on the activity…){/i}"

        show fx taiga4_8 at fx_pos
        voice audio.taiga_vst4b_line10
        t "HEY!"

        voice audio.keitaro_vst4b_line7
        k "W-Wah…! What is it, Taiga?"

        voice audio.taiga_vst4b_line11
        t "Are you even keeping count?! Why the hell are you spacing out again?!"

        voice audio.aiden_v_scheming1
        a "Hehehe~ Looks like Keitaro was busy ‘spotting’ something else, eh?"

        voice audio.keitaro_vst4b_line8
        k "I-I was keeping count…! I swear! "

        show fx taiga4_9 at fx_pos
        voice audio.taiga_vst4b_line12
        t "Just… *huff* do it right, you dumbass! *huff* *huff* I-I’m not doing this for you to *huff* drool all over me!"

        voice audio.keitaro_vst4b_line9
        k "K-Keep going…! You’re almost there!"

        voice audio.keitaro_vst4b_line10
        k "A-Ack…! That s-sounded weird, I’m sorry!"

        show fx taiga4_10 at fx_pos
        voice audio.taiga_vst4b_line13
        t "Grr… I swear, you *huff* b-better not be thinking anything dirty!"

        voice audio.keitaro_vst4b_line11
        k "Forty-eight… Forty-nine… FIFTY!"

        hide cg_fade
        hide fx taiga4_10
        with dissolve

        hide keitaro_swim
        hide keitaro awkward1
        show keitaro2_swim_blush2 at right2
        show keitaro2 awkward2 at right2
        hide taiga3_swim
        hide taiga shy1
        show taiga2_swim_blush2 at right4
        show taiga2 shy7 at right4
        show taiga_sweat2 at right4
        show aiden2 talking1 at left
        voice audio.aiden_v_compliment1c
        a "Good work, Taiga!"
        a "Now it’s your turn, Keitaro! You think you can keep up?"

        show aiden2 confused3 at left
        voice audio.aiden_v_compassion4c
        a "Wait, are you two okay? "

        show keitaro2 worry2 at right2
        voice audio.keitaro_v_aah2
        k "A-Ahh… yeah, I am, sir."

        hide aiden2_swim
        hide aiden2 confused3
        show aiden_swim at left
        show aiden confused1 at left
        voice audio.aiden_v_suspicious1
        a "How do you both look so red?!"

        show taiga2 shy4 at right4
        voice audio.taiga_v_i3
        t "I-It’s just the heat… "

        show aiden talking2 at left
        voice audio.aiden_v_conjunction2b
        a "Well, you two need to get hydrated before the next exercise! Here, drink some water!"

        scene cg black with fade
        k "{i}After a short break, Sir Aiden made sure that I finished all of my sit-ups successfully, and then we moved on to the next exercise…{/i}"
        k "{i}Every exercise kept putting Taiga and I in compromising positions, and I couldn’t help but stare at him… I think I even saw him stare back!{/i}"
        k "{i}We were both so distracted by each other and the activity that the awkward air I was worried about never even came up.{/i}"

        $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        $ renpy.pause (2.0, hard=True)
        k "{i}Eventually, we had finished all of the exercises of Sir Aiden’s strength test.{/i}"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach4_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music coastal_groove loop

    show aiden2_swim at left
    show aiden2 normal1 at left
    show taiga2_swim at center
    show taiga2 tired1 at center
    show taiga_sweat2 at center
    show keitaro2_swim at right
    show keitaro_sweat2 at right
    show keitaro2 tired2 at right
    voice audio.keitaro_v_pant1c
    voice audio.taiga_v_pant1
    kta "*heavy breathing*"

    show aiden2 amazed1 at left
    voice audio.aiden_v_compliment1c
    a "Great workout, you two! Your teamwork was totally spot on!"

    hide keitaro2_swim
    hide keitaro_sweat2
    hide keitaro2 tired2
    show keitaro_swim at right
    show keitaro talking2 at right
    voice audio.keitaro_v_doubt1
    k "*huff* R-Really? Does this mean we passed the test?"

    show aiden2 talking1 at left
    voice audio.aiden_v_agree6a
    a "Of course! You two wouldn’t be out of breath like this if you hadn’t worked together!"
    a "Those exercises make sure that your partner does his share of the work too!"

    show keitaro laugh1 at right
    voice audio.keitaro_v_laugh6
    k "Haha! You’re really fit, Taiga – if it wasn’t for you, there’s no way I could have finished all of those!"

    hide taiga2_swim
    hide taiga2 tired1
    hide taiga_sweat2
    show taiga3_swim at center
    show taiga talking4 at center
    voice audio.taiga_v_meh2
    t "Nah, you weren’t too bad. For a wimp…"

    hide aiden2_swim
    hide aiden2 talking1
    show aiden_swim at left
    show aiden talking2 at left
    voice audio.aiden_v_surprised2b
    a "Oh, before we all forget, I was told to give you two this ‘Scoutmaster Seal of Approval’!"

    show aiden_swim at right
    show aiden talking2 at right
    with move

    show aiden_swim at left
    show aiden talking1 at left
    with move

    show keitaro_camera1 at right
    with dissolve

    voice audio.aiden_v_offer1c
    a "Here ya go~!"

    hide keitaro_swim
    hide keitaro laugh1
    hide keitaro_camera1
    show keitaro2_swim at right
    show keitaro2 confused1 at right
    show keitaro_camera2 at right
    voice audio.keitaro_v_oh3
    k "O-Oh…! This is…"

    hide aiden_swim
    hide aiden talking1
    show aiden2_swim at left
    show aiden2 laugh2 at left
    voice audio.aiden_v_laugh1
    a "Haha! That’s a picture of you two doing a workout!"

    hide taiga3_swim
    hide taiga talking4
    show taiga_swim at center
    show taiga surprised1 at center
    voice audio.taiga_v_what13
    t "W-What?! When did you-"

    show aiden2 confident5 at left
    voice audio.aiden_v_satisfied1
    a "Neat, right~? With you two covered in sweat, you can really see the curves and edges of your muscles!"

    show taiga annoyed2 at center
    voice audio.taiga_v_surprised4c
    t "Gah...! Stop embarrassing us already!"

    hide aiden2_swim
    hide aiden2 confident5
    show aiden_swim at left
    show aiden talking1 at left
    voice audio.aiden_v_needtodo1
    a "Make sure to show this to Yoshi as proof of your hard work!"

    hide keitaro2_swim
    hide keitaro2 confused1
    hide keitaro_camera2
    show keitaro_swim at right
    show keitaro_camera1 at right
    show keitaro talking1 at right
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! Thank you again!"

    if taigakno == True:
        hide aiden_swim
        hide aiden talking1
        show aiden2_swim at left
        show aiden2 amazed1 at left
        voice audio.aiden_v_celebrate3a
        a "Congrats again, buddies!"
        a "Now that you’ve passed both tests, you can head back to Yoshi!"

        hide aiden2_swim
        hide aiden2 amazed1
        show aiden_swim at left
        show aiden playful6 at left
        voice audio.aiden_v_scheming2
        a "You just have his ‘mystery challenge’ left and then you’ll get the badge!"

        show keitaro talking2 at right
        voice audio.keitaro_v_rush2
        k "Alright! Let’s go, Taiga!"

        hide taiga_swim
        hide taiga annoyed2
        show taiga3_swim at center
        show taiga sigh1 at center
        voice audio.taiga2_v_agree2c
        t "Sure…"

        jump day16_taigabadge
    else:
        show aiden talking1 at left
        voice audio.aiden_v_encourage2
        a "You’ve beaten my test, but you still have one more to go! "

        hide aiden_swim
        hide aiden talking1
        show aiden2_swim at left
        show aiden2 playful6 at left
        voice audio.aiden_v_scheming2
        a "You guys can meet up with Yuri in her tent now! She has a special activity planned for you both, hehe~"

        show keitaro talking2 at right
        voice audio.keitaro_v_rush2
        k "Alright! Let’s go, Taiga!"

        hide taiga_swim
        hide taiga annoyed2
        show taiga3_swim at center
        show taiga sigh1 at center
        voice audio.taiga2_v_agree2c
        t "Sure…"

        jump day16_taigakno

label day16_taigabadge:
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_platform_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesday loop
    play music beachside_day loop

    show keitaro_swim at left
    show keitaro_camera1 at left
    show keitaro normal1 at left
    show taiga3_swim at center
    show taiga normal2 at center
    show yoshinori_swim at right
    show yoshinori talking2 at right
    voice audio.yoshinori_v_surprised4a
    yo "Oh, you two are back! How’s the challenge going?"

    show keitaro talking1 at left
    voice audio.keitaro_v_yessir1a
    k "We just finished the tests, sir!"

    show taiga talking2 at center
    voice audio.taiga2_v_here1c
    t "Here are your ‘seals of approval.’ Now give us the badge."

    show yoshinori amazed1 at right
    voice audio.yoshinori_v_amazed3
    yo "Wow! You two actually did it…!"

    show taiga confused3 at center
    voice audio.taiga_v_question2c
    t "Why do you look so surprised? Did you think we would fuck it up?"

    hide yoshinori_swim
    hide yoshinori amazed1
    show yoshinori2_swim at right
    show yoshinori2 talking2 at right
    voice audio.yoshinori_v_disagree1
    yo "Nonsense! I knew you two could pull it off from the start! Especially with Keitaro here being your partner!"

    show taiga talking1 at center
    voice audio.taiga_v_confused3b
    t "What…?"

    hide yoshinori2_swim
    hide yoshinori2 talking2
    show yoshinori_swim at right
    show yoshinori laugh1 at right
    voice audio.yoshinori_v_laugh1
    yo "I assume everything went well during the activity! I was worried Taiga’s temper here would get the best of him. You know how he can get really hostile sometimes!"

    show keitaro talking2 at left
    voice audio.keitaro_v_conjunction2c
    k "A-Actually…. everything went smoothly, sir!"

    show yoshinori talking3 at right
    voice audio.yoshinori_v_compassion1a
    yo "Are you sure? You know you two can always confide in me if you ever have conflicts or concerns with each other!"

    show keitaro talking1 at left
    voice audio.keitaro_v_compassion9
    k "R-Really, Scoutmaster Yoshi…! Taiga and I had a lot of fun today! There’s nothing you should worry about!"

    show yoshinori amazed1 at right
    voice audio.yoshinori_v_impressed4
    yo "That’s very reassuring to hear! I know you two had a rough start at the beginning of the summer, so I’m proud of Taiga here for taking the first step towards friendship! "

    show yoshinori laugh2 at right
    voice audio.yoshinori_v_laugh3
    yo "I’m glad I could push you along the way myself, haha!"

    show taiga annoyed1 at center
    voice audio.taiga_v_annoyed2b
    t "Tch…"

    show keitaro sad1 at left
    k "{i}(Taiga’s getting more and more upset with everything Scoutmaster Yoshi says…){/i}"

    show keitaro talking2 at left
    voice audio.keitaro_v_yoshinori1
    k "Scoutmaster Yoshi, is it time for the mystery challenge yet? You told us it’ll be the final test to see if we can earn our badge!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree4a
    yo "Ah yes, that’s right!"

    show yoshinori thinking1 at right
    voice audio.yoshinori_v_thinking1
    yo "Okay, so hear me out without any violent reactions…"

    show yoshinori compassion1 at right
    voice audio.yoshinori_v_conjunction8b
    yo "My mystery challenge was to ensure that you both came back to me at the end of the day after completing the other tests!"

    hide yoshinori_swim
    hide yoshinori compassion1
    show yoshinori2_swim at right
    show yoshinori2 laugh1 at right
    voice audio.yoshinori_v_whatmatters1
    yo "That’s more than enough proof that you two truly got along with each other and worked hard to reach the same goal!"

    show taiga sigh2 at center
    voice audio.taiga_v_sigh1
    t "*sigh* I knew it was something stupid… "

    show keitaro talking2 at left
    voice audio.keitaro_v_oh3
    k "Oh, then does that mean we-"

    show yoshinori2 talking2 at right
    voice audio.yoshinori_v_agree4a
    yo "That’s right! it’s about time that I give you two your reward for a job well done today!"

    show yoshinori2 talking1 at right
    voice audio.yoshinori_v_celebrate2
    yo "I present to you, the limited-edition..."

    show cg_fade at truecenter
    show fx badge_teamwork at fx_pos
    with dissolve


    yo "Camp Buddy Teamwork Badge!"

    voice audio.keitaro_v_amazed2
    k "Oh wow, my first badge is a one of a kind! How cool is that!"

    voice audio.keitaro_v_laugh4
    k "And we both earned it together, which makes it more special! "

    voice audio.keitaro_v_taiga3
    k "Isn’t this great, Taiga?"

    voice audio.taiga2_v_agree3d
    t "Y-Yeah… I guess…"
    t "This is actually fancier than I expected it to be…"

    voice audio.yoshinori_v_agree2a
    yo "Of course, I made sure the design is more detailed than any of the other ones I’ve made!"
    yo "If you boys start to collect badges and put them on a sash, this will definitely stand out! "

    voice audio.keitaro_v_gratitude1
    k "Thank you, sir!"

    voice audio.yoshinori_v_celebrate2
    yo "Of course! You both earned it!"

    hide cg_fade
    hide fx badge_teamwork
    with dissolve

    hide yoshinori2_swim
    hide yoshinori2 surprised1
    show yoshinori_swim at right
    show yoshinori talking3 at right
    voice audio.yoshinori_v_agree6c
    yo "And that concludes today’s activity for you two!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_gratitude3a
    yo "Thank you so much for being such good sports, and I’m glad you two had fun!"
    yo "You two may take the rest of the day off and resume your vacation!"

    show keitaro talking1 at left
    voice audio.keitaro_v_yessir1a
    k "Yes, sir!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_goodbye1
    yo "I’ll take my leave now! See you two at dinnertime!"

    hide yoshinori_swim
    hide yoshinori talking2
    with dissolve

    show keitaro_swim at left2
    show keitaro_camera1 at left2
    show keitaro normal1 at left2
    show taiga3_swim at right2
    show taiga annoyed4 at right2
    with move

    voice audio.taiga2_v_annoyed1c
    t "Ugh… Thank god it’s over."

    show keitaro confused1 at left2
    voice audio.keitaro_v_taiga3
    k "Now that we have our badges, what do you wanna do now, Taiga?"

    show taiga angry4 at right2
    voice audio.taiga_v_annoyed3a
    t "There you go asking me again…. Can’t you decide without my help? You know I’m fine with whatever."

    show keitaro playful2 at left2
    voice audio.keitaro_v_laugh4
    k "Hehe, you say you don’t mind anything, but whenever I pick something you get annoyed~"

    show taiga surprised3 at right2
    voice audio.taiga2_v_denial1b
    t "H-Hey…! That’s not…."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha! I guess that’s one thing I learned from my one-week stay with you!"

    hide taiga3_swim
    hide taiga surprised3
    show taiga2_swim at right2
    show taiga2 relief3 at right2
    voice audio.taiga_v_dummy1
    t "Heh, is that seriously the only thing you learned, dummy?"

    show keitaro compassion1 at left2
    k "{i}(Wow… Taiga seems like he’s in a good mood…!){/i}"
    k "{i}(This might be the best time to try and get him to open up to me more!){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(This might be the best time to try and get him to open up to me more!){/i}{fast}"
        "Let's go watch the sunset!":
            $ working = True
            $ score_taiga += 2
            show keitaro talking1 at left2
            voice audio.keitaro_v_idea1
            k "Oh, I just had an idea, Taiga!"

            hide taiga2_swim
            hide taiga2 relief3
            show taiga3_swim at right2
            show taiga talking2 at right2
            voice audio.taiga_v_what5
            t "What?"

            show keitaro talking2 at left2
            voice audio.keitaro_v_well1
            k "Well, it’s gonna be sunset real soon, so I was wondering if you wanna go watch it?"

            show taiga talking5 at right2
            voice audio.taiga2_v_agree1b
            t "Sure, why not."

            show keitaro surprised2 at left2
            voice audio.keitaro_v_doubt3
            k "Wah! Really?!"

            show taiga talking4 at right2
            voice audio.taiga2_v_agree3a
            t "Yeah, but the view sucks here. Let’s try to get a better spot somewhere else."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5a
            k "Alright! Let’s go then?"

            show taiga talking5 at right2
            voice audio.taiga2_v_agree1c
            t "Alright."
        "Let's chill somewhere else!":
            $ working = True
            $ score_taiga += 2
            show keitaro talking1 at left2
            voice audio.keitaro_v_taiga2
            k "Hey, Taiga! Wanna go chill somewhere else?"

            hide taiga2_swim
            hide taiga2 relief3
            show taiga3_swim at right2
            show taiga confused2 at right2
            voice audio.taiga2_v_thinking2a
            t "Hmm… Yeah, that sounds nice."

            show keitaro surprised1 at left2
            voice audio.keitaro_v_doubt3
            k "Wah! Really?! I didn’t expect you’d say yes that quick!"

            show taiga talking2 at right2
            voice audio.taiga2_v_conjunction3c
            t "Well, after everything we did today, I guess I’d like some chill time."

            show keitaro amazed1 at left2
            voice audio.keitaro_v_compliment2b
            k "Yeah! That’s what I thought too!"

            show taiga talking5 at right2
            voice audio.taiga_v_agree2a
            t "Alright, let’s go then?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree4c
            k "Yeah!"
        "Let's walk by the shore!":
            $ working = True
            $ score_taiga += 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_taiga1
            k "Hey, Taiga… You wanna walk by the shore for a while?"

            hide taiga2_swim
            hide taiga2 relief3
            show taiga3_swim at right2
            show taiga confident4 at right2
            voice audio.taiga_v_heh4
            t "You have lots of energy left even after everything we did today."

            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ahh… Well, I just thought it’d be relaxing to walk around now that we don’t have any activities to worry about."

            show taiga thinking1 at right2
            voice audio.taiga2_v_thinking1c
            t "I guess we have time to kill anyway before dinnertime."

            show taiga talking5 at right2
            voice audio.taiga_v_agree2a
            t "Alright then, I’m in."

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush2
            k "Awesome! Let’s go then!"
        "Let's go grab some dinner!":
            $ working = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_taiga3
            k "Hey, Taiga. Do you wanna go grab an early dinner like we did yesterday?"

            hide taiga2_swim
            hide taiga2 relief3
            show taiga3_swim at right2
            show taiga confused2 at right2
            voice audio.taiga2_v_thinking2a
            t "Hmm… I’m not feeling that hungry yet. Are you?"

            hide keitaro_swim
            hide keitaro talking2
            hide keitaro_camera1
            show keitaro2_swim at left2
            show keitaro2 talking2 at left2
            show keitaro_camera2 at left2
            voice audio.keitaro_v_disagree3c
            k "N-Not really. I just thought you might be after everything today."

            show taiga talking2 at right2
            voice audio.taiga_v_meh2
            t "Nah, I’m good. I actually don’t mind walking around some to kill some time."

            hide keitaro2_swim
            hide keitaro2 talking2
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Can I come?"

            show taiga annoyed4 at right2
            voice audio.taiga2_v_sarcastic1b
            t "Duh. I’m not going alone, you dummy."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5a
            k "Alright then! Let’s go for a walk!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_beach_sunset with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesnight loop

    show keitaro_swim at left2
    show keitaro amazed1 at left2
    show taiga3_swim at right2
    show taiga normal1 at right2
    voice audio.keitaro_vst5_line1
    k "Wow… The sunset here really is beautiful… This is a great way to end the day, isn’t it?"

    show taiga talking2 at right2
    voice audio.taiga_vst5_line1
    t "Yeah…"

    hide keitaro_swim
    hide keitaro amazed1
    show keitaro2_swim at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_vst5_line2
    k "I know this may sound cheesy, but…"

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at left2
    show keitaro compassion3 at left2
    voice audio.keitaro_vst5_line3
    k "I really had fun spending the whole day with you."

    show taiga annoyed4 at right2
    voice audio.taiga_vst5_line2
    t "Did you really have to add that disclaimer?"

    hide keitaro_swim
    hide keitaro compassion3
    show keitaro2_swim at left2
    show keitaro2 compassion1 at left2
    voice audio.keitaro_vst5_line4
    k "W-Well, you hate hearing those kinds of things so I had to make sure. Hehe… "

    show taiga compassion3 at right2
    voice audio.taiga_vst5_line3
    t "Hehe… You dummy."

    show keitaro2 awkward1 at left2
    k "{i}(Wait…! Is Taiga smiling?!){/i}"

    show taiga talking5 at right2
    voice audio.taiga_vst5_line4
    t "I guess I had fun too."

    hide keitaro2_swim
    hide keitaro2 awkward1
    show keitaro_swim at left2
    show keitaro talking1 at left2
    voice audio.keitaro_vst5_line5
    k "I’m glad you did! I really wanted us to enjoy our day together."

    show taiga talking2 at right2
    voice audio.taiga_vst5_line5
    t "That’s one thing I don’t get about you…"

    show taiga confused1 at right2
    voice audio.taiga_vst5_line6
    t "Why do you try so hard to get along with me when all I do is yell at you and push you around?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Why do you try so hard to get along with me when all I do is yell at you and push you around?{fast}"
        "I want to know you better.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro thinking2 at left2
            voice audio.keitaro_vst5_line6a
            k "Well... I've always wanted to learn more about you! "

            show keitaro talking2 at left2
            voice audio.keitaro_vst5_line7a
            k "I think if we try to understand each other, we’ll get along so much better."

            show keitaro talking1 at left2
            voice audio.keitaro_vst5_line8a
            k "I know we had a rough start, but look at us now, we managed to hang out and have fun together!"
        "I want to be your friend.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop +=1
            show keitaro talking2 at left2
            voice audio.keitaro_vst5_line6b
            k "Well… I’ve never given up on being your friend!"

            show keitaro talking1 at left2
            voice audio.keitaro_vst5_line7b
            k "As I've spent more time with you, I've been able to understand you better."

            show keitaro talking1 at left2
            voice audio.keitaro_vst5_line8a
            k "I know we had a rough start, but look at us now, we managed to hang out and have fun together!"
        "I know you do things for a reason.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            show keitaro talking2 at left2
            voice audio.keitaro_vst5_line6c
            k "Well... I've always thought you did everything for a reason... "

            show keitaro compassion3 at left2
            voice audio.keitaro_vst5_line7c
            k "Even if things were tense between us for most of the camp, I felt there was something more to it."

            voice audio.keitaro_vst5_line8c
            k "You were right when you told me that I don’t know much about you, but…."

            show keitaro talking1 at left2
            voice audio.keitaro_vst5_line7b
            k "As I've spent more time with you, I've been able to understand you better."

            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at left2
            show keitaro2 awkward2 at left2
            voice audio.keitaro_vst5_line9c
            k "That's why I'm going to keep trying my best to earn your trust!"
        "I want to be close to you.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show keitaro compassion1 at left2
            voice audio.keitaro_vst5_line6d
            k "Well... The truth is, I've always wanted to get close to you from the start."

            show keitaro thinking2 at left2
            voice audio.keitaro_vst5_line7d
            k "I don’t really understand it myself, but… I've always thought there was more to you than meets the eye."

            show keitaro talking1 at left2
            voice audio.keitaro_vst5_line8d
            k "Even now, I'm sure there's a lot about you that I don’t know yet."

            show keitaro talking2 at left2
            voice audio.keitaro_vst5_line9d
            k "What I do know for sure is that I want to be someone you can count on!"

            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at left2
            show keitaro2 awkward2 at left2
            voice audio.keitaro_vst5_line9c
            k "That's why I'm going to keep trying my best to earn your trust!"

    show taiga thinking1 at right2
    t "..."

    show taiga talking3 at right2
    voice audio.taiga_vst5_line7
    t "You know what…? It kinda makes sense why everybody likes you."

    show taiga compassion3 at right2
    voice audio.taiga_vst5_line8
    t "You’re annoying and persistent as hell… But that might be the best thing about you."

    hide keitaro2_swim
    hide keitaro2 awkward2
    show keitaro_swim at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_vst5_line10
    k "Wah, Taiga…. That’s the nicest thing you’ve ever said to me…"

    hide taiga3_swim
    hide taiga compassion3
    show taiga2_swim at right2
    show taiga2 talking2 at right2
    voice audio.taiga_vst5_line9
    t "I-It’s nothing, Keitaro."

    show keitaro talking2 at left2
    voice audio.keitaro_vst5_line11
    k "Oh! You haven’t called me by my name since the sportsfest!"

    voice audio.keitaro_vst5_line12
    k "You’ve only called me an idiot or a dummy ever since I moved in, and I always wondered if you really meant it."

    hide taiga2_swim
    hide taiga2 talking2
    show taiga3_swim at right2
    show taiga surprised3 at right2
    voice audio.taiga_vst5_line10
    t "Kkh! I knew you were gonna make a big deal out of this!"

    show keitaro laugh2 at left2
    voice audio.keitaro_vst5_line13
    k "I guess I’m not the only one who can get mushy, huh? Haha!"

    show taiga annoyed4 at right2
    voice audio.taiga_vst5_line11
    t "W-Would you stop that already? You’re killing the mood…"

    show keitaro laugh1 at left2
    voice audio.keitaro_vst5_line14
    k "I can’t help it…! I was really worried we wouldn't have fun today after what happened this morning."

    show taiga confused1 at right2
    voice audio.taiga_vst5_line12
    t "Huh? What happened this morning?"

    show keitaro worry1 at left2
    k "{i}(Crap! That slipped out! I can’t ruin my first good conversation with Taiga!){/i}"
    k "{i}(But how can he trust me if I’m not honest with him…?){/i}"

    show taiga talking2 at right2
    voice audio.taiga_vst5_line13
    t "Hey, I’m talking to you. What did you mean exactly?"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Hey, I’m talking to you. What did you mean exactly?{fast}"
        "It's nothing...!":
            $ working = True
            $ score_taiga -= 1
            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at left2
            show keitaro2 talking2 at left2
            voice audio.keitaro_vst5_line15a
            k "I-It’s nothing…!"

            show taiga annoyed4 at right2
            voice audio.taiga_vst5_line14a
            t "I don’t believe you. "

            show keitaro2 worry3 at left2
            voice audio.keitaro_vst5_line16a
            k "Hngh… I really don’t know how to say this, Taiga…"

            hide taiga3_swim
            hide taiga annoyed4
            show taiga3_swim_blush1 at right2
            show taiga surprised3 at right2
            voice audio.taiga_vst5_line15a
            t "You saw what I did, didn’t you?"

            hide keitaro2_swim
            hide keitaro2 worry3
            show keitaro_swim_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_vst5_line18a
            k "WAH! How did you-"

            show taiga shy1 at right2
            voice audio.taiga_vst5_line16a
            t "It’s written all over your face."
        "You were acting a little awkward.":
            $ working = True
            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at left2
            show keitaro2 shy3 at left2
            voice audio.keitaro_vst5_line15b
            k "W-Well… You were kinda acting a little awkward this morning…"

            show keitaro2 worry2 at left2
            voice audio.keitaro_vst5_line16b
            k "A-And to be honest, I- "

            hide taiga3_swim
            hide taiga annoyed4
            show taiga3_swim_blush1 at right2
            show taiga surprised3 at right2
            voice audio.taiga_vst5_line15a
            t "You saw what I did, didn’t you?"

            hide keitaro2_swim
            hide keitaro2 worry2
            show keitaro_swim_blush1 at left2
            show keitaro panic2 at left2
            voice audio.keitaro_vst5_line18a
            k "WAH! How did you-"

            show taiga shy1 at right2
            voice audio.taiga_vst5_line16a
            t "It’s written all over your face."
        "I woke up and you weren't there.":
            $ working = True
            $ score_taiga += 1
            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at left2
            show keitaro2 worry2 at left2
            voice audio.keitaro_vst5_line15c
            k "Umm… I wondered why you weren’t in the tent when I woke up this morning…"

            show keitaro2 talking3 at left2
            voice audio.keitaro_vst5_line16c
            k "So... when I went outside to look for you, I-"

            hide taiga3_swim
            hide taiga annoyed4
            show taiga_swim_blush2 at right2
            show taiga surprised2 at right2
            voice audio.taiga_vst5_line15b
            t "G-GAH! D-Don’t even say it…!!"
        "I kinda saw you outside...":
            $ working = True
            $ score_taiga += 2
            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at left2
            show keitaro2 worry3 at left2
            voice audio.keitaro_vst5_line15d
            k "W-Well… I honestly didn’t mean to spy on you, but…"

            show keitaro2 shy3 at left2
            voice audio.keitaro_vst5_line16d
            k "When I was looking for you after I woke up… I kinda saw you what you did outside…"

            hide taiga3_swim
            hide taiga annoyed4
            show taiga3_swim_blush1 at right2
            show taiga surprised3 at right2
            t "...!"

            show keitaro2 awkward1 at left2
            voice audio.keitaro_vst5_line17d
            k "Y-You were behind a tree and you-"

            hide taiga3_swim_blush1
            hide taiga surprised3
            show taiga_swim_blush2 at right2
            show taiga surprised2 at right2
            voice audio.taiga_vst5_line15b
            t "G-GAH! D-Don’t even say it…!!"

    hide keitaro_swim_blush1
    hide keitaro panic2
    hide keitaro2_swim
    hide keitaro2 awkward3
    hide keitaro2 talking3
    show keitaro2_swim_blush1 at left2
    show keitaro2 shy3 at left2
    show keitaro_sweat2 at left2
    k "..."

    hide taiga_swim_blush2
    hide taiga surprised2
    hide taiga3_swim_blush1
    hide taiga shy1
    show taiga2_swim_blush1 at right2
    show taiga2 tired1 at right2
    voice audio.taiga_vst5_line17
    t "Shit… You really saw that… "

    show keitaro2 worry3 at left2
    voice audio.keitaro_vst5_line19
    k "I-I swear, I didn’t mean to…!!"

    hide taiga2_swim_blush1
    hide taiga2 tired1
    show taiga_swim_blush1 at right2
    show taiga angry2 at right2
    voice audio.taiga_vst5_line18
    t "Well, it was your fault I did that in the first place!"

    show keitaro2 confused3 at left2
    voice audio.keitaro_vst5_line20
    k "…I-Is that why I heard you say my name when you were doing it?"

    hide taiga_swim_blush1
    hide taiga talking2
    show taiga_swim_blush2 at right2
    show taiga panic1 at right2
    voice audio.taiga_vst5_line19
    t "A-Ack…! That’s not-"

    show taiga panic6 at right2
    voice audio.taiga_vst5_line20
    t "HEY! You’re just as bad!"

    show taiga annoyed2 at right2
    voice audio.taiga_vst5_line21
    t "Don’t think I haven’t noticed how fucking horny you act around me!"

    hide keitaro2_swim_blush1
    hide keitaro2 confused3
    hide keitaro_sweat2
    show keitaro_swim_blush1 at left2
    show keitaro panic2 at left2
    voice audio.keitaro_vst5_line21
    k "W-Wah! Y-You did?!"

    show taiga talking2 at right2
    voice audio.taiga_vst5_line22
    t "The moment I caught you checking me out in the shower I knew you were up to something!"

    show taiga talking1 at right2
    voice audio.taiga_vst5_line23
    t "And you keep stealing glances at me ever since we got to the beach!"

    show taiga annoyed4 at right2
    voice audio.taiga_vst5_line24
    t "Like your bullshit ‘accident’ when we were playing volleyball!"

    show taiga angry2 at right2
    voice audio.taiga_vst5_line25
    t "Or when you spooned me with your damn boner last night!"

    show taiga annoyed3 at right2
    voice audio.taiga_vst5_line26
    t "Even today when we did those stupid tests, you kept acting weird!"

    show taiga annoyed2 at right2
    voice audio.taiga_vst5_line27
    t "You overreact to everything, and you always space out with that stupid look on your face! It’s a dead giveaway!"

    show keitaro shy2 at left2
    voice audio.keitaro_vst5_line22
    k "A-Aahh… I’m so embarrassed…"

    show keitaro worry1 at left2
    voice audio.keitaro_vst5_line23
    k "I swear, Taiga… I’m not a creep… I’m sorry if all of those things bothered you…"

    hide taiga_swim_blush2
    hide taiga annoyed2
    show taiga3_swim_blush1 at right2
    show taiga confused3 at right2
    voice audio.taiga_vst5_line28
    t "Who said I was bothered? I could care less if you’re a pervert."

    show taiga annoyed4 at right2
    voice audio.taiga_vst5_line29
    t "But you really get stupid sometimes and drag me into it."

    voice audio.taiga_vst5_line30
    t "Don’t you know how embarrassing and frustrating that is?"

    hide keitaro_swim_blush1
    hide keitaro worry1
    show keitaro2_swim_blush1 at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_vst5_line24
    k "Y-You’re frustrated…?"

    show taiga annoyed2 at right2
    voice audio.taiga_vst5_line31
    t "How could I not be?! I get turned on too, just like everyone else!"

    hide keitaro2_swim_blush1
    hide keitaro2 confused3
    show keitaro_swim_blush1 at left2
    show keitaro panic1 at left2
    voice audio.keitaro_vst5_line25
    k "Aaahh… I feel like I screwed up a perfectly great day with you…"

    show keitaro sad2 at left2
    voice audio.keitaro_vst5_line26
    k "I keep having these urges around you… And I’m trying really hard to control them."

    show keitaro worry1 at left2
    voice audio.keitaro_vst5_line27
    k "But I just can’t stop thinking about doing it with you…"

    show taiga thinking3 at right2
    voice audio.taiga_vst5_line32
    t "Then why don’t we?"

    show keitaro surprised1 at left2
    voice audio.keitaro_vst5_line28
    k "W-What?"

    show taiga annoyed4 at right2
    voice audio.taiga_vst5_line33
    t "I’m not gonna repeat what I said."

    show taiga talking2 at right2
    voice audio.taiga_vst5_line34
    t "I bet even now, you’re thinking about a bunch of dirty stuff you want to do with me."

    show keitaro surprised2 at left2
    voice audio.keitaro_vst5_line29
    k "T-Taiga…!"

    show taiga playful1 at right2
    voice audio.taiga_vst5_line35
    t "I’m in the mood right now, so let’s have some fun."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    scene cg black with fade
    k "{i}Taiga grabbed my hand and took me behind the bushes.{/i}"
    k "{i}I didn’t know what was going to happen next, but I felt like my heart was going to burst out of my chest.{/i}"
    $ renpy.pause (1.0, hard=True)


    $ foreplay_bg = "beach4"
    $ character = "Taiga"
    $ char1 = "Keitaro"
    $ char2 = "Taiga"
    $ label_afterforeplay = "day16_taiga_afterforeplay"
    $ foreplay_costume_char1 = "beach"
    $ foreplay_costume_char2 = "beach"
    jump foreplay

label day16_taiga_afterforeplay:
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    k "{i}Taiga and I kept fondling each other, completely carried away in the heat of the moment.{/i}"
    k "{i}He then laid me on the ground while positioning himself on top of me with his crotch directly on my face.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music opposites_attract loop
    play bgsound sfxloop_wavesnight loop

    if score_taigabot > score_taigatop:
        jump day16_taiga_2a
    elif score_taigatop > score_taigabot:
        jump day16_taiga_2b
    else:
        $ choicet = renpy.random.randint(1,2)
        if choicet == 1:
            jump day16_taiga_2a
        elif choicet == 2:
            jump day16_taiga_2b

label day16_taigaaftersx:
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_beach_night with fade
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesnight loop

    show keitaro_swim at left2
    show keitaro relief1 at left2
    show taiga3_swim at right2
    show taiga normal1 at right2
    voice audio.keitaro_v_relief4
    k "Whew, all clean…!"

    show taiga talking5 at right2
    voice audio.taiga2_v_response3a
    t "I just finished washing up over here too."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "It’s a good thing we’re just by the waters, huh?"

    show taiga talking6 at right2
    voice audio.taiga2_v_agree3a
    t "Heh, yeah. You made a mess."

    hide keitaro_swim
    hide keitaro smile2
    show keitaro2_swim at left2
    show keitaro2 playful1 at left2
    voice audio.keitaro_v_hey2
    k "H-Hey, so did you…!"

    show taiga laugh1 at right2
    voice audio.taiga_v_scheming1
    t "Hehehe… It was fun though."
    t "You weren’t bad at all, Keitaro!"

    show keitaro2 compassion1 at left2
    k "...!"

    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_taiga7
    k "Y-You too, Taiga…!"

    hide taiga3_swim
    hide taiga laugh1
    show taiga2_swim at right2
    show taiga2 thinking3 at right2
    voice audio.taiga_v_dummy10
    t "Psh. Dummy."

    hide keitaro2_swim
    hide keitaro2 compassion3
    show keitaro_swim at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha. There you go again calling me that whenever I compliment you."

    hide taiga2_swim
    hide taiga2 thinking3
    show taiga3_swim at right2
    show taiga talking2 at right2
    voice audio.taiga2_v_thinking1b
    t "Well, you are, aren’t you?"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "H-Hehe… "

    $ renpy.pause (1.0, hard=True)
    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh8
    k "O-Oh…! I just realized though… Somebody could’ve easily seen what we just did…"

    show taiga confident4 at right2
    voice audio.taiga2_v_disagree2b
    t "Nah, they’re not stalkers like you."

    show keitaro surprised2 at left2
    voice audio.keitaro_v_surprised9
    k "Ack…!"

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction2b
    t "Anyway, we gotta get back to the campsite or we’ll freeze to death here."

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush2
    k "Oh yeah! We should get changed and grab some dinner too!"

    show taiga grin1 at right2
    voice audio.taiga2_v_compliment1c
    t "Good idea. I’m starving after all that."


    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_night_tent with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesnight loop
    play bgsound2 bonfire loop
    play music beachside_night loop

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show taiga3_swim at right2
    show taiga normal1 at right2
    show yoshinori_swim at p8_8a
    show yoshinori talking1 at p8_8a
    voice audio.yoshinori_v_thereyouare1
    yo "Ah! There you are, you two! I was wondering where you went. "

    show keitaro_swim at left
    show keitaro talking1 at left
    show taiga3_swim at center
    show taiga annoyed1 at center
    show yoshinori_swim at right
    show yoshinori normal1 at right
    with move

    voice audio.keitaro_v_greeting2
    k "We just went to watch the sunset, sir!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_relief2
    yo "Oh, isn’t it beautiful out here? That’s good to hear!"

    show yoshinori excited1 at right
    voice audio.yoshinori_v_excited1
    yo "You’re just in time for dinner too! We’re having barbecue tonight! "

    show taiga talking2 at center
    voice audio.taiga2_v_keitaro2c
    t "Great. Come on, Keitaro. Let’s g-"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_surprised1a
    yo "A-Ah! Hold on just a moment, you two…!"

    show taiga annoyed4 at center
    voice audio.taiga2_v_confused1a
    t "Huh? What do you want now?"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction8e
    yo "Well, I was thinking about how successful today’s activity was! Especially the task I gave to you two!"
    yo "I decided to celebrate by crafting something extra special for the both of you!"

    show taiga talking2 at center
    voice audio.taiga_v_question1a
    t "Didn’t you already give us a badge?"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_agree2b
    yo "Yes, but you two can always wear this as a reminder of the bond you developed today!"
    yo "Here, Taiga and Keitaro."

    show yoshinori_swim at right2
    show yoshinori talking2 at right2
    with move

    show cg_fade at truecenter
    show fx taiga7_1 at fx_pos
    with dissolve

    voice audio.yoshinori_v_happy1
    yo "Your very own friendship bracelets!"
    t "...!"

    voice audio.keitaro_v_amazed2
    k "Wow! That’s so cool, Scoutmaster Yoshi! "

    voice audio.yoshinori_v_laugh1
    yo "Haha, I’m glad you like them! It’s been a tradition to make these for the last few years!"

    voice audio.yoshinori_v_conjunction4a
    yo "They’re both stylish and durable too, so please feel free to wear them at all times!"
    yo "It will be the perfect thing to symbolize you two’s budding friendship!"

    hide cg_fade
    hide fx taiga7_1
    with dissolve

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_taiga2
    yo "Here, Taiga. Let me just put it on y-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    show yoshinori_swim at right
    show yoshinori surprised1 at right
    show keitaro worry1 at left
    hide taiga3_swim
    hide taiga talking2
    show taiga_swim at center
    show taiga angry2 at center
    voice audio.taiga_v_angry6b
    t "B-Back off!!!" with vpunch

    $ renpy.pause (1.0, hard=True)

    show taiga annoyed3 at center
    voice audio.taiga_v_angry3c2
    t "Why would you give us this shit?!"

    show yoshinori confused3 at right
    voice audio.yoshinori_v_confused4a
    yo "W-What’s wrong, Taiga? You liked it when I gave something like this to you and Kieran last year…."

    hide keitaro_swim
    hide keitaro worry1
    show keitaro2_swim at left
    show keitaro2 confused1 at left
    voice audio.keitaro_v_question6
    k "K-Kieran…?"

    show taiga awkward4 at center
    t "!!!"

    show taiga angry2 at center
    voice audio.taiga_v_wtf1
    t "Why the fuck would you do this, you stupid scoutmaster?! You’re the worst!!"

    hide taiga_swim
    hide taiga angry2
    with moveoutleft

    hide keitaro2_swim
    hide keitaro2 confused1
    show keitaro_swim at left
    show keitaro talking2 at left
    voice audio.keitaro_v_taiga5
    k "T-Taiga…!" with vpunch

    play music winter_wolf_slow loop
    show keitaro_swim at left2
    show keitaro worry1 at left2
    show yoshinori_swim at right2
    show yoshinori sigh1 at right2
    with move

    voice audio.yoshinori_v_sigh1
    yo "*sigh*"

    hide keitaro_swim
    hide keitaro worry1
    show keitaro2_swim at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_yoshinori4
    k "Ah… Scoutmaster Yoshi, I’m sure he didn’t mean what he said…"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_sad1
    yo "I-I know… I probably just caught him in a bad mood…"

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_goro3
    k "I-If it makes you feel any better, I can hold on to the bracelets, sir…"

    show yoshinori compassion1 at right2
    voice audio.yoshinori_v_agree6e
    yo "Ah yes, Keitaro. That would be a good idea."

    show yoshinori_swim at left2
    show yoshinori compassion1 at left2
    with move

    show yoshinori_swim at right2
    show yoshinori talking2 at right2
    with move

    voice audio.yoshinori_v_gratitude3a
    yo "Here. Thank you for keeping it for him."

    show keitaro compassion1 at left2
    voice audio.keitaro_v_gratitude3a
    k "I’ll take care of it, sir! I really appreciate the gift!"

    show yoshinori compassion3 at right2
    voice audio.yoshinori_v_laugh1
    yo "Haha, you’re really too kind, Keitaro. "

    show keitaro talking2 at left2
    voice audio.keitaro_v_dontworry1
    k "And you don’t have to worry about Taiga that much, sir! I’ll make sure he’s not feeling upset."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_encourage3
    yo "Your determination is truly admirable, Keitaro. You once again inspire me to be a better scoutmaster!"

    hide yoshinori_swim
    hide yoshinori talking1
    show yoshinori2_swim at right2
    show yoshinori2 talking2 at right2
    voice audio.yoshinori_v_scared1
    yo "I will make sure to continue my efforts with Taiga! I will have to try every approach I can to ensure his development!"

    hide yoshinori2_swim
    hide yoshinori2 talking2
    show yoshinori_swim at right2
    show yoshinori smile1 at right2
    voice audio.yoshinori_v_gratitude3b
    yo "Thank you again, Keitaro! Now please go have dinner!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_yessir1a
    k "Y-Yes, sir! I’ll go get changed and invite Taiga too!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree2b
    yo "Of course!"

    hide keitaro_swim
    hide keitaro talking1
    with moveoutleft

    show yoshinori serious1 at right2
    yo "..."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_night_camping with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesindoor loop
    play music beachside_night loop

    show keitaro_swim at center
    show keitaro sad2 at center
    voice audio.keitaro_v_oh2
    k "Oh… Taiga’s not here."
    k "I guess these bracelets really made him upset…"

    hide keitaro_swim
    hide keitaro sad2
    show keitaro2_swim at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking1
    k "Especially when Scoutmaster Yoshi mentioned Kieran… It makes me really wonder why…"
    k "Ah, I’d better just get changed and look for Taiga!"

    show keitaro2_swim at right
    show keitaro2 thinking1 at right
    with move

    play sound bagdrop
    hide keitaro2_swim
    hide keitaro2 thinking1
    show keitaro_swim at right
    show keitaro surprised1 at right
    voice audio.keitaro_v_surprised1b
    k "Oof…!"

    show keitaro talking2 at right
    voice audio.keitaro_v_oh3
    k "Oh, it’s Taiga’s bag."

    show keitaro thinking2 at right
    voice audio.keitaro_v_thinking5a
    k "I think I can see his journal in there, too… So he did bring it with him on this trip!"
    k "..."

    hide keitaro_swim
    hide keitaro thinking2
    show keitaro2_swim at right
    show keitaro2 sad1 at right
    voice audio.keitaro_v_mnn1a
    k "I-I really shouldn’t read it again… Taiga could be back here at any minute…"

    hide keitaro2_swim
    hide keitaro2 sad1
    show keitaro_swim at right
    show keitaro worry1 at right
    voice audio.keitaro_v_unsure3
    k "B-But then again… Maybe I’ll find out what made Taiga so upset about last year and Kieran?"
    k "And as long as he doesn’t find out… Then it’s okay, right?"

    show keitaro thinking2 at right
    k "..."

    show keitaro panic1 at right
    voice audio.keitaro_v_aah3
    k "Gah! I can’t help it, I’m too curious!"
    k "I’ll just read a little and stay alert if anyone’s coming back…"

    show keitaro thinking2 at right
    voice audio.keitaro_v_letssee1
    k "Let’s see… Where did I leave off…?"

    jump day16_taiga_jmg2

label day16_taigaafterjrnl:
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_night_camping with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesindoor loop
    play music beachside_night loop

    play sound footstepssand
    show keitaro2_swim at center
    show keitaro2 worry1 at center
    k "...!"

    show keitaro2 worry2 at center
    voice audio.keitaro_v_surprised1
    k "Someone’s coming…! I better stop here and hide this quick!"

    play sound bagdrop
    show keitaro2_swim at right2
    show keitaro2 worry1 at right2
    with move

    show taiga3_sleep at left2
    show taiga talking2 at left2
    with dissolve

    voice audio.taiga2_v_hey1d
    t "Hey."

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at right2
    show keitaro surprised2 at right2
    show keitaro_sweat1 at right2
    voice audio.keitaro_v_oh3
    k "O-Oh, welcome back, Taiga! "

    show taiga confused2 at left2
    voice audio.taiga2_v_thinking2a
    t "What are you doing here?"

    show keitaro awkward2 at right2
    voice audio.keitaro_v_well2
    k "I-I was just about to get dressed…! Did you already get dinner?"

    show taiga talking2 at left2
    voice audio.taiga2_v_disagree1b
    t "Nah. I just went out for some fresh air."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking2
    k "Y-You wanna come and have barbecue with me?"

    show taiga talking3 at left2
    voice audio.taiga2_v_disagree2a
    t "No thanks. I don’t have an appetite, I’m going to sleep."

    hide keitaro_sweat1
    show taiga3_sleep at right
    show taiga normal2 at right
    show keitaro_swim at center
    show keitaro sad1 at center
    with move

    hide keitaro_swim
    hide keitaro sad1
    show keitaro2_swim at center
    show keitaro2 sad4 at center
    voice audio.keitaro_v_aah2
    k "A-Ah…"

    show taiga sad3 at right
    voice audio.taiga_v_sigh4
    t "Night."

    show keitaro2 talking2 at center
    voice audio.keitaro_v_greeting6d
    k "G-Good night, Taiga…! Rest well!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I didn’t want to bother Taiga about earlier, so I left him alone to rest while I went out and had dinner with everyone else…{/i}"
    k "{i}Once we were finished, I headed back to the tent to get some sleep…{/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}As I headed to bed, I couldn’t help but think of the new things I read in Taiga’s journal.{/i}"
    k "{i}Taiga really seemed different at camp last year… He sounded really friendly, constantly helping others.{/i}"
    k "{i}I wish I could have kept reading… Even though I feel like I learned more about him, I still don’t know what caused all the trouble last year from Taiga’s point of view…{/i}"
    k "{i}I can’t help but feel like this Kieran guy has something to do with it… I guess I’ll have to read it again later when Taiga’s not around…{/i}"
    k "{i}For now, I’d better sleep… Tomorrow I’ll make sure I don’t cause any trouble for Taiga!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day17_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
