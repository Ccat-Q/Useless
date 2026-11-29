label day33_hunterwe:
    $ day = timeline_day33
    $ day_num = "Day 33"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound birds loop

    show keitaro2_camp at p4_1
    show keitaro2 sad1 at p4_1
    show natsumi_camp at p4_2
    show natsumi sad1 at p4_2
    show hiro2_camp at p4_3
    show hiro2 normal2 at p4_3
    show yoichi2_camp at p4_4
    show yoichi2 normal1 at p4_4
    voice audio.natsumi_v_sigh2
    n "There we go… that should be all of Hunter’s stuff."

    show hiro2 sad1 at p4_3
    voice audio.hiro_v_thinking3a
    hi "Hunter’s really leaving us early, huh…?"

    show yoichi2 talking1 at p4_4
    voice audio.yoichi_v_conjunction1a1
    yi "Well, you’re all leaving here in a couple days anyway, aren’t you?"

    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_agree4a
    hi "Yeah, I know. It's just sad that one of us have to leave like this…"
    hi "And I don’t think Hunter will be coming back next summer either…"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_2
    show natsumi2 sigh2 at p4_2
    voice audio.natsumi_v_unwell2
    n "*sigh* Just thinking about it makes me really sad… "

    show yoichi2 thinking1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "What happened with you and Twinkerbell last night anyway, Frogboy?"

    show keitaro2 sad4 at p4_1
    voice audio.keitaro_v_oh4
    k "O-Oh…"

    show natsumi2 sad1 at p4_2
    voice audio.natsumi_v_thinking2b
    n "I suppose you and Hunter had a talk after he found out about his parents’ decision, Keitaro…?"

    voice audio.keitaro_v_agree4d
    k "Yeah… Hunter was so down that I couldn’t convince him to do anything anymore. "

    show keitaro2 sigh1 at p4_1
    voice audio.keitaro_v_sigh1
    k "If I pushed him more, I was scared he just would go against his parents. And that wouldn’t have ended well… "

    show yoichi2 annoyed1 at p4_4
    voice audio.yoichi_v_insult1
    yi "Can’t blame you, Frogboy. It’s all family stuff for Twinkerbell at this point, anyway."

    show hiro2 sigh1 at p4_3
    voice audio.hiro_v_agree4b
    hi "I hope Hunter can still be happy after this…"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p4_2
    show natsumi sad2 at p4_2
    voice audio.natsumi_v_guys1b1
    n "Guys… We did everything we could to support Hunter… Even though things didn’t turn out like we’d hoped, we shouldn’t stop trying to help him out…"

    hide keitaro2_camp
    hide keitaro2 sigh1
    show keitaro_camp at p4_1
    show keitaro sad2 at p4_1
    voice audio.keitaro_v_agree4a
    k "…I agree, Natsumi. I just want Hunter to know that we’ll all still be there for him no matter what happens after this summer…"

    show keitaro_camp at p5_2
    show keitaro awkward1 at p5_2
    show natsumi_camp at p5_3
    show natsumi awkward1 at p5_3
    show hiro2_camp at p5_4
    show hiro2 normal2 at p5_4
    show yoichi2_camp at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show hunter_casual at p5_1
    show hunter smile1 at p5_1
    with dissolve

    voice audio.hunter_v_greeting1
    hu "I’m back, guys...!"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_hunter1
    k "Oh, Hunter! Were you able to say goodbye to everyone?"

    show hunter talking1 at p5_1
    voice audio.hunter_v_agree4e
    hu "Yeah… I went to the office to give all my thanks to Sir Goro and Scoutmaster Yoshi."
    hu "I also dropped by our other friends to say goodbye."

    show hunter compassion1 at p5_1
    voice audio.hunter_v_sad3
    hu "I’m… really gonna miss you guys."

    show natsumi compassion2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww… I’m not really the type who’s good at goodbyes… You’re gonna make me cry, Hunter!"

    show yoichi2 angry5 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Jeez, get a grip! Twinkerbell’s not dying or anything!"

    hide hiro2_camp
    hide hiro2 normal2
    show hiro_camp at p5_4
    show hiro talking2 at p5_4
    voice audio.hiro_v_agree2b
    hi "Yeah, besides, we can still try and get together outside the camp after the summer!"

    show natsumi sad2 at p5_3
    voice audio.natsumi_v_but3
    n "I know… It’s just… after seeing Hunter grow so much as my friend here in camp, I’m gonna miss him so much…"

    show hunter compassion3 at p5_1
    voice audio.hunter_v_laugh2
    hu "I’m… I’m really happy I was able to meet and grow with you guys. "
    hu "Everyone here has done so much for me as friends I never thought I’d have. So, please don’t feel too sad."

    show hunter smile1 at p5_1

    hu "You guys are the one who taught me to be stronger, after all. "

    show keitaro sad1 at p5_2
    voice audio.keitaro_v_hunter5
    k "Hunter…"

    play sound whistle
    show hunter surprised1 at p5_1
    voice audio.hunter_v_surprised2
    hu "Ah, the scoutmaster’s whistle…! My parents must be here."

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you so much for all the good times, guys. And all the lessons you’ve taught me here in camp. "
    hu "I’ll never forget any of them!"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_hunter6a
    n "Goodbye, Hunter!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_hunter3
    hi "Don’t forget to call us, alright? You’ve got all our numbers!"

    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_apology3
    yi "And don’t let your parents cut us off, alright? It’s bad enough they’re taking you out of this dump so soon! "

    show hunter shy1 at p5_1
    voice audio.hunter_v_agree3d1
    hu "I’ll do my best…!"
    hu "A-Anyway… I’ll go ahead now, guys…!"

    show keitaro talking2 at p5_2
    voice audio.keitaro_v_aah2
    k "A-Ah, Hunter..! Let me help you with your bags!"

    hide hunter_casual
    hide hunter talking2
    hide keitaro_camp
    hide keitaro talking2
    with dissolve

    show natsumi_camp at left
    show natsumi sad1 at left
    show hiro_camp at center
    show hiro normal2 at center
    show yoichi2_camp at right
    show yoichi2 sad1 at right
    with move

    hide hiro_camp
    hide hiro normal2
    show hiro2_camp at center
    show hiro2 sad1 at center
    all "..."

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
    play music fireside loop

    show archer_casual at left
    show archer normal1 at left
    show heather_casual at center
    show heather normal1 at center
    show yuri_camp_cap at right
    show yuri talking2 at right
    voice audio.yuri_v_thinking2
    yu "Hunter should be on his way here. Please wait for a moment."

    show archer talking1 at left
    voice audio.archer_v_response1a
    ar "Of course. "

    show yuri worry2 at right
    voice audio.yuri_v_apology3
    yu "If I may… I just want to apologize for any inconvenience that our faculty or scouts may have caused about this matter."
    yu "It wasn’t our intention to meddle or interfere with what you had planned for your son."

    show heather talking2 at center
    voice audio.heather_v_compassion1a
    he "It’s alright, Ms. Nomoru. I know you were all only just doing your jobs."

    show archer talking2 at left
    voice audio.archer_v_thinking1a
    ar "It’s just, we’re just not sure it’s in our best interests to let Hunter stay somewhere that decides on such unconventional things for his future."
    ar "I’m sure you understand."

    show yuri talking2 at right
    voice audio.yuri_v_agree2a
    yu "I certainly do… "

    show heather sad2 at center
    voice audio.heather_v_worry1a
    he "I just hope Hunter doesn’t hold any hard feelings against us…"

    show archer thinking2 at left
    voice audio.archer_v_forthebest1
    ar "We just had to do what needed to be done. This is all for the best."

    show archer_casual at p5_1
    show archer normal1 at p5_1
    show heather_casual at p5_2
    show heather normal1 at p5_2
    show yuri_camp_cap at p5_3
    show yuri talking2 at p5_3
    with move

    show hunter_casual at p5_4
    show hunter normal1 at p5_4
    show keitaro2_camp at p5_5
    show keitaro2 sad1 at p5_5
    with dissolve

    voice audio.yuri_v_surprised1a
    yu "Oh there you are, Hunter…! Are you all set and ready to go?"

    show hunter shy2 at p5_4
    voice audio.hunter_v_agree5f
    hu "Y-Yes, Ms. Yuri… I’ve already said my goodbyes to everyone."

    voice audio.yuri_v_impressed3b
    yu "Ah, that’s good."

    show hunter worry2 at p5_4
    voice audio.hunter_v_doubt1
    hu "Umm… Before I go, Keitaro…"

    show hunter shy2 at p5_4
    voice audio.hunter_v_i1
    hu "I just wanted to say… "

    show hunter shy1 at p5_4
    voice audio.hunter_v_gratitude1
    hu "Thank you…"
    hu "I’ve had so much fun here at camp with you… And I’m going to miss you so much…"

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at p5_5
    show keitaro compassion1 at p5_5
    voice audio.keitaro_v_hunter8
    k "M-Me too, Hunter…"

    show hunter_casual at p5_3
    show hunter talking1 at p5_3
    show yuri_camp_cap at p5_4
    show yuri sad1 at p5_4
    with move

    voice audio.hunter_v_agree2d
    hu "I’m ready, Mom and Dad…!"

    show heather talking2 at p5_2
    voice audio.heather_v_agree1d
    he "Alright, dear… Let’s go."

    show archer talking2 at p5_1
    voice audio.archer_v_thinking1a
    ar "I’ll put your things into the car."

    show hunter compassion4 at p5_3
    voice audio.hunter_v_goodbye2
    hu "Goodbye, Keitaro and Ms. Yuri…! Have fun with the rest of the summer term! I hope we see each other again someday!"

    show keitaro compassion2 at p5_5
    voice audio.keitaro_v_hunter7
    k "G-Goodbye, Hunter…!"

    hide archer_casual
    hide archer talking2
    hide heather_casual
    hide heather talking2
    hide hunter_casual
    hide hunter compassion4
    with dissolve

    show yuri_camp_cap at left2
    show yuri sad1 at left2
    show keitaro_camp at right2
    show keitaro compassion2 at right2
    with move

    hide keitaro_camp
    hide keitaro compassion2
    show keitaro2_camp at right2
    show keitaro2 sad5 at right2
    k "..."

    show keitaro2 sad3 at right2
    voice audio.keitaro_v_sniff1a
    k "*sniff*"

    voice audio.yuri_v_sad2a
    yu "Aww, Keitaro… Don’t cry…"

    show yuri worry1 at left2
    voice audio.yuri_v_counsel1a
    yu "You know all of us were gonna leave this camp soon enough… It just so happened Hunter went home a little earlier…."

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_sigh1
    k "I… I can understand him leaving early…"

    show keitaro2 sad6 at right2
    voice audio.keitaro_v_but1
    k "But what’s making me feel so sad is how his parents didn't even give him a chance to do what he wanted…"

    show keitaro2 sad4 at right2
    k "I thought what we did was enough to show them just how much Hunter wanted to follow his dreams… But I guess it wasn’t…"

    show yuri sad1 at left2
    voice audio.yuri_v_counsel2a
    yu "Please don’t blame yourself like this, Keitaro… You did everything you could for Hunter's happiness…"

    show keitaro2 sad5 at right2
    voice audio.keitaro_v_sniff2b
    k "*cries*"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}It felt so sad to say goodbye to Hunter like this…{/i}"
    k "{i}It’s true that all good things come to an end.{/i}"
    k "{i}But the reason it hurt so much for me is because I never told Hunter just how much I really loved him… {/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.movie_cutscene("images/Credits Camp Buddy Resized.webm")
    $ renpy.pause (3.0, hard=True)

    scene cg white with dissolve
    k "{i}Almost a year has passed, and it’s almost time for summer vacation again…{/i}"
    k "{i}I was so busy with my school life that it’s been rare for me to keep in touch with Hunter or any of the friends I met in Camp Buddy.{/i}"
    k "{i}Unfortunately, I haven’t heard from Hunter ever since...{/i}"
    k "{i}I guess… Hunter’s parents totally stopped him from communicating with us…{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}I received mail from Camp Buddy right after the school semester ended, inviting me to join again this summer.{/i}"
    k "{i}But I thought to myself…{/i}"
    k "{i}What’s the point of coming back if Hunter won’t be there with me…?{/i}"
    k "{i}Things will never be the same without him…{/i}"
    k "{i}And with that, I decided to decline the offer, and let things stay as they are.{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}I guess everything that happened last summer… {/i}"
    k "{i}May have just been the greatest memory I will someday forget…{/i}"

    $ persistent.routes_completed.append("hunter")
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
