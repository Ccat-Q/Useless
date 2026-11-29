label day3:
    $ day = timeline_day03
    $ day_num = "Day 3"
    $ time = timeline_timeday
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu

    scene bg_campsiteday with fade
    play music camping_time loop
    play bgsound birds loop
    show yoshinori_camp at left2
    show yuri_camp_cap at right2

    show yoshinori normal1 at left2
    show yuri normal1 at right2
    voice audio.yoshinori_v_greeting1
    yo "Attention!"
    yo "We’re about to embark on our exciting outdoor adventure!"

    show yoshinori talking1 at left2
    voice audio.yoshinori_v_laugh2
    yo "But to add a little challenge to this activity, we'll be separating all of you into groups of five!"
    voice audio.yoshinori_v_natsumi2
    yo "I will be putting our best scout, Natsumi, in charge of our newest members!"

    hide yoshinori talking1
    hide yoshinori_camp
    show yoshinori2_camp at left2
    show yoshinori2 grin1 at left2
    voice audio.yoshinori_v_happy1
    yo "Yuri and I will watch over each of your performances closely, in order to test your understanding of the second buddy law!"

    hide yuri normal
    show yuri grin1 at right2
    voice audio.yuri_v_agree1a
    yu "That’s right! Now head to your respective groups. We’ll begin the trek shortly!"

    hide yuri_camp_cap
    hide yuri grin1
    hide yoshinori2_camp
    hide yoshinori2 grin1
    with dissolve

    show hunter_camp at p5_1
    show natsumi_camp at p5_2
    show keitaro_camp_camera at p5_3
    show hiro_camp at p5_4
    show yoichi_camp at p5_5
    show hunter normal1 at p5_1
    show natsumi normal1 at p5_2
    show keitaro confused2 at p5_3
    show hiro normal2 at p5_4
    show yoichi normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_surprised6
    k "A test?"

    show natsumi talking1 at p5_2
    voice audio.natsumi_v_yeah1
    n "Yes, Keitaro. The scoutmasters will be evaluating all of us on today’s activity."

    hide hiro normal2
    hide hiro_camp
    show hiro2_camp at p5_4
    show hiro2 shy2 at p5_4
    voice audio.hiro_v_panic3
    hi "What? I’m not good at tests!"

    show hunter normal2 at p5_1
    voice audio.hunter_v_compassion1c
    hu "There won’t be any problem as long as we stick together."

    show natsumi laugh1 at p5_2
    voice audio.natsumi_v_dontworry1
    n "Hunter is right! You don’t have to worry because I have plenty of experience with activities like this!"

    show keitaro laugh1 at p5_3
    voice audio.keitaro_v_amazed2
    k "That's great! We already have a team!"

    show yoichi annoyed4 at p5_5
    voice audio.yoichi_v_hah1
    yi "Hah! I could do this whole thing blindfolded. By myself too."

    show hiro2 annoyed2 at p5_4
    voice audio.hiro_v_sarcastic1
    hi "Oh really? You can’t even pack your own bag."

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr1
    yi "Why you!!"

    show natsumi angry5 at p5_2
    voice audio.natsumi_v_worry2c
    n "Calm down, you two!"

    show hunter_camp at p6_2
    show natsumi_camp at p6_3
    show keitaro_camp_camera at p6_4
    show hiro2_camp at p6_5
    show yoichi_camp at p6_6
    show hunter normal1 at p6_2
    show natsumi angry5 at p6_3
    show keitaro awkward1 at p6_4
    show hiro2 normal2 at p6_5
    show yoichi normal1 at p6_6
    with move

    show yoshinori_camp at p6_1
    show yoshinori normal1 at p6_1
    with dissolve

    voice audio.yoshinori_v_natsumi1
    yo "Natsumi! Is your team ready?"

    show natsumi surprised2 at p6_3
    voice audio.natsumi_v_yoshinori1
    n "S-Scoutmaster Yoshi! Yes! We’re ready!"

    show yoshinori talking1 at p6_1
    voice audio.Yoshinori_v_conjunction1a
    yo "We hope that all of you did some extra research on the basics of survival in the wild as well."
    yo "Before we reach our destination, we will be passing through the forest first. So, to avoid getting lost, always stick together scouts!"

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at p6_1
    show yoshinori2 excited1 at p6_1
    voice audio.yoshinori_v_excited1
    yo "Make sure to use this opportunity to improve your coordination as a team!"
    yo "That will be all for your briefing!"

    hide yoshinori2_camp
    hide yoshinori2 excited1
    show yoshinori_camp at p6_1
    show yoshinori laugh1 at p6_1
    voice audio.yoshinori_v_rush2
    yo "Let's move on, shall we?"

    hide yoshinori_camp
    hide yoshinori_laugh1
    show yoshinori2_camp at p6_1
    show yoshinori2 grin1 at p6_1
    voice audio.yoshinori_v_confident1
    yo "Scouts! Follow me!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade


    $ renpy.music.stop(channel='music', fadeout = 5.0)
    $ renpy.pause (3.0, hard=True)



    scene bg_forestday with fade
    $ time = timeline_timeday
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show hiro_camp at p4_1
    show hunter_camp at p4_2
    show keitaro_camp_camera at p4_3
    show natsumi_camp at p4_4

    show hiro normal1 at p4_1
    show hunter normal1 at p4_2
    show keitaro excited1 at p4_3
    show natsumi normal1 at p4_4

    voice audio.keitaro_v_amazed1
    k "We're really going on an adventure!"

    show natsumi compassion1 at p4_4
    voice audio.natsumi_v_aww1
    n "You look pretty enthusiastic about this, Keitaro."

    show hiro laugh1 at p4_1
    voice audio.hiro_v_laugh2
    hi "He’s been excited for this kind of thing even since way before we got accepted into Camp Buddy."
    hi "You could say this really is our first camping trip together."

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p4_4
    show natsumi2 thinking1 at p4_4
    voice audio.natsumi_v_thinking1
    n "We usually go out camping at least once a week."

    show natsumi2 normal1 at p4_4
    n "Usually to learn more about nature and ensure our survival skills stay sharp."

    show natsumi2 smile1 at p4_4
    n "Passing through this forest is a great learning experience."

    show keitaro excited2 at p4_3
    voice audio.keitaro_v_impressed1
    k "I haven't been in a forest this big before!"
    k "Do you mind if I take a picture first?"

    hide natsumi2_camp
    hide natsumi2 smile
    show natsumi_camp at p4_4
    show natsumi smile1 at p4_4
    voice audio.natsumi_v_yeah1
    n "Yeah, sure thing!"



    show keitaro laugh1 at p4_3
    voice audio.keitaro_v_goodshot1
    play sound camerashot
    with flash
    k "Ah! What a good shot!"
    k "I feel like an expert photographer with this kind of picture!"


    show keitaro excited1 at p4_3
    voice audio.keitaro_v_surprised11
    k "Oh! There’s a weird-looking insect on that trunk!"



    show keitaro amazed1 at p4_3
    voice audio.keitaro_v_amazed3
    play sound camerashot
    with flash
    k "Wow… I've never seen this kind of bug before."

    show natsumi talking1 at p4_4
    voice audio.natsumi_v_iguaranteeit2
    n "That’s a stag beetle, Keitaro. It’s quite common in these parts of the woods."

    hide hunter_camp
    hide hunter normal
    show hunter2_camp at p4_2
    show hunter2 talking2 at p4_2
    voice audio.hunter_v_confident1
    hu "That one is a species of rhinoceros beetle, specifically a male Allomyrina Dichotoma."

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at p4_1
    show hiro2 confused1 at p4_1
    voice audio.hiro_v_question2
    hi "Allo... aliens... die... What...?"

    show hunter2 smile1 at p4_2
    voice audio.hunter_v_conjunction2b
    hu "It's easily identified due to its shape and the 'Y'-shaped horn, which the males use for combat during the mating season."

    show keitaro surprised1 at p4_3
    voice audio.keitaro_v_amazed2
    k "Wow! How did you know all that, Hunter?"

    hide hunter2_camp
    hide hunter2 smile1
    show hunter_camp at p4_2
    show hunter smile2 at p4_2
    voice audio.hunter_v_boastful1
    hu "I read it in a book about insects once."
    hu "But it’s my first time actually seeing this one…"

    show natsumi surprised1 at p4_4
    voice audio.natsumi_v_impressed2
    n "Wow, Hunter! I didn't know you were familiar with insects as well!"

    show keitaro compassion3 at p4_3
    voice audio.keitaro_v_aww1
    k "Aww~! This beetle’s kinda cute!"
    k "Hey there, little buddy! What are you doing here all alone?"

    hide natsumi_camp
    hide natsumi surprised
    show natsumi2_camp at p4_4
    show natsumi2 grin3 at p4_4
    voice audio.natsumi_v_theresmore2
    n "Insects like these are usually found in an area with plenty of tree sap. They enjoy the way it both tastes and smells."

    show keitaro amazed1 at p4_3
    voice audio.keitaro_v_impressed2
    k "Awesome! You two know a lot about this!"

    show natsumi2 laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Beetles are my favorite insects! Unfortunately, I only get to see them during the summer time..."

    show keitaro amazed2 at p4_3
    voice audio.keitaro_v_oh3
    k "Then I should take plenty of pictures of them!"

    play sound camerashot
    show keitaro excited1 at p4_3 with flash
    play sound camerashot
    with flash
    play sound camerashot
    with flash

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at p4_1
    show hiro laugh3 at p4_1
    voice audio.hiro_v_laugh1
    hi "Hahaha! You might kill them with all those flashes, Keitaro!"

    hide natsumi2_camp
    hide natsumi2 relief1
    show natsumi_camp at p4_4
    show natsumi normal2 at p4_4
    voice audio.natsumi_v_dontworry1
    n "Don’t worry, Keitaro! I’ll catch one for you later. You can keep it as a pet."

    show keitaro amazed2 at p4_3
    voice audio.keitaro_v_doubt3
    k "REALLY?!" with vpunch

    show natsumi laugh2
    voice audio.natsumi_v_yeah1
    n "Yes, really! I used to collect bugs when I was younger. That’s why I know where all these little crawlers like to hide."

    show hiro_camp at p5_1
    show hiro surprised2 at p5_1
    show hunter_camp at p5_2
    show hunter normal1 at p5_2
    show keitaro_camp_camera at p5_4
    show natsumi_camp at p5_5
    show keitaro awkward1 at p5_4
    show natsumi surprised1 at p5_5
    with MoveTransition(0.3)

    show yoichi_camp at p5_3
    show yoichi tired3 at p5_3
    with dissolve

    voice audio.yoichi_v_sigh2
    yi "Ughhh…! All this nerd talk is giving me a headache!"

    hide yoichi_camp
    hide yoichi tired3
    show yoichi2_camp at p5_3
    show yoichi2 annoyed4 at p5_3
    voice audio.yoichi_v_unimpressed3
    yi "Can’t you guys talk about something that isn't totally boring?"

    show hiro angry2 at p5_1
    voice audio.hiro_v_hey3
    hi "Hey! You're not a part of this conversation, so back off!"

    hide yoichi2_camp
    hide yoichi2 annoyed4
    show yoichi_camp at p5_3
    show yoichi angry1 at p5_3
    voice audio.yoichi_v_rage1
    yi "Shut up, Torch-head! "

    show yoichi playful1 at p5_3
    voice audio.yoichi_v_loadof1
    yi "I agree catching bugs is kinda impressive. But it's not as awesome as my talent!"

    show hiro pout2 at p5_1
    voice audio.hiro_v_hmph2
    hi "Hmph. No one cares."

    hide keitaro_camp_camera
    hide keitaro awkward1
    show keitaro2_camp_camera at p5_4
    show keitaro2 confused2 at p5_4
    voice audio.keitaro_v_confused1
    k "What is it, Yoichi? I want to know!"

    show yoichi confident3 at p5_3
    voice audio.yoichi_v_hehe1
    yi "Ha! You're lucky I'm in a great mood today, so I'll tell you what it is!"
    yi "I can tell who’s who, just by their scent!"

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at p5_4
    show keitaro surprised2 at p5_4
    voice audio.keitaro_v_doubt1
    k "What? Really?"

    hide yoichi_camp
    hide yoichi confident3
    show yoichi2_camp at p5_3
    show yoichi2 confident3 at p5_3
    voice audio.yoichi_v_yeah2
    yi "Yeah! As long as I’ve smelled it before, I can track it down from a mile away!"

    show natsumi_sweat1 at p5_5
    show natsumi relief1 at p5_5
    voice audio.natsumi_v_unsure3
    n "Yoichi, I don't think that's humanly possible..."

    hide yoichi2_camp
    hide yoichi2 confident3
    show yoichi_camp at p5_3
    show yoichi playful1 at p5_3
    voice audio.yoichi_v_natsumi4
    yi "Mr. Perfect here smells like soap and mint shampoo."

    voice audio.yoichi_v_hunter3
    yi "While Twinkerbell here smells like baby powder."

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_2
    show hunter2 confused1 at p5_2
    voice audio.hunter_v_confused3
    hu "T-Twinkerbell...?"

    show yoichi confident1 at p5_3
    voice audio.yoichi_v_hiro7
    yi "Torch-head is probably the easiest one. He always smells like sweat!"

    show hiro panic1 at p5_1
    voice audio.hiro_v_panic1
    hi "What?! You're just making that up!"

    hide keitaro_camp_camera
    hide keitaro surprised2
    show keitaro2_camp_camera at p5_4
    show keitaro2 awkward1 at p5_4
    voice audio.keitaro_v_thinking1
    k "How about mine, Yoichi?"

    hide yoichi_camp
    hide yoichi confident1
    show yoichi2_camp at p5_3
    show yoichi2 sniff1 at p5_3
    voice audio.yoichi_v_thinking3 
    yi "Hmmm..."

    show hunter2 normal2 at p5_2
    show hiro serious1 at p5_1
    show natsumi surprised1 at p5_5
    hide natsumi_sweat1
    show keitaro2 shy1 at p5_4

    show yoichi2_camp at sniff
    show yoichi2 sniff1 at sniff
    with MoveTransition(0.3)

    voice audio.yoichi_v_sniff1
    yi "*sniff* *sniff*"


    show yoichi2 confused2 at sniff
    yi "Well..."

    show yoichi2_camp at p5_3
    show yoichi2 confused2 at p5_3
    with move

    show hiro panic1 at p5_1
    voice audio.hiro_v_hey2
    hi "Hey! Back off Keitaro, you creep!" with vpunch

    hide hiro_camp
    hide hiro panic1
    show hiro2_camp at p5_1
    show hiro2 annoyed1 at p5_1
    voice audio.hiro_v_insult1
    hi "How is that a useful talent, anyway?"

    hide yoichi2_camp
    hide yoichi2 sniff1
    show yoichi_camp at p5_3
    show yoichi playful1 at p5_3
    voice audio.yoichi_v_confident1
    yi "Well! No one could ever sneak up on me. Cuz I’d catch their scent first!"

    hide hiro2_camp
    hide hiro2 annoyed1
    play music winter_wolf loop

    show hiro_camp at p5_1
    show hiro laugh2 at p5_1
    voice audio.hiro_v_laugh1
    hi "HAHAHA!" with vpunch

    show yoichi annoyed3 at p5_3
    voice audio.yoichi_v_hey2
    yi "What’s so funny, Torch-head?"

    show hiro laugh1 at p5_1
    voice audio.hiro_v_laugh1
    hi "Haha! You're worse than a jungle boy after all!"

    show hiro grin3 at p5_1
    voice audio.hiro_v_yoichi2
    hi "From now on, I’ll call you WOLFBOY! Since you’re about as talented as a dog!"

    show yoichi angry1 at p5_3

    yi "What? I’m not the one with some stupid raccoon tail hanging off my butt!"

    show hiro playful1 at p5_1

    hi "Hey, my tail keychain looks awesome compared to those dog ears you’ve got up there, haha!"

    show yoichi angry4 at p5_3
    voice audio.yoichi_v_grr3
    yi "Grrr!!!"

    hide hiro_camp
    hide hiro playful1
    show hiro2_camp at p5_1
    show hiro2 playful2 at p5_1
    voice audio.hiro_v_boastful1
    hi "See? You're really good at growling at people!"

    show yoichi rage2 at p5_3
    voice audio.yoichi_v_argh1
    yi "Graaaaaah!!!!" with vpunch

    hide hiro2_camp
    hide hiro2 playful2
    show hiro_camp at p5_1
    show hiro laugh3 at p5_1
    voice audio.hiro_v_laugh1
    hi "Hahaha! Oh no, Wolfboy is gonna bite me! Catch me if you can!"

    hide hiro_camp
    hide hiro laugh3
    with moveoutleft

    voice audio.yoichi_v_teasing4
    yi "You're done for, TORCH-HEAD!"

    hide yoichi_camp
    hide yoichi rage2
    with moveoutleft

    show natsumi angry2 at p5_5
    voice audio.natsumi_v_annoyed2
    n "Hey, come back here, guys! We can't get separated from each other!"

    show natsumi angry4 at p5_5
    n "Are you listening to me?! Hey!"

    hide natsumi_camp
    hide natsumi angry4
    with moveoutleft

    hide hunter2_camp
    hide hunter2 normal1
    show hunter_camp at p5_2
    show hunter worry1 at p5_2
    voice audio.hunter_v_natsumi5
    hu "N-Natsumi!"

    hide hunter_camp
    hide hunter worry1
    with moveoutleft

    show keitaro2 pain1 at p5_4
    voice audio.keitaro_v_wait3
    k "W-Wait for me!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 5.0)
    $ renpy.pause (3.0, hard=True)



    scene bg_forestday with fade
    $ time = timeline_timeday
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound birds loop

    show keitaro2_camp_camera
    show keitaro2 sad1
    voice audio.keitaro_v_worry2c
    k "Oh no... Which way did they go?"

    voice audio.keitaro_v_thinking2
    k "Hmmm...?"

    show seto_camp at p6_6
    show seto relief1 at p6_6
    show seto_headphone1 at p6_6
    with dissolve

    show keitaro2_camp_camera at p6_1
    show keitaro2 sad1 at p6_1
    with MoveTransition(0.3)

    voice audio.seto_v_hum1
    mys_seto "Hmm~ Hmm~"

    hide keitaro2_camp_camera
    hide keitaro2 sad1
    show keitaro_camp_camera at p6_1
    show keitaro surprised1 at p6_1
    voice audio.keitaro_v_oh8
    k "Oh! It's another scout! I should probably ask if he saw anyone from my group."

    show keitaro surprised2 at p6_1
    voice audio.keitaro_v_hey2
    k "HEEEY!"

    voice audio.seto_v_hum8
    mys_seto "Hmmmm!"

    hide keitaro_camp_camera
    hide keitaro surprised2
    show keitaro2_camp_camera at p6_1
    show keitaro2 confused1 at p6_1
    voice audio.keitaro_v_unsure3
    k "Seems he can’t hear me from here."

    show seto_camp at p6_5
    show seto relief1 at p6_5
    show seto_headphone1 at p6_5
    with move

    show felix_camp at p6_6
    show felix worry2 at p6_6
    with dissolve
    voice audio.felix_v_seto2
    mys_felix "S-Seto!"

    show felix worry3 at p6_6
    voice audio.felix_v_sigh1
    mys_felix "Seto! There you are!"

    show seto confused2 at p6_5
    voice audio.seto_v_felix3
    s "Oh, Felix. What's up?"

    show felix worry1 at p6_6
    voice audio.felix_v_compassion1c
    f "I've been looking everywhere for you..."
    f "You just separated so suddenly from the team, you couldn't even hear us calling out for you."

    show seto compassion2 at p6_5
    voice audio.seto_v_apology2a
    s "Oops! Sorry about that."

    show felix sigh1 at p6_6
    voice audio.felix_v_sad1
    f "They didn't even care that you split up with us though... So I went to fetch you back..."

    show felix sad9 at p6_6
    voice audio.felix_v_seto8
    f "It was so scary searching for you alone..."

    show seto confused1 at p6_5
    voice audio.seto_v_thinking3a
    s "Hmmm... Where are we supposed to go anyway?"

    show felix worry2 at p6_6
    voice audio.felix_v_confused4
    f "You ran off without even knowing where you were going?"

    hide keitaro2_camp_camera
    hide keitaro2 confused1
    show keitaro_camp_camera at p6_1
    show keitaro confused2 at p6_1

    k "{i}(They seem to be lost as well...){/i}"

    show keitaro talking2 at p6_1
    voice audio.keitaro_v_thinking1
    k "Umm... Excuse me."

    show keitaro_camp_camera at left
    show keitaro talking2 at left
    show felix_camp at right
    show felix worry2 at right
    show seto_camp at center
    show seto confused1 at center
    show seto_headphone1 at center
    with MoveTransition(0.3)

    voice audio.felix_v_surprised1a
    f "Oh...!"

    show keitaro laugh1 at left
    voice audio.keitaro_v_greeting2
    k "Ah! Hi! I’m Keitaro! I’m kinda new here at Camp Buddy!"

    show keitaro talking1 at left
    k "Did you happen to see my friend Hiro? Or Yoichi maybe?"

    show seto confused2 at center
    voice audio.seto_v_confused1c
    s "Hmmm... Yoichi? No, I haven't seen him. Who's Hiro though?"

    show felix talking1 at right
    voice audio.felix_v_idea4
    f "Keitaro and Hiro. They're the newest members. They just joined the other day."

    show seto confused3 at center
    voice audio.seto_v_confused2c
    s "Eh? We have new members?"

    show felix confused3 at right
    voice audio.felix_v_doubt1
    f "They're the ones from the welcome party. Don't you remember?"

    show felix sad4 at right
    voice audio.felix_v_sigh3
    f "You must not have been listening since you were wearing your headphones then. Just like you are now."

    show seto laugh1 at center
    voice audio.seto_v_laugh1b
    s "Hahaha! That must be it!"

    show felix sigh1 at right
    voice audio.felix_v_sigh2
    f "I bet you didn’t listen to Scoutmaster Yoshinori’s briefing either."

    show seto compassion4 at center
    voice audio.seto_v_apology1b
    s "Oops! My bad! I remember seeing everyone head into the forest, so I just went with the flow."

    show felix angry1 at right
    voice audio.felix_v_thinking1c
    f "But you shouldn’t be going anywhere on your own, you know…! "

    show felix angry5 at right
    voice audio.felix_v_annoyed1
    f "If you had just tagged along with the group, I wouldn’t have had to follow you all the way here and get separated from them myself…"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left
    show keitaro2 awkward2 at left
    voice audio.keitaro_v_thinking3
    k "I got separated from my group as well. Some of my groupmates ran off and I wasn’t able to catch up to them. "

    show seto thinking4 at center
    voice audio.seto_v_idea2
    s "How about we just go back to the campgrounds? That seems much easier."

    show felix angry2 at right
    voice audio.felix_v_disagree2c
    f "We can't go back to the camp! Everybody else is heading to the activity destination!"

    show felix sad3 at right
    f "They will worry and look for us!"
    voice audio.felix_v_sad1
    f "Nnn… If I only knew this would happen, I would’ve just spent my summer at home…"

    show seto angry6 at center
    voice audio.seto_v_angry2c
    s "Oh, come on..."

    show felix worry1 at right
    f "..."

    show felix surprised1 at right
    show seto normal1 at center
    voice audio.felix_v_surprised2c
    f "Oh wait, where are our manners?"

    show felix talking1 at right
    voice audio.felix_v_greeting3a
    f "I'm Felix Clermont."
    f "And he’s Shintaro Aihara."

    show seto laugh1 at center
    voice audio.seto_v_laugh2a
    s "But you can call me Seto for short! I prefer being called that!"

    hide keitaro2_camp_camera
    hide keitaro2 awkward2
    show keitaro_camp_camera at left
    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh6
    k "It's nice to meet you, Seto and Felix!"

    show seto talking2 at center
    voice audio.seto_v_thinking1c
    s "Aside from Hiro and Yoichi, who else was with you?"

    show keitaro worry2 at left
    voice audio.keitaro_v_well2
    k "Well… Natsumi and Hunter are part of our group, but they got dragged away, chasing Hiro and Yoichi."

    show seto thinking3 at center
    voice audio.seto_v_thinking3b
    s "Sounds like that Hiro kid is a troublemaker as well…"

    hide keitaro_camp_camera
    hide keitaro worry2
    show keitaro2_camp_camera at left
    show keitaro2 confused2 at left
    voice audio.keitaro_v_thinking1
    k "How about you two? Who are you teamed up with?"

    show keitaro2 confused1 at left
    show felix confused1 at right
    show seto confused1 at center
    voice audio.taiga_v_greeting3c
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    mys_taiga "There you are, you dweebs!"

    show felix_camp at p7_7
    show keitaro2_camp_camera at p7_5
    show seto_camp at p7_6
    show felix confused1 at p7_7
    show keitaro2 sad1 at p7_5
    show seto confused1 at p7_6
    show seto_headphone1 at p7_6
    with MoveTransition(0.3)

    play music foolish_trio loop
    show eduard_camp at p7_3
    show lee_camp at p7_1
    show taiga_camp at p7_2
    show eduard angry1 at p7_3
    show taiga angry2 at p7_2
    show lee normal4 at p7_1
    with dissolve


    voice audio.taiga_v_angry3c2
    t "Argh! You two are so stupid! How dare you ditch us?!"
    t "Don’t you know we already reached the finish line?!"

    show lee angry3 at p7_1
    voice audio.lee_v_insult1a
    l "We were supposed to be the first team to complete the task, but you two separated from us."

    show eduard angry4 at p7_3
    voice audio.eduard_v_celebrate2
    e "Yeah, the scoutmasters were like: “Ooh~ Where are your other two members? Did you leave them behind~?”"

    show taiga annoyed3 at p7_2
    voice audio.taiga_v_worry1c
    t "We even had to listen to that BUDDY LAW crap all over again then get back here just to fetch you!"

    show eduard annoyed3 at p7_3
    voice audio.eduard_v_angry2
    e "Oh look, Taiga~ Look who's with our lovely teammates..."

    show keitaro2 worry2 at p7_5
    k "...!"

    show taiga annoyed2 at p7_2
    voice audio.taiga_v_angry1a
    t "You...!"

    show eduard annoyed1 at p7_3
    voice audio.eduard_v_itmustbesad2
    e "I bet he dragged them away from us so that we’d fail the activity. Talk about desperate~"

    show lee awkward2 at p7_1
    voice audio.lee_v_suspicious2b
    l "This is an act of sabotage towards our squad, Taiga. An adequate punishment is mandatory."

    show keitaro2 worry1 at p7_5
    voice audio.keitaro_v_denial1
    k "T-That's not true...!"

    show felix worry1 at p7_7
    voice audio.felix_v_taiga5
    f "T-Taiga, you were yelling at us before the activity began..."

    show felix sad4 at p7_7
    f "That’s why Seto put on his headphones and ran off…"

    show lee talking2 at p7_1
    voice audio.lee_v_thinking1
    l "It was necessary showmanship in that situation. Taiga was just using his authority as our responsible leader."

    show felix worry1 at p7_7
    voice audio.felix_v_denial2c
    f "But we didn’t even get to vote who should be—"

    show eduard sigh3 at p7_3
    voice audio.eduard_v_sigh2
    e "Sad~"

    show eduard sad4 at p7_3
    voice audio.eduard_v_sad1
    e "Just goes to show they’ve already been infected with Keitaro’s stupidity."

    show eduard playful3 at p7_3
    show taiga normal1 at p7_2
    voice audio.eduard_v_insult2b
    e "I guess birds of a feather flock together! You’re all dimwits!"

    show lee talking3 at p7_1
    voice audio.lee_v_confident2
    l "There’s no question regarding Taiga’s capabilities as a leader. Just as there is no need for any of your opinions."

    show lee confident3 at p7_1
    voice audio.lee_v_teasing1
    l "We understand how brains of such modest limits wouldn’t comprehend matters such as this."

    show seto annoyed2 at p7_6
    voice audio.seto_v_impatient1a
    s "Look, I couldn’t care less about you or your stupid lackeys being the leader."
    s "We’re trying to be nice to you guys but you're just so hard-headed."

    show seto angry3 at p7_6
    voice audio.seto_v_annoyed2a
    s "You can all just shove your opinions up your ass!"

    hide seto angry3
    hide seto_camp
    hide seto_headphone1
    with dissolve

    show felix pain3 at p7_7
    voice audio.felix_v_wait1
    f "S-Seto... Wait for me!"

    hide felix pain3
    hide felix_camp
    with dissolve

    show taiga panic6 at p7_2
    voice audio.taiga_v_edlee6
    t "Eduard, Lee! Follow them! I'll deal with those two later."

    hide eduard playful3
    hide eduard_camp
    hide lee confident3
    hide lee_camp
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)

    show keitaro2 worry2 at p7_5
    k "..."

    play music where_am_i loop
    scene cg taiga1 with fade

    voice audio.taiga_vs8_line1
    t "Heh! See, Keitaro? No one here wants to be friends with you."

    voice audio.taiga_vs8_line2
    t "Those two abandoned you like a used rag."

    voice audio.keitaro_vs8_line1
    k "You're wrong...!"

    voice audio.keitaro_vs8_line2
    k "I... I have friends!"

    show cg taiga2 with Dissolve(0.25)
    voice audio.taiga_vs8_line3
    t "Oh yeah? How come you're alone then?"

    show cg taiga7 with Dissolve(0.25)
    voice audio.taiga_vs8_line4
    t "They must be tired of you already!"

    show cg taiga3 with Dissolve(0.25)
    voice audio.taiga_vs8_line5
    t "They’re just like that… "

    show cg taiga4 with Dissolve(0.25)
    voice audio.taiga_vs8_line6
    t "Everyone's like that!"

    voice audio.keitaro_vs8_line3
    k "Taiga?"

    voice audio.taiga_vs8_line7
    t "Stop calling me by my name! I hate hearing your stupid voice!"

    show cg taiga5 with Dissolve(0.25)
    voice audio.taiga_vs8_line8
    t "You must be living in a fantasy if you believe anyone here cares about you."

    voice audio.taiga_vs8_line9
    t "No one actually cares about anyone else here!"

    show cg taiga4 with Dissolve(0.25)
    voice audio.taiga_vs8_line10
    t "Everything here, this Camp Buddy, is just a stupid show!"


    $ working = False
    $ shuffle_menu()
    menu:
        t "Everything here, this Camp Buddy, is just a stupid show!{fast}"
        "I don't understand...":
            $ working = True
            $ score_taiga += 5
            voice audio.keitaro_vs8_line4a
            k "I don't understand... Why are you so hateful?"
        "Don't say that!":
            $ working = True
            voice audio.keitaro_vs8_line4b
            k "Don't say that!"
        "Camp Buddy is a great place!":
            $ working = True
            voice audio.keitaro_vs8_line4c
            k "You're wrong! Camp Buddy is a great place!"
        "Maybe if you just gave it a chance...":
            $ working = True
            voice audio.keitaro_vs8_line4d
            k "Maybe if you just gave it a chance..."

    show cg taiga5 with Dissolve(0.25)
    voice audio.taiga_vs8_line11
    t "Grr! I’m wasting my time with you!"

    show cg taiga4 with Dissolve(0.25)
    voice audio.taiga_vs8_line12
    t "Screw you!"

    voice audio.hiro_v_keitaro5
    mys_hiro "Keitarooooooo!!!"

    show cg taiga5 with Dissolve(0.25)
    voice audio.taiga_vs8_line13
    t "Kkh..!"

    scene bg_forestday with fade
    $ time = timeline_timeday
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    show keitaro2_camp_camera at left
    show keitaro2 sad3 at left
    show taiga2_camp at right
    show taiga2 angry7 at right
    voice audio.taiga_v_guarddown1
    t "I’m not done with you… I’ll get you next time for real!"

    hide taiga2_camp
    hide taiga2 angry7
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)


    show keitaro2 sad2 at left
    voice audio.keitaro_v_taiga7
    k "Taiga..."

    show hiro_camp at right
    show hiro surprised3 at right
    with dissolve

    voice audio.hiro_v_keitaro12
    hi "Ah! Keitaro, there you are!"

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at right
    show hiro2 worry1 at right
    voice audio.hiro_v_compassion1b
    hi "We've been looking everywhere for you! Are you okay?"

    show keitaro2 awkward1 at left
    voice audio.keitaro_v_agree1
    k "Yeah. I'm alright..."

    hide hiro2_camp
    hide hiro2 worry1
    show hiro_camp at right
    show hiro surprised3 at right
    show keitaro2 sad2 at left
    voice audio.hiro_v_hey2
    hi "Hey, everyone! Keitaro's here!"

    scene cg black with fade
    k "{i}I don't understand what's wrong with Taiga...{/i}"
    k "{i}Why did he say those things about Camp Buddy...?{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ time = timeline_timeday
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music spring_bunny loop
    play bgsound birds loop

    show hunter_camp at p5_1
    show hiro_camp at p5_2
    show keitaro2_camp_camera at p5_3
    show yoichi_camp at p5_4
    show natsumi_camp at p5_5

    show hunter normal1 at p5_1
    show hiro normal2 at p5_2
    show keitaro2 shy1 at p5_3
    show yoichi normal1 at p5_4
    show natsumi compassion1 at p5_5

    voice audio.natsumi_v_sigh3
    n "Ah thank goodness, we were able to regroup.."

    show yoichi tired1 at p5_4
    voice audio.yoichi_v_apology4
    yi "It’s obviously Torch-head’s fault for making me chase him!"

    show hiro angry5 at p5_2
    voice audio.hiro_v_hey1
    hi "Hey! Don't blame this all on me!"

    hide natsumi_camp
    hide natsumi compassion1
    show natsumi2_camp at p5_5
    show natsumi2 sigh2 at p5_5
    voice audio.natsumi_v_apology1
    n "It was my job as leader to guide everyone. And I failed that task…"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_1
    show hunter2 sad5 at p5_1
    voice audio.hunter_v_impatient1
    hu "Please. Keitaro’s already here. There’s no need to talk about this any further."

    hide yoichi_camp
    hide yoichi tired1
    show yoichi2_camp at p5_4
    show yoichi2 angry5 at p5_4
    voice audio.yoichi_v_unimpressed1
    yi "Oh, you’re one to talk. All you ever did was slow us down!"

    show keitaro2 panic1 at p5_3
    voice audio.keitaro_v_worry2a
    k "{i}(They're blaming each other! I should say something!){/i}"


    $ working = False
    $ shuffle_menu()
    menu:
        k "{i}(They're blaming each other! I should say something!){/i}{fast}"
        "What's important is we're together!":
            $ working = True
            $ score_hunter += 1
            show keitaro2 worry3 at p5_3
            voice audio.keitaro_v_stopit1
            k "Guys! Let's not blame each other, okay?"

            show keitaro2 compassion3 at p5_3
            k "What matters is that we're all together now!"

            hide hunter2_camp
            hide hunter2 sad5
            show hunter_camp at p5_1
            show hunter angry1 at p5_1
            voice audio.hunter_v_agree1a
            hu "Keitaro is right..."
            hu "We can't move forward if we keep arguing like this."

            show hunter smile1 at p5_1
            hu "I think this is part of our test."

            show hunter talking1 at p5_1
            hu "Let's move on and finish this activity, okay?"

            hide natsumi2_camp
            hide natsumi2 sigh2
            show natsumi_camp at p5_5
            show natsumi shy2 at p5_5
            voice audio.natsumi_v_agree3a
            n "Hunter's right. It's almost sundown."
            n "We still need to catch up to everybody else."
        "We should’ve stayed together.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 worry2 at p5_3
            voice audio.keitaro_v_apology2
            k "We're sorry, Natsumi."

            show natsumi2 awkward1 at p5_5
            voice audio.natsumi_v_question2
            n "H-Huh? Why me?"

            voice audio.keitaro_v_well1
            k "You asked us to stick close to each other..."

            hide keitaro2_camp_camera
            hide keitaro2 worry2
            show keitaro_camp_camera at p5_3
            show keitaro sigh1 at p5_3
            k "And we didn't follow your orders as our leader."

            hide hiro_camp
            hide hiro angry5
            show hiro2_camp at p5_2
            show hiro2 pout2 at p5_2
            voice audio.hiro_v_hmph1
            hi "Hmph!"

            show yoichi2 annoyed2 at p5_4
            voice audio.yoichi_v_annoyed1
            yi "Tch."

            show natsumi2 compassion2 at p5_5
            voice audio.natsumi_v_panic1
            n "A-Ah… that’s really mature of you, Keitaro…"

            hide natsumi2_camp
            hide natsumi2 sigh2
            show natsumi_camp at p5_5
            show natsumi compassion1 at p5_5
            n "Let's just be careful next time!"

            show natsumi talking2 at p5_5
            voice audio.natsumi_v_rush3
            n "We should go now if we want to catch up to everybody else."
        "I'm sorry! It's my fault!":
            $ working = True
            $ score_hiro += 1
            show keitaro2 worry3 at p5_3
            voice audio.keitaro_v_apology2
            k "I’m sorry, guys. This really is my fault!"

            show keitaro2 sad5 at p5_3
            k "I was really slow! I couldn't keep up with everyone."

            hide hiro_camp
            hide hiro angry5
            show hiro2_camp at p5_2
            show hiro2 pout1 at p5_2
            voice audio.hiro_v_angry3
            hi "Look what you did, Wolfboy! You made Keitaro sad again!"

            show keitaro2 sigh1 at p5_3
            voice audio.keitaro_v_sigh5
            k "I'm not sad Hiro. I'm just taking responsibilities for my actions."

            show keitaro2 compassion3 at p5_3
            k "Let's just move on and finish this activity, okay?"

            hide natsumi2_camp
            hide natsumi2 sigh2
            show natsumi_camp at p5_5
            show natsumi shy2 at p5_5
            voice audio.natsumi_v_agree3a
            n "Keitaro's right. It's almost sundown."
            n "We still need to catch up to everybody else."
        "It's no big deal. No one got hurt, right?":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 worry3 at p5_3
            voice audio.keitaro_v_stopit1
            k "Guys! There's no use arguing with each other!"

            hide keitaro2_camp_camera
            hide keitaro2 worry3
            show keitaro_camp_camera at p5_3
            show keitaro compassion3 at p5_3
            k "What's important is no one got hurt."

            show yoichi2 annoyed1 at p5_4
            voice audio.yoichi_v_yeah1
            yi "Yeah, I’m glad you didn’t get hurt or anything."

            hide natsumi2_camp
            hide natsumi2 sigh2
            show natsumi_camp at p5_5
            show natsumi surprised2 at p5_5
            voice audio.natsumi_v_impressed2
            n "Wow! That's the nicest thing you've ever said, Yoichi."

            show yoichi2 annoyed2 at p5_4
            voice audio.yoichi_v_hey2
            yi "Hey! Don't get your hopes up. I'm just trying to get us all back in one piece with my expert survival abilities!"

            show natsumi talking2 at p5_5
            voice audio.natsumi_v_rush3
            n "Speaking of which, we should go now if we want to catch up to everybody else. "

    hide hunter2_camp
    hide hiro_camp
    hide keitaro2_camp_camera
    show hunter_camp at p5_1
    show hunter worry1 at p5_1
    show hiro2_camp at p5_2
    show hiro2 serious2 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro normal1 at p5_3
    show yoichi2_camp at p5_4
    show yoichi2 thinking2 at p5_4
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5

    show natsumi confused1 at p5_5
    voice audio.hunter_v_rush1
    hu "I think we need to go now, though. The scoutmasters must be waiting for us. "

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_surprised11
    k "Oh, yeah...!"

    show hiro2 confused1 at p5_2
    voice audio.hiro_v_sooo4
    hi "So? Does anyone know which way to go?"

    show natsumi talking1 at p5_5
    voice audio.natsumi_v_followme3
    n "I know the way. Just follow me."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_rush1
    k "Okay! Let's go!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()



    scene bg_forestsunset with fade
    $ time = timeline_timeday
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    show yoichi_camp at p7_1a
    show yoichi normal2 at p7_1a
    show natsumi_camp at p7_2a
    show natsumi confused1 at p7_2a
    show hiro2_camp at p7_5a
    show hiro2 normal2 at p7_5a
    show hunter_camp at p7_4a
    show hunter talking2 at p7_4a
    show keitaro_camp_camera at p7_3a
    show keitaro normal1 at p7_3a
    voice audio.natsumi_v_thinking1
    n "This should be the end of the forest."

    play music camping_time loop
    show yuri_camp_cap at p7_7a
    show yuri surprised3 at p7_7a
    show yoshinori_camp at p7_6a
    show yoshinori surprised1 at p7_6a
    with dissolve

    voice audio.yoshinori_v_thereyouare1
    yo "Ah! There you are!"

    show yoshinori normal1 at p7_6a
    show yuri talking1 at p7_7a
    voice audio.yuri_v_confident3
    yu "Come over here, boys!"

    show yoichi_camp at p7_1b
    show yoichi normal2 at p7_1b
    show natsumi_camp at p7_2b
    show natsumi confused1 at p7_2b
    show hiro2_camp at p7_5b
    show hiro2 normal2 at p7_5b
    show hunter_camp at p7_4b
    show hunter talking2 at p7_4b
    show keitaro_camp_camera at p7_3b
    show keitaro normal1 at p7_3b
    show yuri_camp_cap at p7_7b
    show yuri talking1 at p7_7b
    show yoshinori_camp at p7_6b
    show yoshinori grin1 at p7_6b
    with MoveTransition(0.3)

    voice audio.yoshinori_v_assemble1
    yo "It’s a good thing that everyone’s here!"
    yo "The rest of the scouts are already at the prairie."

    show yoshinori talking4 at p7_6b
    voice audio.yoshinori_v_conjunction5a
    yo "Apparently, your team was the last one to arrive."

    show yuri thinking1 at p7_7b
    voice audio.yuri_v_conjunction5b
    yu "Well… Taiga’s group told us about how both teams got lost on the way here."

    hide yoshinori_camp
    hide yoshinori talking4
    show yoshinori2_camp at p7_6b
    show yoshinori2 talking6 at p7_6b
    voice audio.yoshinori_v_confused1
    yo "I am seriously surprised that, among all the scouts, Natsumi’s team is the last to arrive!"

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at p7_2b
    show natsumi2 sad2 at p7_2b
    voice audio.natsumi_v_apology1
    n "I’m sorry, Scoutmaster Yoshi. I’m the reason we failed in today’s task. I wasn’t able to coordinate with my members!"

    show yoshinori2 normal1 at p7_6b
    voice audio.yoshinori_v_relief2
    yo "Responsible answer, Natsumi."

    show yoshinori2 talking3 at p7_6b
    voice audio.yoshinori_v_conjunction5a
    yo "As penalty for being last, I will ask an important survival question!"

    hide yoshinori2_camp
    hide yoshinori2 talking3
    show yoshinori_camp at p7_6b
    show yoshinori talking2 at p7_6b
    show keitaro surprised1 at p7_3b
    voice audio.yoshinori_v_keitaro2
    yo "Keitaro, you were separated longest from your group!"
    yo "Would you mind answering this question: “What’s the first thing you should do in the occasion you get lost in the woods?”"

    hide hunter_camp
    hide hunter talking2
    hide hiro2_camp
    hide hiro2 normal2
    hide yoichi_camp
    hide yoichi normal2
    hide natsumi2_camp
    hide natsumi2 sad2
    hide yuri_camp_cap
    hide yuri thinking1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro surprised1 at left2
    show yoshinori_camp at right2
    show yoshinori talking2 at right2
    with MoveTransition(0.3)

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking2
    k "Oh! U-Uhh..."

    $ working = False
    $ shuffle_menu()
    menu:
        k "Oh! U-Uhh...{fast}"
        "Use a compass and a map to find the way back.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_unsure1
            k "Use a compass and map to find a way back?"

            show yoshinori laugh1 at right2
            voice audio.yoshinori_v_right1
            yo "Well said!"

            hide yoshinori_camp
            hide yoshinori laugh1
            show yoshinori2_camp at right2
            show yoshinori2 talking4 at right2
            yo "A compass is an item of critical importance when in areas without significant landmarks."
            yo "You can point your compass in the direction of the city or wherever you're embarking from, and remember the direction the compass's pointer points in."

            show yoshinori2 talking2 at right2
            voice audio.yoshinori_v_conjunction3a
            yo "All you have to do is turn around until the compass points in the correct direction, and then follow your way back."
        "Make sure to find a source of food and water.":
            $ working = True
            $ score_hiro += 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_unsure1
            k "Umm... Make sure to find a source of food and water?"

            show yoshinori laugh1 at right2
            voice audio.yoshinori_v_right1
            yo "Well said!"

            hide yoshinori_camp
            hide yoshinori laugh1
            show yoshinori2_camp at right2
            show yoshinori2 talking4 at right2
            voice audio.yoshinori_v_request2
            yo "First things first! Find a source of food and water in order to stay hydrated and full of energy when you look for a way back!"
            yo "In most given survival situations, you can last up to three days without water.."

            show yoshinori2 talking2 at right2
            voice audio.yoshinori_v_conjunction5a
            yo "But, by the end of the second day, you're not going to be in very good shape."
            yo "Find water before then."
        "Mark my tracks to avoid going in circles.":
            $ working = True
            $ score_yoichi += 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_unsure1
            k "Umm… Mark my tracks so I avoid going in circles?"

            show yoshinori laugh1 at right2
            voice audio.yoshinori_v_right1
            yo "Well said!"

            hide yoshinori_camp
            hide yoshinori laugh1
            show yoshinori2_camp at right2
            show yoshinori2 talking4 at right2
            voice audio.yoshinori_v_request2
            yo "Being lost in the woods is a terrible thing!"
            yo "One might tend to panic and wander around in circles!"
            yo "Not only will you not be going anywhere, but you’ll also be wasting precious energy!"

            show yoshinori2 talking2 at right2
            voice audio.yoshinori_v_idea2
            yo "Engraving symbols on the trees that you pass by is a great way to mark your tracks!"
        "Stay where I am and wait for help.":
            $ working = True
            $ score_hunter += 1
            show keitaro2 confused2 at left2
            voice audio.keitaro_v_unsure1
            k "Ummm... Stay where I am and wait for help?"

            show yoshinori laugh1 at right2
            voice audio.yoshinori_v_right1
            yo "Well said!"

            hide yoshinori_camp
            hide yoshinori laugh1
            show yoshinori2_camp at right2
            show yoshinori2 talking4 at right2
            yo "It is always a wise decision to stay where you are!"
            yo "As soon as you realize you may be lost, stop, stay calm and stay put."
            yo "The further you walk, the longer it will take for rescuers to find you."

            show yoshinori2 talking2 at right2
            voice audio.yoshinori_v_conjunction3a
            yo "If you don't know where you are, walking any further has at least a 75 percent chance of heading in the wrong direction."

    show screen quick_menu
    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    hide yoshinori2_camp
    hide yoshinori talking2
    show yoshinori_camp at right2
    show yoshinori smile1 at right2
    voice audio.yoshinori_v_surprised2b
    yo "Either way, I’m impressed with your answer, Keitaro!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_impressed1
    yo "Good job! Your group may now proceed to the prairie!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    k "{i}And so, the scoutmasters led us to our destination.{/i}"
    k "{i}The moment I saw the end of the woods, a bright warm light glimmered into my eyes.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg white with Dissolve(2.0)




    scene bg_fieldsunset with dissolve
    $ time = timeline_timeday
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop

    show yoshinori_camp
    show yoshinori normal1
    voice audio.yoshinori_v_assemble1
    yo "Alright! Is everybody here?"
    yo "I will give you all ten minutes to rest before we start setting up our tents!"
    yo "Don't wander off too far!"

    show yoshinori grin1
    voice audio.yoshinori_v_goodbye2
    yo "Dismissed!"

    hide yoshinori_camp
    hide yoshinori grin1
    with dissolve

    show natsumi_camp at p5_1
    show natsumi laugh1 at p5_1
    show yoichi_camp at p5_2
    show yoichi sigh1 at p5_2
    show hiro_camp at p5_3
    show hiro amazed1 at p5_3
    show keitaro_camp_camera at p5_4
    show keitaro surprised1 at p5_4
    show hunter_camp at p5_5
    show hunter smile3 at p5_5
    with dissolve

    voice audio.keitaro_v_amazed1
    k "Wow... This place is spectacular!"

    show natsumi laugh1 at p5_1
    voice audio.natsumi_v_isntitgreat1
    n "This is the perfect place to watch the sunset."

    show hiro amazed2 at p5_3
    voice audio.hiro_v_agree1
    hi "Yeah. I've never seen a sunset this beautiful before."

    show hunter smile2 at p5_5
    voice audio.hunter_v_laugh2
    hu "Amazing, isn't it?"

    hide yoichi_camp
    hide yoichi sigh1
    show yoichi2_camp at p5_2
    show yoichi2 tired3 at p5_2
    voice audio.yoichi_v_relief1
    yi "Mannn!! I can't feel my feet from all that walking!"

    show natsumi compassion2 at p5_1
    voice audio.natsumi_v_unwell1
    n "Why don't we rest here and sit down for a while?"

    show yoichi2 confused1 at p5_2
    voice audio.yoichi_v_ignored1
    yi "What does it look like I'm doing?"

    hide hiro_camp
    hide hiro amazed1
    show hiro2_camp at p5_3
    show hiro2 angry3 at p5_3
    voice audio.hiro_v_annoyed2
    hi "Ugh! Don't you have to be annoying somewhere else?!"

    show hunter sigh1 at p5_5
    voice audio.hunter_v_sigh3
    hu "I think I’m already used to Yoichi being Yoichi."

    show yoichi2 angry1 at p5_2
    voice audio.yoichi_v_confused1
    yi "Huh?! You guys are making me sound like I'm a horrible person!"

    hide hiro2_camp
    hide hiro2 angry3
    show hiro_camp at p5_3
    show hiro pout2 at p5_3
    voice audio.hiro_v_well2
    hi "Well, you are!"

    show natsumi relief1 at p5_1
    voice audio.natsumi_v_worry2b
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    n "Now, now, you two! How about we just relax for now, and take a moment to appreciate the view?"

    play music greatest_memories loop
    scene cg sunset1 with fade
    voice audio.yoichi_vs9_line1
    yi "Whoa! Would you look at that view!"
    voice audio.yoichi_vs9_line2
    yi "I can see 'Buddy Lake' from here!"

    voice audio.hiro_vs9_line1
    hi "Woah! You're right!"

    voice audio.natsumi_vs9_line1
    n "It's so nice here... I can stay here all day and watch this beautiful sunset."

    show cg sunset2 with Dissolve(0.25)
    voice audio.yoichi_vs9_line3
    yi "Pfft! What a sissy thing to say~"

    voice audio.yoichi_vs9_line4
    yi "Why don't you braid your hair and bake some cookies while you're at it."

    show cg sunset3 with Dissolve(0.25)
    voice audio.natsumi_vs9_line2
    n "No need to get hostile, Yoichi."

    voice audio.natsumi_vs9_line3
    n "Enjoying nature can be fun!"

    show cg sunset4 with Dissolve(0.25)
    voice audio.yoichi_vs9_line5
    yi "Are you for real?"

    show cg sunset5 with Dissolve(0.25)
    voice audio.hunter_vs9_line1
    hu "A-Ahh..."

    voice audio.keitaro_vs9_line1
    k "Did you want to say something, Hunter?"

    show cg sunset6 with Dissolve(0.25)
    voice audio.natsumi_vs9_line4
    n "Haha! Hunter has always been the silent type."

    voice audio.natsumi_vs9_line5
    n "But I'm glad he is starting to get along with everyone."

    show cg sunset7 with Dissolve(0.25)
    voice audio.hunter_vs9_line2
    hu "I'm sorry... I just don't know the right words to say."

    show cg sunset8 with Dissolve(0.25)
    voice audio.keitaro_vs9_line2
    k "There's no such thing as right or wrong things to say!"

    voice audio.keitaro_vs9_line3
    k "Just casually say whatever is on your mind, Hunter!"

    show cg sunset7 with Dissolve(0.25)
    voice audio.hunter_vs9_line3
    hu "A-Alright..."

    voice audio.hunter_vs9_line4
    hu "Then, ummm..."

    show cg sunset9 with Dissolve(0.25)
    voice audio.hunter_vs9_line5
    hu "This... feels nice."

    show cg sunset10 with Dissolve(0.25)
    voice audio.yoichi_vs9_line6
    yi "Geez, can’t you say something that's more than three words?"

    voice audio.yoichi_vs9_line7
    yi "It’s like someone cut your tongue out or something."

    show cg sunset11 with Dissolve(0.25)
    voice audio.natsumi_vs9_line6
    n "Now, now, Yoichi. Just let Hunter be himself."

    show cg sunset12 with Dissolve(0.25)
    voice audio.yoichi_vs9_line8
    yi "Natsumi, your kindness is getting annoying."

    show cg sunset13 with Dissolve(0.25)
    voice audio.natsumi_vs9_line7
    n "Ahaha! Thank you, Yoichi!"

    show cg sunset14 with Dissolve(0.25)
    voice audio.yoichi_vs9_line9
    yi "That wasn't a compliment."

    show cg sunset15 with Dissolve(0.25)
    voice audio.keitaro_vs9_line4
    k "{i}(It's so nice to see everyone having fun like this.){/i}"

    show cg sunset16 with Dissolve(0.25)
    voice audio.keitaro_vs9_line5
    k "{i}(Just seeing them all smile like this… makes me smile as well.){/i}"

    show cg sunset17 with Dissolve(0.25)
    voice audio.keitaro_vs9_line6
    k "{i}(I guess this is why the scoutmasters made the third rule: to try our best and keep a bright smile on our faces.){/i}"

    show cg sunset18 with Dissolve(0.25)
    voice audio.hiro_vs9_line2
    hi "Keitaro? Keitaro?!"

    voice audio.hiro_vs9_line3
    hi "Are you even listening?"

    show cg sunset19 with Dissolve(0.25)
    voice audio.keitaro_vs9_line7
    k "W-What?"

    voice audio.keitaro_vs9_line8
    k "O-Oh! I’m sorry! Hahaha!"

    voice audio.keitaro_vs9_line9
    k "What was it again?"

    show cg sunset20 with Dissolve(0.25)
    voice audio.natsumi_vs9_line8
    n "Keitaro is day-dreaming about something."

    show cg sunset21 with Dissolve(0.25)
    voice audio.natsumi_vs9_line9
    n "Or should I say, afternoon-dreaming! Haha!"

    show cg sunset22 with Dissolve(0.25)
    voice audio.yoichi_vs9_line10
    yi "Seriously… Being you must be so sad."

    show cg sunset23 with Dissolve(0.25)
    voice audio.hiro_vs9_line4
    hi "We were talking about how we joined Camp Buddy, Keitaro."

    voice audio.hiro_vs9_line5
    hi "Natsumi was just telling us how he joined."

    show cg sunset24 with Dissolve(0.25)
    voice audio.keitaro_vs9_line10
    k "Oh! How did you join, Natsumi?"

    show cg sunset25 with Dissolve(0.25)
    voice audio.natsumi_vs9_line10
    n "Well... I usually ask my parents to enroll me to Camp Buddy every summer."

    voice audio.keitaro_vs9_line11
    k "Every summer? You mean, this is not the first time you’ve enrolled here?"

    show cg sunset26 with Dissolve(0.25)
    voice audio.natsumi_vs9_line11
    n "Yes! A lot of us were enrolled from the previous years."

    voice audio.natsumi_vs9_line12
    n "I have been enrolled here for three summers so far!"

    voice audio.natsumi_vs9_line13
    n "You, Hiro, and Hunter are among the few new ones that enrolled this year."

    show cg sunset27 with Dissolve(0.25)
    voice audio.hiro_vs9_line6
    hi "Does that mean that even Yoichi is a regular here?"

    show cg sunset28 with Dissolve(0.25)
    voice audio.natsumi_vs9_line14
    n "Yeah! He may not look like it, but he joins Camp Buddy every year with no fail!"

    voice audio.natsumi_vs9_line15
    n "He was even enrolled way before me! Yoichi must really love this place!"

    show cg sunset29 with Dissolve(0.25)
    voice audio.yoichi_vs9_line11
    yi "Huh? That's not how it is!"

    voice audio.yoichi_vs9_line12
    yi "I wouldn't enroll myself to this lame camp!"

    show cg sunset30 with Dissolve(0.25)
    voice audio.hiro_vs9_line7
    hi "Why are you here then? You're not making any sense."

    show cg sunset31 with Dissolve(0.25)
    voice audio.yoichi_vs9_line13
    yi "I'd rather not talk about it."

    show cg sunset32 with Dissolve(0.25)
    voice audio.yoichi_vs9_line14
    yi "And it’s none of your business!"

    show cg sunset33 with Dissolve(0.25)
    voice audio.hiro_vs9_line8
    hi "Okay, okay! Jeez!"

    show cg sunset34 with Dissolve(0.25)
    voice audio.keitaro_vs9_line12
    k "H-How about you, Hunter?"

    show cg sunset35 with Dissolve(0.25)
    voice audio.hunter_vs9_line6
    hu "Ummm..."

    voice audio.hunter_vs9_line7
    hu "I came from another country."

    show cg sunset36 with Dissolve(0.25)
    voice audio.yoichi_vs9_line15
    yi "That's already obvious. You look and speak so different from everyone else."

    show cg sunset37 with Dissolve(0.25)
    voice audio.hunter_vs9_line8
    hu "I... Uhh..."

    voice audio.natsumi_vs9_line16
    n "*sigh* Yoichi, you should let Hunter finish his story."

    show cg sunset38 with dissolve
    voice audio.hunter_vs9_line9
    hu "I was enrolled here by my parents a few weeks earlier than you and Hiro."

    voice audio.hunter_vs9_line10
    hu "Th-They have work to do here for the entire summer."

    voice audio.natsumi_vs9_line17
    n "And?"

    show cg sunset39 with Dissolve(0.25)
    voice audio.hunter_vs9_line11
    hu "That's it."

    voice audio.natsumi_vs9_line18
    n "Oh... I see."

    show cg sunset40 with Dissolve(0.25)
    voice audio.natsumi_vs9_line19
    n "Sooo! How about you, Keitaro and Hiro?"

    voice audio.natsumi_vs9_line20
    n "We're really curious how you two found out about Camp Buddy!"

    show cg sunset41 with Dissolve(0.25)
    voice audio.hiro_vs9_line9
    hi "Well, I promised myself that I would do something new after the school semester."

    voice audio.hiro_vs9_line10
    hi "And while I was walking back home, a flyer of Camp Buddy just flew right on my face!"

    show cg sunset42 with Dissolve(0.25)
    voice audio.yoichi_vs9_line16
    yi "That doesn't sound believable."

    voice audio.hiro_vs9_line11
    hi "Shush!"

    show cg sunset41 with Dissolve(0.25)
    voice audio.hiro_vs9_line12
    hi "So... I immediately looked it up on the internet when I got home, and I also got permission from my mom."

    voice audio.hiro_vs9_line13
    hi "My mom wouldn’t let me go alone, so I registered Keitaro too."

    show cg sunset43 with Dissolve(0.25)
    voice audio.keitaro_vs9_line13
    k "Yeah. Without my consent."

    voice audio.hiro_vs9_line14
    hi "Aww! Come on, Keitaro. It was a nice surprise, right?"

    show cg sunset44 with Dissolve(0.25)
    voice audio.keitaro_vs9_line14
    k "Haha! Of course! I really like doing something new!"

    voice audio.keitaro_vs9_line15
    k "I’m really looking forward to being friends with everyone and to make plenty of great memories here!"

    voice audio.hunter_vs9_line12
    hu "That sounds really encouraging…"

    show cg sunset45 with Dissolve(0.25)
    voice audio.natsumi_vs9_line21
    n "That's what we're all here for, right?!"

    voice audio.natsumi_vs9_line22
    n "Hey! This is really nice! We're actually learning new things about each other!"

    scene cg black with fade
    $ renpy.music.stop(channel='voice', fadeout = 0.0)

    k "{i}And so, we just sat there watching the beautiful sunset.{/i}"
    k "{i}I’d hoped we could do this again sometime!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.music.stop(channel='music', fadeout = 5.0)
    $ renpy.pause (2.0, hard=True)



    scene bg_fieldsunset with fade
    $ time = timeline_timeday
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    show yoshinori_camp
    show yoshinori normal1
    voice audio.yoshinori_v_greeting1
    yo "Attention!"
    yo "We all need to start setting up our tents before the sun sets completely!"
    yo "I need someone who can take care of the campfire while we set up the tents."

    show yoshinori talking1
    voice audio.yoshinori_v_panic1
    yo "Any volunteers?"


    show keitaro_camp_camera at left
    show keitaro awkward1 at left
    show natsumi_camp at right
    show natsumi normal1 at right
    with dissolve

    voice audio.natsumi_v_relief1
    n "I volunteer, Scoutmaster Yoshi!"

    show natsumi grin1 at right
    n "Keitaro will assist me. Right, Keitaro?"

    show keitaro surprised1 at left
    voice audio.keitaro_v_surprised11
    k "A-Ah! S-Sure!"

    show yoshinori laugh1
    voice audio.yoshinori_v_impressed4
    yo "Good! I knew I could count on you, Natsumi!"
    yo "I'll leave you in charge, okay?"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree1a
    n "Affirmative, Scoutmaster Yoshi!"

    hide yoshinori_camp
    hide yoshinori laugh1
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro surprised1 at left2
    show natsumi_camp at right2
    show natsumi talking1 at right2
    with move

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at left2
    show keitaro2 awkward1 at left2
    voice audio.keitaro_v_thinking1
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    k "N-Natsumi... I don't know how to light up a campfire."

    show natsumi laugh3 at right2
    voice audio.natsumi_v_laugh1
    n "That's exactly why I volunteered, Keitaro!"

    play music summer_beetle loop
    show natsumi normal2 at right2
    voice audio.natsumi_v_compassion1
    n "I’m gonna teach you how to make one!"

    show natsumi grin1 at right2
    voice audio.natsumi_v_excited1
    n "Isn't that exciting?"

    hide keitaro2_camp_camera
    hide keitaro2 awkward1
    show keitaro_camp_camera at left2
    show keitaro excited2 at left2
    voice audio.keitaro_v_gratitude1
    k "Ah! Thank you so much, Natsumi."

    hide keitaro_camp_camera
    hide keitaro excited2
    show keitaro2_camp_camera at left2
    show keitaro2 shy1 at left2
    voice audio.keitaro_v_but2
    k "But... I forgot to bring any matches with me."

    show natsumi normal1 at right2
    voice audio.natsumi_v_itsalright2
    n "It's alright, Keitaro."
    n "I brought a flint with me!"

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? What's that? I thought it was just a keychain?"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at right2
    show natsumi2 talking1 at right2
    voice audio.natsumi_v_conjunction2
    n "It's a substitute tool that we can use to make fire!"

    voice audio.keitaro_v_unsure1
    k "Wouldn't it be a lot easier to use matches?"

    show natsumi2 relief2 at right2
    voice audio.natsumi_v_conjunction4
    n "That’s correct. But during a survival situation, you’ll be battling with the elements. "

    n "Once a matchbox gets wet or even just stored in a damp place, it will be useless."

    hide natsumi2_camp
    hide natsumi2 relief2
    show natsumi_camp at right2
    show natsumi laugh3 at right2
    voice audio.natsumi_v_isntitgreat1
    n "A flint like this is waterproof! So it's more convenient to bring around!"

    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_isee1
    k "Oh, I see!"

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at left2
    show keitaro2 laugh2 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_aah3
    k "But then again, I don't know how to use a flint..."

    show natsumi laugh3 at right2
    hide keitaro2_camp_camera
    hide keitaro2 laugh2
    hide keitaro_sweat2
    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    voice audio.natsumi_v_dontworry1
    n "That's why I'm here to teach you!"

    hide natsumi_camp
    hide natsumi laugh3
    show natsumi2_camp at right2
    show natsumi2 smile1 at right2
    voice audio.natsumi_v_confident2
    n "First, we'll need to get some tinder for our fire!"
    n "Just gather up some dried leaves and pile them up like this..."
    n "Then hold this side of the flint and strike it with the steel!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at left2
    show keitaro2 compassion1 at left2
    k "{i}(Wow... Natsumi really knows a lot... No wonder Scoutmaster Yoshi always puts him in charge.){/i}"

    hide natsumi2_camp
    hide natsumi2 confident1
    show natsumi_camp at right2
    show natsumi smile1 at right2
    voice audio.natsumi_v_laugh1
    n "See? Sparks are coming out from the flint! Make sure to point them at the dried leaves!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_amazed1
    k "It's starting to smoke!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Once you see an ember, gently blow on the tinder."
    n "Try it out for yourself!"

    scene bg_fieldsunset
    show cg_fade at truecenter
    show fx_natsumi at fx_pos with Dissolve(0.25)
    play bgsound bonfire loop
    voice audio.keitaro_v_surprised11
    k "Whoa! It lit up!"

    voice audio.natsumi_v_unsure2
    n "That's because the fire needs oxygen to combust!"
    n "Now we’ll add these dried twigs to fuel the flames."

    voice audio.keitaro_v_surprised6
    k "Oh... When did you gather these branches, Natsumi?"

    voice audio.natsumi_v_surprised1
    n "Oh. I found them lying around as we were passing through the forest. I knew we’d use them for a campfire later!"
    n "You’ll know it’s good firewood if you hear a crisp cracking sound when you snap it."
    k "{i}(This just goes to show how prepared Natsumi is for every situation… I wouldn’t be able to figure these things out by myself!){/i}"

    voice audio.natsumi_v_conjunction1
    n "Now that our fire is getting bigger, it’s time to add the bigger, chopped logs! "

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_sunset_to_night()



    scene bg_fieldscampfire with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound bonfire loop

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    voice audio.natsumi_v_therewego1
    n "And there we go!"

    $ working = False
    $ shuffle_menu()
    menu:
        n "And there we go!{fast}"
        "It feels so warm!":
            $ working = True
            $ score_natsumi += 1
            show keitaro grin1 at left2
            voice audio.keitaro_v_satisfied3
            k "This feels so warm! It’s really refreshing!"

            show natsumi laugh1 at right2
            voice audio.natsumi_v_happy2a
            n "I'm glad you like it!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh7
            k "I'm sure we'll be completely warm for the night with this campfire!"

            show natsumi normal2 at right2
            voice audio.natsumi_v_yeah1
            n "Yeah, this will be enough to warm us up for the rest of the evening!"
        "You're so hot!":
            $ working = True
            show keitaro laugh3 at left2
            voice audio.keitaro_v_laugh7
            k "Making this fire makes you look so hot, Natsumi!"

            hide natsumi_camp
            hide natsumi normal1
            show natsumi2_camp at right2
            show natsumi2 compassion5 at right2
            voice audio.natsumi_v_laugh3
            n "Hahaha! What are you saying, Keitaro?"

            show keitaro shy3 at left2
            voice audio.keitaro_v_denial4
            k "I-I mean, it looks so hot!"
            k "T-The fire looks hot..."

            show natsumi2 awkward2 at right2
            show natsumi_sweat2 at right2
            voice audio.natsumi_v_unsure2
            n "O-of course… It IS fire, Keitaro."
        "Let's add more wood!":
            $ working = True
            $ score_natsumi -= 1
            show keitaro laugh3 at left2
            voice audio.keitaro_v_laugh6
            k "Let's add more wood!"

            hide natsumi_camp
            hide natsumi normal1
            show natsumi2_camp at right2
            show natsumi2 panic1 at right2
            voice audio.natsumi_v_worry3
            n "Ah! Careful when playing with fire Keitaro!"

            show natsumi2 sad2 at right2
            n "Adding more wood will intensify the fire."

            hide natsumi2_camp
            hide nasumi2 sad2
            show natsumi_camp at right2
            show natsumi sad3 at right2
            n "We also need to save our fuel! We’ll still need it for tomorrow’s meals! "

            hide keitaro_camp_camera
            hide keitaro laugh3
            show keitaro2_camp_camera at left2
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_apology2
            k "Oh! Right! I'm sorry, Natsumi. I just got a little carried away!"
        "A perfect campfire!":
            $ working = True
            $ score_natsumi += 2
            show keitaro excited2 at left2
            voice audio.keitaro_v_amazed1
            k "Wow! Natsumi! You made such a perfect campfire!"

            show natsumi smile1 at right2
            voice audio.natsumi_v_gratitude1
            n "Why thank you, Keitaro!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh7
            k "I’m sure we’ll be completely warm for the night with this!"


            show keitaro grin1 at left2
            voice audio.keitaro_v_gratitude1
            k "Thank you for teaching me how to start a fire!"

            show natsumi normal2 at right2
            voice audio.natsumi_v_response3
            n "You are very welcome!"

    hide keitaro2 worry1
    hide natsumi2 awkward2
    hide keitaro2_camp_camera
    hide natsumi2_camp
    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    voice audio.natsumi_v_conjunction1
    n "Okay Keitaro! We finished this right on time! It's already evening!"
    n "I will assist the scoutmasters setting up the tents, okay?"

    voice audio.keitaro_v_agree1
    k "A-Alright, Natsumi! Thank you again!"

    hide natsumi_camp
    hide natsumi normal1
    with dissolve

    show keitaro_camp_camera at center
    show keitaro normal1 at center
    with MoveTransition(0.3)

    show hiro_camp at p7_1
    show hiro annoyed3 at p7_1
    with moveinleft

    voice audio.hiro_v_angry3
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hi "Hnnn..."

    show keitaro panic1
    voice audio.keitaro_v_hiro9
    k "H-Hiro? How long have you been standing there?"


    play music autumn_racoon_slow loop

    show keitaro_camp_camera at right2
    show keitaro panic1 at right2
    show keitaro_sweat2 at right2
    show hiro_camp at left2
    show hiro pout2 at left2
    with MoveTransition(0.3)

    hide keitaro_camp_camera
    hide keitaro panic1
    show keitaro2_camp_camera at right2
    show keitaro2 panic1 at right2
    voice audio.hiro_v_hmph2
    hi "Hmph!"

    voice audio.keitaro_v_question3
    k "What? W-Why are you looking at me like that...?"

    hide hiro_camp
    hide hiro pout2
    show hiro2_camp at left2
    show hiro2 sad4 at left2
    voice audio.hiro_v_sad2
    hi "'Cuz it looks like you made a new best friend."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_surprised6
    k "Huh? What are you talking about, Hiro?"
    k "Y-You mean Natsumi?"

    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at left2
    show hiro pout2 at left2
    voice audio.hiro_v_hmph1
    hi "Hmph."

    show keitaro2 worry1 at right2
    voice audio.keitaro_v_but1
    k "H-He was just showing me how to use a flint."

    hide hiro_camp
    hide hiro pout2
    show hiro2_camp at left2
    show hiro2 annoyed2 at left2
    voice audio.hiro_v_sarcastic1
    hi "Oh really? Then why did he choose you, out of all of us, to start a fire with him?"
    hi "He could've lit it himself right?"

    show hiro2 pout2 at left2
    voice audio.hiro_v_unimpressed1
    hi "Oh! I know. It’s because he’s perfect and handsome and wants to look good in front of you."

    show keitaro2 sad5 at right2
    voice audio.keitaro_v_worry2b
    k "{i}(For some reason… I think Hiro might be jealous. What should I say to him?)"

    $ working = False
    $ shuffle_menu()
    menu:
        k "{i}(For some reason… I think Hiro might be jealous. What should I say to him?){fast}"
        "You're my one and only best friend!":
            $ working = True
            $ score_hiro +=2
            hide keitaro2_camp_camera
            hide keitaro_sweat2
            hide keitaro2 sad5
            show keitaro_camp_camera at right2
            show keitaro angry1 at right2
            voice audio.keitaro_v_well1
            k "No one could ever compare to my bestest buddy!"

            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh6
            k "Everyone knows you're my one and only best friend!"

            hide hiro2_camp
            hide hiro2 angry3
            show hiro_camp at left2
            show hiro surprised2 at left2
            voice audio.hiro_v_panic4
            hi "W-What...?"

            hide keitaro_camp_camera
            hide keitaro laugh1
            show keitaro2_camp_camera at right2
            show keitaro2 compassion2 at right2
            voice audio.keitaro_v_hiro8
            k "I’m just trying to get along with our new friends here at camp, Hiro!"

            hide hiro_camp
            hide hiro surprised2
            show hiro2_camp at left2
            show hiro2 confident1 at left2
            voice audio.hiro_v_well2
            hi "Well… If you put it that way, I guess I can let it slide just this once."

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_confused1
            k "Hiro?"
        "It didn’t mean anything.":
            $ working = True
            $ score_hiro -= 1
            hide keitaro2_camp_camera
            hide keitaro2 sad5
            show keitaro_camp_camera at right2
            show keitaro shy4 at right2
            voice audio.keitaro_v_hiro6
            k "What are you talking about, Hiro? It didn’t mean anything!"

            show hiro2 annoyed2 at left2
            voice audio.hiro_v_sarcastic2
            hi "Really?"

            show hiro2 annoyed4 at left2
            voice audio.hiro_v_suspicious1
            hi "I definitely smell something fishy."

            hide keitaro_camp_camera
            hide keitaro shy4
            show keitaro2_camp_camera at right2
            show keitaro2 tired3 at right2
            show keitaro_sweat2 at right2
            voice audio.keitaro_v_worry1c
            k "C-Calm down. Nothing is fishy about me and Natsumi..."

            hide hiro2_camp
            hide hiro2 annoyed4
            show hiro_camp at left2
            show hiro tired1 at left2
            voice audio.hiro_v_ugh2
            hi "Ugh! You're so dense Keitaro!"
        "Are you jealous?":
            $ working = True
            show keitaro2 sad2 at right2
            voice audio.keitaro_v_hiro4
            k "Hiro... Are you jealous?"

            show hiro2 angry2 at left2
            voice audio.hiro_v_panic7
            hi "What? Me? Jealous? Why would I be? Pffft!"

            show keitaro2 tired2 at right2
            voice audio.keitaro_v_well1
            k "Well, then why are you acting like this?"

            show hiro2 pout2 at left2
            voice audio.hiro_v_hmph2
            hi "It's n-nothing!"

            show keitaro2 confused1 at right2
            voice audio.keitaro_v_confused1
            k "I'm really confused, Hiro..."
        "You'll always be my best friend!":
            $ working = True
            $ score_hiro +=1
            show keitaro2 worry3 at right2
            voice audio.keitaro_v_aww1
            k "You don't have to be jealous, Hiro!"

            hide keitaro2_camp_camera
            hide keitaro_sweat2
            hide keitaro2 worry3
            show keitaro_camp_camera at right2
            show keitaro compassion3 at right2
            k "You'll always be my best friend!"

            show hiro2 annoyed4 at left2
            voice audio.hiro_v_thinking1
            hi "Best friend, huh?"

            show hiro2 shy1 at left2
            voice audio.hiro_v_well2
            hi "I guess I'm fine with that."

            hide keitaro_camp_camera
            hide keitaro compassion3
            show keitaro2_camp_camera at right2
            show keitaro2 confused1 at right2
            voice audio.keitaro_v_confused1
            k "Hiro?"


    hide hiro_camp
    hide keitaro2_camp_camera
    show hiro2_camp at left2
    show hiro2 sigh3 at left2
    show keitaro_camp_camera at right2
    show keitaro awkward1 at right2
    voice audio.hiro_v_sigh1
    hi "*sigh* Nevermind all that, Keitaro."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_conjunction1b
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    k "A-Anyway, I noticed you were carrying something…"
    k "What have you got there, Hiro?"

    play music autumn_racoon loop
    scene bg_fieldscampfire
    show cg_fade at truecenter
    show fx_hiro at fx_pos with Dissolve(0.25)

    voice audio.hiro_v_surprised1a
    hi "Oh this? This is our dinner for tonight!"

    voice audio.keitaro_v_surprised4
    k "Eh? The scoutmasters left you in charge of our dinner?"

    voice audio.hiro_v_nah2
    hi "Nah! This dinner is just for you and me!"

    voice audio.keitaro_v_thinking1
    k "When did you make this, Hiro?"

    voice audio.hiro_v_laugh2
    hi "I made this together with Bro Aiden. I dropped by the mess hall this morning before we left."
    hi "It was really nice of him to let me borrow some of his ingredients."

    voice audio.keitaro_v_surprised6
    k "Wait... What is this?"

    voice audio.hiro_v_mmm3
    hi "It's pumpkin pasta! Sounds special, right?"
    hi "Since I heard we’re camping here for the night, I assumed they were just gonna feed us some grass and sticks. We can’t have that, can we? "

    voice audio.keitaro_v_amazed1
    k "This looks delicious, Hiro!"

    voice audio.hiro_v_rush3
    hi "What are you waiting for? Dig in! There's plenty for both of us!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)



    scene bg_fieldscampfire with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound bonfire loop

    show keitaro_camp_camera at right2
    show keitaro yummy1 at right2
    show hiro_camp at left2
    show hiro craving1 at left2
    voice audio.keitaro_v_relief2
    k "Ahh! That was really delicious!"

    show hiro grin1 at left2
    voice audio.hiro_v_satisfied1
    hi "I'm glad you liked it!"

    hide keitaro_camp_camera
    hide keitaro yummy1
    show keitaro2_camp_camera at right2
    show keitaro2 sigh2 at right2
    voice audio.keitaro_v_sigh5
    k "Though, I feel kinda guilty that we didn't share this with everyone else..."

    hide hiro_camp
    hide hiro grin1
    show hiro2_camp at left2
    show hiro2 confused3 at left2
    voice audio.hiro_v_well1
    hi "There's not enough for everyone anyways."

    hide keitaro2_camp_camera
    hide keitaro2 sigh2
    show keitaro_camp_camera at right2
    show keitaro yummy1 at right2
    voice audio.keitaro_v_well1
    k "I’m gonna say it again, but that was really super yummy. I wish we had more!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh7
    k "You should be a chef someday, Hiro!"

    show hiro2 compassion4 at left2
    voice audio.hiro_v_sad3
    hi "Oh you~! You praise me too much."

    show hiro2 compassion2 at left2
    hi "It's just that I've been cooking more often lately!"

    hide hiro2_camp
    hide hiro2 compassion2
    show hiro_camp at left2
    show hiro grin3 at left2
    voice audio.hiro_v_response1
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    hi "And of course, I’ll only serve you my best dishes!"

    show hiro_camp at left
    show hiro grin3 at left
    show keitaro_camp_camera at right
    show keitaro laugh1 at right
    with move

    show yoichi_camp at center
    show yoichi angry1 at center


    play music winter_wolf loop
    show keitaro surprised2 at right
    show hiro surprised2 at left
    voice audio.yoichi_v_hah1
    yi "Hah! I knew I smelled food around here!" with vpunch

    show keitaro normal2 at right
    hide hiro_camp
    hide hiro surprised2
    show hiro2_camp at left
    show hiro2 tired1 at left
    voice audio.hiro_v_ugh1
    hi "Ughh... I totally forgot about this guy."

    show yoichi laugh3 at center
    voice audio.yoichi_v_aiden3
    yi "Gimme some of that!"

    hide keitaro_camp_camera
    hide keitaro normal2
    show keitaro2_camp_camera at right
    show keitaro2 compassion2 at right
    voice audio.keitaro_v_thinking1
    k "I’m afraid there’s nothing left, Yoichi…"

    show yoichi rage2 at center


    voice audio.yoichi_v_what3
    yi "WHAT?!" with vpunch

    voice audio.yoichi_v_argh1

    yi "NO WAY! I AM NOT HAVING JUST MARSHMALLOWS FOR DINNER!" with vpunch

    show hiro2 confused1 at left
    voice audio.hiro_v_question1
    hi "Did you say marshmallows?"

    hide yoichi_camp
    hide yoichi rage2
    show yoichi2_camp at center
    show yoichi2 angry3 at center
    voice audio.yoichi_v_yeah1
    yi "Yeah! That stupid scoutmaster probably forgot to bring some real food."
    yi "And I heard all we have to eat for dinner are a couple mallows and crackers."

    show yoichi2 tired3 at center
    voice audio.yoichi_v_sigh2
    yi "I’m starving and we’re just having that?!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at left
    show hiro confident3 at left
    voice audio.hiro_v_scheming1
    hi "We can make that taste a lot better, you know?"

    show yoichi2 confused3 at center
    voice audio.yoichi_v_confused1
    yi "How the hell are you going to make a blob of sugar taste any better?"

    show hiro amazed2 at left
    voice audio.hiro_v_rush3
    hi "Come on! Just trust me!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoichi2 thinking1 at center
    yi "..."

    play music time_to_get_some_rest loop
    show yoichi2 sigh1
    voice audio.yoichi_v_agree3b
    yi "Alright, fine!"
    hide yoichi2_camp
    hide yoichi2 sigh1
    show yoichi_camp at center
    show yoichi talking1 at center
    voice audio.yoichi_v_impatient1
    yi "Follow me. The scoutmasters are preparing the mallows over there."

    show hiro smile1 at left
    voice audio.hiro_v_goodbye1
    hi "We'll be back soon, Keitaro!"

    hide hiro_camp
    hide hiro smile1
    hide yoichi_camp
    hide yoichi talking1
    with dissolve

    show keitaro2_camp_camera at center
    show keitaro2 compassion1 at center
    with MoveTransition(0.3)

    voice audio.keitaro_v_glad1
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    k "Those two are actually getting along nicely."

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_oh4
    k "Oh... Isn't that...?"
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)

    scene bg_fieldscampfire
    show cg_fade at truecenter
    show fx_hunter at fx_pos with Dissolve(0.25)
    play music fireside loop
    voice audio.keitaro_v_hunter4
    k "H-Hunter?"

    voice audio.hunter_v_surprised1
    hu "Oh, Keitaro...!"

    voice audio.keitaro_v_thinking3
    k "Umm... What are you doing?"

    voice audio.hunter_v_doubt1
    hu "I-I.. U-Uhh..."

    voice audio.keitaro_v_compassion6
    k "You look like you could use some help…"

    voice audio.hunter_v_unsure5
    hu "I was trying to set up our tent..."

    voice audio.hunter_v_conjunction2a
    hu "I'm not sure if this instruction manual is correct..."
    hu "Or maybe I just didn’t follow it correctly."

    scene bg_fieldscampfire with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound bonfire loop
    show keitaro2_camp_camera at left2
    show keitaro2 shy1 at left2
    show hunter_camp at right2
    show hunter pain2 at right2
    k "{i}(Hunter is having trouble setting up our tent...){/i}"

    $ working = False
    $ shuffle_menu()
    menu:
        k "{i}(Hunter is having trouble setting up our tent...){/i}{fast}"
        "Is it okay if I help you?":
            $ working = True
            $ score_hunter += 1
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_compassion6
            k "Do you mind if I help you out?"

            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro smile1 at left2
            voice audio.keitaro_v_confident1
            k "I think it’d be easier if two people do it."

            hide hunter_camp
            hide hunter pain2
            show hunter2_camp at right2
            show hunter2 compassion2 at right2
            voice audio.hunter_v_agree2b
            hu "Oh, that would be great..."

            show hunter2 talking1 at right2
            hu "This is actually my first time setting up a tent."

            show keitaro laugh1 at left2
            voice audio.keitaro_v_rush1
            k "Let's go set it up!"
        "You need to use common sense.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_camp_camera
            hide keitaro2 shy2
            show keitaro_camp_camera at left2
            show keitaro angry2 at left2
            voice audio.keitaro_v_hunter5
            k "You're too technical, Hunter."
            k "You shouldn't be following exactly what the book says."

            hide hunter_camp
            hide hunter pain2
            show hunter2_camp at right2
            show hunter2 sad2 at right2
            voice audio.hunter_v_thinking4
            hu "Uh… maybe I was thinking about how to do this properly too much."

            show hunter2 worry1 at right2
            voice audio.hunter_v_request2
            hu "I think I could really use some help with this."

            show keitaro talking1 at left2
            voice audio.keitaro_v_encourage1
            k "I'll help you out!"
        "Experience is the best teacher.":
            $ working = True
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_thinking1
            k "Have you tried setting up a tent before?"

            hide keitaro2_camp_camera
            hide keitaro2 shy2
            show keitaro_camp_camera at left2
            show keitaro normal1 at left2
            k "Experience is the best teacher!"

            hide hunter_camp
            hide hunter pain2
            show hunter2_camp at right2
            show hunter2 sad4 at right2
            voice audio.hunter_v_thinking4
            hu "Sadly, this is my first time setting one up."

            show keitaro smile1 at left2
            voice audio.keitaro_v_dontworry1
            k "Don’t worry, I’ll help you out. This instruction manual can’t be that hard."
        "It's easier to do with a friend.":
            $ working = True
            $ score_hunter += 2
            hide keitaro2_camp_camera
            hide keitaro2 confused1
            show keitaro_camp_camera at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_confident1
            k "I'll help you out, Hunter!"

            show hunter surprised2 at right2
            voice audio.hunter_v_really1
            hu "R-Really?! Please do… I’m struggling quite a bit with all this…"

            show keitaro grin1 at left2
            voice audio.keitaro_v_response1
            k "Of course! That’s what friends are for!"

            show keitaro grin2 at left2
            k "Setting up a big tent like this needs at least two people."


    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_fieldscampfirenight with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop
    play bgsound bonfire loop
    show keitaro_camp_camera at left2
    show keitaro laugh1 at left2
    show hunter_camp at right2
    show hunter surprised1 at right2
    voice audio.keitaro_v_happy3
    k "Yay! There we go! "

    voice audio.hunter_v_surprised1
    hu "Oh! I didn’t think it would be this easy."

    show hunter compassion2 at right2
    voice audio.hunter_v_gratitude1
    hu "Thank you for helping me, Keitaro."

    show keitaro smile1 at left2
    voice audio.keitaro_v_response1
    k "You're welcome, Hunter!"

    hide hunter_camp
    hide hunter compassion2
    show hunter2_camp at right2
    show hunter2 sigh2 at right2
    voice audio.hunter_v_sigh2
    hu "The instructions from the book made it sound so easy…"

    show hunter2 sad1 at right2
    hu "I didn’t know it was actually this difficult to execute."

    hide keitaro_camp_camera
    hide keitaro smile1
    show keitaro2_camp_camera at left2
    show keitaro2 compassion1 at left2
    voice audio.keitaro_v_well1
    k "You just really need someone to help you out. Setting up a tent is hard, especially if you're alone."
    k "Even I wouldn’t be able to set this up all by myself."

    show keitaro2 confused2 at left2
    voice audio.keitaro_v_conjunction1a
    k "Why were you doing this alone, anyway?"

    show hunter2 shy4 at right2
    voice audio.hunter_v_well1
    hu "Everyone looked so busy with their own things… I wanted to help out too, without bothering anyone…"

    hide hunter2_camp
    hide hunter2 shy4
    hide keitaro2_camp_camera
    hide keitaro2 confused2
    show keitaro_camp_camera at left2
    show keitaro laugh1 at left2
    show hunter_camp at right2
    show hunter surprised3 at right2
    voice audio.keitaro_v_compassion11
    k "It's okay to ask for help, Hunter!"
    k "We’re all your friends here! Even the scoutmasters!"

    hide hunter_camp
    hide hunter surprised3
    show hunter2_camp at right2
    show hunter2 shy5 at right2
    voice audio.hunter_v_sad1
    hu "Ah..."
    hu "It’s just… I find it too hard to approach anyone…"

    show keitaro surprised2 at left2
    voice audio.keitaro_v_but1
    k "But you’re doing so great around us! With Hiro, Natsumi, Yoichi, even me!"

    hide hunter2_camp
    hide hunter2 shy5
    show hunter_camp at right2
    show hunter surprised1 at right2
    voice audio.hunter_v_really1
    hu "R-Really..?"
    hu "You think they're my friends too...?"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_agree2
    k "Of course! We're all your friends!"

    hide hunter_camp
    hide hunter surprised1
    show hunter2_camp at right2
    show hunter2 laugh1 at right2
    voice audio.hunter_v_laugh1
    hu "Haha..."

    show keitaro compassion1 at left2
    k "{i}(Wow. Hunter looks really happy.){/i}"
    k "{i}(I guess he really wants to make friends with everyone here; just like me.){/i}"

    show keitaro normal1 at left2
    voice audio.keitaro_v_conjunction1a
    k "Anyway, Hunter! You must be hungry too, right?"

    show hunter2 awkward1 at right2
    voice audio.hunter_v_doubt1
    hu "K-Kind of..."

    show keitaro talking1 at left2
    voice audio.keitaro_v_idea1
    k "Okay! I'll get you some marshmallows! Would you like that?"

    hide hunter2_camp
    hide hunter2 awkward1
    show hunter_camp at right2
    show hunter surprised1 at right2
    voice audio.hunter_v_surprised1
    hu "Oh, I would love that, Keitaro! Thank you!"

    show hunter smile3 at right2
    hu "I think I can handle things from here. I'll just put our things inside the tent."

    show keitaro smile1 at left2
    voice audio.keitaro_v_goodbye1
    k "Alright! I'll just get you some yummy marshmallows, okay?"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_fieldscampfirenight with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound bonfire loop

    show keitaro_camp_camera at center
    show keitaro confused1 at center
    voice audio.keitaro_v_letssee1
    k "Okay, let's see..."
    k "Where do they store those marshmallows?"


    show keitaro surprised1 at center

    voice audio.keitaro_v_oh3
    k "Oh! Here we go!"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    k "I guess I'll just take one and..."

    show taiga_camp at right
    show taiga angry2 at right

    voice audio.taiga_v_angry1a
    t "And who said you could take those without my permission?!" with vpunch


    show keitaro worry2 at center
    voice audio.keitaro_v_worry2a
    k "Oh no..."

    show keitaro_camp_camera at p6_2
    show keitaro worry2 at p6_2
    show taiga_camp at p6_5
    show taiga angry1 at p6_5
    with MoveTransition(0.3)

    show lee_camp at p6_4
    show lee normal4 at p6_4
    show eduard_camp at p6_6
    show eduard angry2 at p6_6
    with dissolve

    play music foolish_trio loop
    voice audio.eduard_v_rage2
    e "HOW DARE YOU STEAL FROM TAIGA!"

    show eduard surprised1 at p6_6
    voice audio.eduard_v_omg1
    e "You’re not just a fake idiot, but a thief as well!"

    show eduard angry4 at p6_6
    voice audio.eduard_v_annoyed2
    e "Ugh! Just looking at you gets me so irritated!"

    show lee tired4 at p6_4
    voice audio.lee_v_agree2a
    l "Such avaricious behavior will not be tolerated!"

    show lee angry2 at p6_4
    voice audio.lee_v_teasing1
    l "You should be ashamed of yourself!"

    show natsumi_camp at p6_1
    show natsumi angry1 at p6_1
    with dissolve

    voice audio.natsumi_v_worry1a
    n "What's going on here?"

    show eduard annoyed1 at p6_6
    voice audio.eduard_v_question3
    e "This little runt here is stealing marshmallows from Taiga!"

    voice audio.lee_v_agree1a
    l "It’s true! We witnessed the whole thing! We caught him right in the act!"

    show taiga angry3 at p6_5
    show eduard annoyed2 at p6_6
    show lee angry1 at p6_4
    voice audio.taiga_v_worry2d
    t "This bag of marshmallows was closest to my tent! Who else could it have belonged to?!"

    $ working = False
    $ shuffle_menu()
    menu:
        t "This bag of marshmallows was closest to my tent! Who else could it have belonged to?!{fast}"
        "Finders keepers, Taiga!":
            $ working = True
            show keitaro angry4 at p6_2
            voice audio.keitaro_v_taiga5
            k "Finders keepers, Taiga!"

            show taiga annoyed2 at p6_5
            voice audio.taiga_v_wtf3
            t "What the fuck did you say to me?!"
        "Here, you can have it back.":
            $ working = True
            $ score_taiga += 5
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at p6_2
            show keitaro2 shy1 at p6_2
            voice audio.keitaro_v_ofcourse1
            k "Here, you can have it back."

            show taiga awkward2 at p6_5
            t "...!"

            show taiga panic4 at p6_5
            voice audio.taiga_v_heh2
            t "Ha! So you did steal this from me?"

            show keitaro2 shy3 at p6_2
            voice audio.keitaro_v_disagree2
            k "No, Taiga! I really didn't know it was yours! That's why I'm returning it to you now...!"
        "This is not yours either.":
            $ working = True
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at p6_2
            show keitaro2 worry3 at p6_2
            voice audio.keitaro_v_taiga6
            k "This isn't yours either, Taiga."

            hide keitaro2_camp_camera
            hide keitaro2 worry3
            show keitaro_camp_camera at p6_2
            show keitaro angry1 at p6_2
            k "Just because it’s near your tent doesn’t make it yours!"
        "I didn't know it was yours, I swear!":
            $ working = True
            hide keitaro_camp_camera
            hide keitaro worry2
            show keitaro2_camp_camera at p6_2
            show keitaro2 panic1 at p6_2
            voice audio.keitaro_v_denial1
            k "I didn't know it was yours, I swear!"

            show taiga angry3 at p6_5
            voice audio.taiga_v_unsure1
            t "Lies! You're a liar and a thief!"

            show keitaro2 sad1 at p6_2
            voice audio.keitaro_v_scared1
            k "I... I'm not..."


    hide keitaro_camp_camera
    hide keitaro angry1
    hide keitaro angry4

    show keitaro2_camp_camera at p6_2
    show keitaro2 sad1 at p6_2
    show lee_camp at p6_4
    show lee angry1 at p6_4
    show taiga_camp at p6_5
    show taiga annoyed3 at p6_5
    show eduard_camp at p6_6
    show eduard annoyed2 at p6_6
    show natsumi_camp at p6_1
    show natsumi angry1 at p6_1
    voice audio.taiga_v_insult2a
    t "You really want to pick a fight with me, eh?!"

    voice audio.keitaro_v_denial4
    k "N-No..! I don't!"

    show natsumi angry4 at p6_1
    voice audio.natsumi_v_taiga1
    n "Seriously, Taiga? Over a bag of marshmallows?"

    show natsumi angry5 at p6_1
    n "We can just get you a new bag from the stash."

    show natsumi angry1 at p6_1
    show taiga angry2 at p6_5
    voice audio.taiga_v_disagree1
    t "Shut up! Why the hell do all of you always give this dork special treatment?"

    show taiga panic6 at p6_5
    voice audio.taiga_v_unimpressed2a
    t "What good has he done for you anyway? He’s been here for like a day and everyone is going gaga for him!"

    show keitaro2 awkward2 at p6_2
    voice audio.taiga_v_youdontunderstand1
    t "He doesn't even know how to set up a fire, he secretly brought his own dinner, and he even took over someone else's task!"
    k "{i}(W-Wait... How did he know all of that?){/i}"

    show eduard surprised2 at p6_6
    show lee awkward2 at p6_4
    show taiga surprised4 at p6_5
    show natsumi surprised1 at p6_1

    show yuri_camp_cap at p6_3
    show yuri angry6 at p6_3
    with dissolve

    voice audio.yuri_v_taiga1
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    yu "Here, Taiga. I got you a fresh bag of marshmallows."

    show yuri angry5 at p6_3
    yu "Mr. Nagame didn’t mean to take that bag from you, okay?"

    show yuri talking5 at p6_3
    voice audio.yuri_v_goodbye2a
    yu "So, run along now, Mr. Akatora, Mr. Fitzpatrick and Mr. Kurosawa."

    show taiga angry6 at p6_5
    voice audio.taiga_v_youreallthesame2
    t "Tsk. You're all the same. Come on, guys."

    show taiga pain3 at p6_5
    voice audio.taiga_v_insult1a
    t "This camp is complete bullshit!"

    hide taiga_camp
    hide taiga pain3
    hide lee_camp
    hide eduard_camp
    hide eduard surprised2
    hide lee awkward2
    with dissolve

    play music summer_beetle_slow loop

    show keitaro2_camp_camera at center
    show keitaro2 awkward2 at center
    show natsumi_camp at right
    show natsumi surprised1 at right
    show yuri_camp_cap at left
    show yuri talking5 at left
    with MoveTransition(0.3)

    hide natsumi_camp
    hide natsumi surprised1
    show natsumi2_camp at right
    show natsumi2 sad2 at right
    voice audio.natsumi_v_compassion4
    n "Are you alright, Keitaro?"

    show keitaro2 sad3 at center
    voice audio.keitaro_v_sigh3
    k "If I hadn't touched Taiga's stuff, he wouldn't have gotten angry at me..."
    k "Now Taiga will hate me even more..."
    show keitaro2 sad5 at center
    k "I just want to be his friend..."

    show yuri talking4 at left
    show keitaro2 sad1 at center
    voice audio.yuri_v_keitaro1
    yu "Mr. Nagame, remember what I told you?"
    yu "Buddy Law number three!"

    show yuri thinking1 at left
    voice audio.yuri_v_thinking2
    yu "Now what was it again?"

    show keitaro2 shy1 at center
    voice audio.keitaro_v_thinking1
    k "A buddy always shows a bright smile on his face."

    show yuri grin1 at left
    voice audio.yuri_v_agree2a
    yu "Exactly!"

    show yuri talking5 at left
    voice audio.yuri_v_unimpressed1
    yu "If you really want to be friends with Taiga, you'll have to try harder."
    yu "You won't be able to earn that friendship if you give up and sulk."

    voice audio.natsumi_v_but3
    n "But Scoutmaster Yuri, Taiga’s acting unreasonable…"

    show keitaro2 sigh4 at center
    voice audio.keitaro_v_sigh1
    k "Ms. Yuri is right..."

    show natsumi2 surprised1 at right
    hide keitaro2_camp_camera
    hide keitaro2 sigh4
    show keitaro_camp_camera at center
    show keitaro excited1 at center
    voice audio.keitaro_v_confident1
    k "I just have to try again!"

    show yuri laugh1 at left
    voice audio.yuri_v_encourage1
    yu "That’s the spirit! Come on, let me see that bright smile, Keitaro!"

    hide natsumi2_camp
    hide natsumi2 surprised1
    show natsumi_camp at right
    show natsumi compassion2 at right
    hide keitaro_camp_camera
    hide keitaro excited1
    show keitaro2_camp_camera at center
    show keitaro2 compassion1 at center
    voice audio.keitaro_v_apology2
    k "I’m sorry for making you worry about me, Ms. Yuri and Natsumi!"

    show yuri talking4 at left
    voice audio.yuri_v_surprised1b
    yu "Oh! It’s alright. It’s just a little accident! It’s nobody’s fault!"

    voice audio.natsumi_v_happy1
    n "I'm just glad you're feeling better now."

    show yuri compassion2 at left
    voice audio.yuri_v_counsel3a
    yu "Now promise us you won't let it bother you too much, okay Keitaro?"

    hide keitaro2_camp_camera
    hide keitaro2 compassion1
    show keitaro_camp_camera at center
    show keitaro grin1 at center
    voice audio.keitaro_v_gratitude1
    k "Yes, Ms. Yuri! And thank you!"

    show yuri talking1 at left
    voice audio.yuri_v_conjunction1
    yu "Anyway, I think Yoshinori’s finished preparing our dinner! Let’s all gather up with everyone else~!"

    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}I may not understand why Taiga hates me so much right now…{/i}"
    k "{i}But it's not going to help if I worry about it either.{/i}"
    k "{i}I just have to do better next time!{/i}"
    k "{i}I want to be there for Taiga the same way my friends and the scoutmasters are here for me!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black
    $ renpy.pause (2.0, hard=True)

    scene bg_fieldscampfirenight with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_electric loop
    play bgsound bonfire loop
    show yuri_camp_cap at p7_1c
    show yuri normal1 at p7_1c
    show yoshinori_camp at p7_2c
    show yoshinori normal1 at p7_2c
    show hiro_camp at p7_3c
    show hiro normal1 at p7_3c
    show yoichi_camp at p7_4c
    show yoichi normal1 at p7_4c
    show natsumi_camp at p7_7c
    show natsumi normal1 at p7_7c
    show hunter_camp at p7_6c
    show hunter normal1 at p7_6c
    show keitaro_camp_camera at p7_5c
    show keitaro normal1 at p7_5c
    voice audio.yoshinori_v_assemble1
    yo "Alright! Is everybody here?"
    yo "We know all of you are hungry from today's activity!"

    show yoshinori laugh1 at p7_2c
    voice audio.yoshinori_v_laugh1
    yo "So, who's up for roasted marshmallows?!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p7_7c
    show natsumi2 confused1 at p7_7c
    voice audio.natsumi_v_question1
    n "A-Again?"

    show yoshinori laugh1 at p7_2c
    voice audio.yoshinori_v_agree2a
    yo "Yes! Just like always!"

    show hiro amazed2 at p7_3c
    voice audio.hiro_v_yoshinori1
    hi "Scoutmaster Yoshi! I brought plenty of graham crackers and chocolates! How about we make s’mores?"

    play sound bagdrop
    hi "{i}*opens his bag and drops all of its contents on the ground*{/i}" with vpunch

    voice audio.yoshinori_v_surprised1a
    show yoshinori surprised1 at p7_2c
    yo "Whoa!"

    show keitaro surprised2 at p7_5c
    voice audio.keitaro_v_hiro6
    k "H-Hiro? Where did you get all that?!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p7_6c
    show hunter2 talking2 at p7_6c
    voice audio.hunter_v_conjunction2a
    hu "I saw him packing nothing but food yesterday."

    show hiro grin1 at p7_3c
    voice audio.hiro_v_agree2e
    hi "Yup! I filled my bag with it! This will be more than enough for everyone for sure!"

    show yuri smile1 at p7_1c
    voice audio.yuri_v_impressed1
    yu "Oooh~ I love s'mores!"

    hide yoshinori_camp
    hide yoshinori surprised1
    show yoshinori2_camp at p7_2c
    show yoshinori2 talking1 at p7_2c
    voice audio.yoshinori_v_happy1
    yo "Looks like we’re gonna have an improved version of a campfire treat for tonight, thanks to Hiro!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at p7_2c
    show yoshinori relief1 at p7_2c
    show yoshinori_sweat1 at p7_2c
    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p7_4c
    show yoichi2 angry3 at p7_4c
    voice audio.yoichi_v_apology3
    yi "It was your fault that our dinner was boring to begin with!"
    yi "I wouldn’t call that bunch of sugar balls dinner!"

    show yoshinori awkward2 at p7_2c
    voice audio.yoshinori_v_impressed2
    yo "In any case, this was very resourceful of you, Hiro! Good job!"

    hide yoshinori_camp
    hide yoshinori awkward2
    hide yoshinori_sweat2
    show yoshinori2_camp at p7_2c
    show yoshinori2 laugh1 at p7_2c
    voice audio.yoshinori_v_laugh3
    yo "Everyone, please enjoy the dinner!"

    hide yoshinori2_camp
    hide yoshinori2 laugh1
    hide yuri_camp_cap
    hide yuri smile1
    with dissolve

    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show yoichi2_camp at p5_2
    show yoichi2 angry3 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro normal1 at p5_3
    show hunter2_camp at p5_4
    show hunter2 talking2 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 confused1 at p5_5
    with MoveTransition(0.3)

    hide hunter2_camp
    hide hunter2 talking2
    show hunter_camp at p5_4
    show hunter normal1 at p5_4
    hide yoichi2_camp
    hide yoichi2 angry3
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show hiro laugh1 at p5_1
    voice audio.hiro_v_celebrate1
    hi "Alright! Let's start roasting!"

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at p5_5
    show natsumi2 thinking2 at p5_5
    voice audio.natsumi_v_unsure1
    n "Is this going to be any different from the roasted marshmallows we used to have last summer camp?"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p5_4
    show hunter2 thinking2 at p5_4
    voice audio.hunter_v_thinking4
    hu "We’re going to spread melted chocolate on a cracker and then stuff the roasted mallows between two crackers…"

    show hiro surprised3 at p5_1
    voice audio.hiro_v_amazed4
    hi "Whoa, Hunter! You cook too?"

    show hunter2 compassion1 at p5_4
    voice audio.hunter_v_i1
    hu "N-No... I just read it from a recipe book once..."

    show hunter2 sigh1 at p5_4
    hu "I haven't actually tried eating one..."

    show yoichi tired3 at p5_2
    voice audio.yoichi_v_argh1
    yi "GAH! Enough with the chitchat! I'm starving!"

    hide hiro_camp
    hide hiro surprised3
    show hiro2_camp at p5_1
    show hiro2 tired2 at p5_1
    voice audio.hiro_v_yoichi1
    hi "Geez, Wolfboy! You’re acting like an animal again."

    show yoichi pain1 at p5_2
    voice audio.yoichi_v_argh4
    yi "Go make one for me right now, Torch-head, or I’ll start using your hair to roast marshmallows myself!"

    show hiro2 annoyed4 at p5_1
    voice audio.hiro_v_annoyed2
    hi "Ugh! Are you really this cranky when you’re hungry?!"

    show keitaro laugh1 at p5_3
    voice audio.keitaro_v_laugh6
    k "Here, Natsumi, Hunter. I’ve finished making some for each of you since this is your first time having s’mores."

    hide natsumi2_camp
    hide natsumi2 thinking2
    show natsumi_camp at p5_5
    show natsumi talking1 at p5_5
    voice audio.natsumi_v_gratitude2
    n "Ah! Thank you, Keitaro!"

    hide hunter2_camp
    hide hunter2 sigh1
    show hunter_camp at p5_4
    show hunter pain2 at p5_4
    voice audio.hunter_v_pain3
    hu "Mnn. It's hot!"

    show keitaro laugh2 at p5_3
    voice audio.keitaro_v_laugh7
    k "Haha! Slow down, Hunter!"

    show natsumi relief2 at p5_5
    show keitaro compassion1 at p5_3
    n "Mmm~"

    show hunter smile2 at p5_4
    voice audio.hunter_v_laugh2
    hu "It's yummy."

    show natsumi amazed1 at p5_5
    voice audio.natsumi_v_hiro1
    show hiro2 normal1 at p5_1
    n "I've got to hand it to you, Hiro. These are delicious!"

    hide yoichi_camp
    hide yoichi pain1
    show yoichi2_camp at p5_2
    show yoichi2 sniff1 at p5_2
    voice audio.yoichi_v_apology4
    yi "Hmph! I guess it's not that bad."

    show hunter sad3 at p5_4
    show keitaro awkward1 at p5_3
    voice audio.hunter_v_keitaro2
    hu "Keitaro? You're not eating. Is something wrong?"

    hide natsumi_camp
    hide natsumi amazed1
    show natsumi2_camp at p5_5
    show natsumi2 sad1 at p5_5
    voice audio.natsumi_v_keitaroalright1
    n "Are you still thinking about what happened with Taiga?"

    hide hiro2_camp
    hide hiro2 annoyed4
    show hiro_camp at p5_1
    show hiro panic1 at p5_1
    voice audio.hiro_v_panic1
    hi "Huh? What happened?! Did that Taiga say something mean to you again, Keitaro?"

    show keitaro_sweat1 at p5_3
    show keitaro worry2 at p5_3
    voice audio.keitaro_v_denial4
    k "N-No! It was just a little misundertanding!"

    show natsumi2 sigh2 at p5_5
    voice audio.natsumi_v_unsure2
    n "Taiga wasn’t always like that… He’s quite different today than who he was last summer camp."
    n "But he’s been acting really weird ever since you two joined camp.."

    show hiro angry4 at p5_1
    voice audio.hiro_v_annoyed2
    hi "Ugh. What's his problem then?!"

    show keitaro worry1 at p5_3
    hide keitaro_sweat1
    voice audio.keitaro_v_worry1c
    k "Calm down, Hiro. I’m sure Taiga doesn’t mean any of it."

    show hiro pout2 at p5_1
    voice audio.hiro_v_hmph2
    hi "What did he say to you?"

    hide keitaro_camp_camera
    hide keitaro worry1
    show keitaro2_camp_camera at p5_3
    show keitaro2 worry1 at p5_3
    voice audio.keitaro_v_thinking1
    k "I accidentally picked up his marshmallow bag, and he thought I was stealing it from him…"
    k "I swear, I didn't know... I was just trying to get one-"

    hide yoichi2_camp
    hide yoichi2 sniff1
    show yoichi_camp at p5_2
    show yoichi angry5 at p5_2
    voice audio.yoichi_v_annoyed1
    yi "Tsk! Come on! If you wanted marshmallows so much, you could've just told me!"

    voice audio.yoichi_v_keitaro2
    yi "Here!"

    scene bg_fieldscampfirenight
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    show cg_fade at truecenter
    show fx_yoichi at fx_pos with Dissolve(0.25)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    voice audio.keitaro_v_oh3
    k "O-Oh!"
    voice audio.keitaro_v_yoichi5
    k "W-Where did you get this, Yoichi?"

    voice audio.yoichi_v_ignored1
    yi "It doesn’t matter where I got it, alright?"

    hide cg_fade
    hide fx_yoichi
    with dissolve

    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show yoichi2_camp at p5_2
    show yoichi2 awkward2 at p5_2
    show keitaro2_camp_camera at p5_3
    show keitaro2 compassion1 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show natsumi2_camp at p5_5
    show natsumi2 normal2 at p5_5
    voice audio.yoichi_v_rush3
    yi "Just take the damn bag already!"

    $ working = False
    $ shuffle_menu()
    menu:
        yi "Just take the damn bag already!{fast}"
        "I’ll take it.":
            $ working = True
            $ score_yoichi +=1
            hide keitaro2_camp_camera
            hide keitaro2 compassion1
            show keitaro_camp_camera at p5_3
            show keitaro pain2 at p5_3
            voice audio.keitaro_v_okay1
            k "Okay! Okay! I'll take it!"

            hide yoichi2_camp
            hide yoichi2 awkward2
            show yoichi_camp at p5_2
            show yoichi confident3 at p5_2
            voice audio.yoichi_v_hah1
            yi "Hah! You better take it!"

            hide keitaro_camp_camera
            hide keitaro pain2
            show keitaro2_camp_camera at p5_3
            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_gratitude1
            k "I appreciate the thought, Yoichi!"

            hide yoichi_camp
            hide yoichi confident3
            show yoichi2_camp at p5_2
            show yoichi2 awkward2 at p5_2
            voice audio.yoichi_v_insult1
            yi "I-It's nothing, stupid!"
        "Isn't this...?":
            $ working = True
            show keitaro2 laugh2 at p5_3
            voice audio.keitaro_v_thinking1
            k "Isn't this... the same bag Ms. Yuri gave to-"

            hide yoichi2_camp
            hide yoichi2 awkward2
            show yoichi_camp at p5_2
            show yoichi annoyed3 at p5_2
            voice audio.yoichi_v_what1
            yi "So what?! Sounds like you don't want it!"
            show yoichi angry6 at p5_2
            voice audio.yoichi_v_agree3a
            yi "Fine! Give it back!"

            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_denial4
            k "No, no! I’ll keep this! I appreciate the thought!"
        "These marshmallows weren’t for me.":
            $ working = True
            $ score_yoichi -=1
            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_yoichi4
            k "Thank you, Yoichi..."

            show keitaro2 awkward1 at p5_3
            voice audio.keitaro_v_but1
            k "But these marshmallows aren’t actually for me. "
            k "I was just trying to get some for Hunter since he was hungry…"

            hide yoichi2_camp
            hide yoichi2 awkward2
            show yoichi_camp at p5_2
            show yoichi angry6 at p5_2
            voice audio.yoichi_v_agree3a
            yi "Fine! If you don’t want ‘em, just give ‘em back to me!"

            hide yoichi_camp
            hide yoichi angry6
            show yoichi2_camp at p5_2
            show yoichi2 angry2 at p5_2
            voice audio.yoichi_v_apology3
            yi "I just wasted my time! HMPH!"

            show keitaro2 compassion3 at p5_3
            voice audio.keitaro_v_denial4
            k "No, no! I’ll keep them! I appreciate the thought!"
        "That's really thoughtful of you!":
            $ working = True
            $ score_yoichi +=2
            hide keitaro2_camp_camera
            hide keitaro2 compassion1
            show keitaro_camp_camera at p5_3
            show keitaro laugh2 at p5_3
            voice audio.keitaro_v_aww1
            k "That's so thoughtful of you! Thank you, Yoichi!"
            k "You're really a nice person after all, Yoichi!"

            hide yoichi2_camp
            hide yoichi2 awkward2
            show yoichi_camp at p5_2
            show yoichi panic1 at p5_2
            voice audio.yoichi_v_whatusay2
            yi "H-Hey! D-Don't go all softy-softy on me! It doesn't mean anything!"

            show natsumi2 confused1 at p5_5
            voice audio.natsumi_v_question1
            n "S-Softy-softy?"

            show yoichi pain1 at p5_2
            voice audio.yoichi_v_rage2
            yi "Shut up!!!"
            voice audio.yoichi_v_insult3
            yi "You're all stupid!"

    hide yoichi_camp
    hide keitaro2_camp_camera
    hide keitaro2 compassion3
    hide yoichi angry6
    hide yoichi pain1
    hide natsumi2_camp
    show hiro_camp at p5_1
    show hiro normal1 at p5_1
    show yoichi2_camp at p5_2
    show yoichi2 awkward1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show natsumi_camp at p5_5
    show natsumi normal1 at p5_5
    voice audio.hiro_v_impressed1
    hi "Nice timing, Wolfboy! We can roast a few extra marshmallows, thanks to you!"

    hide yoichi2_camp
    hide yoichi2 awkward1
    show yoichi_camp at p5_2
    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey2
    yi "H-Hey!! That's not for you!!"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p5_3
    show keitaro2 compassion2 at p5_3
    voice audio.keitaro_v_compassion10
    k "It's alright, Yoichi! We can all share it!"

    scene cg black with fade
    k "{i}This has been a new experience for me.{/i}"
    k "{i}Eating and joking around with friends over a warm campfire.{/i}"
    k "{i}Even though I was so full from having two dinners in one night.{/i}"
    k "{i}I completely forgot about how upset I was earlier thanks to everyone's company.{/i}"
    k "{i}I'm really glad to have all these friends around me!{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)
    k "{i}Eventually, Scoutmaster Yoshi wrapped things up and told us all to prepare for bed.{/i}"
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_fieldscampfirenight with fade
    $ time = timeline_timenight
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play music time_to_get_some_rest loop
    play bgsound bonfire loop
    play bgsound2 night loop
    show hiro_camp at p5_1
    show hiro tired2 at p5_1
    show yoichi_camp at p5_2
    show yoichi normal1 at p5_2
    show keitaro_camp_camera at p5_3
    show keitaro normal1 at p5_3
    show hunter_camp at p5_4
    show hunter smile1 at p5_4
    show natsumi_camp at p5_5
    show natsumi normal1 at p5_5
    voice audio.hiro_v_pain2
    hi "Ouch… My tummy’s hurting again."

    show natsumi compassion1 at p5_5
    voice audio.natsumi_v_worry2c
    n "You kept stuffing marshmallows in your mouth. I couldn’t believe how much you could fit in there."

    show hunter smile2 at p5_4
    voice audio.hunter_v_laugh1
    hu "Haha. Hiro looked like a hamster."

    show yoichi confident2 at p5_2
    voice audio.yoichi_v_hehe1
    yi "Hehehe... More like a fireball."

    show hiro tired1 at p5_1
    voice audio.hiro_v_ugh2
    hi "Ugh… I don’t have enough energy to respond to any of that."
    hide hiro_camp
    hide hiro tired1
    show hiro2_camp at p5_1
    show hiro2 sigh1 at p5_1
    voice audio.hiro_v_sigh1
    hi "I just wanna head to bed…"

    show hunter smile3 at p5_4
    voice audio.hunter_v_hiro3
    hu "Our tent's ready, Hiro. Come with me."

    hide hiro2_camp
    hide hiro2 sigh1
    hide hunter_camp
    hide hunter smile3
    with dissolve

    show yoichi_camp at left
    show yoichi normal1 at left
    show keitaro_camp_camera at center
    show keitaro normal1 at center
    show natsumi_camp at right
    show natsumi normal2 at right
    with MoveTransition(0.3)

    voice audio.natsumi_v_unwell1
    n "Shall we go to sleep as well?"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at left
    show yoichi2 confused1 at left
    voice audio.yoichi_v_confused1
    yi "Eh...? We're all sleeping together?"

    show natsumi talking1 at right
    voice audio.natsumi_v_yeah1
    n "Yeah, Yoichi. Just like how we sleep together in the cabin."

    voice audio.yoichi_v_ignored2
    yi "I mean... in one bed?"

    show natsumi laugh1 at right
    voice audio.natsumi_v_isntitgreat1
    n "Yeah! Isn’t it great?"

    show yoichi2 thinking1 at left
    voice audio.yoichi_v_whatever3
    yi "Know what? Nevermind."

    hide yoichi2_camp
    hide yoichi2 thinking1
    with dissolve

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at right
    show natsumi2 confused2 at right
    voice audio.natsumi_v_keitaro2
    n "How about you, Keitaro?"

    show keitaro compassion1 at center
    voice audio.keitaro_v_thinking1
    k "Is it okay if I stay out here for a while? I want to enjoy the fresh night air."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at right
    show natsumi smile1 at right
    voice audio.natsumi_v_agree4a
    n "Ah, of course! If you don’t mind, I’ll go ahead then."

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Sure, Natsumi."

    voice audio.natsumi_v_goodbye1
    n "Don't stay out too late! You don't want to catch a cold!"

    hide natsumi_camp
    hide natsumi smile1
    with dissolve

    show keitaro relief1 at center
    $ renpy.pause (1.0, hard=True)
    voice audio.keitaro_v_satisfied4
    k "Mmmm... Ahh!"

    show keitaro relief2 at center
    k "..."

    show keitaro_camp_camera at right2
    show keitaro relief2 at right2
    with MoveTransition(0.3)

    show yoshinori_camp at left2
    show yoshinori normal1 at left2
    with dissolve

    voice audio.yoshinori_v_keitaro2
    yo "Keitaro! Aren’t you tired yet?"

    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "Oh. I was just getting some fresh air, sir."

    show yoshinori smile1 at left2
    voice audio.yoshinori_v_isee1
    yo "Ah, I see."

    hide yoshinori_camp
    hide yoshinori smile1
    show yoshinori2_camp at left2
    show yoshinori2 worry1 at left2
    voice audio.yoshinori_v_sympathy1
    yo "Yuri told me about what happened earlier with you and Taiga. I apologize on his behalf."

    hide keitaro_camp_camera
    hide keitaro surprised1
    show keitaro2_camp_camera at right2
    show keitaro2 talking2 at right2
    voice audio.keitaro_v_oh1
    k "Oh."

    show yoshinori2 sigh1 at left2
    voice audio.yoshinori_v_apology1
    yo "I hope you don’t get upset over the things Taiga has said to you."

    show keitaro2 compassion2 at right2
    voice audio.keitaro_v_dontworry1
    k "Don't worry, Scoutmaster Yoshi! I won't!"

    hide keitaro2_camp_camera
    hide keitaro2 compassion2
    show keitaro_camp_camera at right2
    show keitaro grin1 at right2
    k "Besides, I'm already surrounded by wonderful people!"

    hide yoshinori2_camp
    hide yoshinori2 sigh2
    show yoshinori_camp at left2
    show yoshinori grin1 at left2
    voice audio.yoshinori_v_encourage3
    yo "That's the spirit!"

    show yoshinori laugh1 at left2
    voice audio.yoshinori_v_laugh1
    yo "I’m amazed by how positive you can be!"
    yo "You're really something else, Keitaro!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh7
    k "T-Thank you, Scoutmaster Yoshi!"

    show yoshinori normal1 at left2
    voice audio.yoshinori_v_conjunction7a
    yo "Anyway, you should head over to your tent and sleep as well. It’s getting pretty late."

    show keitaro normal1 at right2
    voice audio.keitaro_v_okay1
    k "A-Ah, yes! Good night, Scoutmaster Yoshi!"

    hide keitaro_camp_camera
    hide keitaro normal1
    with dissolve

    $ renpy.music.stop(channel='music', fadeout = 3.0)

    show yoshinori_camp at center
    show yoshinori talking3 at center
    with MoveTransition(0.3)

    voice audio.yoshinori_v_sigh1
    yo "Ah... Youth."

    play sound phone
    $ renpy.pause (1.0, hard=True)
    show yoshinori surprised1 at center
    voice audio.yoshinori_v_surprised1a
    yo "Oh. Who could be calling at this time of the night?"

    voice audio.phonebutton
    show yoshinori talking1 at center
    yo "Hello?"

    show yoshinori surprised1
    voice audio.yoshinori_v_goro1
    yo "Oh, sir!"

    show yoshinori sad3
    voice audio.yoshinori_v_isee1
    yo "Yes... I see..."

    scene cg black with fade
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.music.stop(channel='audio', fadeout = 3.0)
    k "{i}When I entered our tent, everyone was already asleep.{/i}"
    k "{i}They all looked so peaceful.{/i}"
    k "{i}I just quietly helped myself to bed.{/i}"
    scene cg_black
    play sound sleeping_time
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_night_to_day()

    jump day4
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
