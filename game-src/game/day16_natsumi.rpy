label day16_natsumi:
    $ day = timeline_day16
    $ day_num = "Day 16"
    $ time = timeline_timeday
    scene bg_tent_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show keitaro2_sleep at center
    show keitaro2 tired2 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro2_sleep at right
    show keitaro2 tired2 at right
    with move

    show hiro_sleep at left
    show hiro talking1 at left
    show hunter_sleep at center
    show hunter normal1 at center
    with dissolve

    voice audio.hiro_v_surprised1a
    hi "Oh, good morning, Keitaro."

    show hunter thinking2 at center
    voice audio.hunter_v_thinking1
    hu "You and Natsumi must’ve been really tired from yesterday. He’s actually still asleep over there."

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at right
    show keitaro surprised1 at right
    voice audio.keitaro_v_amazed2
    k "Oh, wow… Natsumi? Sleeping in later than me?"

    show hiro laugh2 at left
    voice audio.hiro_v_laugh1
    hi "Haha, I know! And you’re always the heaviest sleeper here!"

    show hiro_sleep at p4_1
    show hiro normal1 at p4_1
    show hunter_sleep at p4_2
    show hunter normal1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    with move

    show yoichi2_sleep at p4_4
    show yoichi2 tired3 at p4_4
    with dissolve

    voice audio.yoichi_v_annoyed5b2
    yi "UGH…"

    show yoichi2 annoyed2 at p4_4

    yi "Man, these tents are so lumpy… my back hurts like hell!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_greeting5b
    k "Oh, good morning, Yoichi!"

    show keitaro thinking2 at p4_3
    voice audio.keitaro_v_thinking5a
    k "Do you guys know if there are any activities for today? "

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p4_2
    show hunter2 thinking1 at p4_2
    voice audio.hunter_v_doubt2
    hu "Hmm, I’m not sure, Keitaro… Things are pretty busy outside. And usually Natsumi is the one who knows what to do."

    show hiro talking1 at p4_1
    voice audio.hiro_v_agree4c
    hi "Oh, yeah. You’re right. There’s a lot going on outside… "
    hi "You guys think we should go out and see?"

    show yoichi2 tired1 at p4_4
    voice audio.yoichi_v_thinking1
    yi "No one told us to do anything, Torch-head. So, I say we just lay back and skip. "
    yi "Mr. Perfect will get all the blame anyway!"

    show hiro_sleep at p5_2
    show hiro normal1 at p5_2
    show hunter2_sleep at p5_3
    show hunter2 normal1 at p5_3
    show keitaro_sleep at p5_4
    show keitaro normal1 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show yuri_swim at p5_1
    show yuri talking1 at p5_1
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Good morning, boys~! Better get ready!"
    yu "We have a special activity for us outside, and I need all of you to get in your swimwear and assemble!"

    show keitaro talking2 at p5_4
    voice audio.keitaro_v_agree5a
    k "O-Oh, okay, Ms. Yuri. We’ll prepare right away!"

    hide yuri_swim
    hide yuri talking1
    with dissolve

    show hiro_sleep at p4_1
    show hiro talking1 at p4_1
    show hunter2_sleep at p4_2
    show hunter2 normal1 at p4_2
    show keitaro_sleep at p4_3
    show keitaro normal1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 normal1 at p4_4
    with move

    voice audio.hiro_v_amazed4
    hi "Whoa. Natsumi still didn’t flinch even with a scoutmaster coming in?"

    show yoichi2 playful3 at p4_4
    voice audio.yoichi_v_hah1
    yi "Hah, you guys better check if that dork is still alive."

    hide hunter2_sleep
    hide hunter2 normal1
    show hunter_sleep at p4_2
    show hunter talking1 at p4_2
    voice audio.hunter_v_thinking1
    hu "I guess it’s about time we wake him up. "

    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    with move

    show hiro confused1 at p4_1
    voice audio.hiro_v_yoichi2
    hi "Wolfboy, what are you doing with that pillow?"

    hide yoichi2_sleep
    hide yoichi2 normal1
    show yoichi_sleep at p5_5
    show yoichi talking3 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Well, Mr. Perfect is probably gonna start screaming for waking up late. I’m just preparing my ammo."

    show keitaro laugh2 at p4_3
    voice audio.keitaro_v_laugh1
    k "Haha, in that case, I’ll try and make sure he doesn’t, Yoichi. "

    show keitaro_sleep at p5_4
    show keitaro confused1 at p5_4
    with move

    voice audio.keitaro_v_natsumi10
    k "Natsumi…?"

    voice audio.natsumi_v_cringe1c
    n "Nnn…"

    show keitaro talking1 at p5_4
    voice audio.keitaro_v_natsumi3
    k "Natsumi, wake up."

    show hiro_sleep at p5_1
    show hiro normal1 at p5_1
    show hunter_sleep at p5_2
    show hunter normal1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show yoichi_sleep at p5_5
    show yoichi normal1 at p5_5
    with move

    show natsumi_sleep at p5_4
    show natsumi sigh1 at p5_4
    with dissolve

    voice audio.natsumi_v_confused3c
    n "H-Huh? Keitaro…? Why are you up so early…?"

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at p5_3
    show keitaro2 thinking1 at p5_3
    voice audio.keitaro_v_aah2
    k "A-Ah, no, Natsumi. It’s actually almost lunchtime. "

    show keitaro2 thinking2 at p5_3
    voice audio.keitaro_v_well1
    k "Scoutmaster Yuri just came by to tell us about an activity they’ve got outside. "

    show keitaro2 talking1 at p5_3
    voice audio.keitaro_v_dontworry1
    k "B-But please don’t worry too much about it!"

    show natsumi shy4 at p5_4
    voice audio.natsumi_v_apology2
    n "A-Ah… Sorry, I must’ve been exhausted from yesterday."

    show natsumi sigh1 at p5_4
    voice audio.natsumi_v_sigh3
    n "*yawn*"

    hide yoichi_sleep
    hide yoichi normal1
    show yoichi2_sleep at p5_5
    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_conjunction1a1
    yi "Well, that was… lame."

    show natsumi confused1 at p5_4
    voice audio.natsumi_v_confused3a
    n "Huh?"

    show hiro laugh2 at p5_1
    voice audio.hiro_v_laugh1
    hi "Haha, we’ve never seen you so calm in the morning, Natsumi. Especially with you waking up last."

    show natsumi relief1 at p5_4
    voice audio.natsumi_v_thinking3c
    n "Hmm… It is a bit unlike me to sleep in this much… But I guess there's no point panicking over about it."

    show natsumi talking1 at p5_4

    n "I’ll just make up for it all when I’m doing chores later!"

    show natsumi grin1 at p5_4
    voice audio.natsumi_v_goodbye1
    n "I’ll go wash my face and get dressed."

    hide natsumi_sleep
    hide natsumi grin1
    with dissolve

    show hiro_sleep at p4_1
    show hiro talking1 at p4_1
    show hunter_sleep at p4_2
    show hunter normal1 at p4_2
    show keitaro2_sleep at p4_3
    show keitaro2 normal1 at p4_3
    show yoichi2_sleep at p4_4
    show yoichi2 annoyed3 at p4_4
    with move

    voice audio.yoichi_v_thinking1
    yi "Okay, Frogboy. What have you been feeding Mr. Perfect to get him all calm like that? "

    hide keitaro2_sleep
    hide keitaro2 normal1
    show keitaro_sleep at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_well1
    k "Natsumi and I actually had a little talk yesterday. About remembering that this trip’s a vacation and that he can take it easy from time to time."

    show hunter surprised3 at p4_2
    voice audio.hunter_v_surprised2
    hu "Oh, I’m glad you were able to bring that up to him, Keitaro."

    show yoichi2 talking3 at p4_4
    voice audio.yoichi_v_agree9b
    yi "Yeah. I don’t think I could go another second watching him panic over stupid chores. Ugh. "

    show hiro talking2 at p4_1
    voice audio.hiro_v_conjunction1
    hi "Anyway, guys! We better go get dressed and join everyone outside too!"

    show keitaro surprised1 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh yeah! Don’t wanna be late for the assembly!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_beach2_platform_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show goro_swim at p6_1
    show goro normal1 at p6_1
    show yuri_swim at p6_2
    show yuri normal1 at p6_2
    show aiden2_swim at p6_5
    show aiden2 confused1 at p6_5
    show yoshinori_swim at p6_6
    show yoshinori serious1 at p6_6
    voice audio.aiden_v_yuri3
    a "Yeah, what do you even need all this fancy stuff for, Yuri? I mean, come on. A platform too?"

    show yoshinori thinking1 at p6_6
    voice audio.yoshinori_v_thinking1
    yo "You haven’t even told us what ‘event’ this is going to be. "

    show yuri talking1 at p6_2
    voice audio.yuri_v_conjunction5a
    yu "I’ve been working on this program ever since Dad told me we had plans of going to the beach! "
    yu "And now that we’re here on a perfectly bright, sunny day, I’m definitely taking this chance to do it!"

    hide aiden2_swim
    hide aiden2 talking2
    show aiden_swim at p6_5
    show aiden talking2 at p6_5
    voice audio.aiden_v_goro7
    a "Hey, Gramps. Spill the beans. What’s Yuri up to here?"

    show goro talking1 at p6_1
    voice audio.goro_v_conjunction4a
    g "Honestly, I don’t know much about it either. All I remember is that I gave her my permission to hold one event for this beach trip."

    show yuri laugh1 at p6_2
    voice audio.yuri_v_giggle1
    yu "Just wait and see, boys! You’ll find out soon."

    show goro_swim at p10_1a
    show goro normal1 at p10_1a
    show yuri_swim at p10_2a
    show yuri normal1 at p10_2a
    show aiden_swim at p10_3a
    show aiden normal1 at p10_3a
    show yoshinori_swim at p10_4a
    show yoshinori normal1 at p10_4a
    with move

    show natsumi_swim at p10_6a
    show natsumi talking1 at p10_6a
    show keitaro_swim at p10_7a
    show keitaro normal1 at p10_7a
    show hiro_swim at p10_8a
    show hiro normal1 at p10_8a
    show yoichi_swim at p10_9a
    show yoichi normal1 at p10_9a
    show hunter_swim at p10_10a
    show hunter normal1 at p10_10a
    with dissolve

    voice audio.natsumi_v_greeting3a
    n "Good morning, scoutmasters! We’re all here as requested. "

    show yoshinori talking1 at p10_4a
    voice audio.yoshinori_v_gratitude3a
    yo "Ah! Thank you, Natsumi! "

    show natsumi talking2 at p10_6a
    voice audio.natsumi_v_conjunction8c
    n "We’re sorry we’re a little late this morning. Is there anything we can help for the activity?"

    show yoshinori thinking1 at p10_4a
    voice audio.yoshinori_v_thinking1
    yo "I’m not really sure what Yuri is trying to do either, but she is in charge for today’s activity."

    show yuri_swim at p10_4a
    show yuri talking5 at p10_4a
    show aiden_swim at p10_2a
    show aiden normal1 at p10_2a
    show yoshinori_swim at p10_3a
    show yoshinori serious1 at p10_3a
    with move

    voice audio.yuri_v_scheming1
    yu "Okay!~ Now that the stage is set up, there are just a few things left! "

    show aiden pout2 at p10_2a
    voice audio.aiden_v_rush3c
    a "Yuri, come on! Would you tell us what all this fuss is about already?"

    show yuri sigh1 at p10_4a
    voice audio.yuri_v_sigh1
    yu "Fine! If you guys want to know so much… "

    show yuri excited2 at p10_4a
    voice audio.yuri_v_excited3
    yu "I’m holding a swimsuit contest~! Teehee! Doesn’t that sound exciting?!"

    show aiden confused1 at p10_2a
    voice audio.aiden_v_confused1a
    a "What?"

    show yoshinori confused1 at p10_3a
    voice audio.yoshinori_v_thinking1
    yo "Is this really the event you’ve been planning this whole time?"

    show yuri talking1 at p10_4a
    voice audio.yuri_v_agree1a
    yu "Of course! Don’t you all think it’s perfect~? "

    show yuri laugh1 at p10_4a
    yu "What better way to celebrate the essence of summer than with boys in skimpy swimsuits under a bright and sunny day~?"
    yu "Besides, Dad already approved of it!"

    show goro worry2 at p10_1a
    voice audio.goro_v_cocky1
    g "*gulp*"

    show aiden confused2 at p10_2a
    voice audio.aiden_v_wait2
    a "Wait, wait, aren’t we all in our swimsuits already, Yuri?"

    show yuri talking5 at p10_4a
    voice audio.yuri_v_insult3
    yu "Don’t be silly, Aiden~ I’m talking about tinier, tighter, and skimpier underwear for all of you to try on and flash onstage~!"
    yu "And I’m planning to have the scoutmasters participate too! I have all your sizes~ "

    hide yoshinori_swim
    hide yoshinori confused1
    show yoshinori2_swim at p10_3a
    show yoshinori2 sad2 at p10_3a
    voice audio.yoshinori_v_yuri2
    yo "Y-Yuri! D-Don’t you think that’s a little embarrassing…?"

    show yuri sad2 at p10_4a
    voice audio.yuri_v_sad2b
    yu "Aww, come on! It’s a once-in-a-lifetime opportunity! Just thinking about it is getting me all fired up~! "

    show yoshinori2 angry3 at p10_3a
    voice audio.yoshinori_v_panic1
    yo "Ehem! "

    hide yoshinori2_swim
    hide yoshinori2 angry3
    show yoshinori_swim at p10_3a
    show yoshinori talking3 at p10_3a
    voice audio.yoshinori_v_idea2
    yo "Why don’t we make a challenge based on wilderness survival instead, Yuri? Just so our scouts can put everything they’ve learned about it to good use. "

    show yuri talking2 at p10_4a
    voice audio.yuri_v_conjunction5a
    yu "We already made the scouts do that kind of thing for the camping trip almost two weeks ago!"
    yu "Besides, we did promise the scouts we wouldn’t make them do any of the usual ‘activities’ today? "

    show yoshinori thinking1 at p10_3a
    voice audio.yoshinori_v_but2
    yo "Yeah… but…"

    hide yuri_swim
    hide yuri talking2
    show yuri2_swim at p10_4a
    show yuri2 fangirl1 at p10_4a
    voice audio.yuri_v_giggle2
    yu "Hihi~! Trust me, boys! This is gonna be so much fun!"

    show aiden talking1 at p10_2a
    voice audio.aiden_v_idea1
    a "Oh! Oh! I know, Yuri! You can spice things up a little by making it a strongman contest too! "

    show aiden confident6 at p10_2a
    voice audio.aiden_v_playful1d
    a "Gramps here would totally sweep the competition once he flexes those guns!"

    show yoshinori angry2 at p10_3a
    voice audio.yoshinori_v_aiden3
    yo "You’re not really helping, Aiden."

    hide aiden_swim
    hide aiden talking1
    show aiden2_swim at p10_2a
    show aiden2 thinking3 at p10_2a
    voice audio.aiden_v_worry1b
    a "Why not? I actually think it’s a fun idea~ I get to flash all my hard-earned muscles on the way! "
    a "I'm kinda curious to see Gramps here flex his muscles! He’s always so stiff!"

    hide goro_swim
    hide goro worry2
    show goro2_swim at p10_1a
    show goro2 angry8 at p10_1a
    voice audio.goro_v_disagree2b
    g "I am not! I-I mean…"

    hide goro2_swim
    hide goro2 angry8
    show goro_swim at p10_1a
    show goro confused3 at p10_1a
    voice audio.goro_v_ignored2
    g "*ehem* Yuri, dear. I know I gave you a chance to hold an activity of your own…"
    g "But I am suggesting that it be something that everyone enjoys. Like a scavenger hunt!"

    show goro confused2 at p10_1a
    voice audio.goro_v_thinking2a
    g "What you’re planning dear… it seems a little… unusual."

    hide yuri2_swim
    hide yuri2 fangirl1
    show yuri_swim at p10_4a
    show yuri angry2 at p10_4a
    voice audio.yuri_v_hmph1b
    yu "Hmph! I knew you guys wouldn’t like what I had planned! This is why I didn’t want to tell you all in the first place!"

    show yuri angry1 at p10_4a

    yu "Well, I’ve made up my mind, and that’s that!"

    hide natsumi_swim
    hide natsumi talking2
    show natsumi2_swim at p10_6a
    show natsumi2 thinking1 at p10_6a
    voice audio.natsumi_v_thinking2a
    n "Umm…"

    show yoshinori panic1 at p10_3a
    voice audio.yoshinori_v_panic2a
    yo "A-Ah! W-We’re sorry about that, scouts! You didn’t have to see that."

    hide aiden2_swim
    hide aiden2 thinking3
    show aiden_swim at p10_2a
    show aiden talking1 at p10_2a
    voice audio.aiden_v_idea2
    a "Oh hey, I just had an idea! Why don’t we ask the scouts what they want?"
    a "They can cast their votes, and whichever activity gets the most votes is the one we’ll do!"

    show aiden playful4 at p10_2a
    voice audio.aiden_v_scheming2
    a "That way, it’s win-win for everyone~"

    show goro playful2 at p10_1a
    voice audio.goro_v_cocky4
    g "For once, I agree with you. It would be best to let the campers choose their activity for a change."

    show yuri angry2 at p10_4a
    voice audio.yuri_v_hmph1b
    yu "Hmph! Fine!! Then you scouts better vote for the swimwear contest!"

    show yuri laugh2 at p10_4a
    voice audio.yuri_v_giggle2
    yu "Come on~ Don’t you guys want to wear some luxurious pieces of swimwear? It comes in all sorts of different designs!"
    yu "Not to mention all of them are branded and—"

    show yoshinori angry2 at p10_3a
    voice audio.yoshinori_v_yuri2
    yo "Yuri!"

    show yuri angry2 at p10_4a
    voice audio.yuri_v_hmph1b
    yu "Hmph!"

    show aiden worry1 at p10_2a
    voice audio.aiden_v_thinking3d
    a "I’m more concerned that you even have a collection of luxurious swimwear for guys…"

    show goro confused3 at p10_1a
    voice audio.goro_v_ignored2
    g "*clears throat* Anyway, let’s proceed and have our scouts cast their vote now."
    g "We can just have Mr. Hamasaki’s group cast their votes since they’re already here. They can provide an odd number of votes to prevent any ties."

    show yoshinori talking2 at p10_3a
    voice audio.yoshinori_v_agree5a
    yo "Yes, sir!"

    show yoshinori_swim at p10_4a
    show yoshinori compassion1 at p10_4a
    show yuri_swim at p10_3a
    show yuri angry2 at p10_3a
    with move

    voice audio.yoshinori_v_thinking1
    yo "So, what do you guys think?"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p10_9a
    show yoichi2 annoyed3 at p10_9a
    voice audio.yoichi_v_annoyed5a2
    yi "I can’t believe you whackos are actually making us pick the stuff we have to do now! "
    yi "Y’all might as well just have us make the freakin’ activities next time."

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi_swim at p10_6a
    show natsumi talking2 at p10_6a
    voice audio.natsumi_v_conjunction2
    n "Yoichi, it’s only natural for even the scoutmasters to have trouble deciding on an activity once in a while. "

    show natsumi talking1 at p10_6a
    voice audio.natsumi_v_thinking1
    n "I actually think it’s nice of them to let us--"

    hide yoichi2_swim
    hide yoichi2 annoyed3
    show yoichi_swim at p10_9a
    show yoichi annoyed4 at p10_9a
    voice audio.yoichi_v_yeah3
    yi "Yeah, yeah, save your breath! "

    show yoichi grin1 at p10_9a
    voice audio.yoichi_v_conjunction1a1
    yi "I vote for the strongman contest Buttcheeks talked about~ "
    yi "I mean, he’s got a point. The best activity is one where you get to flex your muscles, am I right?!~"

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at p10_6a
    show natsumi2 talking4 at p10_6a
    voice audio.natsumi_v_unsure1
    n "Well, I think Scoutmaster Yoshi has the most logical point. We need to have an activity that really puts our survival skills to the test! "

    show natsumi2 talking1 at p10_6a
    n "Everyone should vote for Scoutmaster Yoshi’s idea! It’s for the sake of our education~!"

    show yoichi annoyed1 at p10_9a
    voice audio.yoichi_v_disagree3
    yi "I hate to break it to you, but you don’t get to vote for others, got that? I’m not changing my vote! "

    show natsumi2 sigh1 at p10_6a
    voice audio.natsumi_v_sigh3
    n "*sigh*"

    show hiro talking2 at p10_8a
    voice audio.hiro_v_conjunction1
    hi "I kinda like the sound of that swimsuit contest~ "

    show hiro laugh1 at p10_8a
    hi "I actually wanna try out all those cool, new undies Ms. Yuri’s talking about!"

    show yuri laugh2 at p10_3a
    voice audio.yuri_v_giggle2
    yu "That’s my boy! You’re the only one who understands me here, Hiro-"

    show yoshinori sigh1 at p10_4a
    voice audio.yoshinori_v_yuri2
    yo "Yuri. Please. "

    show yoshinori talking1 at p10_4a
    voice audio.yoshinori_v_hunter1
    yo "How about you, Hunter? Which activity are you voting for?"

    show hunter talking1 at p10_10a
    voice audio.hunter_v_conjunction4b2
    hu "W-Well… I’m not as big enough like Yoichi to join a strongman contest… Or as resourceful as Natsumi to do the survival challenge…"

    show hunter talking2 at p10_10a
    voice audio.hunter_v_unsure1
    hu "A-And I’m not sure how comfortable I am going out in a tiny swimsuit in front of everyone."

    show hunter smile1 at p10_10a
    voice audio.hunter_v_thinking4
    hu "But the scavenger hunt does sound interesting!"

    show hunter smile2 at p10_10a
    voice audio.hunter_v_boastful2
    hu "I’ve read about it in some books and I think the idea of searching for things like treasure sounds fun!"
    hu "You have to figure it out for yourself as well. And I love puzzle activities like that."

    hide yoichi_swim
    hide yoichi annoyed1
    show yoichi2_swim at p10_9a
    show yoichi2 annoyed4 at p10_9a
    voice audio.yoichi_v_lame2
    yi "Well, aren’t you just the lamest thing."

    show aiden confused1 at p10_2a
    voice audio.aiden_v_thinking1
    a "That didn’t help at all! The score’s still tied! "

    show yuri angry3 at p10_3a
    voice audio.yuri_v_wait1c
    yu "WAIT. Keitaro hasn’t voted yet! He could be our tiebreaker!"

    show goro talking2 at p10_1a
    voice audio.goro_v_keitaro6f
    g "Ah, yes, Mr. Nagame. Which activity are you voting for?"

    $ shuffle_menu()
    $ working = False
    menu:
        g "Ah, yes, Mr. Nagame. Which activity are you voting for?{fast}"
        "Strongman Contest.":
            $ working = True
            $ sidequest_aiden = True
            show keitaro talking2 at p10_7a
            voice audio.keitaro_v_conjunction2b
            k "Actually, the muscle contest doesn’t sound too bad. I’ve never tried one before. Maybe it’ll be interesting!"

            show aiden laugh2 at p10_2a
            voice audio.aiden_v_laugh1
            a "Haha! See?~ My idea’s the best! "

            show yuri sad2 at p10_3a
            voice audio.yuri_v_sad2b
            yu "Aww… This isn’t fair! I thought I was supposed to be in charge of today’s activity! "

            show aiden laugh1 at p10_2a
            voice audio.aiden_v_laugh2
            a "Haha! Well, technically you still are. We’re just doing a few ‘minor’ tweaks to the theme, is all~"

            show yuri angry2 at p10_3a
            voice audio.yuri_v_hmph1b
            yu "Hmph! "

            show aiden talking1 at p10_2a
            voice audio.aiden_v_rush3d
            a "Come on~ You may not be able to see these boys in your designer underwear…"
            a "But at least you’ll be able to see some juicy, juicy muscles~"

            hide yuri_swim
            hide yuri angry2
            show yuri2_swim at p10_3a
            show yuri2 fangirl9 at p10_3a
            voice audio.yuri_v_hngh1b
            yu "HNGH! I LIKE JUICY!"

            show aiden playful3 at p10_2a
            voice audio.aiden_v_scheming2
            a "Just imagine them, Yuri. All oiled up and shimmering under the hot summer sun!"

            show yuri2 fangirl10 at p10_3a
            voice audio.yuri_v_kyaa3
            yu "Kyahhhh!~ "

            show yuri2 fangirl3 at p10_3a
            voice audio.yuri_v_ugh1a
            yu "Ugh, just thinking about it is making me drool already. "
            yu "This may not be such a bad idea after all!!!"

            show yuri2 fangirl1 at p10_3a
            voice audio.yuri_v_amazed1
            yu "Aiden, you’re a genius! "

            show yoshinori confused2 at p10_4a
            voice audio.yoshinori_v_thinking1
            yo "L-Let’s not be too hasty about this… How do you even plan to pull off this strongman contest, Aiden?"

            show aiden playful1 at p10_2a
            voice audio.aiden_v_boastful1
            a "Just watch and learn! "

            show aiden talking1 at p10_2a
            voice audio.aiden_v_rush2
            a "Gather up, everyone! We’ll be starting the contest soon!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (2.0, hard=True)

            scene bg_beach3_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show aiden_swim at left
            show aiden normal1 at left
            show yoshinori_swim at center
            show yoshinori talking2 at center
            show yuri_swim at right
            show yuri normal1 at right
            voice audio.yoshinori_v_greeting1
            yo "I’ve gathered everyone for you, Aiden. Now, if you could please explain to them what you had in mind for your activity."

            show aiden talking1 at left
            voice audio.aiden_v_agree3c
            a "Alright, scouts! Time to get those muscles pumped! Because today we’re gonna have our very own strongman competition!"

            show aiden talking2 at left
            voice audio.aiden_v_conjunction2b
            a "It’s easy. Really, it's just like a weightlifting contest~ "
            a "See all these barrels and boxes beside me?~ "

            show aiden grin1 at left
            voice audio.aiden_v_needtodo1
            a "Everyone's goal is to transfer as many boxes as from here all the way to the main camping grounds!"
            a "No cheating, alright? Since this is a weightlifting competition, every box and barrel must be carried manually there with no exceptions!"

            show aiden talking1 at left
            voice audio.aiden_v_gottawork2
            a "Each box will count as two points and every barrel will count as three! Whoever can transfer the most cargo wins!"

            hide yuri_swim
            hide yuri normal1
            show yuri2_swim at right
            show yuri2 fangirl8 at right
            voice audio.yuri_v_btw5
            yu "Keke!~ Make sure to remove whatever clothes you guys can, so we can see all those muscles of yours working and pumping… Hehehe."
            yu "And sweating… and… glistening…"

            show yoshinori confused2 at center
            voice audio.yoshinori_v_thinking1
            yo "W-Wait, Aiden. What if some scouts aren’t able carry some of the boxes? "
            yo "Wouldn’t this be unfair to them?"

            show aiden playful4 at left
            voice audio.aiden_v_compassion2b
            a "I already thought that through, of course~ "
            a "The reason I say you scouts need to get those muscles pumping… is because I’m not seeing a lot of them on some of you!"

            show aiden talking6 at left
            voice audio.aiden_v_point1a
            a "But with the help of Yuri here, who… surprisingly enough, has a detailed chart of everybody’s physical traits and measurements…"

            show aiden playful4 at left
            voice audio.aiden_v_response2
            a "…I’ve managed to group you all into balanced pairs based on physical aptitude! You know, to be fair~!"
            a "And of course I’m giving a special prize for the winning team too! So, y'all better do your best!"

            show yoshinori sigh1 at center
            voice audio.yoshinori_v_sigh1
            yo "*sigh* I hope this doesn’t end badly. Sir Goro is watching us…"

            show aiden relief1 at left
            voice audio.aiden_v_compassion1a
            a "Relax~ I’ve got this all covered! "

            show aiden talking1 at left
            voice audio.aiden_v_rush1
            a "Now, I want you all to pair up with your partners and plan out your way to winning this contest~ We’ll begin in five minutes! "

            hide aiden_swim
            hide aiden relief1
            hide yoshinori_swim
            hide yoshinori sigh1
            hide yuri2_swim
            hide yuri2 fangirl8
            with dissolve

            show hunter_swim at p5_1
            show hunter normal1 at p5_1
            show hiro_swim at p5_2
            show hiro normal1 at p5_2
            show keitaro_swim at p5_3
            show keitaro normal1 at p5_3
            show natsumi_swim at p5_4
            show natsumi normal1 at p5_4
            show yoichi2_swim at p5_5
            show yoichi2 confused3 at p5_5
            with dissolve

            voice audio.yoichi_v_confused1
            yi "Isn’t this just some stupid excuse to make us do chores again? "

            show natsumi talking4 at p5_4
            voice audio.natsumi_v_yoichi2
            n "Come on, Yoichi! Don’t be a killjoy. This sounds really fun! "

            show natsumi laugh1 at p5_4
            voice audio.natsumi_v_laugh2
            n "It’s so awesome that our scoutmasters are doing their best to make our stay here so enjoyable!"

            hide hunter_swim
            hide hunter normal1
            show hunter2_swim at p5_1
            show hunter2 sigh1 at p5_1
            voice audio.hunter_v_sigh2
            hu "*sigh* I don’t think I even have a chance, you guys…"

            show hiro compassion1 at p5_2
            voice audio.hiro_v_compassion2
            hi "Haha, don’t worry, Hunter. We’re all gonna be in balanced pairs, remember?"

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_agree5a
            n "Alright, guys! Let’s pair up! "

            show natsumi thinking1 at p5_4
            voice audio.natsumi_v_thinking3a
            n "Now, according to Sir Aiden’s list here…"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach3_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at left2
            show keitaro normal1 at left2
            show natsumi_swim at right2
            show natsumi amazed1 at right2
            voice audio.natsumi_v_impressed2
            n "It seems I’m paired up with Keitaro~ How lucky! "

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh2
            k "Haha, that’s great, Natsumi~!"
            k "I’m not very strong, but I’ll do my best to make sure we do great in this contest."

            show natsumi talking1 at right2
            voice audio.natsumi_v_dontworry1
            n "It’s alright, Keitaro. I’m just happy we’re on the same team. "

            show keitaro_swim at p5_4
            show keitaro normal1 at p5_4
            show natsumi_swim at p5_5
            show natsumi normal1 at p5_5
            with move

            show yoichi2_swim at p5_1
            show yoichi2 annoyed4 at p5_1
            show hunter_swim at p5_2
            show hunter normal1 at p5_2
            with dissolve

            voice audio.yoichi_v_annoyed5a2
            yi "And here I am. Stuck with the scrawniest guy in camp."

            show hunter talking2 at p5_2
            voice audio.hunter_v_conjunction4c1
            hu "W-Well, Yoichi. Since we were all arranged to be in balanced pairs, that must mean you’re the strongest guy in camp."

            show yoichi2 thinking1 at p5_1
            voice audio.yoichi_v_thinking1
            yi "Hmm~ If you put it that way~"

            show keitaro_swim at p8_7a
            show keitaro normal1 at p8_7a
            show natsumi_swim at p8_8a
            show natsumi normal1 at p8_8a
            show yoichi2_swim at p8_4a
            show yoichi2 normal1 at p8_4a
            show hunter_swim at p8_5a
            show hunter normal1 at p8_5a
            with move

            show hiro_swim at p8_1a
            show hiro laugh1 at p8_1a
            show seto_swim at p8_2a
            show seto normal1 at p8_2a
            with dissolve

            voice audio.hiro_v_laugh2
            hi "Hehe~ Guess I’m lucky I’m not paired up with that cocky Wolfboy!"

            hide yoichi2_swim
            hide yoichi2 normal1
            show yoichi_swim at p8_4a
            show yoichi annoyed6 at p8_4a
            voice audio.yoichi_v_annoyed2
            yi "Psh! Let’s see if you still feel that way once Twinkerbell and I here beat your ass into the ground."

            show hiro talking3 at p8_1a
            voice audio.hiro_v_yoichi1
            hi "Whatever, Wolfboy!"

            show seto confident2 at p8_2a
            voice audio.seto_v_confident2b
            s "I have a good feeling we’re gonna win this one, Hiro!"

            show hiro talking2 at p8_1a
            voice audio.hiro_v_agree1
            hi "You bet, dude! "

            show hiro_swim at p12_4
            show hiro laugh1 at p12_4
            show seto_swim at p12_5
            show seto normal1 at p12_5
            show yoichi_swim at p12_7
            show yoichi normal1 at p12_7
            show hunter_swim at p12_8
            show hunter normal1 at p12_8
            show keitaro_swim at p12_10
            show keitaro normal1 at p12_10
            show natsumi_swim at p12_11
            show natsumi normal1 at p12_11
            with move

            show taiga2_swim at p12_1
            show taiga2 angry1 at p12_1
            show lee_swim at p12_2
            show lee confident1 at p12_2
            with dissolve

            voice audio.lee_v_confident2
            l "If anyone’s gonna win here, it’s obviously us! Taiga is the mightiest and the strongest among you weaklings!"
            l "Prepare for utter defeat in the presence of the great overlord, Taiga! "

            show taiga2 angry6 at p12_1
            voice audio.taiga_v_annoyed2a
            t "*facepalm*"
            t "Why am I paired up with you?!"

            show lee talking2 at p12_2
            voice audio.lee_v_conjunction2b
            l "O-Oh… I’m afraid Eduard was quite insistent on staying out of the competition! His fear of breaking his nails was too great for him to participate. "

            show natsumi talking4 at p12_11
            voice audio.natsumi_v_impressed2
            n "Looks like everyone’s happy with their partners!"

            show keitaro excited2 at p12_10
            voice audio.keitaro_v_excited2
            k "And they all look excited to compete too! I think this is really gonna be fun!"

            hide hiro_swim
            hide hiro laugh1
            hide seto_swim
            hide seto normal1
            hide yoichi_swim
            hide yoichi normal1
            hide hunter_swim
            hide hunter normal1
            hide keitaro_swim
            hide keitaro excited2
            hide natsumi_swim
            hide natsumi talking4
            hide taiga2_swim
            hide taiga2 angry6
            hide lee_swim
            hide lee talking2
            with dissolve

            show aiden_swim at center
            show aiden talking1 at center
            with dissolve

            voice audio.aiden_v_agree3b
            a "Alright! Looks like all of you are pumped up and ready to go! Let’s get this show on the road!"
            a "Remember! You’ve all gotta carry as many boxes and barrels to the main camping ground as you can! "

            show aiden talking1 at center
            voice audio.aiden_v_onyourmark1b
            a "Okay! On your marks! Get set! "

            play sound whistle
            show aiden talking2 at center
            voice audio.aiden_v_go1a
            a "Go!"

            show aiden_swim at p5_1
            show aiden playful1 at p5_1
            with move

            show lee_swim at p5_4
            show lee normal1 at p5_4
            show taiga_swim at p5_5
            show taiga annoyed1 at p5_5
            with dissolve

            show aiden playful2 at p5_1
            voice audio.aiden_v_impressed3a
            a "Oho~ Looks like we’ve already got our first team here~ That was pretty quick!"

            show lee thinking1 at p5_4
            voice audio.lee_v_thinking1
            l "Okay, Taiga. I’ve calculated the maximum number of points that we need to earn to attain a 0 percent probability of being defeated in this challen—"

            show taiga talking1 at p5_5
            voice audio.taiga_v_disagree1
            t "Lee! Shut up! What the hell are inside these things? Rocks?!"

            show lee talking3 at p5_4
            voice audio.lee_v_conjunction2b
            l "I suggest we get the barrel for more points."

            show taiga angry3 at p5_5
            voice audio.taiga_v_angry1c
            t "Just shut up and help me lift this thing! We can’t lose to those dweebs again!"

            show lee talking2 at p5_4
            voice audio.lee_v_agree1c
            l "O-Of course…! "

            hide lee_swim
            hide lee talking2
            hide taiga_swim
            hide taiga angry3
            with moveoutright

            show hiro_swim at p5_4
            show hiro normal1 at p5_4
            show seto_swim at p5_5
            show seto normal1 at p5_5
            with moveinright

            show aiden laugh2 at p5_1
            voice audio.aiden_v_laugh1
            a "Haha~ And here comes our resident gamer and hyperactive speedster! Quite the pairing, huh guys? "

            show seto relief2 at p5_5
            voice audio.seto_v_relief2b
            s "Whew, you’re really light on your toes, Hiro! "

            show hiro laugh2 at p5_4
            voice audio.hiro_v_laugh2
            hi "Hehe~ You may be fast on water, but I’m faster on land!"
            hi "Help me lift this thing up! You take the other side! "

            show seto talking2 at p5_5
            voice audio.seto_v_agree5b
            s "Okay!"

            hide seto_swim
            hide seto talking2
            hide hiro_swim
            hide hiro laugh2
            with moveoutright

            show yoichi_swim at p5_4
            show yoichi angry1 at p5_4
            show hunter_swim at p5_5
            show hunter worry2 at p5_5
            with moveinright

            voice audio.yoichi_v_angry1
            yi "God damn it, Twinkerbell! Hurry up! You’re slowing me down!"

            show hunter sad2 at p5_5
            voice audio.hunter_v_apology2
            hu "I-I’m sorry…!! "

            show yoichi_swim at p5_3
            show yoichi annoyed1 at p5_3
            with move

            show hunter talking2 at p5_5
            voice audio.hunter_v_unsure5
            hu "Y-Yoichi… are you sure you want to carry two boxes at the same time…?"

            show yoichi annoyed6 at p5_3
            voice audio.yoichi_v_conjunction1a1
            yi "Well, can you lift one?"

            hide hunter_swim
            hide hunter talking2
            show hunter2_swim at p5_5
            show hunter2 sad1 at p5_5
            voice audio.hunter_v_thinking1
            hu "I-I told you I can’t…"

            show yoichi annoyed1 at p5_3
            voice audio.yoichi_v_agree7a
            yi "Good. Now, just let me do all the work. "

            show aiden talking2 at p5_1
            voice audio.aiden_v_hunter1
            a "Go, Hunter! You can do this! Show Yoichi what you’re made of!"

            hide hunter2_swim
            hide hunter2 sad1
            show hunter_swim at p5_5
            show hunter_sweat1 at p5_5
            show hunter compassion2 at p5_5
            voice audio.hunter_v_agree3a1
            hu "A-Alright, Sir Aiden. I’ll try…"

            hide hunter_swim
            hide hunter_sweat1
            hide hunter compassion2
            hide yoichi_swim
            hide yoichi talking1
            with moveoutright

            show natsumi_swim at p5_4
            show natsumi normal1 at p5_4
            show keitaro2_swim at p5_5
            show keitaro2 normal2 at p5_5
            with moveinright

            show aiden shy3 at p5_1
            voice audio.aiden_v_worry3a
            a "Uh-oh! Looks like you guys are the last to arrive!"

            show keitaro2 worry1 at p5_5
            voice audio.keitaro_v_natsumi3
            k "Oh, no… Will we be able to catch up, Natsumi?"

            show natsumi thinking1 at p5_4
            voice audio.natsumi_v_thinking3a
            n "Hmm… I believe there is an easier way to do this without breaking the rules."

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_idea1
            n "I have an idea. Put that box on my back, Keitaro. And stack three of them. "

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at p5_5
            show keitaro confused1 at p5_5
            voice audio.keitaro_v_question3
            k "W-What? Three? T-That’s impossible! "

            show natsumi grin1 at p5_4
            voice audio.natsumi_v_dontworry1
            n "It’s okay. I learned about this technique from one of the camp survival activities. It’s what you use to carry an unconscious person."
            n "By placing something like this on my back, the weight will be evenly distributed throughout my body!"

            show keitaro worry2 at p5_5
            voice audio.keitaro_v_but1
            k "B-But won’t it be too heavy? "

            show natsumi thinking1 at p5_4
            voice audio.natsumi_v_thinking3a
            n "Judging by the weight of these boxes, I believe my body can only handle two at a time…"

            show natsumi talking2 at p5_4
            voice audio.natsumi_v_but4
            n "But with you here, Keitaro, I can lift three. I just need to you assist me from behind to make sure we don’t drop any of them."

            show keitaro grin1 at p5_5
            voice audio.keitaro_v_confident1
            k "I can do that…!"

            show keitaro_swim at p5_3
            show keitaro talking1 at p5_3
            with move

            voice audio.keitaro_v_agree5a
            k "Okay, that’s one."

            show aiden laugh1 at p5_1
            voice audio.aiden_v_laugh2
            a "Haha! You guys really got some strategy going on here, don’t ya?"

            show keitaro worry1 at p5_3
            voice audio.keitaro_v_natsumi2
            k "That’s two… Are you sure about this, Natsumi?"

            show natsumi playful1 at p5_4
            voice audio.natsumi_v_confident1
            n "I’m fine, really! Trust me on this~ "
            n "I’m a lot stronger than you think!"

            show keitaro talking2 at p5_3
            voice audio.keitaro_v_agree5a
            k "Alright…"
            k "Okay, that’s three! And I’m right here behind you to help you a little with the weight."

            show natsumi talking1 at p5_4
            voice audio.natsumi_v_agree6a
            n "Great! We just have to walk carefully so the boxes don’t fall, alright?"

            show keitaro talking1 at p5_3
            voice audio.keitaro_v_okay1
            k "Got it!"

            show natsumi talking4 at p5_4
            voice audio.natsumi_v_rush2
            n "Come on. Let’s go! We’re falling behind!"

            hide keitaro_swim
            hide keitaro talking1
            hide natsumi_swim
            hide natsumi talking4
            with moveoutright

            show aiden laugh2 at p5_1
            voice audio.aiden_v_laugh2
            a "Looks like everyone’s doing great so far!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show lee_swim at left2
            show lee tired1 at left2
            show taiga_swim at right2
            show taiga angry1 at right2
            voice audio.lee_v_pant1a1
            l "*huff* *huff*"

            show lee talking2 at left2
            voice audio.lee_v_taiga1
            l "Taiga, I can’t lift this barrel any longer. The weight… it’s too much! "

            show taiga annoyed2 at right2
            voice audio.taiga_v_ugh1
            t "Ugh, I knew we should’ve gone for the boxes! "

            show lee thinking1 at left2
            voice audio.lee_v_thinking2a
            l "Hmm… Makes me wonder… why are we working hard… when we can work smart?"

            show taiga confused1 at right2
            voice audio.taiga_v_confused3b
            t "Huh…? "

            voice audio.lee_v_thinking1
            l "This barrel is obviously cylindrical in shape! We can use that to our advantage and roll it on the ground straight to victory! "

            show lee laugh2 at left2
            voice audio.lee_v_laugh3
            l "Kekeke~ We’ll outsmart those slowpokes! "

            show taiga talking2 at right2
            voice audio.taiga_v_agree2b
            t "Alright, alright, fine! Just do it already!"

            show lee confident3 at left2
            voice audio.lee_v_scheming2
            l "See? This is a lot easier, right?! "
            l "We’re almost at the finish line! "

            show lee_swim at center
            show lee surprised1 at center
            show taiga_swim at right
            show taiga surprised1 at right
            with move

            show aiden_swim at left
            show aiden angry1 at left
            with dissolve

            voice audio.aiden_v_angry1
            a "Hey! You two! Stop!"

            show lee thinking2 at center
            voice audio.lee_v_confused3
            l "Huh?!"

            show aiden talking6 at left
            voice audio.aiden_v_disagree2
            a "This is a strongman contest! And I specifically said you can only carry, not roll!"

            show taiga annoyed2 at right
            voice audio.taiga_v_annoyed1a
            t "Ugh! This is so frikking lame! I mean, the finish line is literally three feet away! "

            show aiden worry1 at left
            voice audio.aiden_v_apology2
            a "Sorry, but rules are rules! You two are disqualified!"

            show taiga angry3 at right
            voice audio.taiga_v_angry3a
            t "ARGH! This is your fault, Lee!! We should’ve just finished the race my way!"

            show taiga angry2 at right
            voice audio.taiga_v_rage2
            t "Screw this! I’m outta here!"

            hide taiga_swim
            hide taiga angry2
            with dissolve

            show lee worry2 at center
            voice audio.lee_v_taiga11
            l "T-Taiga!"

            hide lee_swim
            hide lee worry2
            with dissolve

            show aiden relief2 at left
            voice audio.aiden_v_relief1
            a "Geez, that guy has some attitude issues. Good thing Gramps didn’t see that!"

            hide aiden_swim
            hide aiden relief2
            with dissolve

            show hiro2_swim at left2
            show hiro2 confused2 at left2
            show seto_swim at right2
            show seto normal1 at right2
            with dissolve

            voice audio.hiro_v_question1
            hi "Eh…? Where are Lee and Taiga going? "

            show seto thinking1 at right2
            voice audio.seto_v_thinking2a
            s "Looks like they got into trouble with Sir Aiden a while ago…"

            show hiro2 talking2 at left2
            voice audio.hiro_v_conjunction2c
            hi "Oh well, one less team to worry about!"

            show seto talking3 at right2
            voice audio.seto_v_conjunction1b
            s "Anyway, we just moved our first box."

            show hiro2 confused1 at left2
            voice audio.hiro_v_thinking3a
            hi "Hmm…"

            show seto confused1 at right2
            voice audio.seto_v_hiro4
            s "What’s wrong?"

            show hiro2 confused1 at left2
            voice audio.hiro_v_thinking1
            hi "I don’t think we’re going at a very fast pace…"

            show seto confused2 at right2
            voice audio.seto_v_confused1c
            s "Huh? What do you mean? "

            show hiro2 awkward3 at left2
            voice audio.hiro_v_conjunction2b
            hi "Well… we’re carrying one box at a time… and this box is only worth two points…"

            show seto talking3 at right2
            voice audio.seto_v_agree3b
            s "Oh, you’re right. Maybe we should try to carry the barrel next?"

            voice audio.yoichi_v_argh3
            yi "GRAAAAAAAAAAAAAAAAAAAAAAHHHHHHHHHHHHH!!!!!!!!!" with vpunch

            show yoichi_swim at p5_5
            show yoichi rage1 at p5_5
            with moveinleft

            hide hiro2_swim
            hide hiro2 awkward3
            show hiro_swim at left2
            show hiro angry1 at left2
            voice audio.hiro_v_hey2
            hi "W-Whoa! Hey!"

            hide yoichi_swim
            hide yoichi rage1
            with moveoutright

            show hunter_swim at p5_1
            show hunter worry2 at p5_1
            with moveinleft

            voice audio.hunter_v_yoichi3
            hu "Y-Yoichi! W-Wait for me…!!!"

            hide hunter_swim
            hide hunter worry2
            with moveoutright

            show seto amazed1 at right2
            voice audio.seto_v_amazed2
            s "Was he just carrying two boxes in one go?"

            show hiro angry3 at left2
            voice audio.hiro_v_ugh2
            hi "Ugh… That guy is really a savage."

            show seto laugh2 at right2
            voice audio.seto_v_laugh1b
            s "Haha, let’s just try and get as many points as we can. I mean, I don’t think there’s anything wrong with just having fun with this."

            show hiro grin1 at left2
            voice audio.hiro_v_seto4
            hi "Well, the battle’s not over yet! Let’s go get the next two barrels, Seto! "

            show seto laugh2 at right2
            voice audio.seto_v_laugh2c
            s "Haha! You sure are competitive, dude~"

            show hiro talking2 at left2
            voice audio.hiro_v_rush3
            hi "Let’s go, let’s go! We gotta win this!"

            hide hiro_swim
            hide hiro talking2
            hide seto_swim
            hide seto laugh2
            with dissolve

            show keitaro_swim at left3
            show keitaro normal1 at left3
            show natsumi_swim at right3
            show natsumi talking1 at right3
            with dissolve

            voice audio.natsumi_v_keitaro3
            n "Okay, steady now, Keitaro. We’re almost at the finish line… "

            show keitaro smile2 at left3
            voice audio.keitaro_v_laugh4
            k "Ahhh… This plan of yours is actually working, Natsumi! "

            show keitaro thinking2 at left3
            voice audio.keitaro_v_well1
            k "We may be slow but we’re collecting a lot of points in one go!"

            voice audio.yoichi_v_hey2
            yi "MOVE ASIDE, DORKS! COMING THROUGH!" with vpunch

            show yoichi_swim at p5_5
            show yoichi rage1 at p5_5
            with moveinleft

            hide yoichi_swim
            hide yoichi rage1
            with moveoutright

            hide natsumi_swim
            hide natsumi talking1
            show natsumi2_swim at right3
            show natsumi2 panic2 at right3
            voice audio.natsumi_v_panic2
            n "A-Ah!"

            show hunter_swim at p5_1
            show hunter worry2 at p5_1
            with moveinleft

            voice audio.hunter_v_yoichi3
            hu "I… can’t keep up, Yoichi…! S-Slow down…!"

            hide hunter_swim
            hide hunter worry2
            with moveoutright

            show keitaro talking2 at left3
            voice audio.keitaro_v_oh3
            k "Looks like Yoichi’s coming back to get some more boxes… "

            hide natsumi2_swim
            hide natsumi2 panic2
            show natsumi_swim at right3
            show natsumi laugh2 at right3
            voice audio.natsumi_v_laugh2
            n "Haha, I think he might be trying to do this whole thing single-handedly."

            hide keitaro_swim
            hide keitaro talking2
            show keitaro2_swim at left3
            show keitaro2 confused1 at left3
            voice audio.keitaro_v_unsure2
            k "Maybe if he let Hunter help him, they’d have a better chance of winning."

            show natsumi talking2 at right3
            voice audio.natsumi_v_conjunction1
            n "Anyway! There we go! Our first stack! "
            n "I think if we keep this up, we’ll be able to take the lead! "

            hide keitaro2_swim
            hide keitaro2 confused1
            show keitaro_swim at left3
            show keitaro talking1 at left3
            voice audio.keitaro_v_agree3
            k "Right! I hope we win!"

            scene cg black with fade
            k "{i}Natsumi and I continued to repeat our strategy of stacking the boxes on top of each other! Thanks to that, we actually had a shot at winning the contest!{/i}"
            k "{i}For some reason, Taiga’s team was gone, and we saw Hiro’s team just having fun with the activity.{/i}"
            k "{i}Yoichi went back and forth past us a couple of times, but he could only carry two boxes at a time without letting Hunter help him.{/i}"
            k "{i}I never expected to have so much fun competing in this strongman activity!{/i}"
            k "{i}I’m pretty lucky I got paired with Natsumi for it! He’s got both brains and brawn!{/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show yuri_swim at p12_1
            show yuri normal1 at p12_1
            show hiro_swim at p12_3
            show hiro normal1 at p12_3
            show seto_swim at p12_4
            show seto normal1 at p12_4
            show hunter_swim at p12_6
            show hunter worry1 at p12_6
            show yoichi_swim at p12_7
            show yoichi annoyed2 at p12_7
            show aiden_swim at p12_9
            show aiden talking1 at p12_9
            show keitaro_swim at p12_11
            show keitaro normal1 at p12_11
            show natsumi_swim at p12_12
            show natsumi normal1 at p12_12
            voice audio.aiden_v_agree3b
            a "Alright! Time’s up!!"
            a "Time to tally everyone’s boxes and barrels!"

            show aiden grin1 at p12_9
            voice audio.aiden_v_point1d
            a "Here are our finalists for the strongman competition~! And here we have the top three teams who have moved an amazing amount of cargo across the beach!"

            hide yuri_swim
            hide yuri normal1
            show yuri2_swim at p12_1
            show yuri2 fangirl9 at p12_1
            voice audio.yuri_v_kyaa2
            yu "Kyaa! And I’m here as a guest judge too~ "

            show aiden talking1 at p12_9
            voice audio.aiden_v_agree3c
            a "For Hiro and Seto, you got… two boxes and one barrel! That’s a total of seven points!"

            show aiden talking2 at p12_9
            voice audio.aiden_v_gottawork1
            a "Good job! But make sure you guys amp up your game next time, alright? "

            hide hiro_swim
            hide hiro normal1
            show hiro2_swim at p12_3
            show hiro2 sigh1 at p12_3
            voice audio.hiro_v_sigh3a
            hi "*sigh* It can’t be helped, Wolfboy went nuts running around, bumping into me and Seto over and over!"

            show seto laugh2 at p12_4
            voice audio.seto_v_laugh2c
            s "Haha! That’s okay, Hiro. We had fun at least~!"

            show yuri2 fangirl13 at p12_1
            voice audio.yuri_v_kyaa2
            yu "Kyaa! That is true! It was like watching you two on a date carrying all those boxes! "
            yu "I’m giving them an extra point~!"

            show aiden talking2 at p12_9
            voice audio.aiden_v_agree3c
            a "That gives Team Hiro a total of eight points then!"

            show yoichi angry1 at p12_7
            voice audio.yoichi_v_hey2
            yi "HEY! What the hell is with this pointing system?!"

            show aiden thinking1 at p12_9
            voice audio.aiden_v_thinking1
            a "As for your team, Yoichi and Hunter, let’s see how many points you earned!"

            show aiden surprised1 at p12_9
            voice audio.aiden_v_amazed2
            a "One, two, three… Okay, so you collected four boxes and three barrels total! That’s a whopping seventeen points for Yoichi and Hunter!"

            show hunter amazed1 at p12_6
            voice audio.hunter_v_amazed2
            hu "Wow, Yoichi. That’s so many! I think we might actually win this one!"

            hide yoichi_swim
            hide yoichi angry1
            show yoichi2_swim at p12_7
            show yoichi2 grin1 at p12_7
            voice audio.yoichi_v_happy2
            yi "Haha! Isn’t that obvious, Twinkerbell? Nobody can beat that score."

            hide yuri2_swim
            hide yuri2 fangirl13
            show yuri_swim at p12_1
            show yuri laugh2 at p12_1
            voice audio.yuri_v_giggle1
            yu "And I’m giving them an additional six points too~! One for each of Yoichi’s rock-hard abs!"

            hide hiro2_swim
            hide hiro2 sigh1
            show hiro_swim at p12_3
            show hiro angry1 at p12_3
            voice audio.hiro_v_hey2
            hi "Hey! No fair!"

            show seto laugh2 at p12_4
            voice audio.seto_v_unimpressed2
            s "Haha, give it up, dude! With or without those points, we still lose anyway~"

            show yoichi2 confident2 at p12_7
            voice audio.yoichi_v_hah2
            yi "Hah! Take that, Torch-head! Told ya you should do some situps!"
            yi "Now, gimme my prize already, Buttcheeks! "

            show aiden talking1 at p12_9
            voice audio.aiden_v_wait2
            a "Not just yet, bro! We still need to see how many Team Natsumi brought in!"

            show aiden talking2 at p12_9
            voice audio.aiden_v_surprised2b
            a "Whoa! We have twelve boxes over here!"

            hide yoichi2_swim
            hide yoichi2 confident2
            show yoichi_swim at p12_7
            show yoichi surprised1 at p12_7
            voice audio.yoichi_v_doubt1
            yi "What the?! "

            show aiden talking2 at p12_9
            voice audio.aiden_v_amazed2
            a "That’s a total of twenty-four points, all in all!"

            show aiden playful3 at p12_9
            voice audio.aiden_v_scheming2
            a "Not counting Yuri’s extra credit, I guess we have a winner~!"

            show yuri talking3 at p12_1
            voice audio.yuri_v_conjunction5a
            yu "Well~ I would’ve given them points based on all of Natsumi’s back muscles here, but I guess I don’t need to!"

            hide aiden_swim
            hide aiden playful3
            show aiden2_swim at p12_9
            show aiden2 laugh2 at p12_9
            voice audio.aiden_v_celebrate3b
            a "Haha! Who would’ve thought Team Keitaro would win this one! Congratulations, you two! "

            show natsumi laugh1 at p12_12
            voice audio.natsumi_v_laugh2
            n "Haha! Keitaro’s my lucky charm!"

            show keitaro talking1 at p12_11
            voice audio.keitaro_v_conjunction1a
            k "Actually Natsumi, it was your strategy that got us so many points!"

            hide yoichi_swim
            hide yoichi surprised1
            show yoichi2_swim at p12_7
            show yoichi2 angry1 at p12_7
            voice audio.yoichi_v_hey2
            yi "Hold up! How did you two get so many boxes even when I was flying past you dorks the whole time?!"

            show natsumi talking2 at p12_12
            voice audio.natsumi_v_conjunction2
            n "If you were watching closely, Yoichi, we were actually carrying three boxes instead of two each time."
            n "We may have been slower than you, but the results speak for themselves~"

            show natsumi talking1 at p12_12
            voice audio.natsumi_v_conjunction4
            n "Also… if you'd only let Hunter help you more, we wouldn’t stand a chance."

            show yoichi2 angry3 at p12_7
            voice audio.yoichi_v_whatever3
            yi "Whatever! "

            hide aiden2_swim
            hide aiden2 laugh2
            show aiden_swim at p12_9
            show aiden talking1 at p12_9
            hide keitaro_swim
            hide keitaro talking1
            show keitaro_swim at p12_11
            show keitaro talking1 at p12_11
            voice audio.aiden_v_agree3c
            a "Alright! Since you guys are the winners, I’ll let you two decide what everyone gets for dinner tonight!"
            a "It can be anything you want~ "

            show keitaro excited1 at p12_11
            voice audio.keitaro_v_doubt3
            k "Oh, really! That sounds great! "

            show natsumi smile1 at p12_12
            voice audio.natsumi_v_thinking3a
            n "I think I’d love some barbecue then~!"

            show natsumi laugh1 at p12_12
            voice audio.natsumi_v_laugh2
            n "Everyone loves that, so I think it’s a win-win for us all."

            show aiden talking1 at p12_9
            voice audio.aiden_v_agree3b
            a "Alright! Barbecue it is! "
            a "That’s all for today’s activity! Hope you guys had fun! It was nice to see you all get those muscles up and pumping! "

            show aiden grin1 at p12_9
            voice audio.aiden_v_celebrate3a
            a "Everyone dismissed!"

            show keitaro talking1 at p12_11
            voice audio.keitaro_v_gratitude2
            k "Thank you, Sir Aiden!"

            scene cg black with fade
            k "{i}After such an exhausting contest, everyone rested up for a while.{/i}"
            k "{i}And once we all had enough energy, the scoutmasters let us spend the rest of the day relaxing and having fun. {/i}"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_tent_sunset with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_night loop

            show hunter2_sleep at p5_1
            show hunter2 normal1 at p5_1
            show keitaro_sleep at p5_2
            show keitaro relief4 at p5_2
            show natsumi_sleep at p5_3
            show natsumi normal1 at p5_3
            show hiro_sleep at p5_4
            show hiro normal1 at p5_4
            show yoichi2_sleep at p5_5
            show yoichi2 normal1 at p5_5
            voice audio.keitaro_v_relief3
            k "Whew! That was fun! This day got a lot busier than I thought."

            show hiro sigh1 at p5_4
            voice audio.hiro_v_sigh3a
            hi "I can’t believe we went swimming for the rest of the day even after that crazy strongman contest."

            show hunter2 sigh1 at p5_1

            hu "Yeah… I'm exhausted, actually."

            show yoichi2 tired1 at p5_5
            voice audio.yoichi_v_annoyed2
            yi "Psh! I'm not tired at all, haha! What are you weaklings talking about? "

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_unsure1d
            n "Well, on the bright side, we’re having barbecue for dinner tonight!"
        "Survival Challenge.":
            $ working = True
            $ sidequest_yoshinori = True
            show keitaro thinking2 at p10_7a
            voice audio.keitaro_v_thinking5a
            k "I think Scoutmaster Yoshi and Natsumi have a point! A survival challenge sounds like a great chance to show what we’ve all learned. "

            show yoshinori laugh1 at p10_4a
            voice audio.yoshinori_v_laugh2
            yo "Haha! Well said, Keitaro. I’m glad you’ve chosen to see things the traditional Camp Buddy way~"

            show yuri panic1 at p10_3a
            voice audio.yuri_v_takenaway5
            yu "No fair! I thought I was supposed to be in charge of today’s activity! "

            show aiden thinking1 at p10_2a
            voice audio.aiden_v_conjunction2a
            a "Well, it can’t be helped, Yuri. I guess it’s best that our activity has something to do with what the scouts can actually use. "

            show goro talking2 at p10_1a
            voice audio.goro_v_agree2b
            g "I’m fine with the majority decision as well. I, for one, think that a challenge to test your survival is a fitting theme for today’s activity."

            show goro confused2 at p10_1a
            voice audio.goro_v_thinking2a
            g "Although, I want this activity to be safe and free of any trouble. Am I clear on that, Yoshinori?"

            show yoshinori talking2 at p10_4a
            voice audio.yoshinori_v_agree2b
            yo "Right! You don’t have to worry about a thing, sir!"

            show yuri angry2 at p10_3a
            voice audio.yuri_v_hmph1b
            yu "Hmph, fine! I guess I’ll just host my event somewhere else!"

            show yoshinori talking2 at p10_4a
            voice audio.yoshinori_v_compassion2a
            yo "Don’t worry, Yuri! Every scoutmaster will still participate as a judge in this activity!"

            show aiden talking1 at p10_2a
            voice audio.aiden_v_compassion2a
            a "Yeah, Yuri! This could still be fun for you~! Imagine all our campers dressed up like tribesmen and castaways!"
            a "That should be interesting, right?"

            show yuri laugh2 at p10_3a
            voice audio.yuri_v_laugh2a2
            yu "Ohoho~ Now we’re talking, Aiden!"

            show goro confused3 at p10_1a
            voice audio.goro_v_ignored2
            g "Ehem…! Yoshinori, how do you even plan to hold this survival contest?"

            hide yoshinori_swim
            hide yoshinori talking2
            show yoshinori2_swim at p10_4a
            show yoshinori2 talking2 at p10_4a
            voice audio.yoshinori_v_compassion2b
            yo "Oh, I’m prepared for anything, sir! I always carry with me my full-fledged manual on the rules and guidelines of a survival challenge! "
            yo "I’ll also be making sure I oversee every camper during the contest to make sure everything proceeds safely!"

            show goro talking2 at p10_1a
            voice audio.goro_v_agree3a
            g "Alright. You seem to have everything under control then. Please proceed."

            hide yoshinori2_swim
            hide yoshinori2 talking2
            show yoshinori_swim at p10_4a
            show yoshinori talking1 at p10_4a
            voice audio.yoshinori_v_aiden2
            yo "Aiden, I’ll need you to gather up the scouts so I can explain the details of this contest!"

            show aiden grin1 at p10_2a
            voice audio.aiden_v_agree7b
            a "Gotcha, Yoshi!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show aiden_swim at left
            show aiden talking1 at left
            show yoshinori_swim at center
            show yoshinori normal1 at center
            show yuri_swim at right
            show yuri normal1 at right
            voice audio.aiden_v_yoshinori1
            a "Okay, Yoshi! I’ve gathered everyone now!"

            show yoshinori talking1 at center
            voice audio.yoshinori_v_scout1d1
            yo "Alright, scouts! To make our stay here a little bit more interesting, we’ve decided to hold a very unique activity for today!"
            yo "We’re going to have a survival contest!"

            hide yoshinori_swim
            hide yoshinori talking1
            show yoshinori2_swim at center
            show yoshinori2 talking3 at center
            voice audio.yoshinori_v_request2
            yo "The mechanics are simple. You will have to use your wits to survive in a simulation where you are stranded on a deserted island."
            yo "The main reason I decided on this is because it’s a perfectly appropriate activity, given the environment! "

            hide yoshinori2_swim
            hide yoshinori2 talking3
            show yoshinori_swim at center
            show yoshinori talking1 at center
            voice audio.Yoshinori_v_conjunction1a
            yo "You all need to make a fully functioning campsite using only the materials you can find here on the beach."
            yo "A list of tasks will be given to all of you before you go."

            show yoshinori talking1 at center
            voice audio.yoshinori_v_conjunction3a
            yo "Each task is an important matter to consider in this survival contest such as food supply, resource gathering, and shelter! "
            yo "Make sure you accomplish each task before the sun sets!"

            show yoshinori talking1 at center

            yo "First one to finish every task and their fully functioning campsite will be declared the winner!"

            show yoshinori talking3 at center
            voice audio.yoshinori_v_agree2b
            yo "Of course, none of you will be doing this alone as it may be unfair for some of our less experienced campers."
            yo "But with the help of Yuri, who… surprisingly enough, has a detailed chart of everyone’s track record and past wilderness experience here in Camp Buddy…"

            hide yoshinori_swim
            hide yoshinori talking3
            show yoshinori2_swim at center
            show yoshinori2 talking1 at center
            voice audio.yoshinori_v_happy2
            yo "I’ve grouped you all into balanced pairs based on your past performances in survival-related activities! "
            yo "Now, I want you all to pair up with your corresponding member and start strategizing~ We’ll begin in five minutes! "

            hide yoshinori2_swim
            hide yoshinori2 talking1
            hide aiden_swim
            hide aiden talking1
            hide yuri_swim
            hide yuri normal1
            with dissolve

            show hunter_swim at p5_1
            show hunter confused1 at p5_1
            show hiro_swim at p5_2
            show hiro normal1 at p5_2
            show keitaro_swim at p5_3
            show keitaro normal1 at p5_3
            show natsumi_swim at p5_4
            show natsumi normal1 at p5_4
            show yoichi2_swim at p5_5
            show yoichi2 normal1 at p5_5
            with dissolve

            voice audio.hunter_v_confused1
            hu "A survival contest, huh…? I was a little scared at first… but now that we’ll be working with pairs, I guess it won’t be that bad. "

            show yoichi2 annoyed2 at p5_5
            voice audio.yoichi_v_annoyed5a2
            yi "Another lame activity. What a surprise."
            yi "I’ll just sleep through this one and get it over with."

            show natsumi surprised2 at p5_4
            voice audio.natsumi_v_laugh4d
            n "Oh, don’t be like that, Yoichi! This sounds really fun! "

            show natsumi smile1 at p5_4
            voice audio.natsumi_v_thinking3a
            n "I think it’s really awesome that the scoutmasters are doing their best to make our stay here so fun!"

            show yoichi2 talking3 at p5_5
            voice audio.yoichi_v_whatever2
            yi "Whatever."

            show keitaro talking1 at p5_3
            voice audio.keitaro_v_conjunction1c
            k "Anyway, we should all start grouping up! I think Scoutmaster Yoshi already made a list of pairs!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at left2
            show keitaro normal1 at left2
            show natsumi_swim at right2
            show natsumi talking1 at right2
            voice audio.natsumi_v_happy2b
            n "Seems I’m paired up with you, Keitaro~ How lucky! "

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh2
            k "Haha, let’s do our best, Natsumi!"

            show keitaro_swim at p5_4
            show keitaro normal1 at p5_4
            show natsumi_swim at p5_5
            show natsumi normal1 at p5_5
            with move

            show yoichi2_swim at p5_1
            show yoichi2 annoyed2 at p5_1
            show hiro_swim at p5_2
            show hiro normal1 at p5_2
            with dissolve

            voice audio.yoichi_v_annoyed5a2
            yi "And here I am, stuck with the loudest, stupidest guy in camp!"

            show hiro annoyed1 at p5_2
            voice audio.hiro_v_hey3
            hi "Hey, how do you think I feel? I have to try and win this whole thing while I’m stuck with an actual dog like you!"

            show yoichi2_swim at p8_4a
            show yoichi2 annoyed1 at p8_4a
            show hiro_swim at p8_5a
            show hiro annoyed1 at p8_5a
            show keitaro_swim at p8_7a
            show keitaro normal1 at p8_7a
            show natsumi_swim at p8_8a
            show natsumi normal1 at p8_8a
            with move

            show hunter_swim at p8_1a
            show hunter relief2 at p8_1a
            show seto_swim at p8_2a
            show seto normal1 at p8_2a
            with dissolve

            voice audio.hunter_v_relief4a3
            hu "Whew… I’m glad I wasn’t paired up with either of those two for a change…"

            show seto laugh2 at p8_2a
            voice audio.seto_v_laugh1c
            s "Haha! I know what you mean, Hunter~ Those two are too hyped up all the time. I doubt they can get anything done together!"

            show hunter laugh2 at p8_1a
            voice audio.hunter_v_laugh1
            hu "Haha, I agree. Looks like we might really have a shot on winning this then, Seto!"

            show hunter_swim at p12_4
            show hunter relief2 at p12_4
            show seto_swim at p12_5
            show seto normal1 at p12_5
            show yoichi2_swim at p12_7
            show yoichi2 annoyed1 at p12_7
            show hiro_swim at p12_8
            show hiro annoyed1 at p12_8
            show keitaro_swim at p12_10
            show keitaro normal1 at p12_10
            show natsumi_swim at p12_11
            show natsumi normal1 at p12_11
            with move

            show eduard_swim at p12_1
            show eduard relief3 at p12_1
            show lee_swim at p12_2
            show lee normal1 at p12_2
            with dissolve

            voice audio.eduard_v_celebrate7a
            e "If anyone’s glitz and glamming their way to victory here, it’s obviously me! "

            show lee talking3 at p12_2
            voice audio.lee_v_conjunction2a
            l "With Eduard’s attention to detail and my intellectual prowess, this survival activity is a guaranteed victory for us!"

            show eduard playful1 at p12_1
            voice audio.eduard_v_celebrate8a
            e "You guys will behold the most stunning, most gag-worthy, most fabulous makeshift campsite with my expert eye for aesthetics~!"

            show lee thinking1 at p12_2
            voice audio.lee_v_thinking2b
            l "And with my extensive knowledge of survival techniques, we’ll craft the most functional and sustainable campsite this camp has ever seen!"

            show natsumi laugh2 at p12_11
            voice audio.natsumi_v_laugh2
            n "Looks like everyone’s happy with their partners!"

            show keitaro talking1 at p12_10
            voice audio.keitaro_v_agree2
            k "And they all look excited to compete too! I think this is really gonna be fun!"

            hide hunter_swim
            hide hunter relief2
            hide seto_swim
            hide seto normal1
            hide yoichi2_swim
            hide yoichi2 annoyed1
            hide hiro_swim
            hide hiro annoyed1
            hide keitaro_swim
            hide keitaro talking1
            hide natsumi_swim
            hide natsumi laugh2
            hide eduard_swim
            hide eduard angry4
            hide lee_swim
            hide lee thinking1
            with dissolve

            show yoshinori_swim at center
            show yoshinori talking1 at center
            with dissolve

            voice audio.yoshinori_v_assemble1
            yo "Alright! It seems like all pairs are ready! Let’s get this show on the road!"
            yo "You may all now head to your preferred survival locations and start building your camp!"

            show yoshinori grin1 at center
            play sound whistle
            voice audio.yoshinori_v_123march1
            yo "March ahead, campers!"

            hide yoshinori_swim
            hide yoshinori grin1
            with dissolve

            show natsumi_swim at left2
            show natsumi normal1 at left2
            show keitaro_swim at right2
            show keitaro surprised1 at right2
            with dissolve

            voice audio.keitaro_v_oh3
            k "Ah! Looks like everyone's decided on their locations!"

            show natsumi thinking1 at left2
            voice audio.natsumi_v_thinking3a
            n "Hmm… I see most of them have picked the seashore to set up a campsite."
            n "Since the activity is asking us to set up a fully functioning campsite on a deserted island… that doesn’t necessarily mean we need to set up directly near the ocean."

            show keitaro surprised2 at right2
            voice audio.keitaro_v_oh2
            k "Oh! That makes sense, Natsumi! Does that mean we can set up on any part of the island?"

            show natsumi grin3 at left2
            voice audio.natsumi_v_agree3a
            n "Exactly! And I think the nearby woods is the perfect place for that!"

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree2
            k "Oh, yeah! I bet there's lots of stuff in the forest we can work with!"

            show natsumi laugh1 at left2
            voice audio.natsumi_v_laugh2
            n "Haha well, it does have its advantages…"

            show natsumi talking2 at left2
            voice audio.natsumi_v_but1
            n "But there are things we have to look out for as well, Keitaro."

            show natsumi thinking1 at left2
            voice audio.natsumi_v_thinking3a
            n "For instance, it may be easy to find shelter with all the trees around… but they might also be riddled with pests."
            n "Unlike Yoichi’s area in the rocky parts of the shore, it may be hard for them to find spots for them to stay sheltered…"

            show natsumi talking1 at left2
            n "But it’s much easier for them to find food since their area is near the coral reefs where there’s a steady supply of fish!"

            show keitaro talking2 at right2
            voice audio.keitaro_v_oh3
            k "Oh, I see…!"

            show natsumi talking1 at left2
            voice audio.natsumi_v_conjunction1
            n "Anyway, we better get started! "

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree5a
            k "Right!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_forestday with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play music adventure loop

            show keitaro_swim at left2
            show keitaro talking1 at left2
            show natsumi_swim at right2
            show natsumi normal1 at right2
            voice audio.keitaro_v_natsumi2
            k "Okay, Natsumi! Based on the task list Scoutmaster Yoshi gave us, we have to build a sturdy shelter, find a source of fresh water, and gather a decent amount of food."

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "It doesn’t really say here which we should do first, though…"

            show natsumi thinking2 at right2
            voice audio.natsumi_v_thinking1
            n "Hmm… This is tricky. We have to know which one of these tasks is most important for our survival."

            show keitaro confused1 at left2
            voice audio.keitaro_v_confused1
            k "What do you mean? Aren’t they all important, Natsumi? "

            show natsumi talking2 at right2
            voice audio.natsumi_v_unsure1
            n "Well, if we do spend too much energy trying to gather food and shelter first, we might risk dehydration."
            n "I guess Scoutmaster Yoshi didn’t place them in any specific order to test our priority skills in survival."

            show keitaro talking2 at left2
            voice audio.keitaro_v_oh4
            k "Oh, I didn’t notice that at all!"

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "I’m so lucky I’ve got you for a partner, Natsumi! "
            k "I don’t think there’s anyone here who knows about all this more than you do!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_agree4a
            n "Of course! I’ve actually memorized the whole Camp Buddy Survival Guide in my free time! Let’s get started! "

            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "I think our priority here is safety, water, shelter, and food in that order. "
            n "So, before we start, we have to make sure we’re setting up camp in a very safe place, away from any hazards."

            show natsumi talking1 at right2
            voice audio.natsumi_v_conjunction2
            n "The reason why I chose the forest is for this exact reason. We don't need to worry about the tides!"

            show natsumi talking2 at right2
            n "The only thing we should watch out for are wild animals, which really isn’t an issue since we’re not too deep into the woods."

            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh3
            k "Oh! That means we can go straight ahead to the next task: finding a good source of water."

            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking1
            k "Maybe we can just drink from the sea?"

            show natsumi serious1 at right2
            voice audio.natsumi_v_yum1a
            n "That is, in fact, the last thing you should do, Keitaro! "
            n "Seawater is saturated with salt that will only make you more dehydrated!"

            hide keitaro_swim
            hide keitaro thinking2
            show keitaro2_swim at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_oh3
            k "Oh! O-Of course…! I’m sorry, Natsumi. I didn’t know."

            show natsumi talking1 at right2
            voice audio.natsumi_v_compassion6d
            n "It’s alright! It’s an easy mistake to make, anyway!"
            n "We have a lot of places to find fresh water, Keitaro… Streams are the number one source of it in these areas. If we can find one, we can check one more thing off the list."

            hide keitaro2_swim
            hide keitaro2 shy1
            show keitaro_swim at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_rush1
            k "Then let’s go look for it!"

            show natsumi talking2 at right2
            voice audio.natsumi_v_unsure1
            n "Well, to fully utilize our time, I‘ll be the one to look for water!"
            n "How about you gather up some firewood, Keitaro? You can gather up some materials for our shelter too!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree4b
            k "Ahh! That should be easy! I’ll go ahead and get some right now!"

            show natsumi smile1 at right2
            voice audio.natsumi_v_goodbye1
            n "Let’s meet back here in about ten to twenty minutes, alright?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_okay1
            k "Okay, Natsumi! "

            hide natsumi_swim
            hide natsumi talking2
            with dissolve

            show keitaro_swim at center
            show keitaro talking1 at center
            with move

            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking5a
            k "Hmm, let’s see… Now, what kind of wood should I find for a fire…?"
            k "I know Natsumi already taught me a couple things on our first camping trip."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking1
            k "I think I’m supposed to get some dry leaves and dead wood for the fire to burn easier…"
            k "This activity sure is challenging... I wonder how everybody else is doing…"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach3_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show eduard_swim at left2
            show eduard normal1 at left2
            show lee_swim at right2
            show lee thinking2 at right2
            voice audio.lee_v_thinking2
            l "It seems we’ve chosen adequately. The shoreline area is an optimal place to set up camp."
            l "Its proximity to different sources of food, makes it superior grounds for this particular contest."

            show eduard annoyed1 at left2
            voice audio.eduard_v_question3
            e "What? Shouldn’t we be like, doing shelter first? It’s so hot and these UV rays are really bad for my skin!"

            show lee relief4 at right2
            voice audio.lee_v_boastful1
            l "Ehem, who’s the tactical genius here? Right. It’s me. "
            l "So, listen to what I’m saying: We need to compose an SOS signal immediately!"

            show eduard angry5 at left2
            voice audio.eduard_v_celebrate1
            e "But my skin! It’s gonna get sunburnt even with my SPF 2,000 sunscreen! "
            e "Though, a tan might be a good idea, since it’s been trending on Instaglam lately."

            voice audio.eduard_v_disagree2
            e "But still! I don’t wanna get a painful sunburn!"

            show eduard annoyed1 at left2
            voice audio.eduard_v_annoyed2
            e "And eww, I am not gonna risk getting a splinter just to make an LOL message. I’ll definitely break a fingernail! Or two! "
            e "That’s like, the worst thing that could ever happen to me."

            show lee talking2 at right2
            voice audio.lee_v_disagree3a
            l "No, the worst possible thing that could happen to you is that you could die of starvation and dehydration! Now, come assist me with this SOS message already!"

            show eduard annoyed3 at left2
            voice audio.eduard_v_annoyed5b
            e "UGH! Shouldn’t we be like, completing this dumb task list instead of chit-chatting? As if we’re actually gonna starve or thirst to death out here…"
            e "This is just a lame simulation, anyway! But if I ruined my manicure? That’s as real as it gets!"

            show lee sigh2 at right2
            voice audio.lee_v_sigh3
            l "*sigh* This is getting us nowhere…"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach4_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show yoichi2_swim at left2
            show yoichi2 normal1 at left2
            show hiro_swim at right2
            show hiro talking1 at right2
            voice audio.hiro_v_yoichi2
            hi "Hey, Wolfboy! Why’d you have to go and pick the rocky shore area? There’s nothing here we can use for the survival contest!"
            hi "How the hell are we gonna last out here?"

            show yoichi2 annoyed1 at left2
            voice audio.yoichi_v_annoyed5a2
            yi "Don’t be so whiney! This is a challenge for crying out loud~"

            show yoichi2 confident3 at left2
            voice audio.yoichi_v_hah1
            yi "We’re the toughest and the strongest in the camp! So, it’s only natural we pick the hardest place to camp in!"

            show hiro confused1 at right2
            voice audio.hiro_v_question1
            hi "Everything’s a challenge to you, isn’t it, Wolfboy…?"

            show hiro talking2 at right2
            voice audio.hiro_v_conjunction2
            hi "Anyway, how are we gonna finish these tasks? What should we do first? "

            show yoichi2 confused1 at left2
            voice audio.yoichi_v_confused1
            yi "What? Why are you asking me? Do I look like Mr. Perfect to you?"

            show hiro confused1 at right2
            voice audio.hiro_v_but1c
            hi "But you just said that this is a challenge for you! Don’t you have anything planned out?"

            hide yoichi2_swim
            hide yoichi2 confused1
            show yoichi_swim at left2
            show yoichi surprised1 at left2
            voice audio.yoichi_v_what3
            yi "What? Planned out? That’s for wussies! Just be hard as a rock and get through everything the manly way! "

            show hiro angry1 at right2
            voice audio.hiro_v_ugh2
            hi "Why did I even bother asking you…?"

            show hiro talking1 at right2
            voice audio.hiro_v_conjunction2
            hi "Anyway, I think we should start by getting some food. You’re lucky you’re paired up with me. "
            hi "Could you gather up driftwood and some stuff for shelter while I prepare some food for us?"

            hide yoichi_swim
            hide yoichi surprised1
            show yoichi2_swim at left2
            show yoichi2 angry3 at left2
            voice audio.yoichi_v_whatever3
            yi "Whatever, Torch-head! I’ll just go make us a rock fortress, hehe! "

            hide hiro_swim
            hide hiro talking1
            show hiro2_swim at right2
            show hiro2 sigh1 at right2
            voice audio.hiro_v_sigh2
            hi "*sigh* "

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_day loop
            play bgsound sfxloop_wavesday loop

            show hunter_swim at left2
            show hunter thinking2 at left2
            show seto_swim at right2
            show seto normal1 at right2
            voice audio.hunter_v_thinking1
            hu "I guess this should be a good location for us to set up a camp."

            show seto surprised1 at right2
            voice audio.seto_v_surprised3b
            s "Oh! You think so, Hunter?"

            show hunter talking1 at left2

            hu "Yeah, I’ve actually been reading up on some of the camping manuals… "

            show hunter thinking2 at left2
            voice audio.hunter_v_doubt2
            hu "This part of the beach is a middle ground for survival situations… Not too exposed and not too shaded."

            show hunter thinking2 at left2
            voice audio.hunter_v_thinking1
            hu "I think we can start by crafting a makeshift tent with some materials we should look for."

            show seto talking2 at right2
            voice audio.seto_v_surprised3c
            s "Oh! I can start looking for you, Hunter! I don’t know how to set up a tent, anyway."

            show hunter laugh1 at left2
            voice audio.hunter_v_laugh2
            hu "Haha, I didn’t know how to do it either at first. But Keitaro and Natsumi taught me how in our first camping trip two weeks ago."

            show seto amazed1 at right2
            voice audio.seto_v_amazed2
            s "Whoa! Now I feel kinda lucky, Hunter! Who knew I was paired up with someone who was actually good at this survival thing?"
            s "I guess we really could win this survival contest then! Just tell me how I can help, and I’ll do it right away!"

            scene cg black with fade
            k "{i}As the day passed everyone got to work to try and pass Scoutmaster Yoshi’s survival challenge.{/i}"
            k "{i}You could see everyone around the beach doing their very best to show all the skills they’ve learned in Camp Buddy. {/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (1.0, hard=True)

            scene bg_forest_makeshifttent_day with fade
            $ location = location_forest
            show screen location
            show screen timeline
            show screen quick_menu
            play music summer_beetle loop

            show natsumi_swim at left2
            show natsumi talking1 at left2
            show keitaro_swim at right2
            show keitaro normal1 at right2
            voice audio.natsumi_v_agree5a
            n "And there we go! A fully functioning campsite! "

            show natsumi grin1 at left2

            n "We have a fire, a shelter, and some fruits and drinks to last us for a while! "

            show keitaro amazed1 at right2
            voice audio.keitaro_v_amazed2
            k "W-Wow, Natsumi! This is amazing! I can’t believe we really got everything! Where did you even get water? "

            show natsumi talking2 at left2
            voice audio.natsumi_v_unsure1
            n "Well, it’s not really water, Keitaro. I couldn’t find a source that wasn’t too far from our campsite…"

            show natsumi thinking1 at left2
            voice audio.natsumi_v_thinking2a
            n "So, this is actually just coconut juice I got from the trees by the seashore! "

            show natsumi laugh2 at left2
            voice audio.natsumi_v_laugh1
            n "It’s hitting two birds with one stone! Coconuts actually help solve our water problem as well as provide us with nutrition from the meat inside~ "
            n "Nature can be generous in times like this, haha!"

            show keitaro amazed1 at right2
            voice audio.keitaro_v_amazed1
            k "W-Wow! That’s really great, Natsumi! "
            k "I think that’s about everything we need! Did we just finish all our tasks? "

            show natsumi talking2 at left2
            voice audio.natsumi_v_agree3a
            n "Yeah, we did! And just in time too! It’s already sunset!"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh1
            k "Haha, if I really was stuck on a desert island, I wouldn’t want anyone else with me but you, Natsumi. "

            show natsumi compassion1 at left2
            voice audio.natsumi_v_aww1
            n "Aww, Keitaro! You flatter me too much!"

            show keitaro talking2 at right2
            voice audio.keitaro_v_but1
            k "But it’s true! Even though you work too hard sometimes, it’s actually what makes you a really dependable person!"

            show natsumi sad1 at left2
            voice audio.natsumi_v_but4
            n "But I didn’t look like I overworked myself today, did I? "

            show keitaro talking1 at right2
            voice audio.keitaro_v_disagree3c
            k "No, I don’t think so at all! We only did what was needed to be done! "
            k "Just make sure you get plenty of rest after this, alright?"

            show natsumi talking1 at left2
            voice audio.natsumi_v_agree4a
            n "Of course!"

            show keitaro_swim at right
            show keitaro normal1 at right
            show natsumi_swim at center
            show natsumi normal1 at center
            with move

            show yoshinori_swim at left
            show yoshinori talking1 at left
            with dissolve

            voice audio.yoshinori_v_scout1a
            yo "Hey there, scouts! How’s everything going on your—"

            show yoshinori amazed1 at left
            voice audio.yoshinori_v_amazed3
            yo "Oh wow! You guys have already set up your shelter? And a campfire too? Good job! "

            show natsumi talking4 at center
            voice audio.natsumi_v_agree7a
            n "Ah, yes, sir! We’ve actually accomplished all the tasks on the list! We were just waiting for you to check up on our progress!"

            show yoshinori laugh2 at left
            voice audio.yoshinori_v_laugh2
            yo "I expected nothing less from you two! I can see you even managed to gather some food and water as well!"

            show keitaro talking1 at right
            voice audio.keitaro_v_conjunction2b
            k "Actually sir, Natsumi was the one who did most of the work. I just helped out."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_whatmatters1
            yo "It’s alright! As long as you guys are working as a team! "
            yo "I just came by to check on everyone’s progress halfway through the contest! I didn’t expect anyone to perform this well in such a modest amount of time!"

            hide keitaro_swim
            hide keitaro talking1
            show keitaro2_swim at right
            show keitaro2 talking2 at right
            voice audio.keitaro_v_yoshinori3
            k "O-Oh? And how are the other campers doing so far, Scoutmaster Yoshi?"

            show yoshinori thinking1 at left
            voice audio.yoshinori_v_thinking1
            yo "To be honest… you two are quite far ahead of everybody else… Most of the others have only just finished building their shelters now."

            show yoshinori talking1 at left
            voice audio.yoshinori_v_celebrate2
            yo "I suppose I should reassemble everyone and conclude this activity now that we have the clear winner of this contest! Congratulations, you two! "

            hide keitaro2_swim
            hide keitaro2 talking2
            show keitaro_swim at right
            show keitaro talking1 at right
            voice audio.keitaro_v_amazed4
            k "Wah, Natsumi! We really won!"

            show natsumi laugh1 at center
            voice audio.natsumi_v_laugh2
            n "Haha, yeah!"

            show yoshinori talking2 at left
            voice audio.yoshinori_v_impressed3
            yo "I’m so proud that both of you have taken the lessons you’ve been learning at camp and putting them to good use!"
            yo "All your hard work has really paid off today!"

            show yoshinori talking1 at left
            voice audio.yoshinori_v_confident1
            yo "Now please follow me and let’s conclude this event with the rest of the campers and scoutmasters!"

            show natsumi smile1 at center
            voice audio.natsumi_v_agree1a
            n "Yes, sir!"

            scene cg black with fade
            k "{i}After such an exhausting challenge, everyone was dismissed to rest while dinner was being prepared.{/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ time_transition_day_to_sunset()

            scene bg_tent_sunset with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_night loop

            show hunter_sleep at p5_1
            show hunter normal1 at p5_1
            show keitaro_sleep at p5_2
            show keitaro relief4 at p5_2
            show natsumi_sleep at p5_3
            show natsumi normal1 at p5_3
            show hiro_sleep at p5_4
            show hiro normal1 at p5_4
            show yoichi2_sleep at p5_5
            show yoichi2 normal1 at p5_5
            voice audio.keitaro_v_relief4
            k "Whew! That was fun! This day got a lot busier than I thought."

            show hiro angry2 at p5_4
            voice audio.hiro_v_ugh2
            hi "I still can’t believe we lost that survival contest because Wolfboy here was a total idiot like usual."

            show yoichi2 talking2 at p5_5
            voice audio.yoichi_v_conjunction1a1
            yi "Well, we survived, didn’t we? Wasn’t that the point?"

            show hiro angry1 at p5_4
            voice audio.hiro_v_insult1
            hi "I could’ve died inside your stupid rock fortress after it fell on me! That's the opposite of surviving!"

            show yoichi2 confident3 at p5_5
            voice audio.yoichi_v_hah1
            yi "At least I didn't waste my time catching all those stupid fish! You didn’t even know how to start a fire!"

            show hunter thinking2 at p5_1
            voice audio.hunter_v_thinking1
            hu "You guys were lucky you even had any food. Seto and I couldn’t catch a single fish."

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_unsure1d
            n "Well, speaking of food, I heard Sir Aiden’s gonna cook some barbecue for dinner tonight!"
        "Swimsuit Showdown.":
            $ working = True
            $ sidequest_seto = True
            show keitaro talking1 at p10_7a
            voice audio.keitaro_v_well1
            k "W-Well, I think it’s only fair that Ms. Yuri should have a chance this time! "
            k "She said she’s already made the preparations for it anyway."

            show yuri laugh2 at p10_3a
            voice audio.yuri_v_giggle1
            yu "Haha! Hear that? No more take backs, Keitaro! Swimsuit contest it is!"

            show yoshinori angry1 at p10_4a
            voice audio.yoshinori_v_annoyed4c3
            yo "H-Hey, I didn’t hear Keitaro officially cast the vote, Yuri!"

            show aiden sigh2 at p10_2a
            voice audio.aiden_v_sigh1
            a "*sigh* Give it up, Yoshi. Nothing will stop Yuri at this point…"

            show yoshinori talking2 at p10_4a
            voice audio.yoshinori_v_goro3
            yo "Sir…? Are you okay with this activity…?"

            show goro talking2 at p10_1a
            voice audio.goro_v_conjunction4b
            g "W-Well, if the campers have deemed this as “fun,” then I guess it’s alright. I don’t understand what you youngsters are into these days."

            show goro confused3 at p10_1a
            voice audio.goro_v_thinking2a
            g "I just want to make sure we’re doing an activity that’s appropriate for all the campers. "

            show yoshinori talking1 at p10_4a
            voice audio.yoshinori_v_ignored1
            yo "Very well then, sir…"

            hide yuri_swim
            hide yuri laugh2
            show yuri2_swim at p10_3a
            show yuri2 fangirl15 at p10_3a
            voice audio.yuri_v_kyaa2
            yu "*squeals* Then it’s settled! Gather up everyone! It’s time for my dreams to come true!"

            show yuri2 fangirl14
            yu "*drools*"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_day loop
            play bgsound sfxloop_wavesday loop

            show aiden_swim at p4_1
            show aiden talking1 at p4_1
            show yoshinori_swim at p4_2
            show yoshinori serious1 at p4_2
            show yuri_swim at p4_3
            show yuri normal1 at p4_3
            show goro_swim at p4_4
            show goro normal1 at p4_4
            voice audio.aiden_v_agree3c
            a "Alrighty, everyone’s here! "

            show yuri talking1 at p4_3
            voice audio.yuri_v_boys
            yu "Okay, scouts! To make our stay here a little more interesting, we’re going to be holding a very unique activity for today!"

            hide yuri_swim
            hide yuri talking1
            show yuri2_swim at p4_3
            show yuri2 fangirl4 at p4_3
            voice audio.yuri_v_kyaa3
            yu "We’re officially having a swimsuit contest!"

            show yoshinori confused2 at p4_2
            voice audio.yoshinori_v_thinking1
            yo "H-How do you even plan to hold this event, Yuri…? What are the mechanics of the contest?"
            yo "Do you have any judges or guidelines whatsoever? "

            hide yuri2_swim
            hide yuri2 fangirl4
            show yuri_swim at p4_3
            show yuri talking1 at p4_3
            voice audio.yuri_v_agree1a
            yu "Of course I do! I told you, I’ve been preparing for this event for a long time now!"

            show yuri talking2 at p4_3
            voice audio.yuri_v_conjunction5a
            yu "First off, as much as I want everyone to participate, I know the stage won’t be able to fit so many sexy boys all at once…"
            yu "So, the participants will be decided using the raffle I prepared this morning."

            show yoshinori surprised1 at p4_2
            voice audio.yoshinori_v_surprised1a
            yo "Whoa. I didn’t think you were so… ready for this, Yuri."

            show aiden talking5 at p4_1
            voice audio.aiden_v_yoshinori7
            a "Yoshi, she brought an entire, freakin’ wardrobe of men’s underwear and even set up a stage platform. "
            a "No one even knows where she got the materials to do it!"

            show goro talking2 at p4_4
            voice audio.goro_v_ignored2
            g "I am assuming I can excuse myself now that we have decided on our event for the day?"

            show yuri talking3 at p4_3
            voice audio.yuri_v_insult3
            yu "Ah, ah, ah! I’m gonna need you and Yoshi’s help to judge the winners of this event, Dad!"

            show goro talking1 at p4_4
            voice audio.goro_v_yuri4
            g "Do we really have to participate that way, Yuri-dear? "

            show yoshinori talking2 at p4_2
            voice audio.yoshinori_v_agree1b
            yo "I have to agree with you, sir. I mean… I don’t have the slightest idea of how to judge a competition of this nature."

            show yuri talking5 at p4_3
            voice audio.yuri_v_disagree1a
            yu "Of course, you do. You two are the beefiest hunks around here~!"

            show yoshinori sigh2 at p4_2
            voice audio.yoshinori_v_sigh2
            yo "*sigh* Why do I have a feeling this is just an excuse for you to see the boys in tight underwear?"

            hide yuri_swim
            hide yuri talking5
            show yuri2_swim at p4_3
            show yuri2 fangirl9 at p4_3
            voice audio.yuri_v_kyaa1
            yu "BECAUSE IT IS EXACTLY THAT, YOSHI! "

            show yuri2 fangirl15 at p4_3
            voice audio.yuri_v_toocute1
            yu "JUST IMAGINE! Glistening abs and glorious thighs all highlighted by the sun as the hottest boys strut their stuff down a runway~! "

            show yuri2 fangirl14 at p4_3
            voice audio.yuri_v_kyaa3
            yu "Kyaaa!!! This is a wet dream come true!!!"

            show aiden laugh2 at p4_1
            voice audio.aiden_v_scheming2
            a "Hehe… Better prepare buckets for Yuri’s nosebleeds."

            hide yuri2_swim
            hide yuri2 fangirl14
            show yuri_swim at p4_3
            show yuri talking2 at p4_3
            voice audio.yuri_v_conjunction3
            yu "Anyway, let’s get this show on the road and start the raffle for our contestants!"
            yu "I’ll be needing a total of five models, so I’ll go ahead and draw five name tags from this pool!"

            show yuri thinking1 at p4_3
            yu "..."

            show yuri thinking1 at p4_3
            voice audio.yuri_v_thinking2
            yu "Hmm…"

            show yuri talking2 at p4_3
            voice audio.yuri_v_agree3b2
            yu "There we go!"
            yu "And we’ll be having, Keitaro Nagame, Eduard Fitzpatrick, Shintaro Aihara, Natsumi Hamasaki and Yoichi Yukimura as our five contestants!"

            show yuri fangirl9 at p4_3
            voice audio.yuri_v_kyaa3
            yu "KYAAAA! What a perfect draw!!"

            show yoshinori sigh1 at p4_2
            voice audio.yoshinori_v_sigh2
            yo "*sigh* I sure hope this is really alright with our scouts…"

            show yuri talking1 at p4_3
            voice audio.yuri_v_rush1
            yu "Of course it is! Now, everyone please get into your special swimsuits, and we’ll get this show started in a few minutes~!"

            hide aiden_swim
            hide aiden laugh2
            hide yoshinori_swim
            hide yoshinori sigh1
            hide yuri_swim
            hide yuri talking1
            hide goro_swim
            hide goro talking1
            with dissolve

            show hunter_swim at p5_1
            show hunter normal1 at p5_1
            show hiro_swim at p5_2
            show hiro pout1 at p5_2
            show keitaro_swim at p5_3
            show keitaro normal1 at p5_3
            show natsumi_swim at p5_4
            show natsumi normal1 at p5_4
            show yoichi2_swim at p5_5
            show yoichi2 angry1 at p5_5
            with dissolve

            voice audio.yoichi_v_question1c1
            yi "What the hell?! I didn’t sign up for this shit!"
            yi "This crazy lady is just getting worse and worse every day!"

            show yoichi2 annoyed2 at p5_5
            voice audio.yoichi_v_annoyed5a2
            yi "I was fine doing lame activities, but letting her lead this time and have us dress up like her man-dolls is just creepy as fuck!"

            show natsumi compassion1 at p5_4
            voice audio.natsumi_v_surprised1
            n "Oh, don’t be like that, Yoichi! "
            n "I think it’s great that the scoutmasters are doing their best to make our stay here so enjoyable!"

            show yoichi2 playful3 at p5_5
            voice audio.yoichi_v_hah2
            yi "Admit it, Mr. Perfect. You’re just as into crazy lady’s fantasies as she is, aren’t you?"

            hide natsumi_swim
            hide natsumi compassion1
            show natsumi2_swim at p5_4
            show natsumi2 thinking1 at p5_4
            voice audio.natsumi_v_unsure1d
            n "Well, it’s not something I’ve ever tried before."
            n "Besides, all we have to do is change into a different swimwear and walk on the stage, right? That shouldn’t be too bad."

            show hiro pout2 at p5_2
            voice audio.hiro_v_aww1e1
            hi "Aww, and I really wanted to join too!"

            hide yoichi2_swim
            hide yoichi2 playful3
            show yoichi_swim at p5_5
            show yoichi annoyed1 at p5_5
            voice audio.yoichi_v_hiro1
            yi "You can have my spot, Torch-head!"

            show natsumi2 confused2 at p5_4
            voice audio.natsumi_v_disagree3a
            n "I don’t think we can do that, you two. We can’t just overturn a scoutmaster’s decision like that."

            hide hunter_swim
            hide hunter normal1
            show hunter2_swim at p5_1
            show hunter2 talking2 at p5_1
            voice audio.hunter_v_hiro8b
            hu "And are you sure you even want to join, Hiro…?"
            hu "Knowing Ms. Yuri’s tastes, you might get to wear something that's… a little too much…"

            hide hiro_swim
            hide hiro pout2
            show hiro2_swim at p5_2
            show hiro2 sigh1 at p5_2
            voice audio.hiro_v_sigh3a
            hi "*sigh* I guess it won’t hurt just to watch for now."

            hide hiro2_swim
            hide hiro2 sigh1
            show hiro_swim at p5_2
            show hiro talking1 at p5_2
            voice audio.hiro_v_keitaro2
            hi "Hey, Keitaro! Since you’re one of the contestants, wanna tell us what’re you gonna wear? "

            show keitaro panic2 at p5_3
            voice audio.keitaro_v_aah2
            k "A-Ack…!"

            hide natsumi2_swim
            hide natsumi2 confused2
            show natsumi_swim at p5_4
            show natsumi talking1 at p5_4
            voice audio.natsumi_v_agree8d
            n "Oh, yeah! You haven't said a word ever since they announced you were a contestant, Keitaro."

            show keitaro thinking2 at p5_3
            voice audio.keitaro_v_thinking5a
            k "Ah… I really don’t know what to do onstage… This whole event is really out of my league."

            show hunter2_swim at p6_1
            show hunter2 normal1 at p6_1
            show hiro_swim at p6_2
            show hiro normal1 at p6_2
            show keitaro_swim at p6_3
            show keitaro awkward1 at p6_3
            show natsumi_swim at p6_4
            show natsumi normal1 at p6_4
            show yoichi_swim at p6_5
            show yoichi angry3 at p6_5
            with move

            show seto_swim at p6_6
            show seto talking3 at p6_6
            with dissolve

            voice audio.seto_v_greeting1a
            s "Hey, guys! You all excited for the contest?"

            show keitaro surprised1 at p6_3
            voice audio.keitaro_v_oh3
            k "O-Oh, Seto!"

            show hiro amazed2 at p6_2
            voice audio.hiro_v_amazed2
            hi "Dude, do you even have to change swimwear? You already look pretty slick in that suit of yours!"

            show seto laugh1 at p6_6
            voice audio.seto_v_laugh2b
            s "Hehe, I know, right? But I actually have a lot of other trunks I’d like to show off too!"

            hide yoichi_swim
            hide yoichi angry3
            show yoichi2_swim at p6_5
            show yoichi2 confused1 at p6_5
            voice audio.yoichi_v_confused1
            yi "Huh. And I thought you were just a Tech-geek. I didn't know were like a tiny underwear model too."

            show seto laugh2 at p6_6
            voice audio.seto_v_laugh1b
            s "Haha! It’s not like that, Yoichi! I just wear this kind of thing when I have swimming classes!"
            s "I’m sure Natsumi has a few spare swimsuits to show off too! We’re both swimmers, after all."

            show natsumi surprised1 at p6_4
            voice audio.natsumi_v_surprised1
            n "O-Oh…! Yeah, I kinda do, but I’m not sure if they’re flashy enough for an event like this. I might just use whatever Scoutmaster Yuri has in store."

            show seto talking3 at p6_6
            voice audio.seto_v_conjunction3b
            s "Well, as long as they can catch a lot of attention, I know they’re gonna like it! Our judge is Ms. Yuri, after all!"
            s "The less we wear, the better, right? Yoichi’s already rockin’ that look too!"

            show yoichi2 annoyed1 at p6_5
            voice audio.yoichi_v_agree9a1
            yi "Yeah, but just thinking about that crazy lady staring at my bod still creeps me the hell out!"

            hide hunter2_swim
            hide hunter2 normal1
            show hunter_swim at p6_1
            show hunter smile1 at p6_1
            voice audio.hunter_v_thinking3
            hu "Honestly, anyone could win at this rate!"

            show hunter_swim at p7_1d
            show hunter normal1 at p7_1d
            show hiro_swim at p7_2d
            show hiro normal1 at p7_2d
            show keitaro_swim at p7_3d
            show keitaro awkward1 at p7_3d
            show natsumi_swim at p7_4d
            show natsumi normal1 at p7_4d
            show yoichi2_swim at p7_5d
            show yoichi2 angry3 at p7_5d
            show seto_swim at p7_6d
            show seto normal1 at p7_6d
            with move

            show eduard_swim3 at p7_7d
            show eduard confident4 at p7_7d
            with dissolve

            voice audio.eduard_v_omg1
            e "Oh. My. God. Are you all seriously my competition here?"
            e "Like, is this it? ‘Cuz you people have no fashion sense at all~!"

            hide yoichi2_swim
            hide yoichi2 angry3
            show yoichi_swim at p7_5d
            show yoichi angry1 at p7_5d
            voice audio.yoichi_v_eduard1c
            yi "Go away, Spaghetti-boy! I don’t need you to make this even weirder for me!"

            show eduard talking1 at p7_7d
            voice audio.eduard_v_boastful3
            e "Well, I’m just here to say that if you all think you’re gonna win a runway challenge against a supermodel like me, then you can kiss your chances goodbye~!"

            show keitaro thinking2 at p7_3d
            voice audio.keitaro_v_thinking5a
            k "Looks like you guys are really taking this contest seriously, huh?"

            show natsumi smile1 at p7_4d
            voice audio.natsumi_v_unsure1d
            n "Well, let’s just try to have fun with it! We might as well get changed ASAP!"

            show hiro laugh1 at p7_2d
            voice audio.hiro_v_laugh2
            hi "Hehe, good luck with the contest, guys!"

            scene cg black with fade
            k "{i}Once it was time to get ready, we headed over backstage to pick out what we wanted to wear from Ms. Yuri's collection.{/i}"
            k "{i}We were all shocked to see just how many different kinds of swimsuits Ms. Yuri was able to bring with her to camp.{/i}"
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            k "{i}After we all picked which pair we wanted to wear onstage, we started putting them on...{/i}"
            play sound clotheschanging
            $ renpy.pause (2.0, hard=True)
            k "{i}As soon as everyone finished changing into Ms. Yuri's swimsuits, we got ready for the contest.{/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach2_platform_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show goro_swim at p4_1
            show goro normal1 at p4_1
            show yuri_swim at p4_2
            show yuri talking2 at p4_2
            show yoshinori_swim at p4_3
            show yoshinori normal1 at p4_3
            show aiden_swim at p4_4
            show aiden normal1 at p4_4
            voice audio.yuri_v_greeting2
            yu "Hellloooooo everyone~! Welcome to Camp Buddy's very first swimsuit contest."
            yu "On this lovely sunny summer day, we have five juicy boys who will be competing for the coveted title of Mr. Buddy!"

            show yoshinori awkward3 at p4_3
            voice audio.yoshinori_v_yuri2
            yo "Y-Yuri… You didn’t have to say juicy…"

            show goro sigh2 at p4_1
            voice audio.goro_v_sigh3
            g "*sigh* I should have known better than to agree to this..."

            show aiden laugh2 at p4_4
            voice audio.aiden_v_laugh1
            a "Haha! Relax, you two. It'll be fun!"

            show yuri talking1 at p4_2
            voice audio.yuri_v_agree1c
            yu "Exactly! Now hush, all of you! It's too late to back out now!"
            yu "Places, everyone! The show’s about to begin!"

            hide goro_swim
            hide goro sigh2
            hide yuri_swim
            hide yuri talking1
            hide yoshinori_swim
            hide yoshinori awkward3
            hide aiden_swim
            hide aiden laugh2
            with dissolve

            voice audio.yuri_v_giggle1
            yu "Everyone, please clap your hands and cheer for the show opener, our first contestant, Keitaro Nagame! "

            play sound applause
            show keitaro_swim2 at center
            show keitaro shy1 at center
            with dissolve

            k "..."

            voice audio.yuri_v_kyaa3
            yu "KYAAA! Look at cutie Keitaro in those little froggie swim trunks!"

            voice audio.yuri_v_keitaro1
            yu "Mr. Nagame here loves frogs, and judging by the way he looks, they must love him too! "

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking1
            k "U-Umm... What am I supposed to do?"

            voice audio.yuri_v_conjunction5a
            yu "Give us a walk, dear~"

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking2
            k "O-Okay...? "

            show keitaro_swim2 at p5_5
            show keitaro thinking2 at p5_5
            with move

            show keitaro_swim2 at p5_1
            show keitaro awkward1 at p5_1
            with move

            show keitaro_swim2 at center
            show keitaro panic2 at center
            with move

            k "*gulp* "

            voice audio.yoichi_v_happy2
            yi "Hahaha! What’s up with that walk, Frogboy? "

            voice audio.hunter_v_doubt2
            hu "I think Keitaro’s a little nervous…"

            voice audio.hiro_v_laugh2
            hi "Haha! That’s ‘cuz he’s never done anything like this before."

            voice audio.natsumi_v_keitaro1
            n "You’re doing great, Keitaro! Just keep walking!"

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking1
            k "I-Is there anything else I should do...?"

            voice audio.yuri_v_impressed2
            yu "No, dear. That was perfect!"

            hide keitaro_swim2
            hide keitaro thinking2
            with dissolve

            show goro_swim at p4_1
            show goro normal1 at p4_1
            show yuri_swim at p4_2
            show yuri thinking1 at p4_2
            show yoshinori_swim at p4_3
            show yoshinori normal1 at p4_3
            show aiden_swim at p4_4
            show aiden normal1 at p4_4
            with dissolve

            voice audio.yuri_v_thinking2
            yu "So, judges, what did you think of our first contestant~?"

            show aiden grin1 at p4_4
            voice audio.aiden_v_amazed2
            a "Keitaro really rocked those trunks! Didn’t know the dude would look so good in one~"

            show yoshinori confused2 at p4_3
            voice audio.yoshinori_v_thinking1
            yo "U-Um… Well, I think the colors and design of the swimsuit are rather… eye-catching?"

            show yuri excited1 at p4_2
            voice audio.yuri_v_encourage3
            yu "That’s the spirit, Yoshi! And what about you, Dad?"

            show goro talking2 at p4_1
            voice audio.goro_v_conjunction4a
            g "W-Well… from the shape of that swimwear, it must be quite efficient for gliding through water faster…"

            show yuri laugh2 at p4_2
            voice audio.yuri_v_giggle2
            yu "Hehe, there we go~ That wasn’t too hard, was it?"

            show yuri talking1 at p4_2
            voice audio.yuri_v_agree3a2
            yu "Now, let’s move onto the next contestant!"

            hide goro_swim
            hide goro talking2
            hide yuri_swim
            hide yuri talking1
            hide yoshinori_swim
            hide yoshinori talking2
            hide aiden_swim
            hide aiden grin1
            with dissolve

            show eduard_swim2 at center
            show eduard confident1 at center
            with dissolve

            voice audio.yuri_v_giggle2
            yu "Give it up for our most fabulous and flamboyant camper! Eduard Fitzpatrick! "

            voice audio.eduard_v_celebrate10a
            e "Yass~! I’m serving you all the colors of the rainbow with my razzle-bedazzled, glitterrific leg skins~!"

            voice audio.yuri_v_amazed1
            yu "And doesn't even sound like I have to give commentary for Mr. Fitzpatrick! He’s saying everything for us!"

            show eduard_swim2 at right2
            show eduard confident4 at right2
            with move

            voice audio.eduard_v_celebrate9a
            e "Workin’ it~! Slayin’ it on the runway~!"

            show eduard_swim2 at left2
            show eduard talking1 at left2
            with move

            voice audio.eduard_v_sickening1a
            e "Come on, camp daddies~! Let’s get sickening~!"

            hide eduard_swim2
            hide eduard talking4
            with dissolve

            show goro_swim at p4_1
            show goro normal1 at p4_1
            show yuri_swim at p4_2
            show yuri talking1 at p4_2
            show yoshinori_swim at p4_3
            show yoshinori serious1 at p4_3
            show aiden_swim at p4_4
            show aiden normal1 at p4_4
            with dissolve

            voice audio.yuri_v_conjunction5a
            yu "Well, scoutmasters, what did you think?"

            show goro confused3 at p4_1
            voice audio.goro_v_thinking2a
            g "Hmm… That suit really didn’t seem practical for any of our outdoor activities. "

            show yoshinori awkward3 at p4_3
            voice audio.yoshinori_v_agree1a
            yo "I have to agree with Sir Goro here… Those colors are too much for anyone’s eyes, I believe…."

            show aiden playful3 at p4_4
            voice audio.aiden_v_scheming2
            a "He looks like he’s having fun at least! That boy really knows how to put on a show!"

            show yuri talking1 at p4_2
            voice audio.yuri_v_agree2a
            yu "Exactly! But I do think Dad and Yoshi have some valid points, hihi~"
            yu "We’ll take that into account with our judging! But for now, our next contestant!"

            hide goro_swim
            hide goro confused3
            hide yuri_swim
            hide yuri talking1
            hide yoshinori_swim
            hide yoshinori awkward3
            hide aiden_swim
            hide aiden playful3
            with dissolve

            show seto_swim2 at center
            show seto confident1 at center
            with dissolve

            voice audio.yuri_v_kyaa3
            yu "KYAAAA! The most boyish of the boys, our dear Shintaro Aihara! Just look at that slim yet toned physique! "
            yu "Doesn’t he just scream ‘swimmer’ to you all?!"

            show seto laugh2 at center
            voice audio.seto_v_laugh2a
            s "Heh, I knew this would be easy – my suit’s the most practical and the most fun~"

            show seto_swim2 at right
            show seto confident2 at right
            with move

            show cg_fade at truecenter
            show fx_natsumi_sidequest_seto at fx_pos with dissolve

            voice audio.seto_v_agree4a
            s "Check this out, judges~"

            voice audio.yuri_v_hngh1b
            yu "HNGH! THAT BACKSIDE VIEW! I CAN’T EVEN TELL WHERE THE SKIN ENDS AND THE SUIT BEGINS!"

            voice audio.seto_v_laugh1a
            s "Hahaha! Guess that’s that, then~"

            hide cg_fade
            hide fx_natsumi_sidequest_seto
            hide seto_swim2
            hide seto laugh2
            with dissolve

            show goro_swim at p4_1
            show goro normal1 at p4_1
            show yuri2_swim at p4_2
            show yuri2 fangirl1 at p4_2
            show yoshinori_swim at p4_3
            show yoshinori normal1 at p4_3
            show aiden_swim at p4_4
            show aiden normal1 at p4_4
            with dissolve

            voice audio.yuri_v_agree3e2
            yu "Alright! It looks like we have our winner!"

            show yoshinori talking2 at p4_3
            voice audio.yoshinori_v_yuri2
            yo "W-Wait, Yuri! Aren’t there two other contestants left? "

            hide yuri2_swim
            hide yuri2 fangirl1
            show yuri_swim at p4_2
            show yuri confused1 at p4_2
            voice audio.yuri_v_confused2
            yu "What does it matter? We’ve already seen the peak of tiny, teasing swimsuits!"

            show goro talking2 at p4_1
            voice audio.goro_v_conjunction4b
            g "W-Well, I do have to admit that the Shintaro boy does have quite the swimmer’s physique. "

            hide aiden_swim
            hide aiden normal1
            show aiden2_swim at p4_4
            show aiden2 talking2 at p4_4
            voice audio.aiden_v_agree5f
            a "Oh, yeah! The dude can seriously swim! You didn’t see him at the sportsfest? He’s almost as good as Natsumi!"

            show yoshinori confused1 at p4_3
            voice audio.yoshinori_v_thinking1
            yo "Speaking of Natsumi, isn’t he the next contestant? "

            show yoshinori talking1 at p4_3
            voice audio.yoshinori_v_yuri1
            yo "We should give him a chance, Yuri!"

            show yuri surprised1 at p4_2
            voice audio.yuri_v_hngh1b
            yu "Hnghhh… Alright fine! But I don’t think that anyone here could ‘top’ our dear Seto!"

            show yoshinori talking1 at p4_3
            voice audio.yoshinori_v_conjunction8a
            yo "Well, I guess we’ll see then, Yuri. Come on out, Natsumi!"

            hide goro_swim
            hide goro talking2
            hide yuri_swim
            hide yuri surprised1
            hide yoshinori_swim
            hide yoshinori talking1
            hide aiden2_swim
            hide aiden2 talking2
            with dissolve

            show natsumi_swim3 at center
            show natsumi panic1 at center
            with dissolve

            voice audio.natsumi_v_panic1
            n "A-Ah, this is a bit embarrassing… I don’t ever wear this type of cut. "

            voice audio.yuri_v_kyaa2
            yu "KYAAAA! Natsumi, what are you hiding down there?!"

            show natsumi_swim3 at right
            show natsumi panic1 at right
            with move

            show natsumi sad2 at right
            voice audio.natsumi_v_apology2
            n "A-Ah, I’m sorry if this looks a little tight… I just thought it would be a shame not to use anything from Ms. Yuri’s collections! All of them look really cool!"

            show natsumi talking2 at right
            voice audio.natsumi_v_but4
            n "But I guess I just had a bit of trouble ‘fitting’ into this suit, Ms. Yuri… "

            voice audio.keitaro_v_natsumi5
            k "Wah, Natsumi…!"

            voice audio.hiro_v_laugh2
            hi "Haha! You’re totally killing the game, Natsumi!"

            voice audio.hunter_v_sigh2
            hu "…I keep getting distracted by his… *gulp*"

            voice audio.yoichi_v_hah2
            yi "Hah! Looks like you’re the only competition I’ve got here, Mr. Perfect! "

            show natsumi_swim3 at left
            show natsumi laugh1 at left
            with move

            voice audio.natsumi_v_laugh2
            n "Hehe, so I guess that means you guys like it?"

            hide natsumi_swim3
            hide natsumi laugh1
            with dissolve

            show goro_swim at left
            show goro normal1 at left
            show yuri2_swim at center
            show yuri2 fangirl1 at center
            show yoshinori_swim at right
            show yoshinori laugh1 at right
            with dissolve

            voice audio.yoshinori_v_laugh1
            yo "Haha! Well, this is Natsumi we're talking about. I'm not even surprised he was able to pull something like this off."

            show goro confused2 at left
            voice audio.goro_v_impressed2a
            g "It seems like Mr. Hamasaki is no doubt a true role model both in terms of physique and upholding the Camp Buddy ideals."

            show yoshinori compassion2 at right
            voice audio.yoshinori_v_thinking2
            yo "Umm. Yuri? Anything to say?"

            show yuri2 fangirl8 at center
            voice audio.yuri_v_kyaa2
            yu "Where to begin?! First of all, the outline of his d-"

            hide yoshinori_swim
            hide yoshinori compassion2
            show yoshinori2_swim at right
            show yoshinori2 compassion1 at right
            voice audio.yoshinori_v_panic2a
            yo "OKAY! Nevermind. Aiden, what about-"

            hide yoshinori2_swim
            hide yoshinori2 compassion1
            show yoshinori_swim at right
            show yoshinori confused1 at right
            voice audio.yoshinori_v_confused4a
            yo "Wait, where’s Aiden?"

            hide goro_swim
            hide goro confused2
            hide yuri2_swim
            hide yuri2 fangirl8
            hide yoshinori_swim
            hide yoshinori confused1
            with dissolve

            show aiden2_leaf at center
            show aiden2 playful4 at center
            with dissolve

            voice audio.aiden_v_laugh1
            a "Haha! Bet you guys weren’t expecting this!"

            voice audio.yoshinori_v_aiden4
            yo "A-Aiden! What are you wearing?!"

            voice audio.yuri_v_kyaa3
            yu "KYAAAAAA!!! That’s it! I’ve made it to BARADISE!"

            show aiden2 laugh2 at center
            voice audio.aiden_v_laugh3a
            a "Hahaha! Yuri did say the scoutmasters could join too, right?"

            show aiden2 playful2 at center
            voice audio.aiden_v_relief1
            a "And, whew~! Is it just me or does it feel really breezy down here~?"

            show aiden2_leaf at left2
            show aiden2 normal1 at left2
            with move

            show yuri2_swim at right2
            show yuri2 fangirl1 at right2
            with dissolve

            voice audio.yuri_v_fanfic2
            yu "NEVERMIND! Everyone! We have a winner! I repeat! We have a--"

            voice audio.yoichi_v_hey2
            yi "Hold it right there, crazy lady!"

            show aiden2_leaf at left
            show aiden2 surprised2 at left
            show yuri2_swim at center
            show yuri2 fangirl1 at center
            with move

            show yoichi_naked at right
            show yoichi grin1 at right
            with moveinright

            voice audio.aiden_v_woah1
            a "Whoa! "

            show yoichi laugh3 at right
            voice audio.yoichi_v_happy2
            yi "No way am I gonna lose this stupid contest! Y'all like my birthday suit?! "

            show yuri2 fangirl10 at center
            voice audio.yuri_v_kyaa2
            yu "T-THE HOLY GRAIL!!!"

            show yuri2 fangirl14 at center
            yu "*faints*"

            hide yuri2_swim
            hide yuri2 fangirl14
            with moveoutbottom

            show yoichi_naked at center
            show yoichi laugh3 at center
            with move

            show yoshinori2_swim at right
            show yoshinori2 angry4 at right
            with dissolve

            voice audio.yoshinori_v_yoichi6
            yo "Y-Yoichi! Put some clothes on!!"

            show yoichi laugh3 at center
            voice audio.yoichi_v_happy2
            yi "Hahaha! Make me, Sheriff Brokeback!"

            hide yoichi_naked
            hide yoichi laugh3
            with moveoutleft

            hide aiden2_leaf
            hide aiden2 surprised1
            hide yoshinori2_swim
            hide yoshinori2 angry4
            with dissolve

            show hiro2_swim at p6_1
            show hiro2 sigh1 at p6_1
            show seto_swim2 at p6_2
            show seto normal1 at p6_2
            show natsumi_swim3 at p6_3
            show natsumi normal2 at p6_3
            show keitaro_swim2 at p6_4
            show keitaro awkward1 at p6_4
            show eduard_swim2 at p6_5
            show eduard annoyed1 at p6_5
            show hunter2_swim at p6_6
            show hunter2 awkward1 at p6_6
            with dissolve

            voice audio.hiro_v_sigh3a
            hi "*sigh* There goes Wolfboy again, ruining everything."

            show natsumi sigh1 at p6_3
            voice audio.natsumi_v_cringe1c
            n "I hope Sir Goro doesn't take Yoichi's antics too seriously."

            show hunter2 normal1 at p6_6
            voice audio.hunter_v_thinking3
            hu "I think we’re safe this time, Natsumi. He knows everyone’s just having fun, anyway."

            show keitaro thinking2 at p6_4
            voice audio.keitaro_v_thinking1
            k "Umm… So, I guess no one wins the contest, huh?"

            show eduard annoyed2 at p6_5
            voice audio.eduard_v_annoyed4a
            e "HMPH! I would’ve won for sure if the judges actually knew anything about true fashion! No one understands me here!"
            e "I don’t know why I even bothered!"

            hide eduard_swim2
            hide eduard annoyed2
            with dissolve

            show hiro2_swim at p5_1
            show hiro2 sigh1 at p5_1
            show seto_swim2 at p5_2
            show seto normal1 at p5_2
            show natsumi_swim3 at p5_3
            show natsumi compassion2 at p5_3
            show keitaro_swim2 at p5_4
            show keitaro normal1 at p5_4
            show hunter2_swim at p5_5
            show hunter2 normal1 at p5_5
            with move

            voice audio.natsumi_v_unsure1b
            n "Well, at least all of us had fun, right?"

            show seto laugh2 at p5_2
            voice audio.seto_v_laugh2b
            s "Haha, yeah! And I gotta say I’m really impressed, you guys!"
            s "I never thought you’d all join in on something like this!"

            show keitaro compassion3 at p5_4
            voice audio.keitaro_v_well2
            k "W-Well, it was a little awkward, but it was more fun than I thought!"

            show seto talking3 at p5_2
            voice audio.seto_v_agree3b
            s "Yeah, it was! Although, I guess I gotta hand it to you again Natsumi."

            show natsumi surprised1 at p5_3
            voice audio.natsumi_v_thinking3d
            n "Eh? Why is that?"

            show seto relief3 at p5_2
            voice audio.seto_v_conjunction3a
            s "Just check yourself out, dude! You’ve clearly got the better bod here."
            s "And that suit is doing a lot to show off your… you know…"

            hide natsumi_swim3
            hide natsumi surprised3
            show natsumi_swim3_blush1 at p5_3
            show natsumi surprised3 at p5_3
            voice audio.natsumi_v_panic1
            n "A-Ah!"

            show seto playful1 at p5_2
            voice audio.seto_v_conjunction1c
            s "Haha, anyway! Don’t think I’m losing a third time! We’re definitely having another rematch in the water! "
            s "And you know, it’s kinda fun having a rival like this! It’s just like playing a video game!"

            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_laugh2
            n "I feel the same way, Seto! I’m looking forward for that rematch! "

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}And with that, Ms. Yuri’s activity came to an end…{/i}"
            k "{i}It was definitely one of the strangest activities I’ve done at camp… {/i}"
            k "{i}But it was nice seeing everyone have fun with something different this time!{/i}"
            k "{i}After a while, the scoutmasters let us spend the rest of the day relaxing and having fun. {/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_tent_sunset with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_night loop

            show hunter_sleep at p5_1
            show hunter normal1 at p5_1
            show keitaro_sleep at p5_2
            show keitaro relief4 at p5_2
            show natsumi_sleep at p5_3
            show natsumi normal1 at p5_3
            show hiro_sleep at p5_4
            show hiro normal1 at p5_4
            show yoichi2_sleep at p5_5
            show yoichi2 normal1 at p5_5
            voice audio.keitaro_v_relief4

            k "Whew! That was fun! This day got a lot busier than I thought."

            show hunter sigh2 at p5_1
            voice audio.hunter_v_sigh2
            hu "I still can’t get over what Yoichi did at the swimsuit contest earlier... "

            show hiro sigh1 at p5_4
            voice audio.hiro_v_sigh3a
            hi "Tell me about it, Hunter! I'll never forget seeing those awful, doggy balls dangling onstage..."

            show yoichi2 annoyed1 at p5_5
            voice audio.yoichi_v_annoyed5a2
            yi "You guys are still going on about that?!"

            show natsumi compassion1 at p5_3
            voice audio.natsumi_v_unsure1b
            n "Well, it was a really bold move, Yoichi. "

            show keitaro talking2 at p5_2
            voice audio.keitaro_v_oh4
            k "Oh, and you never told us what you got for winning first place!"

            show yoichi2 tired2 at p5_5
            voice audio.yoichi_v_annoyed5b2
            yi "Ugh! It was just three pieces of string tied together! That crazy lady even told me to wear it in front of her! "

            show hiro laugh2 at p5_4
            voice audio.hiro_v_laugh1
            hi "Hahaha! Ms. Yuri gave you sexy underwear?! "

            show yoichi2 annoyed4 at p5_5
            voice audio.yoichi_v_vomit1a
            yi "I’d be better off with a sandwich! All that contest crap did was make me hungry!"

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_unsure1d
            n "Well, speaking of food, I heard Sir Aiden’s gonna cook some barbecue tonight!"
        "Scavenger Hunt.":
            $ working = True
            $ sidequest_hunter = True
            show keitaro thinking2 at p10_7a
            voice audio.keitaro_v_thinking5a
            k "Hmm… I kinda think Sir Goro’s idea sounds interesting!"
            k "We've never really tried a scavenger hunt before. It’ll be like we’re looking for buried treasure, so I think it’ll be really fun!"

            show goro talking3 at p10_1a
            voice audio.goro_v_happy1a
            g "I’m glad Mr. Nagame here agrees with my idea."
            g "It’s decided then! We’ll be holding the scavenger hunt!"

            show yuri talking4 at p10_3a
            voice audio.yuri_v_goro1b
            yu "That’s not fair, Dad! You said that I could host the activity today!"

            show goro talking2 at p10_1a
            voice audio.goro_v_conjunction4c
            g "We really can’t change the decision now that the scouts have made it clear what activity they prefer."

            show yuri sad2 at p10_3a
            voice audio.yuri_v_sad2c
            yu "Aww…"

            show goro sigh1 at p10_1a
            voice audio.goro_v_sigh3
            g "*sigh* How about this, Yuri-dear? I’ll let you host the activity with me."

            show yoshinori talking1 at p10_4a
            voice audio.yoshinori_v_agree2b
            yo "Yeah, Yuri. Maybe you can help write up the list of items to search for. I’m sure Sir Goro wouldn’t mind you helping with that!"

            show yuri sigh1 at p10_3a
            voice audio.yuri_v_agree3a1
            yu "Alright, fine…"
            yu "But I’m totally in charge of what everyone is supposed to get, got that Dad?!"

            show goro talking3 at p10_1a
            voice audio.goro_v_agree3a
            g "Y-Yes, dear…"

            hide goro_swim
            hide goro talking3
            hide yuri_swim
            hide yuri sigh1
            hide yoshinori_swim
            hide yoshinori talking1
            hide aiden_swim
            hide aiden worry1
            with dissolve

            show natsumi2_swim at p5_1
            show natsumi2 normal1 at p5_1
            show keitaro_swim at p5_2
            show keitaro normal1 at p5_2
            show hiro_swim at p5_3
            show hiro normal1 at p5_3
            show yoichi2_swim at p5_4
            show yoichi2 angry4 at p5_4
            show hunter_swim at p5_5
            show hunter smile1 at p5_5
            with move

            voice audio.yoichi_v_grr1
            yi "Why the hell did you pick the scavenger hunt, Frogboy?! You know the old man’s idea was the lamest!"

            show hiro talking1 at p5_3
            voice audio.hiro_v_agree4c
            hi "Yeah, Keitaro! The other activities would have been a lot more fun!"

            show natsumi2 talking2 at p5_1
            voice audio.natsumi_v_wait4
            n "H-Hold on, guys! Sir Goro’s activity could be something really interesting!"
            n "You never know what you can find at the beach, after all! "

            show hunter smile2 at p5_5
            voice audio.hunter_v_agree1b
            hu "I-I agree…! I’ve always wanted to try a scavenger hunt. "

            show keitaro talking1 at p5_2
            voice audio.keitaro_v_dontworry1
            k "Trust me, guys! I’m sure we’ll have fun! "

            voice audio.goro_v_assemble1b
            g "Attention, campers!"

            hide natsumi2_swim
            hide natsumi2 talking2
            show natsumi_swim at p5_1
            show natsumi surprised1 at p5_1
            voice audio.natsumi_v_surprised1
            n "Oh! It looks like the scoutmasters are about to announce the mechanics of the game!"

            hide natsumi_swim
            hide natsumi surprised1
            hide keitaro_swim
            hide keitaro talking1
            hide yoichi2_swim
            hide yoichi2 angry4
            hide hiro_swim
            hide hiro talking1
            hide hunter_swim
            hide hunter smile2
            with dissolve

            show aiden_swim at p4_1
            show aiden normal1 at p4_1
            show yoshinori_swim at p4_2
            show yoshinori normal1 at p4_2
            show goro_swim at p4_3
            show goro talking2 at p4_3
            show yuri_swim at p4_4
            show yuri normal1 at p4_4
            with dissolve

            voice audio.goro_v_agree3a
            g "Alright, scouts. As you all know, we will be holding a traditional scavenger hunt today! This is a classic scout activity I’m sure you’ll all enjoy!"
            g "You will each team up in groups of three and find the items that Scoutmaster Yuri has written down on this scavenger’s list."

            show goro talking3 at p4_3
            voice audio.goro_v_yuri1
            g "Yuri, if you don’t mind?"

            show yuri talking1 at p4_4
            voice audio.yuri_v_hereyougo1
            yu "Of course! The first item that I want all of you to find is “something hard and long.” Hehe, I need you all to be as creative as possible with this one~"

            show yuri thinking1 at p4_4
            voice audio.yuri_v_thinking1
            yu "The next item will be “something wet and slimy.” I’m sure you all know what I mean here as well~"

            show yoshinori awkward3 at p4_2
            voice audio.yoshinori_v_yuri5c
            yo "Y-Yuri…!"

            show yuri laugh1 at p4_4
            voice audio.yuri_v_giggle2
            yu "AND the last item will be “something white and delicious!” Please don’t disappoint, everyone~"

            show goro talking3 at p4_3
            voice audio.goro_v_impressed2b
            g "Huh. I’m impressed, dear. Those are all interesting subjects."

            show aiden playful4 at p4_1
            voice audio.aiden_v_satisfied2
            a "Oh, yeah! They’re definitely “interesting.” "

            show yoshinori talking1 at p4_2
            voice audio.yoshinori_v_aiden1
            yo "A-Aiden! Shhh!"

            show goro talking2 at p4_3
            voice audio.goro_v_conjunction1b
            g "Anyway, all of you should pair into your groups now. You can begin the activity as soon as you have formed your teams!"
            g "Please bring the items to us for evaluation once you’ve found them all. "

            show goro talking2 at p4_3
            g "Dismissed!"

            hide aiden_swim
            hide aiden talking2
            hide yoshinori_swim
            hide yoshinori talking1
            hide yuri_swim
            hide yuri laugh1
            hide goro_swim
            hide goro talking4
            with dissolve

            show natsumi_swim at p5_1
            show natsumi amazed1 at p5_1
            show keitaro_swim at p5_2
            show keitaro normal1 at p5_2
            show hiro_swim at p5_3
            show hiro normal1 at p5_3
            show yoichi2_swim at p5_4
            show yoichi2 normal1 at p5_4
            show hunter_swim at p5_5
            show hunter smile1 at p5_5
            with dissolve

            voice audio.natsumi_v_impressed1
            n "Wow! Ms. Yuri really put some thought into this list… I’m not sure what to get for all these items!"

            show yoichi2 confused3 at p5_4
            voice audio.yoichi_v_confused1
            yi "Seriously?"

            show hunter talking2 at p5_5
            voice audio.hunter_v_agree4c1
            hu "Yeah… She really stumped me with some of them… I’m not sure how to complete the list…"

            show yoichi2 annoyed1 at p5_4
            voice audio.yoichi_v_unsure4
            yi "You gotta be kidding me! Obviously, she just wants all of us to whip it out and jack off in front of-"

            show natsumi_swim at p7_1d
            show natsumi normal1 at p7_1d
            show keitaro_swim at p7_2d
            show keitaro normal1 at p7_2d
            show hiro_swim at p7_3d
            show hiro normal1 at p7_3d
            show yoichi2_swim at p7_4d
            show yoichi2 normal1 at p7_4d
            show hunter_swim at p7_5d
            show hunter smile1 at p7_5d
            with move

            show seto_swim at p7_6d
            show seto talking3 at p7_6d
            show felix_swim at p7_7d
            show felix normal1 at p7_7d
            with dissolve

            voice audio.seto_v_greeting1b
            s "Hey, guys! You all excited?"

            show felix thinking1 at p7_7d
            voice audio.felix_v_thinking1b
            f "I’m not sure what to find for all these items… It might be difficult."

            show keitaro talking1 at p7_2d
            voice audio.keitaro_v_greeting1
            k "Oh, hello Seto, Felix!"

            show seto talking2 at p7_6d
            voice audio.seto_v_conjunction1c
            s "Any of you guys wanna team up? There’s only two of us right now, so we need one more."

            show hiro surprised2 at p7_3d
            voice audio.hiro_v_surprised1a
            hi "Oh! I’ll go with you guys! I wanna try teaming up with the other campers too!"
            hi "You guys don’t mind, do you?"

            show keitaro talking1 at p7_2d
            voice audio.keitaro_v_sure1
            k "Sure, Hiro! Natsumi and I will be a team… "

            show keitaro talking2 at p7_2d
            voice audio.keitaro_v_natsumi3
            k "That is, if you don’t mind, Natsumi?"

            show natsumi talking4 at p7_1d
            voice audio.natsumi_v_surprised1a
            n "Oh, I’d love too, Keitaro!"

            hide hunter_swim
            hide hunter smile1
            show hunter2_swim at p7_5d
            show hunter2 smile3 at p7_5d
            voice audio.hunter_v_thinking1
            hu "Can I join in too? I think this’ll be fun if you guys are with me!"

            show keitaro talking1 at p7_2d
            voice audio.keitaro_v_sure1
            k "Sure, Hunter! And that makes three!"

            show yoichi2 talking1 at p7_4d
            voice audio.yoichi_v_doubt1
            yi "What the hell?! You guys left me out!"

            hide hiro_swim
            hide hiro surprised2
            show hiro2_swim at p7_3d
            show hiro2 confused1 at p7_3d
            voice audio.hiro_v_question1
            hi "Eh? But you said this was gonna be lame! Weren’t you gonna ditch?"

            show yoichi2 tired1 at p7_4d
            voice audio.yoichi_v_annoyed2
            yi "Like these geezers would let me. Psh."

            show keitaro confused1 at p7_2d
            voice audio.keitaro_v_thinking1
            k "Why don’t you go and ask Scoutmaster Yoshi, Yoichi? I’m sure he’ll help you find a team!"

            hide yoichi2_swim
            hide yoichi2 tired1
            show yoichi_swim at p7_4d
            show yoichi sigh2 at p7_4d
            voice audio.yoichi_v_agree3a
            yi "*sigh* Fine. But you guys are gonna pay for ditching me!"

            hide yoichi_swim
            hide yoichi sigh2
            with dissolve

            show seto talking3 at p7_6d
            voice audio.seto_v_conjunction1b
            s "We’d better head out too."

            hide hiro2_swim
            hide hiro2 confused1
            show hiro_swim at p7_3d
            show hiro talking2 at p7_3d
            voice audio.hiro_v_agree3a
            hi "Good luck with your hunt, guys!"

            hide hiro_swim
            hide hiro talking2
            hide seto_swim
            hide seto talking3
            hide felix_swim
            hide felix thinking1
            with dissolve

            show natsumi_swim at left
            show natsumi thinking2 at left
            show keitaro_swim at center
            show keitaro normal1 at center
            show hunter2_swim at right
            show hunter2 normal1 at right
            with move

            voice audio.natsumi_v_thinking3a
            n "Hmm… So, where do we start, guys?"

            show hunter2 talking1 at right
            voice audio.hunter_v_doubt2
            hu "The first item Ms. Yuri mentioned was ‘something hard and long.’ Do you guys have any ideas about that?"

            show keitaro talking1 at center
            voice audio.keitaro_v_idea1
            k "Oh, I know! What about a rock? That’s hard!"

            hide natsumi_swim
            hide natsumi thinking2
            show natsumi2_swim at left
            show natsumi2 thinking1 at left
            voice audio.natsumi_v_unsure1a
            n "W-Well, that’s true, but I don’t think it’s very long, though…"

            hide hunter2_swim
            hide hunter2 talking1
            show hunter_swim at right
            show hunter surprised3 at right
            voice audio.hunter_v_surprised2
            hu "Oh, and Ms. Yuri did tell us to be as ‘creative’ as we could too. I think we’ll have to really look around for something that'll stand out!"

            show keitaro laugh2 at center
            voice audio.keitaro_v_laugh1
            k "Ah, I get it…! Haha, I guess we’d all pick up the same boring thing if she didn’t tell us that."

            hide natsumi2_swim
            hide natsumi2 thinking1
            show natsumi_swim at left
            show natsumi talking1 at left
            voice audio.natsumi_v_impatient3
            n "Well, let’s go around the shore and see what we can find!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach3_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at left
            show keitaro talking2 at left
            show hunter_swim at center
            show hunter normal1 at center
            show natsumi_swim at right
            show natsumi normal1 at right
            voice audio.keitaro_v_agree5a
            k "Alright, Natsumi. Now that we’re here, what did you have in mind for our first item?"

            show natsumi talking4 at right
            voice audio.natsumi_v_surprised1b
            n "Oh, I was thinking we could scout for shells since they’re generally hard and they come in lots of different shapes and sizes!"

            show keitaro talking1 at left
            voice audio.keitaro_v_amazed2
            k "That’s a great idea, Natsumi!"

            show hunter talking1 at center
            voice audio.hunter_v_surprised1
            hu "Oh! It looks like someone else is here too…!"

            show keitaro_swim at p7_1
            show keitaro normal1 at p7_1
            show hunter_swim at p7_2
            show hunter normal1 at p7_2
            show natsumi_swim at p7_3
            show natsumi normal1 at p7_3
            with move

            show hiro_swim at p7_5
            show hiro normal1 at p7_5
            show seto_swim at p7_6
            show seto normal1 at p7_6
            show felix_swim at p7_7
            show felix normal1 at p7_7
            with dissolve

            hide keitaro_swim
            hide keitaro normal1
            show keitaro2_swim at p7_1
            show keitaro2 thinking1 at p7_1
            voice audio.keitaro_v_thinking5a
            k "Hmm, isn’t that Hiro’s group?"

            show natsumi thinking1 at p7_3
            voice audio.natsumi_v_thinking3a
            n "I wonder if they’re having any luck…?"

            show seto sad1 at p7_6
            voice audio.seto_v_felix2
            s "Come on, Felix! You have to help us look!"

            show felix sad4 at p7_7
            voice audio.felix_v_reasoning4
            f "But it’s hot out here! And the water is too cold!"

            hide hiro_swim
            hide hiro normal1
            show hiro2_swim at p7_5
            show hiro2 sad2 at p7_5
            voice audio.hiro_v_sad2
            hi "Aww, Felix, can’t you just bear with it a little?"

            show seto sigh1 at p7_6
            voice audio.seto_v_sigh4
            s "*sigh* He’s been like this since yesterday…"

            show felix thinking1 at p7_7
            voice audio.felix_v_thinking1b
            f "Why don’t we just pick up some driftwood instead? They’re pretty long and hard…"

            show hiro2 talking1 at p7_5
            voice audio.hiro_v_agree1
            hi "Yeah, I guess that's good enough?"

            show seto sigh1 at p7_6
            voice audio.seto_v_sigh3
            s "*sigh* Fine… But we gotta find something better for the next one!"

            hide seto_swim
            hide seto sigh1
            hide felix_swim
            hide felix thinking1
            hide hiro2_swim
            hide hiro2 talking1
            with dissolve

            show keitaro2_swim at left
            show keitaro2 normal1 at left
            show hunter_swim at center
            show hunter normal1 at center
            show natsumi_swim at right
            show natsumi compassion2 at right
            with move

            voice audio.natsumi_v_unsure1
            n "I guess we weren’t the only ones with the rock idea!"

            hide keitaro2_swim
            hide keitaro2 normal1
            show keitaro_swim at left
            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh2
            k "Hehe, well I guess it’s a good thing you guys stopped me…"

            show hunter surprised1 at center
            voice audio.hunter_v_surprised1
            hu "Hey, guys! I found something!"

            show cg_fade at truecenter
            show fx_natsumi_sidequest_hunter1 at fx_pos with dissolve

            voice audio.keitaro_v_amazed2
            k "Oh, wow! That’s a conch shell! And it’s really long too!"

            voice audio.natsumi_v_laugh1
            n "And it’s completely intact too! Where did you find that, Hunter?"

            voice audio.hunter_v_conjunction2c
            hu "I actually just saw it sticking out of the sand. "

            voice audio.keitaro_v_hunter2
            k "This is perfect, Hunter! We can use this for sure!"

            voice audio.natsumi_v_agree3a
            n "Yeah! And it looks pretty too! I’m sure the scoutmasters will be impressed!"

            hide cg_fade
            hide fx_natsumi_sidequest_hunter1
            with dissolve

            show natsumi smile1 at right
            show keitaro normal1 at left
            show hunter smile1 at center
            voice audio.hunter_v_agree3e2
            hu "Alright! Then we’re a third of the way there. What was next on the list?"

            show keitaro thinking2 at left
            voice audio.keitaro_v_thinking5a
            k "Hmmm…. Something wet and slimy? How are we going to look for that?"

            show natsumi surprised1 at right
            voice audio.natsumi_v_surprised1
            n "Oh! I remember seeing some tide pools near the rocky shore yesterday!"

            show natsumi thinking1 at right
            voice audio.natsumi_v_thinking3a
            n "Maybe we can find some marine life there that’ll suit Ms. Yuri's list."

            show keitaro talking1 at left
            voice audio.keitaro_v_sure2
            k "Sure! Let’s go check it out!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach4_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at left
            show keitaro normal1 at left
            show hunter_swim at center
            show hunter normal1 at center
            show natsumi_swim at right
            show natsumi talking1 at right
            voice audio.natsumi_v_agree5a
            n "Alright. Now, we just need to find the right tide pool around here for something wet and slimy…"

            show natsumi talking2 at right
            voice audio.natsumi_v_keitaro1
            n "Keitaro, you and Hunter can start looking for something over on this side of the area. I can take that side over there."

            show hunter talking1 at center
            voice audio.hunter_v_compliment2b1
            hu "Oh, that's a good idea, Natsumi. If we split up, I'm sure we'll cover a lot of ground easier."

            show natsumi talking1 at right
            voice audio.natsumi_v_gratitude2
            n "Thanks, guys! Now, let's do this!"

            show keitaro compassion3 at left
            voice audio.keitaro_v_oh4
            k "Oh, somebody’s over here too, Hunter…!"

            show keitaro_swim at p7_1
            show keitaro normal1 at p7_1
            show hunter_swim at p7_2
            show hunter normal1 at p7_2
            show natsumi_swim at p7_3
            show natsumi normal1 at p7_3
            with move

            show eduard_swim at p7_5
            show eduard normal1 at p7_5
            show lee_swim at p7_6
            show lee talking2 at p7_6
            show taiga_swim at p7_7
            show taiga annoyed1 at p7_7
            with dissolve

            voice audio.lee_v_eduard4
            l "Eduard! Please quicken your pace! I need your assistance! "

            show eduard annoyed1 at p7_5
            voice audio.eduard_v_response1
            e "But I gotta be careful making my way through all this gunk and moss! It’s getting my premium swimsuit all dirty!"

            show taiga thinking2 at p7_7
            voice audio.taiga_v_thinking3b
            t "Let’s just pick up some seaweed for that stupid wet and slimy thing and go already!"

            show lee thinking2 at p7_6
            voice audio.lee_v_thinking2a
            l "Hmm… I’m afraid that might not be slimy enough to meet the criteria, Taiga."

            show eduard annoyed2 at p7_5
            voice audio.eduard_v_annoyed5b
            e "And… seaweed is just, ugh, disgusting too... Can’t we look for something… prettier? "

            show taiga angry3 at p7_7
            voice audio.taiga_v_angry3a
            t "Grr! Screw this! We’re not gonna spend all day scrounging around for random stuff here! This kelp will do fine!"

            hide taiga_swim
            hide taiga angry3
            with dissolve

            show lee surprised2 at p7_6
            voice audio.lee_v_surprised1c
            l "A-Ah! Taiga, please! Don’t depart without us!"

            hide lee_swim
            hide lee surprised2
            hide eduard_swim
            hide eduard annoyed2
            with dissolve

            show keitaro_swim at left
            show keitaro normal1 at left
            show hunter_swim at center
            show hunter normal1 at center
            show natsumi_swim at right
            show natsumi normal1 at right
            with move

            hide hunter_swim
            hide hunter normal1
            show hunter2_swim at center
            show hunter2 thinking1 at center
            voice audio.hunter_v_doubt2
            hu "I think they’re settling for something simple like Hiro’s group."

            show keitaro laugh1 at left
            voice audio.keitaro_v_laugh2
            k "We might really win this scavenger hunt at this rate!"

            show natsumi talking1 at right
            voice audio.natsumi_v_guys1a
            n "Hey, guys! I think I found our 'wet and slimy' item! Check this out!"

            show cg_fade at truecenter
            show fx_natsumi_sidequest_hunter2 at fx_pos with dissolve

            voice audio.hunter_v_surprised1
            hu "Oh! It’s a sea sponge! "

            voice audio.keitaro_v_amazed2
            k "Wow! It looks just like the sponges you use to clean back home!"

            voice audio.natsumi_v_unsure1
            n "This little guy looks slimy enough. We can show him to the scoutmasters before he dries out!"

            voice audio.hunter_v_compassion1b
            hu "I wouldn’t worry too much, Natsumi. Sea sponges are known for retaining water for quite a while!"
            hu "We can keep it outside for the rest of the day before it’s in any danger!"

            voice audio.keitaro_v_amazed2
            k "Whoa, how did you know about that, Hunter? "

            voice audio.hunter_v_boastful2
            hu "W-Well, I read about it in an encyclopedia once…"
            hu "I’ve never been to a beach, but I do like reading about these kinds of things."

            voice audio.natsumi_v_unsure1
            n "Hehe, well, it seems like it came in pretty handy this time, Hunter!"

            hide cg_fade
            hide fx_natsumi_sidequest_hunter2
            with dissolve

            show keitaro thinking2 at left
            voice audio.keitaro_v_thinking2
            k "And it looks like we only need one more item – what was it again?"

            hide natsumi_swim
            hide natsumi talking1
            show natsumi2_swim at right
            show natsumi2 talking1 at right
            voice audio.natsumi_v_surprised4d
            n "Ah, the last item should be “something white and delicious?”"

            show hunter2 thinking1 at center
            voice audio.hunter_v_thinking1
            hu "Hmm… That sounds very specific… And a little difficult to find here at the beach."
            hu "But if anything, it’s got to be something that’s edible! So that should be a good lead!"

            hide natsumi2_swim
            hide natsumi2 talking1
            show natsumi_swim at right
            show natsumi laugh2 at right
            voice audio.natsumi_v_idea1
            n "Oh! I just had an idea for that one! Follow me, guys!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_day loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at left
            show keitaro normal1 at left
            show natsumi_swim at center
            show natsumi normal1 at center
            show hunter_swim at right
            show hunter smile1 at right
            voice audio.hunter_v_amazed2
            hu "I can’t believe we’re so close to getting everything on this list."

            show natsumi laugh1 at center
            voice audio.natsumi_v_laugh2
            n "And I think we’re gonna be the first ones to finish too~!"

            show keitaro talking1 at left
            voice audio.keitaro_v_wait2
            k "Guys, wait! I think I see Yoichi over there…! "
            k "And I think he’s with Scoutmaster Yoshi and Sir Aiden too!"

            show hunter talking2 at right
            voice audio.hunter_v_conjunction4c1
            hu "Well, we did tell him to approach the scoutmasters for this activity… Maybe they decided to team up with him for the actual hunt!"

            show natsumi confused1 at center
            voice audio.natsumi_v_thinking1
            n "Looks like Yoichi is acting up again, though."

            show keitaro_swim at p7_1
            show keitaro normal1 at p7_1
            show hunter_swim at p7_2
            show hunter normal1 at p7_2
            show natsumi_swim at p7_3
            show natsumi normal1 at p7_3
            with move

            show aiden_swim at p7_5
            show aiden normal1 at p7_5
            show yoichi2_swim at p7_6
            show yoichi2 angry4 at p7_6
            show yoshinori_swim at p7_7
            show yoshinori normal1 at p7_7
            with dissolve

            voice audio.yoichi_v_grr2
            yi "I told you two to stop following me around! I can do this stupid hunt by myself! "

            show aiden compassion1 at p7_5
            voice audio.aiden_v_bro1
            a "Well, bro, you did tell us you ran out of people to team up with. Aren’t you happy you got Yoshi and me to back you up? "

            show yoshinori compassion1 at p7_7
            voice audio.yoshinori_v_conjunction3a
            yo "And more importantly, Yoichi… you haven’t collected a single item from the list. "

            show yoichi2 angry5 at p7_6
            voice audio.yoichi_v_annoyed5e1
            yi "I’m telling you, I don’t need to collect anything! I know exactly what that crazy lady wants!"

            show yoshinori surprised1 at p7_7
            voice audio.yoshinori_v_confused4a
            yo "W-What are you planning to do?"

            show yoichi2 confused3 at p7_6
            voice audio.yoichi_v_sarcastic2
            yi "Isn’t it obvious? ‘Hard and long?’ She was talking about my dick! So, I’m gonna give it to her!"

            show yoshinori panic1 at p7_7
            voice audio.yoshinori_v_yoichi6
            yo "W-Wha…! Yoichi, that’s very inappropriate! You know that’s not what Yuri meant!"

            show aiden compassion3 at p7_5
            voice audio.aiden_v_conjunction2a
            a "We can’t blame Yoichi here, Yoshi. Yuri does have a way with saying stuff a little weird…"

            show yoichi2 talking1 at p7_6
            voice audio.yoichi_v_agree9c
            yi "Yeah! And that ‘wet, slimy, white and delicious’ thing she’s asking for? That’s basically jizz!"

            show aiden laugh1 at p7_5
            voice audio.aiden_v_laugh3a
            a "Hahaha! I was thinking the same thing!"

            show yoshinori sigh1 at p7_7
            voice audio.yoshinori_v_aiden1
            yo "Not you too, Aiden! White and delicious could mean a lot of other things! Like eggs, milk and even salt!"

            show yoichi2 playful3 at p7_6
            voice audio.yoichi_v_hah2
            yi "Good luck finding any of that crap here. I’m off to put on a jerk-off show for crazy lady!"

            hide yoichi2_swim
            hide yoichi2 playful3
            with moveoutright

            show yoshinori angry1 at p7_7
            voice audio.yoshinori_v_yoichi6
            yo "Y-Yoichi! Come back here! That’s absolutely preposterous!"

            hide yoshinori_swim
            hide yoshinori angry1
            with moveoutright

            show aiden laugh1 at p7_5
            voice audio.aiden_v_laugh2
            a "Hahaha! I guess Gramps’ idea wasn't as boring as I thought."

            hide aiden_swim
            hide aiden laugh1
            with moveoutright

            show keitaro_swim at left
            show keitaro normal1 at left
            show natsumi_swim at center
            show natsumi laugh1 at center
            show hunter_swim at right
            show hunter smile1 at right
            with move

            voice audio.natsumi_v_laugh2
            n "Hahaha! It’s just like I thought. Yoichi has something totally different in mind for the activity."

            hide hunter_swim
            hide hunter smile1
            show hunter2_swim at right
            show hunter2 talking2 at right
            voice audio.hunter_v_conjunction4c2
            hu "Well… it’s a good thing he’s teamed up with the scoutmasters. Or else he might really do something that’ll get him in a lot of trouble."

            show keitaro laugh2 at left
            voice audio.keitaro_v_laugh1
            k "Haha, and drive Ms. Yuri nuts!"

            show natsumi talking4 at center
            voice audio.natsumi_v_rush3
            n "We should hurry and finish our activity now, guys. We have this one last item to look for after all!"

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at right
            show hunter talking2 at right
            voice audio.hunter_v_natsumi2
            hu "What did you have in mind for ‘white and delicious’, Natsumi?"

            show natsumi compassion1 at center
            voice audio.natsumi_v_conjunction2
            n "It’s pretty simple, actually! I’m just planning to get some coconut meat~!"

            show keitaro amazed1 at left
            voice audio.keitaro_v_amazed2
            k "Wow, that’s really clever, Natsumi! I didn’t think of that at all!"

            show natsumi talking1 at center
            voice audio.natsumi_v_relief1
            n "You guys just stay put here and I’ll climb that tree over there for the coconut!"

            show keitaro_swim at center
            show keitaro normal1 at center
            show natsumi_swim at p5_1
            show natsumi normal1 at p5_1
            with move

            show hunter worry1 at right
            voice audio.hunter_v_natsumi3
            hu "B-Be careful, Natsumi…!"

            show natsumi talking1 at p5_1
            voice audio.natsumi_v_confident1
            n "Haha, don’t worry, Hunter! I got this!"

            show natsumi talking4 at p5_1
            voice audio.natsumi_v_keitaro3
            n "Keitaro, come over here and catch!"

            show keitaro surprised1 at center
            voice audio.keitaro_v_agree5a
            k "R-Right!"

            show keitaro_swim at p5_2
            show keitaro normal1 at p5_2
            with move

            show natsumi talking4 at p5_1
            voice audio.natsumi_v_here
            n "Here!"

            show keitaro talking1 at p5_2

            k "Got it!"

            show natsumi_swim at left
            show natsumi grin1 at left
            show keitaro_swim at center
            show keitaro normal1 at center
            with move

            voice audio.natsumi_v_compassion7a
            n "Now, we just have to cut it open and-"

            show cg_fade at truecenter
            show fx_natsumi_sidequest_hunter3 at fx_pos with dissolve

            voice audio.natsumi_v_laugh2
            n "Tada~! White and delicious coconut meat!"

            voice audio.hunter_v_surprised2
            hu "Oh! Now that we have this, that means-"

            voice audio.natsumi_v_agree3a
            n "That’s right, guys! We’ve completed the list!"

            voice audio.keitaro_v_impressed1
            k "This is awesome! I think we’re the first ones to finish!"

            voice audio.hunter_v_laugh4
            hu "And we managed to make them all really unique too!"

            voice audio.natsumi_v_rush2
            n "Come on, let’s show these to Sir Goro and Scoutmaster Yuri!"

            voice audio.keitaro_v_agree5a
            k "Alright!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach2_platform_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show keitaro_swim at p5_1
            show keitaro normal1 at p5_1
            show hunter_swim at p5_2
            show hunter smile1 at p5_2
            show natsumi_swim at p5_3
            show natsumi talking1 at p5_3
            show yuri_swim at p5_4
            show yuri normal1 at p5_4
            show goro_swim at p5_5
            show goro normal1 at p5_5
            voice audio.natsumi_v_reportingforduty2
            n "Hello, Sir Goro, Ms. Yuri!"

            show yuri surprised1 at p5_4
            voice audio.yuri_v_surprised1b
            yu "Oh, welcome back, boys! Did you finish collecting all the items on the scavenger hunt?"

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_agree3a
            n "Yes ma’am! We found all three items, just like you asked!"

            hide yuri_swim
            hide yuri surprised1
            show yuri2_swim at p5_4
            show yuri2 fangirl10 at p5_4
            voice audio.yuri_v_kyaa3
            yu "Kyaaa! Let me have a look then, boys! Or better yet, you three can start getting busy right now!"

            show hunter confused1 at p5_2
            voice audio.hunter_v_confused2
            hu "H-Huh?"

            show goro sigh1 at p5_5
            voice audio.goro_v_sigh3
            g "*sigh* She did this with the other groups, too… "
            g "Please ignore her, scouts. Show us what you came up with."

            show hunter smile1 at p5_2
            voice audio.hunter_v_agree3b1
            hu "R-Right! First for 'something hard', we went around the beachside and found this!"

            show cg_fade at truecenter
            show fx_natsumi_sidequest_hunter1 at fx_pos with dissolve

            voice audio.goro_v_surprised5
            g "Oh! That’s quite the large conch shell! It’s so beautifully colored as well! "

            voice audio.yuri_v_hngh1b
            yu "Hngh… That’s not what I meant by something hard and long…"

            voice audio.goro_v_amazed1a
            g "But it is easily one of the most unique items I’ve seen so far from all the groups! Well done!"

            voice audio.hunter_v_gratitude2
            hu "T-Thank you, sir!"

            voice audio.yuri_v_thinking1
            yu "Next is something wet and slimy… Tell me you have something to show me, boys~!"

            voice audio.natsumi_v_here
            n "We actually do, Ms. Yuri! Here, take a look!"

            hide fx_natsumi_sidequest_hunter1
            show fx_natsumi_sidequest_hunter2 at fx_pos with dissolve

            voice audio.yuri_v_question1
            yu "KYA- wait, what is that?"

            voice audio.goro_v_surprised5
            g "Oh! That’s a sea sponge! Where did you boys find that?"

            voice audio.natsumi_v_conjunction2
            n "Actually, we found some tide pools with a lot of marine life over on the rocky shores."

            voice audio.goro_v_amazed2c
            g "Very resourceful, scout. None of the other groups have managed to come up with something this interesting for the wet and slimy category!"

            voice audio.natsumi_v_laugh2
            n "We’re glad you found it interesting, sir!"

            voice audio.yuri_v_wait1
            yu "Wait, wait! There’s still the last item! What did you boys bring for 'something white and delicious?'"

            voice audio.keitaro_v_oh3
            k "O-Oh! We got it fresh just for you!"

            voice audio.yuri_v_kyaa2
            yu "C-Cutie Keitaro’s juices?! Yes! Serve it to me please!"

            hide fx_natsumi_sidequest_hunter2
            show fx_natsumi_sidequest_hunter3 at fx_pos with dissolve

            voice audio.keitaro_v_happy2
            k "Tada!"

            voice audio.goro_v_laugh2
            g "Of course! A coconut, hahaha! Very clever, boys!"

            voice audio.yuri_v_sad2c
            yu "Aww… I was so sure this one was foolproof…"

            hide fx_natsumi_sidequest_hunter3
            show fx_natsumi_sidequest_hunter4 at fx_pos with dissolve

            voice audio.goro_v_impressed3a
            g "You know, the other teams did bring plenty of random things that fit Yuri's criteria earlier, but you boys actually managed to make a consistent theme out of our beach setting here."

            voice audio.yuri_v_hngh1b
            yu "Hngh… As different as they are from what I was thinking…"

            voice audio.yuri_v_conjunction5a
            yu "I have to admit you boys took things to the next level with these items! Very creative work! "

            voice audio.goro_v_amazed1b
            g "It’s clear you boys understood the spirit of this contest! Truly remarkable!"

            hide cg_fade
            hide fx_natsumi_sidequest_hunter4
            with dissolve

            hide yuri2_swim
            hide yuri2 fangirl10
            show yuri_swim at p5_4
            show yuri laugh1 at p5_4
            voice audio.yuri_v_impressed2
            yu "I think it’s safe to say that you boys have won this contest!"

            show keitaro amazed2 at p5_1
            voice audio.keitaro_v_amazed2
            k "Wow! We really did it, guys! We won!"

            show natsumi smile1 at p5_3
            voice audio.natsumi_v_laugh4a
            n "I guess all our hard work really paid off."

            show hunter smile1 at p5_2
            voice audio.hunter_v_gratitude2
            hu "Thank you so much Ms. Yuri and Sir Goro!"

            show goro talking3 at p5_5
            voice audio.goro_v_agree4a
            g "Of course! You boys earned it!"
            g "Yuri and I will go and gather the other campers to make the announcement. "

            show yuri talking1 at p5_4
            voice audio.yuri_v_gratitude1
            yu "Thanks for joining the activity, boys! I hope you all had fun~!"

            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            scene cg black with fade
            k "{i}And so, the scavenger hunt came to an end with Natsumi, Hunter, and I declared as the winners!{/i}"
            k "{i}Even if the other groups took a while to catch up, it seemed like everyone had a great time playing!{/i}"
            k "{i}As soon as everyone was dismissed the scoutmasters let us spend the rest of the day relaxing and having fun. {/i}"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ time_transition_day_to_sunset()

            scene bg_tent_sunset with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_night loop

            show hunter_sleep at p5_1
            show hunter normal1 at p5_1
            show keitaro_sleep at p5_2
            show keitaro relief4 at p5_2
            show natsumi_sleep at p5_3
            show natsumi normal1 at p5_3
            show hiro_sleep at p5_4
            show hiro normal1 at p5_4
            show yoichi2_sleep at p5_5
            show yoichi2 normal1 at p5_5
            voice audio.keitaro_v_relief4

            voice audio.keitaro_v_relief4
            k "Whew! That was fun! This day got a lot busier than I thought."

            show yoichi2 annoyed1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "Ughhh… And it was so freaking boring too!"

            show hunter talking2 at p5_1
            voice audio.hunter_v_yoichi2
            hu "Didn’t you enjoy the activity, Yoichi?"

            show yoichi2 talking3 at p5_5
            voice audio.yoichi_v_disagree3
            yi "Hell no! I was stuck with Sheriff and Buttcheeks for the whole thing. How was I supposed to have any fun?"

            show hiro talking1 at p5_4
            voice audio.hiro_v_conjunction2a
            hi "Well, at least you didn’t have to deal with Felix whining all day about everything."
            hi "I hate to say it, but we probably would’ve even won if I teamed up with Wolfboy."

            show yoichi2 annoyed1 at p5_5
            voice audio.yoichi_v_doubt4b1
            yi "Like I’d wanna! You’d probably just drag me down, Torch-head!"

            show natsumi compassion1 at p5_3
            voice audio.natsumi_v_compassion7b
            n "Now, now, you two~ At least we still had time to play around and swim right after."

            show hunter smile1 at p5_1
            voice audio.hunter_v_agree4d1
            hu "Yeah. It has been a long day. I've kinda been wondering what we're gonna have for dinner..."

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_unsure1d
            n "Well, I heard Sir Aiden’s gonna cook some barbecue tonight!"

    show hiro hungry1 at p5_4
    voice audio.hiro_v_starving2
    hi "Oh, yeah! Now that you mention it, I am feeling really hungry."

    show yoichi2 sniff1 at p5_5
    voice audio.yoichi_v_sniff1
    yi "*sniff* I don’t smell anything, though. I bet Buttcheeks hasn’t even started cooking yet!"

    hide hiro_sleep
    hide hiro hungry1
    show hiro2_sleep at p5_4
    show hiro2 tired2 at p5_4
    voice audio.hiro_v_worry2a
    hi "Hngh… Guess I’m gonna have to go through another cold night on an empty stomach, huh? "

    hide hunter_sleep
    hide hunter smile1
    hide hunter sigh2
    hide hunter sigh1
    hide hunter thinking2
    show hunter2_sleep at p5_1
    show hunter2 sad1 at p5_1
    voice audio.hunter_v_thinking1
    hu "It does get really cold out here. Especially at night."

    hide hiro2_sleep
    hide hiro2 tired2
    show hiro_sleep at p5_4
    show hiro angry3 at p5_4
    voice audio.hiro_v_ugh2
    hi "Tell me about it! Last night was so cold I had to snuggle up to Wolfboy just to get a little warm."

    hide keitaro_sleep
    hide keitaro relief4
    show keitaro2_sleep at p5_2
    show keitaro2 thinking1 at p5_2
    voice audio.keitaro_v_thinking5a
    k "Hmm… Maybe we could use some more blankets."

    show natsumi surprised1 at p5_3
    voice audio.natsumi_v_surprised1b
    n "Oh, I can get some blankets from the scoutmasters!"
    n "And I can ask Sir Aiden when dinner is going to be ready while I’m at it!"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_compliment1b
    k "Good idea, Natsumi! I’ll come with you!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_rush3
    hi "Come on, Keitaro! Just stay here for a while with us, you’re always following Natsumi around and watching over him."

    hide yoichi2_sleep
    hide yoichi2 sniff1
    show yoichi_sleep at p5_5
    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Heh, I bet these two are just gonna sneak in a quickie! I totally saw Frogboy and Mr. Perfect spooning each other last night!"

    hide hunter_sleep
    hide hunter thinking2
    show hunter2_sleep at p5_1
    show hunter2 talking1 at p5_1
    voice audio.hunter_v_surprised1
    hu "Oh… So, that’s what I felt moving then…"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro_sleep_blush1 at p5_2
    show keitaro panic1 at p5_2
    voice audio.keitaro_v_panic1
    k "W-Wah, what are you guys talking about?!"

    show natsumi laugh1 at p5_3
    voice audio.natsumi_v_laugh2
    n "Hahaha, you can stay here, Keitaro, I promise I won’t take long. "

    hide keitaro_sleep_blush1
    hide keitaro panic1
    show keitaro2_sleep_blush1 at p5_2
    show keitaro2 talking2 at p5_2
    voice audio.keitaro_v_agree5a
    k "A-Alright…"

    hide natsumi_sleep
    hide natsumi laugh1
    with dissolve

    show hiro laugh2 at p5_4
    voice audio.hiro_v_laugh1
    hi "Hahaha! You’re so red, Keitaro! "

    hide yoichi_sleep
    hide yoichi playful1
    show yoichi2_sleep at p5_5
    show yoichi2 confident3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Hah! That’s because he knows I'm right."

    show keitaro2 worry1 at p5_2
    voice audio.keitaro_v_stopit1
    k "Come on, guys! Stop it already…!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach2_platform_night with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop
    play bgsound sfxloop_wavesnight loop

    show yoshinori_camp at p5_1
    show yoshinori normal1 at p5_1
    show natsumi_sleep at p5_5
    show natsumi surprised2 at p5_5
    voice audio.natsumi_v_surprised2
    n "Oh, there's Scoutmaster Yoshi! Maybe I can ask him where I can find some spare blankets."

    show yoshinori_camp at left2
    show yoshinori normal1 at left2
    show natsumi_sleep at right2
    show natsumi talking1 at right2
    with move

    voice audio.natsumi_v_greeting6d
    n "Good evening, Scoutmaster Yoshi!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_natsumi2
    yo "Ah! Perfect timing, Natsumi! "
    yo "Could you help me disassemble this platform? "

    show natsumi talking2 at right2
    voice audio.natsumi_v_yoshinori5
    n "Ah, Scoutmaster Yoshi, I-"

    show yoshinori sigh1 at left2
    voice audio.yoshinori_v_sigh2
    yo "I can’t let Sir Goro see this still here in the morning. He did say we need to keep the area we're occupying as clean as possible."
    yo "Yuri sure outdid herself on this project of hers, huh? I don’t even know how she managed to set this up all on her own!"

    show yoshinori talking2 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, you can start helping me by disassembling that side. I’ll work on this side!"

    $ shuffle_menu()
    $ working = False
    menu:
        yo "Anyway, you can start helping me by disassembling that side. I’ll work on this side!{fast}"
        "Roger that!":
            $ working = True
            $ score_natsumi -= 1
            show natsumi talking2 at right2
            voice audio.natsumi_v_agree2a
            n "R-Roger that!"

            show yoshinori talking1 at left2
            voice audio.yoshinori_v_impressed4
            yo "Great! "

            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "Although, may I ask for some blankets for our tent as soon as we finish, sir?"

            show yoshinori talking1 at left2
            voice audio.yoshinori_v_agree2b
            yo "Of course you can, Natsumi!"

            show yoshinori_camp at center
            show yoshinori normal1 at center
            show natsumi_sleep at right
            show natsumi surprised1 at right
            with move

            show aiden_casual at left
            show aiden talking1 at left
            with dissolve

            voice audio.aiden_v_yoshinori1
            a "I’m done cooking, Yoshi! I can help you with the--"

            show aiden surprised1 at left
            voice audio.aiden_v_surprised2a
            a "Oh! You’re having Natsumi help instead? "
        "Maybe after I get the blankets.":
            $ working = True
            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "I was just out here to get some blankets for everyone in the tent. They're waiting for me, right now…"

            show yoshinori_camp at center
            show yoshinori normal1 at center
            show natsumi_sleep at right
            show natsumi surprised1 at right
            with move

            show aiden_casual at left
            show aiden talking1 at left
            with dissolve

            voice audio.aiden_v_yoshinori1
            a "I’m done cooking, Yoshi! I can help you with the--"

            show aiden surprised1 at left
            voice audio.aiden_v_surprised2a
            a "Oh! You’re having Natsumi help instead? "

            show natsumi thinking1 at right
            voice audio.natsumi_v_conjunction2
            n "A-Actually sir, I-"
        "Umm...":
            $ working = True
            $ score_natsumi += 1
            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking2a
            n "Umm… I don’t know how to say this, sir, but… "

            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "I was just out here to get some blankets for everyone in the tent. They're waiting for me, right now…"

            show yoshinori_camp at center
            show yoshinori normal1 at center
            show natsumi_sleep at right
            show natsumi surprised1 at right
            with move

            show aiden_casual at left
            show aiden talking1 at left
            with dissolve

            voice audio.aiden_v_yoshinori1
            a "I’m done cooking, Yoshi! I can help you with the--"

            show aiden surprised1 at left
            voice audio.aiden_v_surprised2a
            a "Oh! You’re having Natsumi help instead? "

            show natsumi thinking1 at right
            voice audio.natsumi_v_conjunction2
            n "A-Actually sir, I-"
        "I'm not sure if I can...":
            $ working = True
            $ score_natsumi += 2
            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking2a
            n "I-I’m not sure if I can do this right now, Scoutmaster Yoshi. I'm sorry."

            show natsumi thinking1 at right2
            voice audio.natsumi_v_thinking3a
            n "I was just out here to get some blankets for everyone in the tent. They're waiting for me, right now…"

            show yoshinori_camp at center
            show yoshinori normal1 at center
            show natsumi_sleep at right
            show natsumi surprised1 at right
            with move

            show aiden_casual at left
            show aiden talking1 at left
            with dissolve

            voice audio.aiden_v_yoshinori1
            a "I’m done cooking, Yoshi! I can help you with the--"

            show aiden surprised1 at left
            voice audio.aiden_v_surprised2a
            a "Oh! You’re having Natsumi help instead? "

            show natsumi thinking1 at right
            voice audio.natsumi_v_conjunction2
            n "A-Actually sir, I-"
    show aiden sad1 at left
    voice audio.aiden_v_rush2
    a "Come on, Yoshi. We told the boys they were on vacation, right? Let Natsumi off the hook this time!"

    show yoshinori compassion1 at center
    voice audio.yoshinori_v_agree2b
    yo "Ah, yes, of course! I just figured I'd get this done faster with his help while you were preparing dinner!"

    show yoshinori compassion2 at center
    voice audio.yoshinori_v_thinking1
    yo "I guess it can’t be helped that I know I can always rely on my best scout. Isn’t that right, Natsumi? "

    show natsumi surprised3 at right
    voice audio.natsumi_v_surprised4b
    n "A-Ah…"

    show aiden sigh2 at left
    voice audio.aiden_v_sigh1
    a "There you go again, Yoshi. You're always saying Natsumi’s your best scout. Don't you think that might pressure him a little?"

    hide yoshinori_camp
    hide yoshinori compassion2
    show yoshinori2_camp at center
    show yoshinori2 talking2 at center
    voice audio.yoshinori_v_request2
    yo "Oh, I didn’t mean to do that at all! It just so happens that Natsumi here has been the role model of Camp Buddy for several summer terms now."
    yo "I can only hope the other campers will become as bright and diligent as he is someday."

    hide aiden_casual
    hide aiden sigh2
    show aiden2_casual at left
    show aiden2 compassion4 at left
    voice audio.aiden_v_laugh1
    a "Now, you’re pressuring Natsumi even more! Hahaha!"

    hide yoshinori2_camp
    hide yoshinori2 talking2
    show yoshinori_camp at center
    show yoshinori talking3 at center
    voice audio.yoshinori_v_conjunction8a
    yo "Well, I’m sure he understands~!"

    show natsumi awkward1 at right
    voice audio.natsumi_v_agree7b
    n "Y-Yes, sir."

    show yoshinori talking1 at center
    voice audio.yoshinori_v_goodbye1
    yo "But you may take your leave for now, Natsumi. Aiden and I can take care of this platform ourselves!"
    yo "As for the blankets, you can just fetch them from our storage tent. They should be on your right when you enter!"

    show natsumi talking4 at right
    voice audio.natsumi_v_gratitude2
    n "U-Understood, sir…! Thank you!"

    hide aiden2_casual
    hide aiden2 compassion4
    show aiden_casual at left
    show aiden talking1 at left
    voice audio.aiden_v_natsumi3
    a "Oh, and Natsumi! You can call up your friends for dinner too! The barbecue’s all ready!"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree7a
    n "Y-Yes, sir! Thank you again!"

    hide natsumi_sleep
    hide natsumi talking1
    with dissolve

    show yoshinori talking2 at center
    voice audio.yoshinori_v_agree6e
    yo "Alright… Now, to disassemble this stage."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_tent_night with fade
    $ location = location_beach
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music beachside_night loop

    show hunter_sleep at p5_1
    show hunter normal1 at p5_1
    show keitaro_sleep at p5_2
    show keitaro surprised1 at p5_2
    show natsumi_sleep at p5_3
    show natsumi normal1 at p5_3
    show hiro_sleep at p5_4
    show hiro normal1 at p5_4
    show yoichi2_sleep at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.keitaro_v_oh3
    k "Oh, Natsumi! You’re back!"

    show natsumi surprised3 at p5_3
    voice audio.natsumi_v_surprised4b
    n "A-Ah… I got you guys some blankets…!"

    show hunter smile1 at p5_1
    voice audio.hunter_v_gratitude2
    hu "Thank you, Natsumi!"

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at p5_2
    show keitaro2 talking2 at p5_2
    voice audio.keitaro_v_compassion4
    k "Hmm? Are you alright, Natsumi? You seem a little dazed…"

    show natsumi surprised1 at p5_3
    voice audio.natsumi_v_surprised1b
    n "O-Oh! Yes, I’m fine!"

    show yoichi2 playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Heh, you probably went to do some chores outside again, huh?"

    voice audio.natsumi_v_denial2
    n "N-No, not at all, Yoichi! "

    show hiro laugh2 at p5_4
    voice audio.hiro_v_natsumi2
    hi "Hehe, what about dinner, Natsumi? Is it ready yet?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_conjunction2
    n "Ah, yes, Hiro! Sir Aiden actually told me to call you guys just now."

    show hiro talking2 at p5_4
    voice audio.hiro_v_celebrate1
    hi "Alright! Let’s go and have some barbecue! I’m starving! Last one out of the tent doesn’t get any! "

    hide hiro_sleep
    hide hiro talking2
    with dissolve

    hide yoichi2_sleep
    hide yoichi2 playful1
    show yoichi_sleep at p5_5
    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr1
    yi "Eat any of my barbecue and you’re dead, Torch-head! "

    hide yoichi_sleep
    hide yoichi angry4
    with dissolve

    hide hunter_sleep
    hide hunter smile1
    show hunter2_sleep at p5_1
    show hunter2 sigh1 at p5_1
    voice audio.hunter_v_sigh4
    hu "*sigh* I better catch up to those two before they make trouble again…"

    hide hunter2_sleep
    hide hunter2 sigh1
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 worry1 at left2
    show natsumi_sleep at right2
    show natsumi sigh3 at right2
    with move

    voice audio.natsumi_v_relief2
    n "Whew…"

    voice audio.keitaro_v_thinking1
    k "Umm… Are you sure you’re okay, Natsumi? You look a little troubled…"

    show natsumi compassion1 at right2
    voice audio.natsumi_v_itsalright1
    n "I-It’s nothing, Keitaro! I’m just a little hungry. That’s all!"

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, if there’s anything you wanna tell me, I’m right here, okay?"

    show natsumi smile1 at right2
    voice audio.natsumi_v_gratitude2
    n "Thanks, Keitaro."

    show natsumi talking1 at right2
    voice audio.natsumi_v_rush3
    n "Now, let’s go catch up with everyone and have some dinner!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}We all went straight to the dinner area and ate a ton of Sir Aiden’s delicious barbecue that night.{/i}"
    k "{i}Once we were done, we all headed back to the tents to finally get some sleep after a long day.{/i}"
    k "{i}Even though Natsumi said he was alright, I knew he had something on his mind… But at least, he was able to shrug things off and relax for the rest of the night.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day17_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
