label day23_natsumi:
    $ day = timeline_day23
    $ day_num = "Day 23"
    $ time = timeline_timeday
    $ location = location_campsite
    scene bg_campsiteday with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show natsumi_camp at center
    show natsumi talking1 at center
    show naoto_camp at right
    show naoto normal1 at right
    voice audio.natsumi_v_greeting3b
    n "Good morning, Naoto!"

    show naoto talking1 at right
    voice audio.naoto_v_natsumi1
    na "There you are, Natsumi! And I see you finally got our sleepyhead up!"

    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at left
    show keitaro2 awkward1 at left
    voice audio.keitaro_v_apology2
    k "I’m sorry I’m so late…!"

    show naoto smile2 at right
    voice audio.naoto_v_response3b
    na "No problem, Keitaro. My little bro here insisted that we let you sleep in a little bit more! Isn’t that sweet~?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at center
    show natsumi2 confused4 at center
    voice audio.natsumi_v_conjunction1
    n "A-Anyway, Naoto…! I noticed that shirt you’re wearing… Where did that come from?"

    show naoto talking4 at right
    voice audio.naoto_v_surprised1b
    na "Oh! You mean my volunteer uniform? Yoshi gave one to me to wear around camp!"

    show naoto talking1 at right
    voice audio.naoto_v_conjunction2a
    na "I actually started helping him and Aiden out with chores earlier this morning while you guys were preparing!"
    na "They told me a lot of things about you, Natsumi! I didn’t know you were so active with daily camp maintenance! That’s really hardworking of you~!"

    show natsumi2 thinking2 at center
    voice audio.natsumi_v_thinking2a
    n "Ah… Thanks, I guess."

    show naoto grin1 at right
    voice audio.naoto_v_confident1a1
    na "But you don’t have to worry about chores from now on! Big bro’s here to take over while you have some actual fun!"

    show keitaro2 thinking2 at left
    voice audio.keitaro_v_well2
    k "W-Well, Natsumi really didn’t mind doing them, Naoto. And he’s been enjoying his stay here all the same."

    show naoto laugh2 at right
    voice audio.naoto_v_laugh1c
    na "Haha! You guys really are adorable, you know? Looking out for each other like that~!"

    show keitaro2_camp at p5_1
    show keitaro2 normal1 at p5_1
    show natsumi2_camp at p5_2
    show natsumi2 normal1 at p5_2
    show naoto_camp at p5_3
    show naoto normal1 at p5_3
    with move

    show lee_camp at p5_4
    show lee talking3 at p5_4
    show seto_camp at p5_5
    show seto normal1 at p5_5
    with dissolve

    voice audio.lee_v_greeting3
    l "Greetings! We have returned from mapping out the locations for our filming today."

    show seto talking3 at p5_5
    voice audio.seto_v_agree3b
    s "I’ve got the equipment fully set up too! We can start filming now! "

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at p5_1
    show keitaro smile1 at p5_1
    voice audio.keitaro_v_laugh4
    k "The weather’s perfect today, and it’s still really early, so I’m sure we can get a lot of things done."

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree2a
    na "That’s right! Now, time to get your blood all pumped and running! We have a big day ahead of us!"
    na "To get this show on the road, let’s have a quick recap of our progress so far!"

    show naoto talking2 at p5_3
    voice audio.naoto_v_thinking2a
    na "Yesterday, you guys finished filming the entrance sequence to Camp Buddy. "
    na "That means today we’ll be tackling its accommodations, followed by the health, fitness, recreation, and education portions of the video! "

    show seto talking2 at p5_5
    voice audio.seto_v_surprised3b
    s "Oh, so we’ll be filming inside one of the cabins today, right?"

    show lee talking1 at p5_4
    voice audio.lee_v_agree2a
    l "In all likelihood, yes. We’ll require a cabin in the most pristine of conditions."

    show seto talking1 at p5_5
    voice audio.seto_v_conjunction3a
    s "Well, I’d like to offer our cabin, but it’s really messy…"

    show keitaro surprised1 at p5_1
    voice audio.keitaro_v_oh3
    k "Oh! Natsumi keeps our cabin clean all the time! He checks on it from time to time throughout the day too."
    k "Right, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at p5_2
    show natsumi laugh1 at p5_2
    voice audio.natsumi_v_agree4a
    n "Oh! Yes, it’s part of my daily routine, actually. "

    show lee talking1 at p5_4
    voice audio.lee_v_amazed2
    l "As expected from Natsumi! Prim, proper, and well-organized! I suppose we’ve found our first shooting area!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree1c1
    na "Oh, let’s get to filming then!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_cabin_mess2_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show lee_camp at p5_1
    show lee surprised1 at p5_1
    show seto_camp at p5_2
    show seto talking2 at p5_2
    show naoto_camp at p5_3
    show naoto surprised1 at p5_3
    show keitaro_camp at p5_4
    show keitaro surprised1 at p5_4
    show natsumi_camp at p5_5
    show natsumi surprised1 at p5_5
    voice audio.seto_v_surprised3c
    s "Oh. I thought you said your cabin was tidy, Keitaro?"

    voice audio.lee_v_surprised4a
    l "My word! This whole area is even filthier than our cabin, Seto! "

    show naoto talking1 at p5_3
    voice audio.naoto_v_natsumi5a
    na "Natsumi, I thought you said you made it a routine to keep this place clean."

    show natsumi panic1 at p5_5
    voice audio.natsumi_v_panic1
    n "I-I swear I tidied this place up before we left. Didn’t I, Keitaro?"

    hide keitaro_camp
    hide keitaro surprised1
    show keitaro2_camp at p5_4
    show keitaro2 confused1 at p5_4
    voice audio.keitaro_v_agree2
    k "Yeah, I even saw you triple-check this place was spotless before we met up with everyone…"

    hide natsumi_camp
    hide natsumi panic1
    show natsumi2_camp at p5_5
    show natsumi2 sigh1 at p5_5
    voice audio.natsumi_v_sigh2
    n "*sigh* I’m pretty sure Yoichi made this mess by goofing around in the cabin again after we left…"

    show naoto laugh1 at p5_3
    voice audio.naoto_v_laugh1d
    na "Haha! Are you sure you just didn’t forget to clean, Natsumi? I mean we can understand!"

    show natsumi2 panic2 at p5_5
    voice audio.natsumi_v_denial2
    n "N-No! I really did clean it! J-Just give me a little time to tidy this place up again."

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree1b
    na "Alright then, let me help you!"

    show natsumi2 awkward1 at p5_5
    voice audio.natsumi_v_i3
    n "I-I can do it…! "

    hide natsumi2_camp
    hide natsumi2 awkward1
    with dissolve

    show naoto laugh1 at p5_3
    voice audio.naoto_v_laugh2a
    na "Haha! And there he goes, trying too hard like always."
    na "He always tries to show how independent he can be even when he could use the help. "

    show keitaro2 talking2 at p5_4
    voice audio.keitaro_v_but1
    k "But all of us here at camp know Natsumi’s really reliable, Naoto."

    show seto thinking2 at p5_2
    voice audio.seto_v_thinking3c
    s "I guess Natsumi’s a different guy back home, huh? "

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree3b
    na "You could say that. I can’t even remember the last time he asked me for help."

    hide keitaro2_camp
    hide keitaro2 talking2
    show keitaro_camp at p5_4
    show keitaro talking2 at p5_4
    voice audio.keitaro_v_conjunction1c
    k "Anyway, let's just give Natsumi a few minutes - he'll have everything picked up!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree2b
    na "Sure thing!"

    scene bg_cabin_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show lee_camp at p5_1
    show lee normal1 at p5_1
    show seto_camp at p5_2
    show seto normal1 at p5_2
    show naoto_camp at p5_3
    show naoto normal1 at p5_3
    show keitaro_camp at p5_4
    show keitaro normal1 at p5_4
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_greeting2
    n "…Everything’s clean again, guys! We can start filming here now! "

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree1c1
    na "Alright! Good to know! "

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show naoto talking1 at p5_3
    voice audio.naoto_v_rush1c
    na "Places, everyone! Let’s get this started!"

    show lee_camp at p5_4
    show lee normal1 at p5_4
    show seto_camp at p5_3
    show seto normal1 at p5_3
    show naoto_camp at p5_5
    show naoto normal1 at p5_5
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show natsumi_camp at p5_1
    show natsumi normal1 at p5_1
    with move

    show cg_blur at truecenter
    show fx_natsumifr1 at fx_pos
    play music camping_time loop

    voice audio.naoto_v_agree1c2
    na "Alright, Natsumi. I hope you’ve memorized your script! It’s not much, but Lee will be here to help you out with these cues just in case."

    voice audio.naoto_v_seto1
    na "Also, Seto, please make sure that the mic is off frame, okay?"

    voice audio.naoto_v_keitaro2
    na "And Keitaro, don’t forget! Steady hands and proper focus, alright? Make sure everything’s perfect!"

    voice audio.naoto_v_action1a
    na "And… action!"

    hide fx_natsumifr1
    show fx_natsumifr2 at fx_pos
    voice audio.natsumi_v_greeting2
    n "“Hi! Welcome to Camp Buddy! A place where you can experience the adventure of a lifetime!” "

    voice audio.natsumi_v_unsure1
    n "\"Here at camp, we offer—\""

    voice audio.naoto_v_cut1b
    na "Okay, cut! "

    hide fx_natsumifr2
    show fx_natsumifr3 at fx_pos
    voice audio.naoto_v_natsumi5a
    na "Natsumi, you’ve gotta speak with more enthusiasm! You sound like one of those text-to-speech robot voices!"
    na "Remember: Since you’re the audience’s tour guide in this video, you have to smile and have a really friendly tone!"

    voice audio.natsumi_v_agree3b
    n "R-Right… I’m sorry!"

    voice audio.naoto_v_agree1d
    na "Okay, again! "

    voice audio.naoto_v_action1b2
    na "And… action!"

    hide fx_natsumifr3
    show fx_natsumifr4 at fx_pos
    voice audio.natsumi_v_greeting2
    n "“Hi! Welcome to Camp buddy! A place where you can experience the adventure of a lifetime!” "

    voice audio.natsumi_v_denial3b
    n "\"Here at offer, we camp—\" I mean… \"Here at camp, we offer—\""

    voice audio.naoto_v_cut1b
    na "Okay, cut!"

    hide fx_natsumifr4
    show fx_natsumifr5 at fx_pos
    voice audio.natsumi_v_apology1
    n "I’m sorry! I just got a little sidetracked there…!"

    voice audio.naoto_v_natsumi3
    na "Focus, Natsumi! Eyes on the cue board!"

    voice audio.natsumi_v_agree2a
    n "O-Okay…"

    voice audio.naoto_v_agree1c3
    na "One more time!"

    voice audio.naoto_v_action1c2
    na "Annnd… action!"

    hide fx_natsumifr5
    show fx_natsumifr6 at fx_pos
    voice audio.seto_v_keitaro5
    s "Psst, Keitaro. Is Natsumi okay? He seems a little shaky today."

    voice audio.keitaro_v_aah1
    k "Ahh, I’m not sure either, Seto…"

    voice audio.seto_v_thinking3d
    s "It’s just really weird seeing him make mistakes like these. He usually gets things done perfectly and on the first try!"

    voice audio.keitaro_v_well2
    k "W-Well, maybe he just needs a little time to adjust."

    voice audio.naoto_v_cut1a
    na "CUT!!"

    hide cg_blur
    hide fx_natsumifr6
    with dissolve

    show lee awkward1 at p5_4
    show seto awkward1 at p5_3
    show naoto confused2 at p5_5
    hide keitaro_camp
    hide keitaro normal1
    show keitaro2_camp at p5_2
    show keitaro2 awkward1 at p5_2
    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p5_1
    show natsumi2 sad1 at p5_1
    voice audio.naoto_v_natsumi1
    na "Natsumi, why do you keep looking away from the camera?"
    na "You should always maintain eye contact with the viewers so it would feel like you’re talking to them personally."

    show lee thinking2 at p5_4
    voice audio.lee_v_thinking2b
    l "I do suppose Natsumi was adjusting his line of sight a little too much that it could possibly be perceived as a distraction…"

    show natsumi2 sad2 at p5_1
    voice audio.natsumi_v_apology1
    n "I’m sorry, everyone. Let me try again."

    show keitaro2 thinking1 at p5_2
    voice audio.keitaro_v_thinking2
    k "U-Umm… Naoto, I think that last take was alright. Was there really anything wrong with it?"

    show seto talking3 at p5_3
    voice audio.seto_v_agree3b
    s "Yeah, it looked fine to me too. I’m pretty sure we can edit the bad parts out later anyway~!"

    show naoto talking1 at p5_5
    voice audio.naoto_v_seto3a
    na "Good call, Seto. I guess we can just clean up the flaws in post-production. "
    na "This’ll have to do for now since we still have much more to film today!"

    show naoto talking1 at p5_5
    voice audio.naoto_v_rush1d
    na "Okay, let’s wrap things up and proceed to the next part of the video! "
    na "Our next filming location should be the obstacle course! Seto, Lee, could you two come with me and help clear out enough space for our next shoot?"

    show seto talking1 at p5_3
    voice audio.seto_v_agree5b
    s "Gotcha!"

    show naoto talking1 at p5_5
    voice audio.naoto_v_natsumi1
    na "Natsumi, I’ll leave the equipment here for you to move, alright?"
    na "Alright, guys! Let’s go!"

    hide naoto_camp
    hide naoto talking1
    hide seto_camp
    hide seto talking1
    hide lee_camp
    hide lee thinking2
    with dissolve

    show natsumi2_camp at left2
    show natsumi2 sad1 at left2
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    with move

    voice audio.keitaro_v_natsumi3
    k "Natsumi, you okay?"

    show natsumi2 shy2 at left2
    voice audio.natsumi_v_surprised2
    n "O-Oh, yeah, Keitaro. I’m just feeling a little shaky today. "
    n "I didn’t realize acting was so hard! I should’ve practiced when I had the chance."

    hide keitaro2_camp
    hide keitaro2 worry1
    show keitaro_camp at right2
    show keitaro compassion3 at right2
    voice audio.keitaro_v_conjunction2c
    k "I actually think you did alright, considering you have such a pressuring role!"

    show natsumi2 compassion1 at left2
    voice audio.natsumi_v_keitaro5
    n "T-Thanks for understanding, Keitaro."
    n "I’m sure I’ll pick it up soon. I just need a little more time to learn everything better."

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, of course, Natsumi. I’m sure your brother just knows more about this because he’s had experience with it before. "

    show keitaro talking2 at right2
    voice audio.keitaro_v_but1
    k "But since this is your first time, it’s only natural you’re still getting used to it. I’m sure everyone understands that! "

    hide natsumi2_camp
    hide natsumi2 compassion1
    show natsumi_camp at left2
    show natsumi compassion1 at left2
    voice audio.natsumi_v_gratitude3
    n "Thank you, Keitaro. I can always count on you to help me see the positive side to everything."

    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction1
    n "Anyway, we better catch up with everyone! I still have to carry all this equipment after all."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, let me carry them for you instead, Natsumi~! "
    k "You can just prep yourself for the next shoot! Besides, you can’t turn out all sweaty and worn-out in front of the camera, right? "

    show natsumi compassion2 at left2
    voice audio.natsumi_v_agree5a
    n "A-Alright, Keitaro! Thanks again!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_obstacle_day with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show seto_camp at p8_6
    show seto normal1 at p8_6
    show lee_camp at p8_7
    show lee normal1 at p8_7
    show naoto_camp at p8_8
    show naoto talking4 at p8_8

    show natsumi_camp at p8_1
    show natsumi normal2 at p8_1
    show keitaro_camp at p8_2
    show keitaro normal2 at p8_2
    voice audio.naoto_v_rush1a
    na "Come on! Better pick up the pace, Natsumi!"

    show natsumi_camp at p5_1
    show natsumi awkward1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal2 at p5_2
    show seto_camp at p5_3
    show seto normal1 at p5_3
    show lee_camp at p5_4
    show lee normal1 at p5_4
    show naoto_camp at p5_5
    show naoto normal1 at p5_5
    with move

    voice audio.natsumi_v_surprised4a
    n "R-Right! "

    show naoto talking1 at p5_5
    voice audio.naoto_v_agree1d
    na "Okay! Now that everyone’s here, the next scene we’re gonna film has to tackle promoting the camp’s recreational activities! "
    na "We should highlight all the outdoor activities offered by the camp in each scene. "

    show naoto thinking1 at p5_5
    voice audio.naoto_v_thinking2a
    na "Camp Buddy has tons of activities like rope climbing, track and field, rock climbing, swimming, boating, fishing and of course… camping! "
    na "So, we’ll be filming short scenes wherein you’ll be doing all those corresponding activities, Natsumi. "

    show naoto talking1 at p5_5
    voice audio.naoto_v_conjunction3b
    na "And you don’t have to worry much about script reading this time since this session is jam-packed with action!"

    show lee confident2 at p5_4
    voice audio.lee_v_thinking1
    l "According to our storyboard, we need two actors to convey the spirit of competition to our viewers."
    l "And to make that work, we need a volunteer to compete with Natsumi on screen."

    show lee talking1 at p5_4
    voice audio.lee_v_conjunction1a
    l "Let me just preface this all with the fact that I definitely will decline the role as I’m quite incapable of any strenuous physical activity. "
    l "We want to impress our audience not depress them. "

    show seto thinking1 at p5_3
    voice audio.seto_v_thinking3b
    s "Hmm… As much as I wanna compete with Natsumi, I’m a really bad actor. So you guys better not be thinking of me."

    show lee talking2 at p5_4
    voice audio.lee_v_surprised1b
    l "Oh! How about you, Mr. Naoto? You’ve got experience in acting, right?"

    show naoto talking2 at p5_5
    voice audio.naoto_v_conjunction1a
    na "Well, I actually wouldn’t mind."

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p5_1
    show natsumi2 talking2 at p5_1
    voice audio.natsumi_v_wait4
    n "W-Wait, can’t we let someone else take the role? Like Keitaro…?"

    show naoto compassion3 at p5_5
    voice audio.naoto_v_compassion1a
    na "Aww, why don’t you want me in the role, Natsumi? Are you scared I might beat you by a landslide?"

    show natsumi2 awkward1 at p5_1
    n "..."

    show naoto laugh1 at p5_5
    voice audio.naoto_v_laugh1c
    na "Hahaha! I’m just kidding, bro! "
    na "Though I guess I see your point. I might look way too mature to be competing with a camper for the ad."

    show seto laugh2 at p5_3
    voice audio.seto_v_laugh1b
    s "Hahaha! You bet! That’d be so awkward!"

    show lee thinking1 at p5_4
    voice audio.lee_v_thinking2b
    l "I guess that only really leaves us with Keitaro here as our second actor. As long as he agrees, we should be set!"

    show naoto talking1 at p5_5
    voice audio.naoto_v_agree3d
    na "Our little cameraman is cute enough to be an actor himself! "

    show keitaro panic1 at p5_2
    voice audio.keitaro_v_aah2
    k "A-Ah, I’d love to help out! But who will be in charge of the camera?"

    show naoto talking2 at p5_5
    voice audio.naoto_v_seto3a
    na "Well, since we won’t be needing Seto to hold a boom mic for this scene, he can operate the camera. That shouldn’t be a problem, right Seto? "

    show seto laugh2 at p5_3
    voice audio.seto_v_response2d
    s "Hehe, sure, Naoto. I’m just as good with video too!"

    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at p5_2
    show keitaro2 thinking2 at p5_2
    voice audio.keitaro_v_okay1
    k "Okay, I guess…"

    show naoto talking1 at p5_5
    voice audio.naoto_v_agree1c3
    na "Alright! Then it’s settled! Let’s get into places, everyone!"

    show natsumi2_camp at p9_2
    show natsumi2 normal2 at p9_2
    show keitaro2_camp at p9_3
    show keitaro2 normal2 at p9_3
    show naoto_camp at p5_4
    show naoto normal1 at p5_4
    show lee_camp at p5_5
    show lee normal1 at p5_5
    with move

    show cg_blur at truecenter
    show fx_natsumifr7 at fx_pos

    voice audio.naoto_v_thinking2a
    na "Okay, so our first scene of the batch will be rock climbing! I want you guys to make it look as action-packed as you can, alright? "

    voice audio.naoto_v_action1a
    na "In three, two, one… Action! "

    hide fx_natsumifr7
    show fx_natsumifr8 at fx_pos
    na "Make it look as real as you can, guys!"

    voice audio.naoto_v_keitaro2
    na "That’s good, Keitaro! Amazing form! Keep that up! "

    voice audio.naoto_v_natsumi2
    na "Natsumi, try to keep up with Keitaro please!"

    voice audio.natsumi_v_question3b
    n "W-What?"

    voice audio.naoto_v_cut1b
    na "Okay, cut!"

    hide fx_natsumifr8
    show fx_natsumifr9 at fx_pos
    voice audio.naoto_v_natsumi10
    na "Natsumi, you were going too fast! The scene came out looking way too scripted! "
    na "You’re not the only actor this time! You need to keep your pace the same as Keitaro's so that it looks natural!"

    voice audio.seto_v_natsumi1
    s "Natsumi, maybe you can get a little bit closer to Keitaro so that you can see where he is better?"

    voice audio.natsumi_v_apology2
    n "Okay. Sorry about that, guys."

    voice audio.naoto_v_agree1c3
    na "Alright! Let’s do it again!"

    voice audio.naoto_v_action1a
    na "And… action! "

    hide fx_natsumifr9
    show fx_natsumifr10 at fx_pos

    na "Okay! Great! Keep going, you guys!"

    voice audio.naoto_v_cut2a
    na "And… cut!"

    hide cg_blur
    hide fx_natsumifr10
    with dissolve

    show naoto talking1 at p5_4
    show natsumi2 awkward1 at p9_2
    voice audio.naoto_v_keitaro2
    na "Keitaro, that was perfect! Good job! You’re a natural at this! "

    show naoto talking2 at p5_4
    voice audio.naoto_v_natsumi5b
    na "Natsumi, you were a little stiff, but that should do for now! Just step up your game for the next scenes, alright?"

    show natsumi2 awkward3 at p9_2
    n "..."

    show keitaro2 worry2 at p9_3
    k "{i}(Natsumi…){/i}"

    show naoto talking1 at p5_4
    voice audio.naoto_v_rush1c
    na "Let’s move on to the next highlight, shall we?"

    scene cg black with fade
    k "{i}As we continued filming through the rest of the day, I started noticing Natsumi get more and more stressed with the activity highlights.{/i}"
    k "{i}Naoto also seemed so much stricter on Natsumi than the rest of the film crew now.{/i}"
    k "{i}I knew Natsumi was trying his best… But it didn’t seem like Naoto was giving him much credit for anything...{/i}"
    k "{i}M-Maybe, it was just their way of showing their brotherly love?{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}We actually got to finish each of the activity highlights by sundown, even though Naoto’s demand for retakes took up a lot more time than needed.{/i}"
    k "{i}At the end of the day, Natsumi and I were feeling really exhausted. {/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_obstacle_sunset with fade
    $ location = location_training
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show lee_camp at p5_1
    show lee normal1 at p5_1
    show seto_camp at p5_2
    show seto normal1 at p5_2
    show naoto_camp at p5_3
    show naoto talking1 at p5_3
    show keitaro2_camp at p5_4
    show keitaro2 awkward1 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 sad1 at p5_5
    voice audio.naoto_v_agree1c2
    na "Alright! That's a wrap for this film section!"

    show naoto relief4 at p5_3
    voice audio.naoto_v_relief1b
    na "Man, that took longer than I thought."

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_apology2
    n "I’m sorry for causing such a big delay, guys… "

    show naoto thinking1 at p5_3
    voice audio.naoto_v_thinking1a
    na "I guess this was just too much for you, huh?"

    show natsumi2 shy2 at p5_5
    voice audio.natsumi_v_unsure1c
    n "Well… if it weren’t for the retakes, we would’ve finished faster…"

    show naoto thinking2 at p5_3
    voice audio.naoto_v_thinking1a
    na "It’s not like we should settle for less for our promotional video either, Natsumi."

    $ shuffle_menu()
    $ working = False
    menu:
        na "It’s not like we should settle for less for our promotional video either, Natsumi.{fast}"
        "Stop arguing, you two.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_stopit1
            k "P-Please stop arguing, you two."

            show naoto talking4 at p5_3
            voice audio.naoto_v_surprised1a2
            na "Oh! We’re not arguing at all, Keitaro! Haha!"
        "Let's take a pause for now.":
            $ working = True
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_worry1b
            k "C-Calm down, you two. Maybe it’s time we take a pause for now."
        "Natsumi tried his best.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_naoto1b
            k "But Naoto… Natsumi did his best."

            show naoto talking2 at p5_3
            voice audio.naoto_v_agree2b
            na "Of course he did! But I know my little brother here is capable of a lot more!"
        "What Natsumi did was good enough.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry1 at p5_4
            voice audio.keitaro_v_naoto1b
            k "But Naoto… what Natsumi did was good enough for the video."

            show naoto talking2 at p5_3
            voice audio.naoto_v_agree2b
            na "Of course it is! I was just talking about his overall performance. I know my little brother here is capable of a lot more!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_conjunction1b
    na "I was just giving Natsumi here some constructive criticism! I want him to improve, after all!"

    show keitaro2 thinking1 at p5_4
    voice audio.keitaro_v_thinking2
    k "Are we gonna continue filming? It’s already sunset."

    show seto talking2 at p5_2
    voice audio.seto_v_conjunction3a
    s "Well… the only scenes left to film are mostly indoors. Maybe we can work on those instead?"

    show naoto talking2 at p5_3
    voice audio.naoto_v_disagree1a
    na "No can do, Seto. We’d still need natural lighting for those."

    show naoto talking1 at p5_3
    voice audio.naoto_v_but1c
    na "But luckily, we still have enough time to film the ending scene in advance!"
    na "I did plan ahead for it to be filmed during sunset. It gives the video a more organic feeling when we start it just after sunrise and end just before sunset. "
    na "That way, it’ll seem like the viewer will have spent the whole day in camp just from a short video."

    show lee grin1 at p5_1
    voice audio.lee_v_amazed2
    l "How perceptive of you, Mr. Naoto! You’re quite the talent at directing as well! "
    l "I’m sure no one among us could’ve ushered in that kind of creativity. Not even I."

    show naoto talking1 at p5_3
    voice audio.naoto_v_conjunction3b
    na "This final scene should be a little shorter than the rest so we might still have time to film it! "

    show naoto talking1 at p5_3
    na "It’ll take place at the entrance, so let’s head there, right away."

    hide naoto_camp
    hide naoto talking1
    hide lee_camp
    hide lee amazed2
    hide seto_camp
    hide seto talking2
    with dissolve

    show keitaro2_camp at p5_1
    show keitaro2 sigh1 at p5_1
    show natsumi2_camp at p5_2
    show natsumi2 confused2 at p5_2
    with move

    voice audio.natsumi_v_confused3e
    n "H-Huh…?"

    show natsumi2 confused2 at p5_2
    voice audio.natsumi_v_keitaroalright1
    n "Keitaro? Are you okay?"

    hide keitaro2_camp
    hide keitaro2 sigh1
    show keitaro_camp at p5_1
    show keitaro panic1 at p5_1
    voice audio.keitaro_v_aah2
    k "Ah, I’m alright! Just a little worn out, really. Carrying the equipment and filming the activity highlights over and over was really tiring."

    show natsumi2 sad2 at p5_2
    voice audio.natsumi_v_apology2a
    n "Oh, I’m really sorry! It’s my fault! I just couldn’t act the scenes out properly… "

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p5_2
    show natsumi shy2 at p5_2
    voice audio.natsumi_v_doubt3
    n "Maybe you wouldn’t be so tired if I was actually able to do this right. "
    n "At least, let me help you to carry the equipment this time. Your body must be aching right now."

    hide keitaro_camp
    hide keitaro panic1
    show keitaro2_camp at p5_1
    show keitaro2 compassion1 at p5_1
    voice audio.keitaro_v_well2
    k "Well, I’m sure yours is too… We went all out on that action shoot together after all! Hahaha!"

    hide natsumi_camp
    hide natsumi shy2
    show natsumi2_camp at p5_2
    show natsumi2 sad1 at p5_2
    voice audio.natsumi_v_conjunction8b
    n "There's one more scene to film. Think you're still up for it?"

    hide keitaro2_camp
    hide keitaro2 compassion1
    show keitaro_camp at p5_1
    show keitaro smile2 at p5_1
    voice audio.keitaro_v_dontworry1
    k "I think I’m good! Don’t worry! I don’t want to slow you guys down."

    show natsumi2 compassion2 at p5_2

    n "Okay, great! Let’s join up with them, shall we?"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_sure1
    k "Sure, Natsumi! Right behind you! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_sunset with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show natsumi_camp at p5_1
    show natsumi normal2 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal2 at p5_2
    show seto_camp at p5_3
    show seto normal1 at p5_3
    show lee_camp at p5_4
    show lee normal1 at p5_4
    show naoto_camp at p5_5
    show naoto talking1 at p5_5
    voice audio.naoto_v_agree1c3
    na "Okay, great! Now that everyone’s here, let’s get to filming this last scene for the day!"
    na "We don’t have that much time, so we need to wrap this up quickly before the sun completely sets!"

    show naoto talking1 at p5_5
    voice audio.naoto_v_rush1d
    na "Let’s get into position, everyone!"

    show naoto talking4 at p5_5
    voice audio.naoto_v_action1c2
    na "In three! Two! One! Action! "

    show cg_blur at truecenter
    show fx_natsumifr11 at fx_pos

    voice audio.natsumi_v_therewego1
    n "\"And that's it for our tour of Camp Buddy! We hope you enjoyed it, and if you'd like to come adventures your own experience here-\""

    hide fx_natsumifr11
    show fx_natsumifr12 at fx_pos
    voice audio.naoto_v_cut1b
    na "Okay, cut! Natsumi, the line is, \"Come experience your own adventures here.\""

    voice audio.natsumi_v_surprised1
    n "Oh! S-Sorry, I got it mixed up!"

    voice audio.naoto_v_sigh1b
    na "*sigh* One more time then!"

    voice audio.naoto_v_action1c2
    na "Take two! And… action! "

    hide fx_natsumifr12
    show fx_natsumifr13 at fx_pos
    voice audio.natsumi_v_conjunction8c
    n "\"And that's it for our tour of Camp Buddy! We hope you enjoyed it, and if you'd like to come experience your own adventures here, please don’t hesitate to give the camp a visit or…\""

    voice audio.natsumi_v_thinking2a
    n "Uh… "

    hide fx_natsumifr13
    show fx_natsumifr14 at fx_pos
    voice audio.naoto_v_cut1a
    na "Okay, cut! Natsumi! That was terrible! Focus!"

    voice audio.natsumi_v_apology2
    n "S-Sorry… I seem to be forgetting my words."

    voice audio.lee_v_thinking2b
    l "Maybe the cue board will be of some assistance to help you recall your words."

    voice audio.seto_v_natsumi4
    s "Natsumi, I think you need to relax. You seem stressed out."

    voice audio.naoto_v_sigh1c
    na "We don’t have all day! The sun is already setting! I know you’re better than this!"

    voice audio.naoto_v_action1a
    na "Okay, take three… Action!"

    hide cg_blur
    hide fx_natsumifr14
    with dissolve

    show natsumi worry1 at p5_1
    show naoto annoyed1 at p5_5
    show lee awkward1 at p5_4
    show keitaro worry1 at p5_2
    show seto talking1 at p5_3
    voice audio.seto_v_keitaro4
    s "Keitaro, is Natsumi really alright? His acting has been off since morning... I’ve never seen him like this before. Should we do something?"

    $ shuffle_menu()
    $ working = False
    menu:
        s "Keitaro, is Natsumi really alright? His acting has been off since morning... I’ve never seen him like this before. Should we do something?{fast}"
        "Guide Natsumi and give him feedback.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at p5_2
            show keitaro2 thinking1 at p5_2
            voice audio.keitaro_v_thinking2
            k "Umm… Excuse me, guys! I need to say something to Natsumi."

            show naoto angry2 at p5_5
            voice audio.naoto_v_cut1b
            na "Ah, please go ahead, Keitaro! CUT!"

            show natsumi_camp at p9_2
            show natsumi sad1 at p9_2
            show keitaro2_camp at p9_3
            show keitaro2 worry1 at p9_3
            with move

            voice audio.keitaro_v_natsumi4
            k "I know you’re exhausted from the physical shoot earlier, and you’re really pressured right now but…"

            show keitaro2 thinking1 at p9_3
            voice audio.keitaro_v_thinking1
            k "I think you should try and follow Naoto’s guidance. That way, we’ll finish faster and you can get some rest, Natsumi."

            show natsumi shy2 at p9_2
            voice audio.natsumi_v_but4
            n "But I can still do it! Let me try one more time! "

            show naoto sad2 at p5_5
            voice audio.naoto_v_apology1c2
            na "I’m sorry, but I’m going to have to disagree. I don’t think Natsumi can get it together at this point. He’s obviously having too hard a time."

            show naoto thinking2 at p5_5
            voice audio.naoto_v_thinking1d
            na "I think we should consider having another actor cover for him."

            show natsumi awkward4 at p9_2
            n "...!"

            show lee thinking1 at p5_4
            voice audio.lee_v_thinking3a1
            l "But won’t that conflict with the storyboard we made, Mr. Naoto? I think it’s only fitting that Natsumi close the video since he was the one featured in the opening sequence…"

            show naoto talking4 at p5_5
            voice audio.naoto_v_surprised1a2
            na "Oh! I just had an idea! We can let Keitaro here take over!"
            na "He already appeared plenty in the scenes before, and he managed to deliver his lines really well too!"

            show naoto talking2 at p5_5
            voice audio.naoto_v_keitaro6
            na "Are you up for it, Keitaro?"

            show keitaro2 worry1 at p9_3
            voice audio.keitaro_v_unsure4b
            k "I don’t mind, but are you guys sure…? And is it alright with you, Natsumi…?"

            hide natsumi_camp
            hide natsumi awkward4
            show natsumi2_camp at p9_2
            show natsumi2 sad1 at p9_2
            voice audio.natsumi_v_compassion6a
            n "It’s fine…"

            show seto talking1 at p5_3
            voice audio.seto_v_natsumi3
            s "Maybe you should go ahead back to the cabin, Natsumi? I mean, you look really beat! "

            show natsumi2 thinking1 at p9_2
            voice audio.natsumi_v_thinking2a
            n "Can I least stay and watch until you guys finish?"
        "Calm Natsumi down.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at p5_2
            show keitaro2 thinking1 at p5_2
            voice audio.keitaro_v_thinking2
            k "Umm… Excuse me, guys! I want to say something to Natsumi."


            show naoto angry2 at p5_5
            voice audio.naoto_v_cut1b
            na "Ah, please go ahead, Keitaro! CUT!"

            show natsumi_camp at p9_2
            show natsumi sad1 at p9_2
            show keitaro2_camp at p9_3
            show keitaro2 worry1 at p9_3
            with move

            voice audio.keitaro_v_natsumi4
            k "I know you’re exhausted from the physical shoot earlier, and you’re really pressured right now…"
            k "You can try and take some deep breaths for now, Natsumi. "

            show keitaro2 talking1 at p9_3
            voice audio.keitaro_v_well1
            k "It’ll calm you down, and you’ll be able to finish this so you can get some rest soon."

            show naoto sad2 at p5_5
            voice audio.naoto_v_apology1c2
            na "I’m sorry, but I’m going to have to disagree. I don’t think Natsumi can get it together at this point. He’s obviously having too hard a time."

            show naoto thinking2 at p5_5
            voice audio.naoto_v_thinking1d
            na "I think we should consider having another actor cover for him."

            show natsumi awkward4 at p9_2
            n "...!"

            show lee thinking1 at p5_4
            voice audio.lee_v_thinking3a1
            l "But won’t that conflict with the storyboard we made, Mr. Naoto? I think it’s only fitting that Natsumi close the video since he was the one featured in the opening sequence…"

            show naoto talking4 at p5_5
            voice audio.naoto_v_surprised1a2
            na "Oh! I just had an idea! We can let Keitaro here take over!"
            na "He already appeared plenty in the scenes before, and he managed to deliver his lines really well too!"

            show naoto talking2 at p5_5
            voice audio.naoto_v_keitaro6
            na "Are you up for it, Keitaro?"

            show keitaro2 worry1 at p9_3
            voice audio.keitaro_v_unsure4b
            k "I don’t mind, but are you guys sure…? And is it alright with you, Natsumi…?"

            hide natsumi_camp
            hide natsumi awkward4
            show natsumi2_camp at p9_2
            show natsumi2 sad1 at p9_2
            voice audio.natsumi_v_compassion6a
            n "It’s fine…"

            show seto talking1 at p5_3
            voice audio.seto_v_natsumi3
            s "Maybe you should go ahead back to the cabin, Natsumi? I mean, you look really beat! "

            show natsumi2 thinking1 at p9_2
            voice audio.natsumi_v_thinking2a
            n "Can I least stay and watch until you guys finish?"
        "Take over.":
            $ working = True
            $ score_natsumi += 1
            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at p5_2
            show keitaro2 thinking1 at p5_2
            voice audio.keitaro_v_thinking2
            k "Umm… Excuse me, guys! I want to say something…!"

            show naoto angry2 at p5_5
            voice audio.naoto_v_cut1b
            na "Ah, please go ahead, Keitaro! CUT!"

            show natsumi_camp at p9_2
            show natsumi sad1 at p9_2
            show keitaro2_camp at p9_3
            show keitaro2 worry1 at p9_3
            with move

            voice audio.keitaro_v_well2
            k "Natsumi looks exhausted from the physical shoot earlier, and I think he’s way too pressured right now…"

            hide natsumi_camp
            hide natsumi worry1
            show natsumi2_camp at p9_2
            show natsumi2 sad1 at p9_2
            voice audio.natsumi_v_keitaro5
            n "K-Keitaro..."

            show keitaro2 thinking1 at p9_3
            voice audio.keitaro_v_thinking1
            k "Can I take over Natsumi’s part for this scene at least?"

            show lee talking1 at p5_4
            voice audio.lee_v_thinking2b
            l "But won’t that conflict with the storyboard we made, Mr. Naoto? I think it’s only fitting that Natsumi close the video since he was the one featured in the opening sequence…"

            show naoto talking2 at p5_5
            voice audio.naoto_v_conjunction2a
            na "Keitaro has a point, though. Besides, he’s already appeared plenty in the scenes before, and he managed to deliver his lines really well too!"

            show keitaro2 talking1 at p9_3
            voice audio.keitaro_v_well1
            k "I really don’t mind as long as it’s alright with Natsumi…!"

            show natsumi2 talking2 at p9_2
            voice audio.natsumi_v_compassion6a
            n "I-It’s alright… But are you sure about this, Keitaro?"

            show keitaro2 talking1 at p9_3
            voice audio.keitaro_v_agree2
            k "Yeah, I’m sure! You can go back to the cabin for now and get some rest."

            show natsumi2 thinking1 at p9_2
            voice audio.natsumi_v_unsure1a
            n "W-Well… Can I least stay and watch until you guys finish?"
        "Let Natsumi get some rest.":
            $ working = True
            $ score_natsumi += 2
            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at p5_2
            show keitaro2 thinking1 at p5_2
            voice audio.keitaro_v_thinking2
            k "Umm… Excuse me, guys! I need to say something…!"

            show naoto angry2 at p5_5
            voice audio.naoto_v_cut1b
            na "Ah, please go ahead, Keitaro! CUT!"

            show natsumi_camp at p9_2
            show natsumi sad1 at p9_2
            show keitaro2_camp at p9_3
            show keitaro2 worry1 at p9_3
            with move

            voice audio.keitaro_v_well2
            k "Natsumi looks exhausted from the physical shoot earlier, and I think he’s way too pressured right now…"

            hide natsumi_camp
            hide natsumi worry1
            show natsumi2_camp at p9_2
            show natsumi2 sad1 at p9_2
            voice audio.natsumi_v_keitaro5
            n "K-Keitaro..."

            show keitaro2 thinking1 at p9_3
            voice audio.keitaro_v_thinking5a
            k "Can we wrap up filming for today and let him get some rest?"

            show naoto thinking1 at p5_5
            voice audio.naoto_v_thinking1c
            na "Hmm… But this scene is actually really short, Keitaro! This shouldn’t take long at all! "

            show keitaro2 thinking1 at p9_3
            voice audio.keitaro_v_thinking1
            k "Then what if I cover for him instead…?"

            show lee talking1 at p5_4
            voice audio.lee_v_thinking2b
            l "But won’t that conflict with the storyboard we made, Mr. Naoto? I think it’s only fitting that Natsumi close the video since he was the one featured in the opening sequence…"

            show naoto talking2 at p5_5
            voice audio.naoto_v_conjunction2a
            na "Keitaro has a point, though. Besides, he’s already appeared plenty in the scenes before, and he managed to deliver his lines really well too!"

            show keitaro2 talking1 at p9_3
            voice audio.keitaro_v_well1
            k "I really don’t mind as long as it’s alright with Natsumi…!"

            show natsumi2 talking2 at p9_2
            voice audio.natsumi_v_compassion6a
            n "I-It’s alright… But are you sure about this, Keitaro?"

            show keitaro2 talking1 at p9_3
            voice audio.keitaro_v_agree2
            k "Yeah, I’m sure! You can go back to the cabin for now and get some rest."

            show natsumi2 thinking1 at p9_2
            voice audio.natsumi_v_unsure1a
            n "W-Well… Can I least stay and watch until you guys finish?"
    hide keitaro2_camp
    hide keitaro2 talking1
    hide keitaro2 worry1
    show keitaro_camp at p9_3
    show keitaro talking1 at p9_3
    voice audio.keitaro_v_agree2
    k "Of course! As long as you’re relaxed!"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p9_2
    show natsumi compassion1 at p9_2
    voice audio.natsumi_v_gratitude3
    n "Alright… Thank you, Keitaro. "

    show naoto talking1 at p5_5
    voice audio.naoto_v_agree1c2
    na "It’s settled then! Keitaro will be our actor for the ending sequence."

    show naoto talking1 at p5_5
    voice audio.naoto_v_laugh1d
    na "Places, everyone! I'll operate the camera this time!"
    na "We have to wrap this up ASAP! It’s getting cloudy now, and we’re about to run out of light."

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show naoto_camp at p5_2
    show naoto talking1 at p5_2
    show natsumi_camp at p5_5
    show natsumi normal2 at p5_5
    with move

    voice audio.naoto_v_keitaro2
    na "Okay, Keitaro! Good luck! "

    show naoto talking1 at p5_2
    voice audio.naoto_v_action1a
    na "Three, two, one! Action!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I knew it might not have been the right thing to take Natsumi’s place, but I needed to do something before the pressure became too much for him.{/i}"
    k "{i}Natsumi seemed really down after everything, but we were all hoping he’d cheer up soon.{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Eventually, we finished with the shoot and Naoto seemed really happy with how everything turned out.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.pause (2.0, hard=True)

    scene bg_entrance_gloom with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound windy loop

    show seto_camp at p5_1
    show seto normal1 at p5_1
    show lee_camp at p5_2
    show lee normal1 at p5_2
    show naoto_camp at p5_3
    show naoto talking1 at p5_3
    show keitaro2_camp at p5_4
    show keitaro2 tired1 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 awkward1 at p5_5
    voice audio.naoto_v_agree1c2
    na "Okay! That should be all the filming we can do for today."

    show naoto relief4 at p5_3
    voice audio.naoto_v_relief1b
    na "Whew, we made it just in time too! Looks like it’s gonna rain in a bit, judging by these clouds."
    na "Good job, everyone! Although, I expect you to do a little bit better tomorrow, alright Natsumi?"

    show natsumi2 awkward3 at p5_5
    n "..."

    show natsumi2 sad2 at p5_5
    voice audio.natsumi_v_apology2
    n "I’m sorry I screwed up today."

    show naoto talking1 at p5_3
    voice audio.naoto_v_compassion2b
    na "It’s fine, really! I’m sure it’s just one of those rare bad days! You can always make up for it!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_conjunction3b
    na "Anyway, how about you guys go ahead back to your cabins now?"

    show seto talking1 at p5_1
    voice audio.seto_v_agree3b
    s "Ah yeah, that’d be great! My back is killing me, and I think I need to lie down!"

    show lee talking2 at p5_2
    voice audio.lee_v_agree1c
    l "Indeed! I’d prefer a long bath as well! I’ve never perspired so much just from holding placards all day! "

    show naoto grin1 at p5_3
    voice audio.naoto_v_exited1b
    na "Awesome! I’ll see you two tomorrow! "

    hide seto_camp
    hide seto talking1
    hide lee_camp
    hide lee talking2
    with dissolve

    show naoto_camp at left
    show naoto talking1 at left
    show keitaro2_camp at center
    show keitaro2 tired1 at center
    show natsumi2_camp at right
    show natsumi2 normal2 at right
    with move

    voice audio.naoto_v_agree1b
    na "Alright, Keitaro. Let’s pack up all the equipment."

    hide natsumi2_camp
    hide natsumi2 normal2
    show natsumi_camp at right
    show natsumi talking4 at right
    voice audio.natsumi_v_surprised1
    n "Let me help!"

    show keitaro2 awkward2 at center
    voice audio.keitaro_v_aah2
    k "A-Ah, Natsumi! You don’t have to…! Let me and Naoto handle this for now!"

    hide natsumi_camp
    hide natsumi talking4
    show natsumi2_camp at right
    show natsumi2 sad2 at right
    voice audio.natsumi_v_but4
    n "But Keitaro, I’m fine. I already dragged you guys down the whole day. The least I could do is help pack up…"

    show keitaro2 sad1 at center
    voice audio.keitaro_v_thinking5a
    k "I really think you should go ahead and rest up at the cabin. That way, you’ll be in top condition for the rest of the scenes we film tomorrow!"

    show naoto talking1 at left
    voice audio.naoto_v_natsumi2
    na "Now listen to your friend, Natsumi. Keitaro here is just saying that because he cares about you."
    na "Go ahead and call it a day, li’l bro. We can take it from here. "

    hide keitaro2_camp
    hide keitaro2 sad1
    show keitaro_camp at center
    show keitaro compassion1 at center
    voice audio.keitaro_v_dontworry1
    k "Don’t worry, Natsumi. I’ll be back right away."

    show natsumi2 sad1 at right
    voice audio.natsumi_v_thinking3a
    n "A-Alright, Keitaro… If you insist…"

    hide natsumi2_camp
    hide natsumi2 sad1
    with dissolve

    show naoto_camp at left2
    show naoto talking1 at left2
    show keitaro_camp at right2
    show keitaro normal2 at right2
    with move

    voice audio.naoto_v_agree1d
    na "Alright! Now that’s taken care of, we’d better start getting all this equipment moved in before the rain catches us!"

    hide keitaro_camp
    hide keitaro normal2
    show keitaro2_camp at right2
    show keitaro2 worry1 at right2
    voice audio.keitaro_v_naoto5
    k "Ah… Naoto? Can I ask you something…? "

    show naoto confused2 at left2
    voice audio.naoto_v_surprised1a2
    na "Oh, what is it, Keitaro?"

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_thinking1
    k "Umm, I don’t mean to pry, but is that how you’ve always treated Natsumi, even out of camp?"

    show naoto talking4 at left2
    voice audio.naoto_v_surprised1b
    na "Oh! You mean how I push him to excel?"

    show naoto talking1 at left2
    voice audio.naoto_v_agree2d
    na "Why, yes! As brothers, it’s our own special way of bringing the best out of each other! "

    show keitaro2 thinking1 at right2
    voice audio.keitaro_v_isee2
    k "I see…"

    show naoto laugh2 at left2
    voice audio.naoto_v_laugh1d
    na "Haha, if you’re worried that Natsumi is getting upset under my guidance, I’ve known him long enough to know that he grows much faster because of it! "
    na "It’s how we were raised after all! So, trust me, Keitaro! He’s used to it!"

    show keitaro2 awkward1 at right2
    voice audio.keitaro_v_agree5c
    k "O-Okay..."

    show naoto talking1 at left2
    voice audio.naoto_v_compassion1c2
    na "Aww, you’re worried about my little brother~! You’re such a sweet boy, Keitaro!"

    show naoto smile1 at left2
    voice audio.naoto_v_laugh2a
    na "Natsumi really is lucky to have someone like you, you know."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    play sound thunder1
    show naoto surprised1 at left2
    voice audio.naoto_v_surprised1a1
    na "Whoops! Looks like it's gonna rain soon! We better get these things inside now! " with flash

    hide keitaro2_camp
    hide keitaro2 awkward1
    show keitaro_camp at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_okay1
    k "R-Right!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_night_lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play bgsound2 sfxloop_rainindoor loop
    play music fireside loop

    show natsumi_sleep at center
    show natsumi surprised1 at center
    voice audio.natsumi_v_worry4b
    n "Oh, no… It’s pouring outside! I knew I should’ve helped Keitaro and Naoto with the equipment…"
    n "It’s not too late to go out there and-"

    show natsumi_sleep at p4_1
    show natsumi worry1 at p4_1
    with move

    show natsumi_sleep at p4_4
    show natsumi surprised1 at p4_4
    with move

    show hiro2_camp at p4_1
    show hiro2 normal2 at p4_1
    show yoichi_camp at p4_2
    show yoichi rage2 at p4_2
    show hunter2_camp_cap at p4_3
    show hunter2 normal1 at p4_3
    with dissolve

    voice audio.yoichi_v_angry1
    yi "Goddamn, where’d all this rain come from all of a sudden?!"

    show hunter2 talking1 at p4_3
    voice audio.hunter_v_greeting2
    hu "Oh, hi, Natsumi."

    show natsumi surprised3 at p4_4
    voice audio.natsumi_v_panic1
    n "A-Ah, hey, guys! You must’ve all been really busy! I haven’t seen any of you guys the entire day."

    show hiro2 awkward1 at p4_1
    voice audio.hiro_v_agree2d
    hi "Yeah, we were kinda swamped…"
    hi "But you and Keitaro must’ve been too."

    show hiro2 confused2 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Speaking of Keitaro, where is he?"

    show hiro2_camp at p5_2
    show hiro2 confused2 at p5_2
    show yoichi_camp at p5_3
    show yoichi angry2 at p5_3
    show hunter2_camp_cap at p5_4
    show hunter2 normal1 at p5_4
    show natsumi_sleep at p5_5
    show natsumi surprised1 at p5_5
    with move

    show keitaro_camp_wet at p5_1
    show keitaro sigh1 at p5_1
    with dissolve

    voice audio.keitaro_v_relief3
    k "Whew!! "

    show hunter2 worry1 at p5_4
    voice audio.hunter_v_keitaro1
    hu "W-Whoa! Keitaro! "

    hide keitaro_camp_wet
    hide keitaro sigh1
    show keitaro2_camp_wet at p5_1
    show keitaro2 worry1 at p5_1
    voice audio.keitaro_v_apology2
    k "A-Ah, sorry guys… This rain came out of nowhere while were packing stuff up."
    k "There was still some stuff outside so me and Naoto really needed to get them in the office."

    show keitaro2 talking2 at p5_1
    voice audio.keitaro_v_but1
    k "But I got drenched while we’re doing that and– "

    hide keitaro2_camp_wet
    hide keitaro2 talking2
    show keitaro_camp_wet at p5_1
    show keitaro pain1 at p5_1
    voice audio.keitaro_v_sick3a
    k "ACHOO!" with vpunch

    hide hiro2_camp
    hide hiro2 confused2
    show hiro_camp at p5_2
    show hiro angry1 at p5_2
    voice audio.hiro_v_keitaro1
    hi "Geez! We need to get you into some dry clothes right away, Keitaro!"

    hide keitaro_camp_wet
    hide keitaro pain1
    show keitaro2_camp_wet at p5_1
    show keitaro2 talking2 at p5_1
    voice audio.keitaro_v_hiro1
    k "W-Wait, Hiro…!"

    hide hiro_camp
    hide hiro angry1
    hide keitaro2_camp_wet
    hide keitaro2 talking2
    with dissolve

    show yoichi_camp at left
    show yoichi normal1 at left
    show hunter2_camp_cap at center
    show hunter2 normal1 at center
    show natsumi_sleep at right
    show natsumi worry1 at right
    with move

    show yoichi talking1 at left
    voice audio.yoichi_v_hey1
    yi "Hey, Mr. Perfect! I thought you were with Frogboy for the day?! Why didn’t you help him out?!"

    show natsumi worry2 at right
    voice audio.natsumi_v_i1
    n "I did, but I had to turn in earlier, and I wasn’t able to help them pack up…!"

    hide hunter2_camp_cap
    hide hunter2 normal1
    show hunter_camp_cap at center
    show hunter surprised2 at center
    voice audio.hunter_v_surprised2
    hu "Oh! That must mean you’ve had a tiring day too, huh Natsumi? It’s not like you to rest this early, after all!"

    hide natsumi_sleep
    hide natsumi worry2
    show natsumi2_sleep at right
    show natsumi2 shy2 at right
    voice audio.natsumi_v_agree8c
    n "Y-Yeah… I really didn’t mean to…"

    show hunter talking1 at center
    voice audio.hunter_v_compassion2b
    hu "Don’t worry! All of us are tired from the campaign too! So, we understand!"

    show hunter talking2 at center
    voice audio.hunter_v_conjunction1b3
    hu "Anyway! Let’s get changed too, Yoichi! You don’t want to sleep in your uniform, do you?"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at left
    show yoichi2 tired1 at left
    voice audio.yoichi_v_annoyed2
    yi "Psh. Fine. Since when did you become a nagger too, Twinkerbell?"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    hide hunter_camp_cap
    hide hunter talking1
    with dissolve

    show natsumi2_sleep at center
    show natsumi2 sigh1 at center
    with move

    voice audio.natsumi_v_sigh2
    n "*sigh*… What’s wrong with me today?"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    scene cg black with fade
    k "{i}After I got dressed, I noticed Natsumi was already in bed, so I decided to turn in as well.{/i}"
    k "{i}I was happy that I managed to help Natsumi in whatever way I could, even though I was just as tired from all the work we did today.{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day24_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
