label day16_hunter:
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
    voice audio.keitaro_v_yawn1a
    k "*yawn* What time is it? The sun looks like it’s already out…"

    hide keitaro2_sleep
    hide keitaro2 tired2
    show keitaro_sleep at center
    show keitaro surprised1 at center
    voice audio.keitaro_v_surprised6
    k "Oh! It’s already 9 o’clock! I must have slept in!"

    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    with move

    show hunter2_sleep at right2
    show hunter2 tired1 at right2
    with dissolve

    voice audio.hunter_v_mnn1a
    hu "Mnnn… Keitaro?"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_greeting5a
    k "Oh, good morning, Hunter!"
    k "Looks like we stayed up all night writing in the journal."

    show keitaro thinking2 at left2
    voice audio.keitaro_v_thinking5a
    k "And yesterday left us exhausted too."

    show hunter2 tired2 at right2
    voice audio.hunter_v_yawn1a3
    hu "*yawn* Yeah I guess so… It’s pretty quiet, though… Where is everyone?"

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking2
    k "I’m not too sure! It looks like we’re the last two to wake up… Even Yoichi is gone this morning!"

    hide hunter2_sleep
    hide hunter2 tired2
    show hunter_sleep at right2
    show hunter surprised3 at right2
    voice audio.hunter_v_confused3
    hu "Wow, that’s a surprise. I would’ve guessed Yoichi was still asleep."

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_unsure3
    k "Hmm… maybe they went out to get some breakfast? It’s about that time already."

    hide hunter_sleep
    hide hunter sirprised3
    show hunter2_sleep at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking4
    hu "It’s a bit strange that they didn’t call us, though… usually they wake everyone up before we start eating."

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_rush1
    k "Why don’t we head outside and see for ourselves?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "But first, let’s get changed into our swimwear!"

    hide hunter2_sleep
    hide hunter2 thinking1
    show hunter_sleep at right2
    show hunter smile1 at right2
    voice audio.hunter_v_agree3a1
    hu "Alright, Keitaro. That sounds good to me."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    scene bg_beach_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at left2
    show keitaro relief4 at left2
    show hunter_swim at right2
    show hunter smile1 at right2
    voice audio.keitaro_v_relief4
    k "Ahh, it feels really nice out here today… The beach is such a great place to wake up in!"

    show hunter talking2 at right2
    voice audio.hunter_v_agree4c2
    hu "Yeah, it really is. I never knew that the ocean breeze would feel so calming in the morning! "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Hehe, I still can’t believe this is your first time going to the beach, Hunter."
    k "I always used to love going to the beach with my family when I was little."

    hide hunter_swim
    hide hunter talking2
    show hunter2_swim at right2
    show hunter2 talking2 at right2
    voice audio.hunter_v_conjunction4b1
    hu "Well, I’ve never really had the chance to go out to places like this. I’ve been missing out on so much."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "It’s a good thing your parents sent you here for the summer at least. Or else I wouldn’t have met you."

    hide hunter2_swim
    hide hunter2 talking2
    show hunter_swim at right2
    show hunter smile1 at right2
    voice audio.hunter_v_agree1b
    hu "You’re right, Keitaro. And I've got a lot of other friends now thanks to them too."

    show hunter shy2 at right2
    hu "It's just that… my parents are always so occupied with work… And even if they weren't busy, I know they wouldn't take me to a beach."

    hide keitaro_swim
    hide keitaro smile2
    show keitaro2_swim at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_doubt1
    k "Really? Haven't you ever gone on a vacation with them, Hunter?"

    show hunter talking2 at right2
    voice audio.hunter_v_well1
    hu "Well, I have… It’s just, the outdoors has never been their top pick."
    hu "The most they’ve taken me to are convention centers or museums. Places where they can take me and do business at the same time.."

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh… I see…"

    show hunter smile2 at right2
    voice audio.hunter_v_laugh2
    hu "Back then, I only read about going out into nature, camping and spending time with friends. And getting to do all these things now... it makes me really happy."

    voice audio.keitaro_v_aww1
    k "Aww… I’m glad you’re enjoying your first trip to the beach, Hunter."

    show hunter smile1 at right2
    voice audio.hunter_v_conjunction2c
    hu "Yeah… It’s actually really nice feeling the warm sand between my toes."

    show keitaro2_swim at left
    show keitaro2 compassion3 at left
    show hunter_swim at center
    show hunter smile1 at center
    with move

    show yuri_swim at right
    show yuri talking1 at right
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Good morning, you two~!"

    hide keitaro2_swim
    hide keitaro2 compassion3
    show keitaro_swim at left
    show keitaro talking2 at left
    voice audio.keitaro_v_greeting1
    k "Oh! Hello, Ms. Yuri!"

    show hunter talking1 at center
    voice audio.hunter_v_greeting2
    hu "Good morning."

    show yuri talking3 at right
    voice audio.yuri_v_thinking1
    yu "Looks like you two sleepyheads are the last to get up. "

    show keitaro thinking2 at left
    voice audio.keitaro_v_well2
    k "W-Well, Hunter and I just spent all night—"

    hide yuri_swim
    hide yuri talking3
    show yuri2_swim at right
    show yuri2 fangirl9 at right
    voice audio.yuri_v_surprised1a
    yu "MAKING OUT?!"

    show keitaro surprised1 at left
    voice audio.keitaro_v_denial4
    k "N-No… Writing in my journal…"

    show keitaro talking2 at left
    voice audio.keitaro_v_conjunction1a
    k "A-Anyway Ms. Yuri, do you know where everyone is this morning?"

    show hunter confused1 at center
    voice audio.hunter_v_doubt3
    hu "Did we miss out on today’s activity…?"

    hide yuri2_swim
    hide yuri2 fangirl9
    show yuri_swim at right
    show yuri surprised1 at right
    voice audio.yuri_v_surprised1b
    yu "Oh no~ Everyone is just doing their own business~ This day really is dedicated for all of you to just have fun! "

    show yuri smile1 at right
    yu "No activities, no strict schedule! Just go out there and enjoy!"

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, so that’s why nobody woke us up."

    show yuri laugh1 at right
    voice audio.yuri_v_laugh2a2
    yu "Hoho~ Well, your friends didn’t bother to wake you guys up because you two were hugging each other like you were glued together!"

    show keitaro surprised1 at left
    voice audio.keitaro_v_doubt1
    k "W-What? Really…?"

    show yuri talking2 at right
    voice audio.yuri_v_conjunction5a
    yu "Well, that’s what I wanted them to say."

    hide keitaro_swim
    hide keitaro surprised1
    show keitaro2_swim at left
    show keitaro2 compassion2 at left
    k "..."

    show yuri talking3 at right
    voice audio.yuri_v_conjunction2
    yu "Anyway! I was on my way to wake you two up for breakfast, but since you guys are already up..."

    show yuri talking1 at right
    voice audio.yuri_v_goodbye2a
    yu "Why don’t you two go ahead and have some? Some of your friends are already there and eating now."

    hide keitaro2_swim
    hide keitaro2 compassion2
    show keitaro_swim at left
    show keitaro talking1 at left
    voice audio.keitaro_v_gratitude2
    k "Ah, yes! Thank you, Ms. Yuri! We’ll go right away!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at left
    show keitaro talking1 at left
    show hunter_swim at center
    show hunter normal1 at center
    show natsumi_swim at p5_5
    show natsumi normal1 at p5_5
    voice audio.keitaro_v_greeting5a
    k "Good morning, Natsumi! "

    show natsumi talking4 at p5_5
    voice audio.natsumi_v_surprised1
    n "Ah! There you are Hunter and Keitaro! Come and join me for breakfast!"

    show natsumi_swim at right
    show natsumi talking4 at right
    with move

    n "Sir Aiden made some sausages and eggs. Perfect for starting another great day at the beach."

    show keitaro smile2 at left
    voice audio.keitaro_v_laugh4
    k "I’m glad we caught up to you, Natsumi! I thought we missed out on everything."

    show natsumi laugh1 at right
    voice audio.natsumi_v_laugh2
    n "Haha! Well, you two were sleeping so peacefully. I told Hiro and Yoichi to let you sleep in a little. I knew how tired you two must have been from yesterday’s hike."

    show hunter confused1 at center
    voice audio.hunter_v_confused3
    hu "Where are they now, though? Didn’t you eat with them, Natsumi?"

    show natsumi talking3 at right
    voice audio.natsumi_v_unsure2
    n "Well, you guys just missed them. They ran off as soon as they finished having breakfast. You know how those two always have to rush on every single thing with each other."
    n "I was a bit late too. I had to clean up some leftover trash from last night’s dinner so Sir Goro wouldn’t scold us once he woke up. "

    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh2
    k "Haha, Natsumi, you’re always so responsible."

    show natsumi laugh3 at right
    voice audio.natsumi_v_gratitude2
    n "Why thank you, Keitaro! "

    show hunter talking2 at center
    voice audio.hunter_v_natsumi2
    hu "Natsumi, you should give yourself a break from doing chores once in a while, though… The scoutmasters told us to have as much fun as we can, after all."

    show natsumi compassion2 at right
    voice audio.natsumi_v_unsure1d
    n "Well, I do have fun with chores! But I get what you mean, Hunter~"

    show natsumi thinking1 at right
    voice audio.natsumi_v_conjunction2
    n "In fact, I’m planning to swim all day today. It's why I’m really loading up on carbs right now!"

    show natsumi talking1 at right
    n "How about you two? With the kind of talents you have, I bet you guys are gonna do something creative while we’re here at the beach!"

    show keitaro excited1 at left
    voice audio.keitaro_v_oh3
    k "Oh, that’s right, Natsumi! I haven’t taken that many pictures since yesterday!"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree5a
    n "Looks like you have a plan for today, then!"

    show keitaro talking1 at left
    voice audio.keitaro_v_goodbye2
    k "I’ll go get my camera!! Be right back, guys!"

    show natsumi surprised2 at right
    voice audio.natsumi_v_keitaro9a
    n "A-Ah! Keitaro, wait! Your breakfast-"

    hide keitaro_swim
    hide keitaro talking1
    with dissolve

    show hunter_swim at left2
    show hunter smile1 at left2
    show natsumi_swim at right2
    show natsumi compassion5 at right2
    with move

    voice audio.natsumi_v_laugh5a
    n "Hahaha… He really gets excited when it comes to his hobby, huh?"

    voice audio.hunter_v_agree4c1
    hu "Yeah. It’s fun seeing Keitaro like that."

    show natsumi laugh3 at right2
    voice audio.natsumi_v_laugh2
    n "You’re pretty much the same way with your art, Hunter! Haha!"

    show hunter laugh1 at left2
    voice audio.hunter_v_laugh2
    hu "Haha! You’re right."

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway, I couldn't help but notice that you've worked past your issues from yesterday, Hunter!"
    n "I'm so glad to see you cheerful again! Your talk with Keitaro must have really helped!"

    show hunter compassion2 at left2
    voice audio.hunter_v_agree4d1
    hu "Ah, yeah, it did... He made me realize that I shouldn't be too hard on myself..."

    show hunter smile2 at left2
    voice audio.hunter_v_laugh3
    hu "You guys were right. I shouldn’t overthink the little slip-ups I make and start to acknowledge there are lots of other great things I can do instead."

    show natsumi compassion1 at right2
    voice audio.natsumi_v_aww1
    n "Aww, I'm so glad you've realized that Hunter! I feel like a proud big brother now!"

    show hunter smile1 at left2
    voice audio.hunter_v_conjunction2b
    hu "I'm also going to try and improve myself, too. I want to be as dependable as you guys are!"

    show natsumi grin1 at right2
    voice audio.natsumi_v_encourage1
    n "I'm sure you'll get there, Hunter! You just have to try your best, and take things one step at a time!"
    n "For now though, you should relax and enjoy yourself! We're on vacation after all~"

    show hunter smile2 at left2
    voice audio.hunter_v_agree2b
    hu "Yes, Natsumi! I will!"

    show hunter_swim at center
    show hunter smile2 at center
    show natsumi_swim at right
    show natsumi grin1 at right
    with move

    show keitaro_swim at left
    show keitaro talking1 at left
    show keitaro_camera1 at left
    with dissolve

    voice audio.keitaro_v_greeting2
    k "Hey, guys! I got my camera~! Did I miss anything?"

    show hunter smile1 at center
    voice audio.hunter_v_greeting2
    hu "Welcome back, Keitaro. Natsumi and I were just talking."

    hide natsumi_swim
    hide natsumi grin1
    show natsumi2_swim at right
    show natsumi2 confused1 at right
    voice audio.natsumi_v_keitaro2
    n "Are those pictures in your pocket, Keitaro? Looks like you already took a few shots on your way back here, huh?"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh2
    k "Haha, yeah! I had to make up for all the chances I missed to take some yesterday!"

    show hunter confused2 at center
    voice audio.hunter_v_thinking1
    hu "It looks like you’re carrying something else too, Keitaro."

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, this shovel and pail? I just thought that it would be fun to build some sandcastles before we swim! They'd look like one really cool thing I could take pictures of here!"

    show hunter laugh1 at center
    voice audio.hunter_v_surprised1
    hu "Oh, that sounds fun, Keitaro!"

    show keitaro talking1 at left
    voice audio.keitaro_v_agree2
    k "Yeah! Come on then, Hunter! Let’s go!"

    hide keitaro_swim
    hide keitaro_camera1
    hide keitaro talking1
    hide hunter_swim
    hide hunter laugh1
    with moveoutleft

    show natsumi2_swim at center
    show natsumi2 sigh1 at center
    with move

    voice audio.natsumi_v_sigh2
    n "And there they go… completely forgetting their breakfast."

    show natsumi2 compassion2 at center
    n "Oh well! Looks like there’s gonna be two more jumpy friends I’m gonna have to take care of!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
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
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show keitaro_swim at left2
    show keitaro_camera1 at left2
    show keitaro excited1 at left2
    show hunter_swim at right2
    show hunter excited1 at right2
    voice audio.keitaro_v_agree5d
    k "Alright~! This should be a perfect spot! "
    k "This is the first time you’ll be making a sandcastle, right Hunter?"

    voice audio.hunter_v_agree4e2
    hu "Yes, Keitaro! "

    show keitaro excited2 at left2
    voice audio.keitaro_v_happy2
    k "Great! This is my first time too, haha!"

    show hunter confused3 at right2
    voice audio.hunter_v_confused2
    hu "What?? I thought you told me you always went to the beach before?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, but I was playing in the water for most of the time, haha!"

    show hunter smile2 at right2
    voice audio.hunter_v_happy1a1
    hu "Well, I guess it’d be fun to try something new together like this then."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh2
    k "Haha, exactly! I can’t wait to take a picture of it when it’s done! It’s gonna be so cool!"

    hide hunter_swim
    hide hunter smile2
    show hunter2_swim at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "Hmm, if we want it to look cool, how about we build a really big and fancy one?"

    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed1
    k "That’d be awesome, Hunter! Let’s get started!"

    show cg_fade at truecenter
    show fx_hunter5_1 at fx_pos with dissolve

    voice audio.keitaro_v_thinking5a
    k "So, let’s start putting some sand in the bucket and work from there."

    voice audio.hunter_v_laugh2
    hu "Haha, that seems easy enough~ "

    show fx_hunter5_2 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_laugh4
    k "There we go~! That should be g-"

    play sound sand
    show fx_hunter5_3 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_sad3
    k "Whoops. It… fell…"

    voice audio.hunter_v_keitaro2
    hu "Keitaro, I think we need to add water to it first so it can hold its shape."

    voice audio.keitaro_v_oh3
    k "Oh, right! Why didn’t I think of that?"

    show fx_hunter5_4 at fx_pos with Dissolve(0.25)
    voice audio.hunter_v_laugh2
    hu "There~! That should be a good foundation."
    hu "But since we’re building a big castle, I think we’ll need a bigger base mound."

    voice audio.keitaro_v_agree5a
    k "I’ll mix some more sand then!"

    voice audio.hunter_v_agree2a
    hu "Sure! And after that, we can stack smaller mounds on top of each other! "

    show fx_hunter5_5 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_thinking2
    k "Like this, Hunter~? "

    voice audio.hunter_v_agree4b1
    hu "That’s perfect, Keitaro."

    voice audio.keitaro_v_laugh1
    k "Haha! It kinda looks like a birthday cake, huh?"

    voice audio.hunter_v_doubt2
    hu "I think we can start building the parts around it now."

    show fx_hunter5_6 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_unsure4a
    k "Are you sure this is your first time building a sandcastle, Hunter? You seem to know how to do this so well."

    voice audio.hunter_v_conjunction2a
    hu "Well, it’s kinda similar to sculpting with clay."

    voice audio.keitaro_v_laugh1
    k "Haha! I guess your talent for art is that versatile, huh?"

    voice audio.hunter_v_laugh2
    hu "It’s not much, really! Anyone can do this, I’m sure! "


    k "Really? I’ll go make that same shape over here at the other side, then~!"

    show fx_hunter5_7 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_laugh1
    k "Haha! I can already see where this is going!"

    voice audio.hunter_v_thinking2
    hu "It’s time to decorate it a little!"

    show fx_hunter5_8 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_impressed1
    k "Wow! That’s so cool, Hunter! It looks like an actual castle now!"

    voice audio.keitaro_v_surprised6
    k "H-How did you sculpt out all those doors and windows so perfectly?!"

    voice audio.hunter_v_surprised1
    hu "Oh! I just used my fingers to poke holes and refine the edges!"

    voice audio.keitaro_v_doubt2
    k "Seriously! You’re messing with me! You’ve made a sandcastle before, haven’t you, Hunter?"

    voice audio.hunter_v_disagree3
    hu "No! I really haven’t! Like I said, it’s just really similar to sculpting clay. "

    voice audio.hunter_v_conjunction1d3
    hu "Anyway! I wanna add one final touch!"

    show fx_hunter5_9 at fx_pos with Dissolve(0.25)
    voice audio.hunter_v_agree3e3
    hu "There we go!"

    voice audio.keitaro_v_amazed1
    k "Wahhh…. It looks so beautiful, Hunter! "

    voice audio.hunter_v_thinking2
    hu "If you want, you can add a tower or two, Keitaro."

    voice audio.keitaro_v_laugh2
    k "Haha, it’s alright! There’s no way I could sculpt a tower as perfect as yours, Hunter."
    k "I’m too scared to even touch it. It might crumble."


    k "I don’t want to destroy our kingdom."

    voice audio.hunter_v_laugh1
    hu "Haha, that sounds fun! Our own kingdom~"

    voice audio.keitaro_v_agree4b
    k "Yeah, just like a king and a queen~"

    voice audio.keitaro_v_oh3
    k "Oh! I think I know what else it needs!"

    show fx_hunter5_10 at fx_pos with Dissolve(0.25)
    voice audio.keitaro_v_laugh4
    k "There, some flags so everyone knows it’s our kingdom!"

    voice audio.hunter_v_laugh1
    hu "Haha! Keitaro, you’re funny!"

    voice audio.hunter_v_conjunction2a
    hu "I always do art by myself. Creating a piece like this with someone else is so much fun!"

    voice audio.keitaro_v_agree2
    k "Of course! It’s always great to do the things you love, but doing them with someone else is even more fun!"

    voice audio.keitaro_v_oh3
    k "Oh! Let me take a picture of our castle! I can’t wait to paste this in my journal!"

    voice audio.hunter_v_agree3a
    hu "Go ahead, Keitaro!"

    play sound camerashot
    hide fx_hunter5_1
    hide fx_hunter5_2
    hide fx_hunter5_3
    hide fx_hunter5_4
    hide fx_hunter5_5
    hide fx_hunter5_6
    hide fx_hunter5_7
    hide fx_hunter5_8
    hide fx_hunter5_9
    hide fx_hunter5_10
    hide cg_fade with flash

    show keitaro laugh2 at left2
    voice audio.keitaro_v_goodshot1
    k "Haha! What a great shot~"

    hide hunter2_swim
    hide hunter2 thinking1
    show hunter_swim at right2
    show hunter amazed2 at right2
    voice audio.hunter_v_amazed1
    hu "It looks a lot nicer in the photo."

    show keitaro_swim at p4_3
    show keitaro_camera1 at p4_3
    show keitaro laugh2 at p4_3
    show hunter_swim at p4_4
    show hunter amazed2 at p4_4
    with move

    show hiro_swim at p4_1
    show hiro talking2 at p4_1
    show yoichi_swim at p4_2
    show yoichi grin1 at p4_2
    with dissolve

    voice audio.hiro_v_greeting1
    hi "Hey there, Keitaro and Hunter!"

    show yoichi playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "What are you two dorks doing here by yourselves?"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh hi, guys~! Hunter and I just finished building our very first sandcastle!"

    hide yoichi_swim
    hide yoichi playful3
    show yoichi2_swim at p4_2
    show yoichi2 annoyed1 at p4_2
    voice audio.yoichi_v_lame3
    yi "Shouldn’t have asked. I knew it was something lame."

    show hunter compassion2 at p4_4
    voice audio.hunter_v_yoichi1
    hu "It’s not lame at all, Yoichi. Keitaro and I did have a lot fun making it. You should try it too!"

    show hiro excited2 at p4_1
    voice audio.hiro_v_surprised1a
    hi "Ooh! Ooh! I wanna see what it looks like!"

    show keitaro grin1 at p4_3
    voice audio.keitaro_v_hiro8
    k "Ah, Hiro! It’s right behin-"

    show keitaro surprised2 at p4_3
    voice audio.keitaro_v_panic2
    k "WAH! Where did it go?!" with vpunch

    show hunter shy2 at p4_4
    voice audio.hunter_v_doubt1
    hu "I think… the waves washed it away when we weren’t looking…"

    hide keitaro_swim
    hide keitaro_camera1
    hide keitaro surprised2
    show keitaro2_swim at p4_3
    show keitaro_camera2 at p4_3
    show keitaro2 sad2 at p4_3
    voice audio.keitaro_v_sad1
    k "Oh no… Our kingdom..."

    show yoichi2 playful3 at p4_2
    voice audio.yoichi_v_hah2
    yi "Pfft! You know, you two don’t have to make stuff up just to hide that you were making out."

    show hunter worry1 at p4_4
    voice audio.hunter_v_yoichi4
    hu "Ah, Yoichi! We weren’t doing anything like that! Keitaro, show him the picture!"

    hide keitaro2_swim
    hide keitaro_camera2
    hide keitaro2 sad2
    show keitaro_swim at p4_3
    show keitaro_camera1 at p4_3
    show keitaro talking2 at p4_3
    voice audio.keitaro_v_agree2
    k "Oh, right! Luckily, I got a shot of the castle before it got washed away."
    k "Here, guys!"

    show hiro_swim at p4_2
    show hiro amazed2 at p4_2
    show yoichi2_swim at p4_1
    show yoichi2 playful3 at p4_1
    with move

    voice audio.hiro_v_amazed2
    hi "Oh, wow! You’re right! It does look good!"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_well1
    k "Well, Hunter was the one who designed the castle. He’s really good at building stuff like this."

    show hiro laugh1 at p4_2
    voice audio.hiro_v_laugh1
    hi "Haha! I’m not surprised. Hunter is really crafty to start with. He could probably make anything from scratch!"

    show yoichi2 confused1 at p4_1
    voice audio.yoichi_v_confused1
    yi "Huh?! Lemme see that!"

    show yoichi2_swim at p4_2
    show yoichi2 annoyed3 at p4_2
    show hiro_swim at p4_1
    show hiro laugh1 at p4_1
    with move

    voice audio.yoichi_v_annoyed4
    yi "Psh. No big deal. I could make something like this, easy."

    show yoichi2 confident3 at p4_2
    voice audio.yoichi_v_hah1
    yi "Hell, it'd be even better than this. Mine would be a rock fortress!"

    show hiro annoyed2 at p4_1
    voice audio.hiro_v_insult2
    hi "That wouldn’t be a sandcastle anymore, stupid!"

    hide yoichi2_swim
    hide yoichi2 confident3
    show yoichi_swim at p4_2
    show yoichi talking2 at p4_2
    voice audio.yoichi_v_hiro8
    yi "You’re just afraid it’ll look cooler than anything you can make, Torch-head!"
    yi "I’ll go get some rocks!"

    hide yoichi_swim
    hide yoichi talking2
    with moveoutleft

    show hiro angry1 at p4_1
    voice audio.hiro_v_hey2
    hi "Hey, you completely missed the point, Wolfboy! Come back here!"

    hide hiro_swim
    hide hiro angry1
    with moveoutleft

    show keitaro_swim at left2
    show keitaro_camera1 at left2
    show keitaro laugh3 at left2
    show hunter_swim at right2
    show hunter normal1 at right2
    with move

    voice audio.keitaro_v_laugh1
    k "Hahaha! Those two never run out of steam, do they?"

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at right2
    show hunter2 thinking1 at right2
    voice audio.hunter_v_thinking1
    hu "I don’t think either of them can ever really win if they keep trying to top each other like that."

    show keitaro talking1 at left2
    voice audio.keitaro_v_well1
    k "Oh, well! At least they’re having fun! I never thought those two would get along so well!"

    voice audio.keitaro_v_conjunction1b
    k "Anyway, Hunter! I think I have enough pictures for my journal entry today!"

    show hunter2 surprised1 at right2
    voice audio.hunter_v_surprised2
    hu "Oh? What do you want to do now then?"

    $ shuffle_menu()
    $ working = False
    menu:
        hu "Oh? What do you want to do now then?{fast}"
        "Let's go swim!":
            $ working = True
            $ sidequest_natsumi = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "How about we go swimming?"

            hide hunter2_swim
            hide hunter2 surprised1
            show hunter_swim at right2
            show hunter smile1 at right2
            voice audio.hunter_v_agree3a2
            hu "Sure, Keitaro! I don’t think a dip in the water would be too bad."
            hu "Besides, we haven’t really gone for a swim today."

            voice audio.keitaro_v_dontworry1
            k "I promise we won’t go anywhere deep either! I know you’re still getting used to the open waters."

            show keitaro thinking2 at left2
            voice audio.keitaro_v_letssee1
            k "We’ll just swim by the shoreline! Does that sound good, Hunter?"

            show hunter talking2 at right2
            voice audio.hunter_v_agree5b
            hu "Yes, Keitaro. That’d be fine."

            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh1
            k "Cool! Lemme just put my camera away first! Haha!"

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

            show keitaro_swim at left3
            show keitaro normal1 at left3
            show hunter_swim at right3
            show hunter relief4 at right3
            voice audio.hunter_v_happy1a2
            hu "Ah, this is so nice. The water feels just right~"

            show keitaro talking2 at left3
            voice audio.keitaro_v_agree2
            k "Yeah! It's a really perfect day to swim!"

            show keitaro talking1 at left3
            voice audio.keitaro_v_hunter4
            k "Say, Hunter, you look like you're enjoying yourself a lot more in the water today!"

            hide hunter_swim
            hide hunter relief4
            show hunter2_swim at right3
            show hunter2 talking2 at right3
            voice audio.hunter_v_conjunction4b
            hu "Well, it's because it's just the two of us here right now, Keitaro. It's really relaxing."

            show keitaro compassion3 at left3
            voice audio.keitaro_v_aww1
            k "Aww, Hunter~ "

            show keitaro playful1 at left3
            voice audio.keitaro_v_thinking5a
            k "Say, how about we have little more fun while no one's around, huh?"

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at right3
            show hunter worry1 at right3
            voice audio.hunter_v_surprised4b
            hu "W-Wah, Keitaro! What are you saying?"

            show keitaro surprised2 at left3
            voice audio.keitaro_v_panic3
            play sound splash
            k "Whoa!" with vpunch

            show natsumi_swim at p4_4
            show natsumi relief5 at p4_4
            with dissolve

            voice audio.natsumi_v_exhale1b
            n "Fwah! "

            show keitaro_swim at p4_1
            show keitaro surprised2 at p4_1
            show hunter_swim at p4_2
            show hunter surprised1 at p4_2
            show natsumi_swim at p4_3
            show natsumi relief5 at p4_3
            with move

            show seto_swim at p4_4
            show seto relief4 at p4_4
            with dissolve

            voice audio.seto_v_relief2a
            s "Whew!"

            show seto talking2 at p4_4
            voice audio.seto_v_natsumi5
            s "Dang, Natsumi! You won again!"

            show natsumi laugh1 at p4_3
            voice audio.natsumi_v_laugh2
            n "Haha! It was really close this time, though!"

            show keitaro talking2 at p4_1
            voice audio.keitaro_v_greeting1
            k "Hi, Natsumi and Seto! Looks like you two were having a little race!"

            show natsumi talking4 at p4_3
            voice audio.natsumi_v_greeting2
            n "Oh hey there, guys! And that’s right, Keitaro! We were just swimming a few laps."

            show seto laugh2 at p4_4
            voice audio.seto_v_laugh1c
            s "Haha! I just wanted a rematch with Natsumi to see if I could even out the score from our sportsfest race."
            s "But it looks like I’m totally out of my league here! This is my fourth loss so far!"

            show hunter smile2 at p4_2
            voice audio.hunter_v_laugh2
            hu "I always forget how good Natsumi is at swimming."

            show keitaro talking1 at p4_1
            voice audio.keitaro_v_agree2
            k "Yeah, he swims like a fish in the water."

            hide natsumi_swim
            hide natsumi talking4
            show natsumi2_swim at p4_3
            show natsumi2 talking1 at p4_3
            voice audio.natsumi_v_unsure1
            n "Well, I do swim competitively back at school. So, I think I may somewhat have an advantage."
            n "Although, Seto’s pretty fast for someone who swims casually!"

            show seto laugh2 at p4_4
            voice audio.seto_v_laugh2b
            s "Hehe! Now you’re just teasing me, Natsumi!"

            hide hunter_swim
            hide hunter smile2
            show hunter2_swim at p4_2
            show hunter2 thinking1 at p4_2
            voice audio.hunter_v_thinking1
            hu "I wish I knew how to swim. It looks like a lot of fun..."

            show keitaro surprised3 at p4_1
            voice audio.keitaro_v_oh3
            k "Oh! Maybe Natsumi and Seto can teach us how to swim like that, Hunter!"

            hide natsumi2_swim
            hide natsumi2 talking1
            show natsumi_swim at p4_3
            show natsumi talking1 at p4_3
            voice audio.natsumi_v_compliment1b
            n "Oh, that sounds fun~ I’ve never really had experience teaching anyone anything before."
            n "I’ll teach you guys how to swim, no problem!"

            show seto talking2 at p4_4
            voice audio.seto_v_excited1
            s "I’d love to help you guys out too."

            show seto thinking3 at p4_4
            voice audio.seto_v_thinking2a
            s "How about I teach Froggy over there, and you teach Hunter, Natsumi."

            show natsumi talking1 at p4_3
            voice audio.natsumi_v_agree2a
            n "Sounds cool to me! Let’s get started!"

            show keitaro_swim at left2
            show keitaro normal1 at left2
            show seto_swim at left
            show seto normal1 at left
            show natsumi_swim at right2
            show natsumi talking2 at right2
            show hunter2_swim at right
            show hunter2 worry1 at right
            with move

            voice audio.natsumi_v_hunter1
            n "Hunter, are you sure you want to learn how to swim?"
            n "Just yesterday, you were too scared to go in the water. And I want to make sure…"

            hide hunter2_swim
            hide hunter2 worry1
            show hunter_swim at right
            show hunter talking2 at right
            voice audio.hunter_v_agree4c3
            hu "Ah, yes, Natsumi. I really want to try this out for myself."

            show hunter thinking2 at right
            voice audio.hunter_v_thinking1
            hu "After yesterday, I decided I wanted to be a little braver and make sure I opened myself to new things like this from now on."

            show natsumi compassion1 at right2
            voice audio.natsumi_v_aww1
            n "Aww~ You’re really trying your best, aren’t you, Hunter~?"
            n "I guess you can do just about anything when you’re trying to impress someone."

            show hunter confused1 at right
            voice audio.hunter_v_confused1
            hu "H-Huh?"

            show natsumi laugh1 at right2
            voice audio.natsumi_v_laugh1
            n "Haha, nothing~ "

            show natsumi talking1 at right2
            voice audio.natsumi_v_conjunction1
            n "Anyway, why don’t we start with the basics?"
            n "For the first lesson, I’ll be teaching you how to float~ "

            show hunter smile1 at right
            voice audio.hunter_v_agree2b
            hu "Okay! "

            show seto confused1 at left
            voice audio.seto_v_thinking3d
            s "So, Keitaro~ Mind filling me in on something? "

            show keitaro surprised1 at left2
            voice audio.keitaro_v_surprised7
            k "E-Eh? Like what, Seto?"

            show seto relief2 at left
            voice audio.seto_v_conjunction3a
            s "Well, you and Hunter seem to be getting along really well lately~"
            s "Is there something going on between you two?"

            show keitaro surprised2 at left2
            voice audio.keitaro_v_question3
            k "W-What…? Where did that come from, Seto?"

            show seto thinking3 at left
            voice audio.seto_v_thinking1a
            s "I enrolled around the same time as Hunter here at camp, and I gotta say, he never was the most outgoing person."
            s "But ever since you arrived and started hanging out with him, I noticed he's really been putting himself out there more."

            hide keitaro_swim
            hide keitaro surprised2
            show keitaro2_swim at left2
            show keitaro2 confused1 at left2
            voice audio.keitaro_v_doubt2
            k "R-Really? "

            show seto talking3 at left
            voice audio.seto_v_agree1b
            s "Yup! He’s always had his own little world before."

            hide keitaro2_swim
            hide keitaro2 confused1
            show keitaro_swim at left2
            show keitaro talking2 at left2
            voice audio.keitaro_v_well1
            k "Hunter really does want to hang out with everyone. I think all he needed was for someone to give him a little push."

            show seto smile2 at left
            voice audio.seto_v_laugh2d
            s "It’s a good thing you’re always there to be that someone he can count on."

            show seto_swim at p4_1
            show seto smile2 at p4_1
            show keitaro_swim at p4_2
            show keitaro awkward1 at p4_2
            show natsumi_swim at p4_3
            show natsumi normal1 at p4_3
            show hunter_swim at p4_4
            show hunter laugh1 at p4_4
            with move

            voice audio.hunter_v_keitaro3
            hu "Keitaro, look!"

            show hunter_swim at p4_3
            show hunter laugh1 at p4_3
            show natsumi_swim at p4_4
            show natsumi normal1 at p4_4
            with move

            voice audio.hunter_v_laugh2
            hu "I know how to float now!"

            show keitaro compassion1 at p4_2
            voice audio.keitaro_v_aww1
            k "Aww~ That’s so cool, Hunter! "

            show natsumi amazed1 at p4_4
            voice audio.natsumi_v_impressed2
            n "I’m actually surprised! Hunter’s a really fast learner! "

            show seto amazed1 at p4_1
            voice audio.seto_v_amazed1
            s "That’s great! A lot of people have a hard time floating like that even though the trick to it is really to just relax."

            show hunter laugh2 at p4_3
            voice audio.hunter_v_agree4c3
            hu "Yeah, I never thought it was this easy!"

            show hunter amazed2 at p4_3
            voice audio.hunter_v_amazed1
            hu "Gosh! I’m learning lots of stuff."

            show hunter compassion3 at p4_3
            voice audio.hunter_v_gratitude2
            hu "Thank you for teaching me, Natsumi!"

            show natsumi talking1 at p4_4
            voice audio.natsumi_v_response4
            n "It’s my pleasure, Hunter~ "

            scene cg black with fade
            k "{i}Natsumi and Seto really put the effort in teaching us how to swim. {/i}"
            k "{i}And it wasn’t long until Hunter really learned to waddle around in the water on his own! I was so proud of him!{/i}"
            k "{i}It was so nice to see him having fun with something so new to him like this! {/i}"
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)
            k "{i}After a while, Sir Aiden started calling everyone for lunch.{/i}"
        "Let's have some lunch!":
            $ working = True
            $ sidequest_aiden = True
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "How about we get some lunch? I’m sure you feel hungry by now."

            hide hunter2_swim
            hide hunter2 surprised1
            show hunter_swim at right2
            show hunter surprised3 at right2
            voice audio.hunter_v_surprised1
            hu "Oh, that’s right! We totally skipped out on breakfast."

            show keitaro compassion3 at left2
            show keitaro_sweat1 at left2
            voice audio.keitaro_v_apology2
            k "Y-Yeah… I’m sorry. It’s just, I was so excited, I dragged you away."

            show hunter compassion3 at right2
            voice audio.hunter_v_compassion1b
            hu "Oh, that’s alright, Keitaro. I was too!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_laugh3
            k "Hehe, let’s go back to the campsite then, shall we?"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_beach_day_tent with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music coastal_groove loop
            play bgsound sfxloop_wavesday loop

            show aiden_swim at left
            show aiden talking5 at left
            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro normal1 at center
            show hunter_swim at right
            show hunter smile1 at right
            voice audio.aiden_v_greeting2
            a "If you two are looking for lunch, it’s still on its way."
            a "I’m a bit late on food prep since Yoshinori needed me for something earlier."

            show hunter surprised3 at right
            voice audio.hunter_v_surprised2
            hu "Oh. How about we help Sir Aiden prepare lunch, Keitaro?"

            show keitaro talking1 at center
            voice audio.keitaro_v_excited4a
            k "That sounds like a great idea, Hunter!"

            hide aiden_swim
            hide aiden talking5
            show aiden2_swim at left
            show aiden2 talking1 at left
            voice audio.aiden_v_impressed3a
            a "Oho~ Do I have myself some new volunteers today?"
            a "Normally, Hiro’s in charge of helping me out, but a helping hand’s a helping hand! "

            show aiden2 thinking1 at left
            voice audio.aiden_v_thinking1
            a "How familiar are you both with kitchen duty?"

            show hunter smile1 at right
            voice audio.hunter_v_conjunction2b
            hu "Hiro actually taught me a little bit about cooking the other day."

            show keitaro surprised1 at center
            voice audio.keitaro_v_oh3
            k "Oh, right! You two worked together on that soup I had when I was sick!"

            show aiden2 amazed1 at left
            voice audio.aiden_v_amazed2
            a "Oh, wow! Really? I didn’t know you knew your way around the kitchen, Hunter!"

            show hunter worry1 at right
            voice audio.hunter_v_surprised3c2
            hu "A-Ah… Not completely, Sir Aiden. "

            show keitaro thinking2 at center
            voice audio.keitaro_v_thinking5a
            k "And I’m not exactly sure which part I can help with either."

            hide aiden2_swim
            hide aiden2 amazed1
            show aiden_swim at left
            show aiden talking4 at left
            voice audio.aiden_v_compassion2b
            a "That’s alright! I think I have just the right tasks for you two!"

            show aiden talking1 at left
            voice audio.aiden_v_hunter2
            a "Hunter – I’ll have you chop up some of the ingredients while Keitaro gathers some wood for us to build a fire!"
            a "Can you both do that?"

            show keitaro talking1 at center
            show hunter smile1 at right
            voice audio.hunter_v_yessir1e
            hu "Yes, sir!"

            show aiden talking2 at left
            voice audio.aiden_v_keitaro2
            a "You can get some firewood from beside the scoutmaster’s tent, Keitaro!"

            show keitaro talking2 at center
            voice audio.keitaro_v_agree5a
            k "Alright, Sir Aiden! I’ll head there right away!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking2
            with dissolve

            show hunter smile1 at right
            voice audio.hunter_v_aiden5
            hu "I’ll get started on cutting these ingredients, Sir Aiden."

            show aiden talking1 at left
            voice audio.aiden_v_agree3d
            a "Alright! Thanks again for the help! Saves me a lot of time!"

            play sound chopping
            show aiden playful1 at left
            voice audio.aiden_v_impressed3b
            a "Oho~ You sure do know how to use a knife, Hunter!"

            show hunter shy1 at right
            voice audio.hunter_v_gratitude2
            hu "Ah, thank you, sir."

            show aiden talking1 at left
            voice audio.aiden_v_thinking3d
            a "You know, you could really become a great cook if you wanted! I see a lot of potential in you."

            show hunter worry1 at right
            voice audio.hunter_v_surprised1
            hu "O-Oh no, not at all, Sir Aiden. I may be good with my hands, but… my sense of taste isn’t as good."

            show hunter worry2 at right

            hu "And that may be the most important part of cooking, when you think about it. "

            hide aiden_swim
            hide aiden talking1
            show aiden2_swim at left
            show aiden2 talking4 at left
            voice audio.aiden_v_conjunction2b
            a "Well, everything can be learned through patience and hard work! I’m sure you know that!"

            show hunter confused1 at right
            voice audio.hunter_v_agree4b
            hu "Ah, I guess that’s true, Sir Aiden! You do a lot of different things for the camp!"
            hu "I really want to learn as many useful things as I can while I’m here!"

            show aiden2 talking2 at left
            voice audio.aiden_v_surprised2b
            a "Oh, I’d be glad to teach you everything I can!"

            show aiden2 laugh1 at left
            voice audio.aiden_v_scheming2
            a "You’re really working hard to impress a special someone, huh?"

            show hunter worry1 at right
            voice audio.hunter_v_surprised4c2
            hu "A-Ah…! That’s-"

            show aiden2 talking3 at left
            voice audio.aiden_v_conjunction2a
            a "Well, if you’re trying to woo someone, I’d say the best way to a man’s heart is through his stomach!"

            hide hunter_swim
            hide hunter worry1
            show hunter_swim_blush1 at right
            show hunter shy2 at right
            show hunter_sweat1 at right
            voice audio.hunter_v_mnn1a3
            hu "Nnn…"

            hide aiden2_swim
            hide aiden2 talking3
            show aiden_swim at left
            show aiden laugh2 at left
            voice audio.aiden_v_laugh2
            a "Haha, what I’m saying is true, though! It’s really easy to fall for a person who knows how to cook~"

            hide hunter_swim_blush1
            hide hunter shy2
            hide hunter_sweat1
            show hunter_swim at right
            show hunter thinking2 at right
            voice audio.hunter_v_soo1b
            hu "So, does that mean there are lots of people who have a crush on you, Sir Aiden?"

            hide aiden_swim
            hide aiden laugh2
            show aiden2_swim at left
            show aiden2 thinking2 at left
            voice audio.aiden_v_conjunction2a
            a "Well, I think I’d be okay telling you that ‘Sir’ Aiden was pretty popular back in his hometown~!"

            show aiden2 talking4 at left
            voice audio.aiden_v_conjunction5b
            a "I’m actually trying to impress someone, right now. But damn… he can just be so…"

            show aiden2 talking2 at left
            voice audio.aiden_v_wait2
            a "W-WAIT!"

            voice audio.aiden_v_angry1
            a "How did I suddenly end up in the hot seat?!"
            a "You sneaky, little rascal!"

            show hunter smile2 at right
            voice audio.hunter_v_laugh1
            hu "Hehe~"

            show aiden2 talking1 at left
            voice audio.aiden_v_rush2
            a "Now, get back to slicing up those ingredients!"

            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro talking1 at center
            with dissolve

            voice audio.keitaro_v_aiden4
            k "Sir Aiden, I got the firewood!"

            hide aiden2_swim
            hide aiden2 talking1
            show aiden_swim at left
            show aiden talking1 at left
            voice audio.aiden_v_gratitude2
            a "Thanks, Keitaro! You can put them over here."

            show keitaro sigh1 at center
            voice audio.keitaro_v_relief2
            k "Whew! There we go!"

            show aiden talking5 at left
            voice audio.aiden_v_keitaro2
            a "You okay, buddy? "

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro sigh1
            show keitaro2_swim at center
            show keitaro_camera2 at center
            show keitaro2 worry1 at center
            voice audio.keitaro_v_aah2
            k "A-Ah, yeah. I just didn’t know firewood was that heavy."

            hide aiden_swim
            hide aiden talking5
            show aiden2_swim at left
            show aiden2 talking2 at left
            voice audio.aiden_v_conjunction5a
            a "You didn’t really have to bring it all in one trip. Now, you’re all sweaty."

            hide hunter_swim
            hide hunter smile2
            show hunter_swim_blush1 at right
            show hunter surprised1 at right
            show hunter_sweat1 at right
            hu "...!"

            show keitaro2 laugh2 at center
            voice audio.keitaro_v_laugh2
            k "Haha, yeah. I guess it’s good exercise for me, at least."

            show keitaro2_swim at right2
            show keitaro2 laugh2 at right2
            show keitaro_camera2 at right2
            with move

            hide keitaro2_swim
            hide keitaro2 laugh2
            hide keitaro_camera2
            show keitaro_swim at right2
            show keitaro_camera1 at right2
            show keitaro talking2 at right2
            voice audio.keitaro_v_hunter4
            k "How are you doing on your end, Hunter?"

            play sound choppingfast
            show hunter worry1 at right
            voice audio.hunter_v_surprised3c2
            hu "A-Ah, I-I’m still j-just—"

            $ renpy.music.stop(channel='sound', fadeout = 0.0)
            hide hunter_swim_blush1
            hide hunter surprised1
            hide hunter_sweat1
            show hunter_swim at right
            show hunter pain2 at right
            voice audio.hunter_v_pain5
            hu "Ow!!" with vpunch

            show keitaro worry1 at right2
            voice audio.keitaro_v_hey2
            k "H-Hey! Be careful, Hunter!"

            show aiden2 talking2 at left
            voice audio.aiden_v_compassion4a
            a "Whoa, are you alright, buddy?"

            show hunter shy3 at right
            voice audio.hunter_v_i1
            hu "I-I think I just cut myself…"

            show keitaro worry1 at right2
            voice audio.keitaro_v_hunter6b
            k "Oh, no! Your finger is bleeding, Hunter!"

            hide aiden2_swim
            hide aiden2 talking2
            show aiden_swim at left
            show aiden grin1 at left
            voice audio.aiden_v_atyourservice1
            a "Here. Let me take care of that for you."

            show aiden talking1 at left
            voice audio.aiden_v_keitaro1
            a "Keitaro, could you help me out and get some bandages from the first-aid kit?"

            show keitaro_swim at right
            show keitaro_camera1 at right
            show keitaro talking2 at right
            show aiden_swim at left2
            show aiden talking1 at left2
            show hunter_swim at center
            show hunter worry1 at center
            with move

            voice audio.keitaro_v_yessir1a
            k "Yes, sir!"

            show cg_fade at truecenter
            show fx_hunter_sidequest_aiden1 at fx_pos with dissolve

            voice audio.aiden_v_compassion1a
            a "Jeez, you should be more careful. What happened back there?"

            voice audio.hunter_v_apology6g
            hu "I-I’m sorry, I just got distracted…"

            show fx_hunter_sidequest_aiden2 at fx_pos with dissolve
            voice audio.aiden_v_surprised2a
            a "Oh~! I get it now~!"

            show fx_hunter_sidequest_aiden3 at fx_pos with dissolve
            voice audio.aiden_v_scheming2
            a "You were checking out Keitaro’s bod, weren’t you?!"

            voice audio.hunter_v_surprised4d
            hu "Wah! Sir Aiden!!"

            show fx_hunter_sidequest_aiden4 at fx_pos with dissolve
            voice audio.aiden_v_compassion3c
            a "Don’t worry. It’s our little secret~ *wink*"

            voice audio.keitaro_v_aiden2
            k "Here are the bandages, sir!"

            show fx_hunter_sidequest_aiden5 at fx_pos with dissolve
            show aiden talking1 at left2
            voice audio.aiden_v_agree3b
            a "Okay, good."

            hide cg_fade
            hide fx_hunter_sidequest_aiden1
            hide fx_hunter_sidequest_aiden2
            hide fx_hunter_sidequest_aiden3
            hide fx_hunter_sidequest_aiden4
            hide fx_hunter_sidequest_aiden5
            with dissolve

            show keitaro_swim at right
            show keitaro_camera1 at right
            show keitaro talking2 at right
            show aiden_swim at left
            show aiden talking1 at left
            with move

            a "There we go! All good as new~"

            voice audio.aiden_v_conjunction1b
            a "Anyway! Thanks a bunch for the help, you two! You saved me a lot of time cutting the ingredients and gathering all this wood!"

            show hunter worry2 at center
            voice audio.hunter_v_aiden5
            hu "A-Ah, Sir Aiden! Can I at least watch you cook? I want to learn how to season too!"

            show aiden talking3 at left
            voice audio.aiden_v_agree2a
            a "Sure thing, buddy! Just don’t get yourself hurt again, okay? Hahaha!"

            show keitaro talking1 at right
            voice audio.keitaro_v_oh3
            k "Oh! I’ll take pictures too! "

            scene cg black with fade
            k "{i}Sir Aiden continued preparing lunch right beside Hunter, who was so excited, he asked about every single thing that Sir Aiden did.{/i}"
            k "{i}Hunter really liked trying out new things now.{/i}"
            k "{i}And he was learning so quickly too! I guess he really was just born a talented person.{/i}"
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)
            k "{i}As soon as the food was ready, Sir Aiden asked us to gather everyone else for some lunch.{/i}"
        "Let's go back to our tent!":
            $ working = True
            $ sidequest_yuri = True
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "How about we go back to our tent to cool off for a bit?"

            show hunter2 talking2 at right2
            voice audio.hunter_v_agree3a2
            hu "That’d be nice. I am feeling kinda hot…"

            show keitaro worry1 at left2
            voice audio.keitaro_v_thinking1
            k "I think being out in the heat for too long has worn you out."

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at right2
            show hunter laugh1 at right2
            voice audio.hunter_v_laugh2
            hu "Haha, it’s alright. I really enjoyed being under the sun for a change."

            show keitaro talking1 at left2
            voice audio.keitaro_v_well1
            k "Well, it’s already peaking now. We can wait until after it's a little cooler, then we’ll play again! How does that sound?"

            show hunter smile1 at right2
            voice audio.hunter_v_agree2a
            hu "That sounds great, Keitaro. Thanks for looking out for me!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree5a
            k "Alright! Let’s go back to our tent then!"

            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)

            scene bg_tent_day with fade
            $ location = location_beach
            show screen location
            show screen timeline
            show screen quick_menu
            play music beachside_day loop
            play bgsound sfxloop_wavesindoor loop

            show keitaro_swim at p4_1
            show keitaro_camera1 at p4_1
            show keitaro confused1 at p4_1
            show hunter_swim at p4_2
            show hunter confused1 at p4_2
            show yuri2_swim at p4_4
            show yuri2 fangirl14 at p4_4
            voice audio.yuri_v_kyaa2
            yu "Huheehuhenghhenhh uehhehe…"

            show keitaro confused3 at p4_1
            voice audio.keitaro_v_surprised6
            k "H-Hey, is that…?"

            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro confused3 at left
            show hunter_swim at center
            show hunter confused1 at center
            show yuri2_swim at right
            show yuri2 fangirl14 at right
            with move

            hide hunter_swim
            hide hunter confused1
            show hunter2_swim at center
            show hunter2 confused3 at center
            voice audio.hunter_v_yuri4
            hu "Ms. Yuri…?"

            hide yuri2_swim
            hide yuri2 fangirl14
            show yuri_swim at right
            show yuri surprised1 at right
            voice audio.yuri_v_ohdear2
            yu "Oh dear! You two startled me!"

            show hunter2 confused1 at center
            voice audio.hunter_v_doubt2
            hu "Ms. Yuri, what are you doing in our tent?"

            show yuri talking4 at right
            voice audio.yuri_v_surprised1b
            yu "Oh, nothing. Just writing some fanfics and stuff~"

            show yuri thinking1 at right
            voice audio.yuri_v_thinking2
            yu "I couldn’t find any privacy for myself, but then I saw your tent was empty, so now, I’m using it as the perfect place to write~"

            show hunter2 talking1 at center
            voice audio.hunter_v_surprised1
            hu "O-Oh, you were writing."

            show yuri talking1 at right
            voice audio.yuri_v_conjunction5a
            yu "Were you two gonna use the tent? "
            yu "If you need some private time, I can leave you two alone. Huehuehuehehe~"

            show keitaro surprised1 at left
            voice audio.keitaro_v_denial7c2
            k "N-No, Ms. Yuri. It’s okay. We were just getting out of the sun for a little bit."

            hide hunter2_swim
            hide hunter2 talking1
            show hunter_swim at center
            show hunter talking1 at center
            voice audio.hunter_v_agree4c
            hu "Yeah, it was getting hot outside."

            show keitaro talking1 at left
            voice audio.keitaro_v_conjunction1b
            k "Anyway, Ms. Yuri. What are those piles of books behind you?"

            show hunter shy2 at center
            voice audio.hunter_v_keitaro2
            hu "K-Keitaro, I don’t think you should be asking—"

            hide yuri_swim
            hide yuri talking1
            show yuri2_swim at right
            show yuri2 fangirl4 at right
            voice audio.yuri_v_kyaa1
            yu "OH! I’M SO GLAD YOU ASKED, KEITARO!"
            yu "These are limited-edition doujinshis that I ordered online! "

            show yuri2 fangirl11 at right
            voice audio.yuri_v_giggle2
            yu "I have a huge collection back at the camp, but I can’t bring the entire bookshelf, now can I?"
            yu "I just use these to get some inspiration and ideas for my fanfics!"

            show yuri2 fangirl10 at right
            voice audio.yuri_v_heavybreathing2
            yu "Ahh~ I hope someday, my fanfics can become doujinshis of their own!"
            yu "Or better yet! A visual novel!!"

            show yuri2 fangirl1 at right
            voice audio.yuri_v_excited3
            yu "That would be so cool, wouldn’t it?! "
            yu "It’s a writer’s dream to see their work become a reality!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking1
            show keitaro2_swim at left
            show keitaro_camera2 at left
            show keitaro2 confused1 at left
            voice audio.keitaro_v_aah2
            k "A-Ah, w-what’s a doujinshi, Ms. Yuri…?"

            hide yuri2_swim
            hide yuri2 fangirl1
            show yuri_swim at right
            show yuri talking2 at right
            voice audio.yuri_v_question2
            yu "W-What?! You don’t know?!" with vpunch

            show yuri talking1 at right
            voice audio.yuri_v_hunter5b
            yu "Hunter, why haven’t you been enlightening him with BL?"

            show keitaro2 confused3 at left
            voice audio.keitaro_v_question6
            k "W-What? Y-You know about it too, Hunter?"

            show hunter worry1 at center
            voice audio.hunter_v_surprised3c2
            hu "A-Ahh… Ms. Yuri… I didn’t want Keitaro to know about that…"

            show keitaro2 worry1 at left
            voice audio.keitaro_v_yuri3
            k "Ms. Yuri, Hunter… do you guys have something to show me?"

            hide hunter_swim
            hide hunter worry1
            show hunter2_swim at center
            show hunter2 sigh2 at center
            voice audio.hunter_v_sigh3
            hu "*sigh*"

            show hunter2 talking3 at center
            voice audio.hunter_v_conjunction4c1
            hu "Well… since I read a lot of books, I’m really fond of reading different genres as well…"
            hu "And to put it simply, a doujinshi is kind of like a self-published work by an amateur or professional artist."

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 worry1
            show keitaro_swim at left
            show keitaro_camera1 at left
            show keitaro compassion3 at left
            voice audio.keitaro_v_oh4
            k "Oh, kinda like a comic?"

            hide hunter2_swim
            hide hunter2 talking3
            show hunter_swim at center
            show hunter talking2 at center
            voice audio.hunter_v_thinking2
            hu "To put it bluntly, yes. It’s a bit like a comic book."

            show keitaro amazed1 at left
            voice audio.keitaro_v_impressed1
            k "Oh, that’s cool!"

            show keitaro thinking2 at left
            voice audio.keitaro_v_thinking5a
            k "That’s kinda like the stuff my sister has… Hmm, interesting. So, that’s what it’s called!"
            k "Why were you so embarrassed to tell me about it, Hunter?"

            hide hunter_swim
            hide hunter talking2
            show hunter2_swim at center
            show hunter2 shy2 at center
            voice audio.hunter_v_conjunction2b
            hu "W-Well… what Ms. Yuri is reading is a different genre of doujinshi…"

            show keitaro talking1 at left
            voice audio.keitaro_v_doubt1
            k "R-Really…? Can I have a look?"

            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro talking1 at center
            show hunter2_swim at left
            show hunter2 shy2 at left
            with move

            hide hunter2_swim
            hide hunter2 shy2
            show hunter_swim at left
            show hunter talking1 at left
            voice audio.hunter_v_keitaro1
            hu "W-Wait, Keitaro-!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking1
            show keitaro2_swim_blush1 at center
            show keitaro_camera2 at center
            show keitaro2 awkward1 at center
            voice audio.keitaro_v_oh4
            k "O-Oh… T-They’re d-doing ‘it’ here…"

            hide yuri_swim
            hide yuri talking1
            show yuri2_swim at right
            show yuri2 fangirl14 at right
            voice audio.yuri_v_kyaa2
            yu "IT’S MAGNIFICENT, RIGHT?! WELCOME TO THE WORLD OF BL!!!" with vpunch

            hide hunter_swim
            hide hunter talking1
            show hunter2_swim_blush1 at left
            show hunter2 talking3 at left
            voice audio.hunter_v_thinking1
            hu "It’s kinda the stuff Ms. Yuri is into…"

            hide yuri2_swim
            hide yuri2 fangirl14
            show yuri_swim at right
            show yuri angry1 at right
            voice audio.yuri_v_hunter5a
            yu "WHY ARE YOU SO EMBARRASSED, HUNTER?! I THOUGHT WE’D GET ALONG WITH THIS KIND OF STUFF!"

            hide keitaro2_swim_blush1
            hide keitaro2 awkward1
            hide keitaro_camera2
            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro talking2 at center
            voice audio.keitaro_v_hunter4
            k "You read this kind of stuff too, Hunter?"

            hide hunter2_swim_blush1
            hide hunter2 talking3
            show hunter_swim_blush1 at left
            show hunter worry1 at left
            voice audio.hunter_v_surprised3c2
            hu "I-It’s not my fault! Ms. Yuri was the one who influenced me!"

            hide yuri_swim
            hide yuri angry1
            show yuri2_swim at right
            show yuri2 fangirl4 at right
            voice audio.yuri_v_conjunction5a
            yu "Well~ That’s true, but you were sooo curious just like Keitaro here~"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking2
            show keitaro2_swim at center
            show keitaro_camera2 at center
            show keitaro2 talking3 at center
            voice audio.keitaro_v_well2
            k "W-Well, I don’t think it’s a bad thing, really."
            k "I think it’s really nice that Ms. Yuri is proud of what she likes."

            hide yuri2_swim
            hide yuri2 fangirl4
            show yuri_swim at right
            show yuri compassion1 at right
            voice audio.yuri_v_compassion1a
            yu "Aww~ Keitaro, you’re such a sweetheart~"

            hide keitaro2_swim
            hide keitaro2 talking3
            hide keitaro_camera2
            show keitaro_swim at center
            show keitaro_camera1 at center
            show keitaro talking1 at center
            voice audio.keitaro_v_conjunction1b
            k "By the way, Ms. Yuri, if you really want to, why don’t you make your own doujinshi? "

            show yuri talking2 at right
            voice audio.yuri_v_surprised1b
            yu "Oh, how I wish I could! There are lots of ideas I have in mind for a short comic!"
            yu "But alas, I was not given such artistic talent to illustrate such a high-quality doujin."

            show yuri talking5 at right
            voice audio.yuri_v_conjunction5b
            yu "On the other hand~ I think Hunter here might have a shot at it."
            yu "With his artistic skills, I honestly think he’ll be an amazing artist in the future~"

            show keitaro laugh1 at center
            voice audio.keitaro_v_laugh2
            k "Haha, I think Hunter can pull it off! I mean, even I can see his art is a lot better than the stuff in these!"

            show yuri smile2 at right
            voice audio.yuri_v_giggle1
            yu "See, Hunter? Keitaro thinks so too!"

            hide hunter_swim_blush1
            hide hunter worry1
            show hunter2_swim at left
            show hunter2 thinking1 at left
            voice audio.hunter_v_thinking2
            hu "I guess… I can give it a try someday…"

            hide yuri_swim
            hide yuri smile2
            show yuri2_swim at right
            show yuri2 fangirl9 at right
            voice audio.yuri_v_kyaa3
            yu "REALLY?! OKAY WELL, I HAVE THESE SHORT STORIES THAT I WOULD DIE TO SEE COME ALIVE IN A COMIC STRIP!"
            yu "I HAVE HERE AN ORIGINAL PIECE CALLED HOMERUN!! I WOULD LOVE TO SEE YOU TURN IT INTO A DREAM COME TRUE!!"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro laugh1
            show keitaro2_swim at center
            show keitaro_camera2 at center
            show keitaro2 worry1 at center
            voice audio.keitaro_v_yuri5
            k "U-Uhh… Calm down, Ms. Yuri."

            show yuri2 fangirl10 at right
            voice audio.yuri_v_heavybreathing3
            yu "OH!!!! OR MAYBE YOU WANT ME TO MAKE A LITTLE FANFIC ABOUT YOU TWO?!"
            yu "KIND OF LIKE A LITTLE STORY ABOUT THE JOURNEY OF YOUR LOVE!!!"

            hide hunter2_swim
            hide hunter2 thinking1
            show hunter_swim at left
            show hunter worry1 at left
            voice audio.hunter_v_yuri5
            hu "Ms. Yuri--!!"

            show yuri2 fangirl14 at right
            voice audio.yuri_v_toocute1
            yu "OR MAYBE YOU GUYS ARE THE TYPES WHO SHIP PEOPLE! WHO IN THE CAMP DO YOU WANNA SEE GET IT ON? NATSUMI? YOICHI? HIRO?!"


            show hunter_swim at p4_1
            show hunter worry1 at p4_1
            show keitaro2_swim at p4_2
            show keitaro_camera2 at p4_2
            show keitaro2 worry1 at p4_2
            show yuri2_swim at p4_3
            show yuri2 fangirl14 at p4_3
            with move

            show yoshinori_swim at p4_4
            show yoshinori angry2 at p4_4

            voice audio.yoshinori_v_yuri4
            yo "Yuri! There you are! I’ve been looking everywhere for you!" with vpunch
            yo "I heard high-pitched squealing from in here! Are you saying inappropriate things around the scouts again?"

            show yoshinori angry4 at p4_4
            voice audio.yoshinori_v_annoyed2
            yo "Need I remind that, as a scoutmaster, you should be helping me and Aiden with our duties?! "

            show yuri2 fangirl16 at p4_3
            voice audio.yuri_v_icanttake3
            yu "WAIT! I’M ON THE VERGE OF MAKING MY DREAMS INTO A REALITY!!!"

            show yoshinori_swim at right2
            show yoshinori talking2 at right2
            with move

            voice audio.yoshinori_v_rush3
            yo "No more. Come on. Your dad is looking for you as well."

            show yuri2_swim at p5_4
            show yuri2 fangirl9 at p5_4
            show yoshinori_swim at p5_5
            show yoshinori talking2 at p5_5
            with move

            voice audio.yuri_v_takenaway5
            yu "NOOOO!!!!"

            hide yuri2_swim
            hide yuri2 fangirl9
            hide yoshinori_swim
            hide yoshinori talking2
            with moveoutright

            show hunter_swim at left2
            show hunter worry1 at left2
            show keitaro2_swim at right2
            show keitaro_camera2 at right2
            show keitaro2 worry1 at right2
            with move

            hide hunter_swim
            hide hunter worry1
            show hunter2_swim at left2
            show hunter2 sigh1 at left2
            voice audio.hunter_v_sigh3
            hu "T-This is why I never accepted her requests to draw her stories… She gets too excited by her ideas, and everything always goes out of control…"

            hide keitaro2_swim
            hide keitaro_camera2
            hide keitaro2 worry1
            show keitaro_swim at right2
            show keitaro_camera1 at right2
            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh1
            k "Haha, I’m sorry I offered your talents up like that. I didn’t know it would trigger Ms. Yuri so much. "

            hide hunter2_swim
            hide hunter2 shy2
            show hunter_swim at left2
            show hunter smile1 at left2
            voice audio.hunter_v_compassion1b
            hu "It’s alright, Keitaro! I’m actually just flattered you think I’m skilled enough to make my own comic!"

            show keitaro talking1 at right2
            voice audio.keitaro_v_agree2
            k "Of course, you are! I’d totally support you if you made one someday! Haha!"

            scene cg black with fade
            k "{i}Hunter and I spent our time relaxing and cooling off inside the tent.{/i}"
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)
            k "{i}After a while, Sir Aiden started calling everyone for lunch.{/i}"
        "Let's take a nap on the hammock!":
            $ working = True
            $ sidequest_felix = True
            show keitaro talking2 at left2
            voice audio.keitaro_v_idea1
            k "Oh! How about we go back to our spot to relax a little?"

            show hunter2 talking1 at right2
            voice audio.hunter_v_surprised1
            hu "Oh, you mean the hammock, Keitaro?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah!"

            hide hunter2_swim
            hide hunter2 talking1
            show hunter2_swim_blush1 at right2
            show hunter2 shy1 at right2
            voice audio.hunter_v_thinking1
            hu "I-Isn’t that where we…"

            hide keitaro_swim
            hide keitaro_camera1
            hide keitaro talking1
            show keitaro2_swim_blush1 at left2
            show keitaro_camera2 at left2
            show keitaro2 shy1 at left2
            voice audio.keitaro_v_oh4
            k "O-Oh… Umm… "

            hide keitaro2_swim_blush1
            hide keitaro2 shy1
            hide keitaro_camera2
            show keitaro_swim at left2
            show keitaro_camera1 at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_conjunction2a
            k "I’m actually thinking if we could take a nap there this time!"

            hide hunter2_swim_blush1
            hide hunter2 shy1
            show hunter_swim_blush1 at right2
            show hunter compassion3 at right2
            show hunter_sweat1 at right2
            voice audio.hunter_v_agree4e3
            hu "Oh, r-right! O-Of course! A nap! W-What was I thinking?! Haha!"

            hide hunter_swim_blush1
            hide hunter compassion3
            show hunter_swim at right2
            show hunter compassion5 at right2
            hide hunter_sweat1
            voice audio.hunter_v_agree2c
            hu "Sure thing, Keitaro! Let’s go there! I am feeling kinda worn out from the heat, anyway…!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree5a
            k "Okay then lemme just put my camera away first! Haha!"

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

            show seto_swim at p5_1
            show seto normal1 at p5_1
            show felix_swim at p5_2
            show felix normal1 at p5_2
            show keitaro_swim at p5_4
            show keitaro talking2 at p5_4
            show hunter_swim at p5_5
            show hunter normal1 at p5_5
            voice audio.keitaro_v_oh3
            k "Oh, look! It’s Seto and Felix!"

            show seto_swim at p4_1
            show seto normal1 at p4_1
            show felix_swim at p4_2
            show felix normal1 at p4_2
            show keitaro_swim at p4_3
            show keitaro normal1 at p4_3
            show hunter_swim at p4_4
            show hunter smile1 at p4_4
            with move

            voice audio.hunter_v_greeting2
            hu "Hi, guys."

            show seto talking3 at p4_1
            voice audio.seto_v_greeting1a
            s "Oh, hey there~"

            show keitaro confused3 at p4_3
            voice audio.keitaro_v_thinking1
            k "Were you guys gonna use the hammock?"

            show seto talking2 at p4_1
            voice audio.seto_v_disagree1c
            s "Oh, no. I’m just trying to get Felix to jump in the water with me."

            show felix talking5 at p4_2
            voice audio.felix_v_seto5
            f "I-I told you! I don’t want to go in the water!"
            f "What if there are sharks or jellyfish in there?!"

            show seto confused2 at p4_1
            voice audio.seto_v_confused2a
            s "Natsumi and the others are swimming, and they’re doing just fine!"

            show seto talking2 at p4_1
            voice audio.seto_v_felix5
            s "Come on, Feliiiix. It’s so hot, I’m already sweating my balls off here!"

            show felix talking1 at p4_2
            voice audio.felix_v_conjunction2c
            f "W-Well, maybe you shouldn’t have worn something that tight then."

            show seto sigh1 at p4_1
            voice audio.seto_v_sigh1
            s "*sigh* You’re still going on about that?"

            show felix talking6 at p4_2
            voice audio.felix_v_conjunction1b
            f "B-Besides, it’s extra hot out there! I don’t wanna get sunburnt!"

            show seto sad3 at p4_1
            voice audio.seto_v_sad2c
            s "You’re just making excuses not to go…"

            show seto talking3 at p4_1
            voice audio.seto_v_agree4b
            s "Fine, then. I’ll go swim on my own! Just catch up to me if you change your mind, okay?"

            hide seto_swim
            hide seto talking3
            with dissolve

            show felix_swim at left
            show felix normal1 at left
            show keitaro_swim at center
            show keitaro normal1 at center
            show hunter_swim at right
            show hunter normal1 at right
            with move

            hide keitaro_swim
            hide keitaro normal1
            show keitaro2_swim at center
            show keitaro2 smile1 at center
            voice audio.keitaro_v_laugh4
            k "Looks like there’s no chance of getting you in the water, huh Felix?"
            k "Not even when Seto was the one asking you…"

            show felix talking1 at left
            voice audio.felix_v_conjunction3a1
            f "Nnn… It’s actually because Seto was the one asking me."
            f "There’s just no way I’m going to swim again, especially after everything that happened yesterday!"

            show hunter confused1 at right
            voice audio.hunter_v_confused3
            hu "Eh? What happened yesterday, Felix?"

            show felix talking6 at left
            voice audio.felix_v_conjunction2b
            f "W-Well… how should I say this…?"
            f "Seto and I were swimming together and splashing around…"

            show felix thinking1 at left
            voice audio.felix_v_thinking1b
            f "And I have to admit, I was actually really starting to have a little fun…"
            f "But then he started diving right under me, and going in between my legs…"

            hide felix_swim
            hide felix thinking1
            show felix_swim_blush at left
            show felix shy1 at left
            show keitaro2 awkward1 at center
            voice audio.felix_v_thinking2c
            f "T-Then… he… kept grabbing my butt…"

            hide hunter_swim
            hide hunter confused1
            show hunter2_swim_blush1 at right
            show hunter2 surprised1 at right
            show hunter_sweat2 at right
            voice audio.hunter_v_surprised1
            hu "O-Oh…!"

            show felix shy6 at left
            voice audio.felix_v_conjunction2c
            f "He didn’t stop there either! He kept teasing me when I told him I was ready to get out of the water!"
            f "But just when I thought he was gonna stop…"

            show felix sigh3 at left
            voice audio.felix_v_sigh1
            f "He splashed me and dove under me again… j-just to pull my pants down!"

            hide hunter2_swim_blush1
            hide hunter2 surprised1
            hide hunter_sweat2
            show hunter_swim_blush1 at right
            show hunter shy2 at right
            show hunter_sweat1 at right
            hide keitaro2_swim
            hide keitaro2 awkward1
            show keitaro_swim_blush1 at center
            show keitaro awkward1 at center
            show keitaro_sweat1 at center
            k "..."

            show felix sad4 at left
            voice audio.felix_v_relief1c
            f "It’s a good thing no one was near enough to notice… "
            f "I would’ve been so embarrassed… "

            hide keitaro_swim_blush1
            hide keitaro awkward1
            hide keitaro_sweat1
            show keitaro2_swim at center
            show keitaro2 awkward1 at center
            voice audio.keitaro_v_isee2
            k "I-I guess now we know why you didn’t wanna play with him again."

            hide hunter_swim_blush1
            hide hunter shy2
            hide hunter_sweat1
            show hunter2_swim at right
            show hunter2 talking2 at right
            voice audio.hunter_v_felix2
            hu "Well, Felix… Maybe that’s just Seto’s way of enjoying his time with you."

            hide felix_swim_blush
            hide felix sad4
            show felix_swim at left
            show felix surprised1 at left
            voice audio.felix_v_question2
            f "W-What? Hunter, I thought we were on the same page!"
            f "I’m not outgoing, energetic, and sporty like Seto… It’s so hard to keep up with him. "

            show felix sad3 at left
            voice audio.felix_v_thinking2a
            f "It’s just, I really don’t have that much experience dealing with people…"

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at right
            show hunter shy1 at right
            voice audio.hunter_v_compassion2a
            hu "I know how that feels, Felix. "
            hu "At first, I didn’t know how I was going to keep up with everyone too, or if I could even do it in the first place."

            show hunter talking1 at right
            voice audio.hunter_v_denial4
            hu "But I realized nothing would ever change if I kept putting myself in the corner away from everyone."

            show felix sad1 at left
            f "..."

            show hunter sad1 at right
            voice audio.hunter_v_felix6
            hu "I’m sure you don’t like getting left behind, do you, Felix?"

            show felix talking2 at left
            voice audio.felix_v_agree4c
            f "O-Of course not…"

            show hunter smile1 at right
            voice audio.hunter_v_conjunction4c2
            hu "Well, neither did I. There were a lot of times I felt down because of it too."
            hu "It might be hard to keep trying over and over! But I’m telling you that it’s worth it!"

            show hunter compassion4 at right
            voice audio.hunter_v_laugh2
            hu "We’re all here to have fun after all! "

            show felix talking3 at left
            voice audio.felix_v_agree2c
            f "Alright, Hunter…! If it’s coming from you, then I’m sure it’ll work for me too."

            show hunter laugh1 at right
            voice audio.hunter_v_laugh1
            hu "Haha! That’s the spirit, Felix!"

            show felix talking3 at left
            voice audio.felix_v_goodbye2b
            f "I’ll go catch up with Seto now!"

            show felix laugh1 at left
            voice audio.felix_v_laugh1a
            f "Hehe, let’s see how he likes it when someone pulls his swimsuit down!"

            show hunter worry1 at right
            voice audio.hunter_v_wait3
            hu "W-Wait, Felix! That’s not what I m-"

            hide felix_swim
            hide felix laugh1
            with dissolve

            show keitaro2_swim at left2
            show keitaro2 laugh2 at left2
            show hunter_swim at right2
            show hunter compassion2 at right2
            with move

            voice audio.hunter_v_laugh2
            hu "Hahaha… I think he got the wrong idea."

            hide keitaro2_swim
            hide keitaro2 laugh2
            show keitaro_swim at left2
            show keitaro compassion1 at left2
            k "..."

            hide hunter_swim
            hide hunter compassion2
            show hunter2_swim at right2
            show hunter2 confused3 at right2
            voice audio.hunter_v_confused1
            hu "H-Huh? What are you looking at me for, Keitaro?"

            show keitaro surprised1 at left2
            voice audio.keitaro_v_oh4
            k "O-Oh! It’s nothing, Hunter~!"

            show keitaro smile2 at left2
            voice audio.keitaro_v_laugh4
            k "I just wanted to ask if you still wanted to take a nap is all."

            hide hunter2_swim
            hide hunter2 confused3
            show hunter_swim at right2
            show hunter surprised3 at right2
            voice audio.hunter_v_surprised1
            hu "Oh yeah! That’s what we came here for, haha!"

            show keitaro_swim at left
            show keitaro compassion3 at left
            show hunter_swim at left2
            show hunter surprised4 at left2
            with move

            voice audio.keitaro_v_hunter2
            k "Come here, Hunter~ I wanna cuddle!"

            hide hunter_swim
            hide hunter surprised4
            show hunter_swim_blush1 at left2
            show hunter surprised2 at left2
            voice audio.hunter_v_surprised4f
            hu "W-Wah...!"

            scene cg black with fade
            k "{i}Hunter and I spent our time relaxing and cooling off by the hammock. {/i}"
            k "{i}I kept cuddling with him as we enjoyed the sea breeze and the sound of the crashing waves.{/i}"
            $ renpy.music.stop(channel='music', fadeout = 3.0)
            $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
            $ renpy.pause (1.0, hard=True)
            k "{i}After a while, Sir Aiden started calling everyone for lunch.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_tent_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesindoor loop

    show keitaro_swim at p5_1
    show keitaro normal1 at p5_1
    show hunter_swim at p5_2
    show hunter smile1 at p5_2
    show natsumi_swim at p5_3
    show natsumi normal1 at p5_3
    show hiro_swim at p5_4
    show hiro relief3 at p5_4
    show yoichi_swim at p5_5
    show yoichi normal1 at p5_5
    voice audio.hiro_v_relief4
    hi "Fwah~ I’m so full!"

    hide keitaro_swim
    hide keitaro normal1
    show keitaro2_swim at p5_1
    show keitaro2 confused1 at p5_1
    voice audio.keitaro_v_thinking5a
    k "So, what do we do now? Do you think we have an activity later?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_disagree3a
    n "I don’t think so. They did say today was part of our vacation too, so I think we actually are free to do whatever we want!"
    n "Do you guys want to go swimming again?"

    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p5_5
    show yoichi2 tired1 at p5_5
    voice audio.yoichi_v_disagree2
    yi "Ugh, no thanks! I’ve been playing in the water the whole day! I’m basically a giant prune by now."

    hide hiro_swim
    hide hiro relief3
    show hiro2_swim at p5_4
    show hiro2 playful2 at p5_4
    voice audio.hiro_v_scheming1
    hi "Well, I think you were marinating in seawater for too long, since you’re extra ‘salty’ today!"

    hide yoichi2_swim
    hide yoichi2 tired1
    show yoichi_swim at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_what3
    yi "What did you say?!"

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_guys1a
    n "Come on, guys! Don’t you two ever get tired of bickering?"

    hide keitaro2_swim
    hide keitaro2 confused1
    show keitaro_swim at p5_1
    show keitaro laugh1 at p5_1
    voice audio.keitaro_v_laugh1
    k "Hahaha, I just got an idea, guys~ Now that we’re all here, how about we have a little fun together?"
    k "We were all so busy doing our own thing at the beach today. I really missed spending time with you guys!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_happy2b
    n "That’s a great idea, Keitaro! Should we go outside and play some more?"

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr2
    yi "Weren’t you freaking listening?! I’m so fed up with the outside! Can’t we just stay in and chill?"

    hide hiro2_swim
    hide hiro2 playful2
    show hiro_swim at p5_4
    show hiro angry1 at p5_4
    voice audio.hiro_v_shush2c
    hi "Shut up already, Wolfboy! You done nothing but complain and call everything lame all the time!"

    hide yoichi_swim
    hide yoichi angry4
    show yoichi2_swim at p5_5
    show yoichi2 angry2 at p5_5
    voice audio.yoichi_v_whatever1
    yi "Whatever, Torch-head."

    show hiro angry5 at p5_4
    voice audio.hiro_v_hmph1
    hi "Hmph!"

    hide hunter_swim
    hide hunter smile1
    show hunter2_swim at p5_2
    show hunter2 thinking1 at p5_2
    voice audio.hunter_v_thinking2
    hu "Why don’t we try and play a game here in the tent instead? We have the entire afternoon, anyway."

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_excited4a
    k "Sure! That sounds like fun – but what kind of game should we play?"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_idea1
    n "How about ‘Truth or Dare’?"
    n "I hear it’s at the top of “A Cool Guy's Guide to Party Games: Two or More Friends Edition”."

    hide yoichi2_swim
    hide yoichi2 angry2
    show yoichi_swim at p5_5
    show yoichi playful3 at p5_5
    voice audio.yoichi_v_hah2
    yi "And I hear you're at the top of 'Lamest Scouts to Ever Enroll'! Dork."

    show natsumi angry2 at p5_3
    voice audio.natsumi_v_annoyed2
    n "H-Hey! I don’t see you coming up with any ideas, Yoichi!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_wait1
    hi "W-Wait! I actually think that sounds fun! I wanna play!"

    hide yoichi_swim
    hide yoichi playful3
    show yoichi2_swim at p5_5
    show yoichi2 annoyed2 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "Psh. Count me out. "

    show natsumi smile1 at p5_3
    voice audio.natsumi_v_comeon2
    n "Come on, Yoichi. I know it's gonna be fun."

    show yoichi2 annoyed1 at p5_5
    voice audio.yoichi_v_conjunction1d
    yi "Well, if Mr. Perfect says so... why would I say no?"
    yi "I don’t even know how this stupid game works!"

    show hunter2 smile1 at p5_2
    voice audio.hunter_v_boastful2
    hu "I’ve actually heard of this before, and the rules are very simple, Yoichi."
    hu "Basically, turn by turn, a person gets to pick someone and asks them ‘Truth or Dare?'"

    show hunter2 talking2 at p5_2
    voice audio.hunter_v_conjunction2a
    hu "If the person chooses ‘Truth,’ they get asked a question that they have to answer truthfully."
    hu "But if they choose ‘Dare,’ then they have to do something the other person says."

    show yoichi2 angry1 at p5_5
    voice audio.yoichi_v_lame1
    yi "What? That sounds lame! Who wants to play a game where you can just lie your way to winning?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_conjunction2
    n "Actually, you have to abide by the rules no matter what, Yoichi. That’s the point of the game!"
    n "Besides, we’re all close friends, right? Telling truths or doing dares shouldn’t be that big of a deal!"

    show yoichi2 tired2 at p5_5
    voice audio.yoichi_v_annoyed5a1
    yi "Ugh… This is so lame…"

    hide hiro_swim
    hide hiro talking1
    show hiro2_swim at p5_4
    show hiro2 annoyed2 at p5_4
    voice audio.hiro_v_annoyed2
    hi "Why the hell are you being such a killjoy over this game, Wolfboy? Scared of doing dares or having your dirty secrets out in the open?"

    hide yoichi2_swim
    hide yoichi2 tired2
    show yoichi_swim at p5_5
    show yoichi angry1 at p5_5
    voice audio.yoichi_v_scared1
    yi "W-What?! Why the hell would I be scared?!"

    show hiro2 pout1 at p5_4
    voice audio.hiro_v_hmph2
    hi "If you aren’t, then just play the damn game!"

    hide yoichi_swim
    hide yoichi angry1
    show yoichi2_swim at p5_5
    show yoichi2 angry1 at p5_5
    voice audio.yoichi_v_agree3a
    yi "Okay, fine! Whatever! You guys aren’t gonna stop ‘til I say yes anyway!"

    show natsumi talking1 at p5_3
    voice audio.natsumi_v_conjunction1
    n "Anyway! Let’s get this started before Yoichi quits on us again! I’ll go first!"

    show natsumi playful1 at p5_3
    voice audio.natsumi_v_keitaro1
    n "And I choose you, Keitaro!"

    show keitaro surprised1 at p5_1
    voice audio.keitaro_v_surprised7
    k "E-Eh? Me? "

    show natsumi confident1 at p5_3
    voice audio.natsumi_v_question1
    n "Truth or dare?!"

    $ shuffle_menu()
    $ working = False
    menu:
        n "Truth or dare?!{fast}"
        "Truth!":
            $ working = True
            show keitaro thinking2 at p5_1
            voice audio.keitaro_v_thinking2
            k "I pick truth!"

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_agree5a
            n "Alright! I’ve got the perfect one…! "

            show natsumi laugh2 at p5_3

            n "I hope you’re ready Keitaro. This one is going to be really embarrassing!"

            hide keitaro_swim
            hide keitaro thinking2
            show keitaro2_swim at p5_1
            show keitaro2 worry2 at p5_1
            k "*gulp*"

            hide natsumi_swim
            hide natsumi laugh2
            show natsumi2_swim at p5_3
            show natsumi2 playful1 at p5_3
            voice audio.natsumi_v_conjunction8c
            n "Have you ever…"

            show keitaro2 worry1 at p5_1
            voice audio.keitaro_v_worry2c
            k "H-Here it comes…"

            hide natsumi2_swim
            hide natsumi2 playful1
            show natsumi_swim at p5_3
            show natsumi confident1 at p5_3
            voice audio.natsumi_v_laugh4d
            n "…gone to bed without brushing your teeth?!"

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at p5_1
            show keitaro talking2 at p5_1
            voice audio.keitaro_v_question3
            k "What?"

            hide hiro2_swim
            hide hiro2 angry5
            show hiro_swim at p5_4
            show hiro laugh3 at p5_4
            voice audio.hiro_v_laugh1
            hi "HAHAHA!! Natsumi, come on!!"

            show yoichi2 sigh1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "Ugh. I knew it."

            show natsumi confused1 at p5_3
            voice audio.natsumi_v_question3b
            n "W-What? I thought it was a good question!"

            show keitaro compassion3 at p5_1
            voice audio.keitaro_v_compassion11
            k "I-It’s okay, Natsumi. You’ll get to ask better questions on your next turn."
            k "And to answer your question... yes. I have gone to bed before without brushing."

            show natsumi annoyed1 at p5_3
            voice audio.natsumi_v_hmm1
            n "When?!"

            hide keitaro_swim
            hide keitaro compassion3
            show keitaro2_swim at p5_1
            show keitaro2 thinking2 at p5_1
            voice audio.keitaro_v_thinking2
            k "Umm… Almost a week ago when I got sick…?"

            show hiro laugh3 at p5_4
            voice audio.hiro_v_laugh3b
            hi "Pfft! It’s a good thing Hunter didn’t smell your bad breath that day!"

            show hunter2 shy2 at p5_2
            voice audio.hunter_v_err1a
            hu "Erm…"

            show natsumi laugh2 at p5_3
            voice audio.natsumi_v_confident3a
            n "Haha! See, guys? It’s really embarrassing! I am getting the hang of it!"

            hide yoichi2_swim
            hide yoichi2 sigh1
            show yoichi_swim at p5_5
            show yoichi nyeh1 at p5_5
            voice audio.yoichi_v_agree8d1
            yi "Wow, now I’m horrified. I’ll never be able to look at Frogboy the same again."

            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_laugh2
            n "I know, right Yoichi? I didn’t know I was this good at this game!"

            hide yoichi_swim
            hide yoichi nyeh1
            show yoichi2_swim at p5_5
            show yoichi2 sigh1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "You can’t even get my sarcasm, can you…?"
        "Dare.":
            $ working = True
            show keitaro thinking2 at p5_1
            voice audio.keitaro_v_thinking2
            k "Umm… How about a dare?"

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at p5_2
            show hunter amazed1 at p5_2
            voice audio.hunter_v_amazed3
            hu "Wow, Keitaro… You’re so brave…"

            show natsumi surprised1 at p5_3
            voice audio.natsumi_v_surprised1
            n "Oh! I have to think of something really good for this, then! You'd better get ready!"

            show keitaro worry2 at p5_1
            k "*gulp*"

            hide natsumi_swim
            hide natsumi surprised1
            show natsumi2_swim at p5_3
            show natsumi2 talking2 at p5_3
            voice audio.natsumi_v_conjunction8c
            n "Keitaro has to…"

            hide keitaro_swim
            hide keitaro worry2
            show keitaro2_swim at p5_1
            show keitaro2 worry1 at p5_1
            voice audio.keitaro_v_worry2c
            k "H-Here it comes…"

            hide natsumi2_swim
            hide natsumi2 talking2
            show natsumi_swim at p5_3
            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_laugh2
            n "…do a handstand!"

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at p5_1
            show keitaro surprised1 at p5_1
            voice audio.keitaro_v_surprised7
            k "Eh?"

            hide hiro2_swim
            hide hiro2 angry5
            show hiro_swim at p5_4
            show hiro laugh2 at p5_4
            voice audio.hiro_v_laugh1
            hi "HAHAHA!! Natsumi, come on!!"

            show yoichi2 sigh1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "Ugh. I knew it."

            show natsumi confused1 at p5_3
            voice audio.natsumi_v_question3b
            n "W-What? I thought it was a good dare!"

            show keitaro compassion1 at p5_1
            voice audio.keitaro_v_compassion11
            k "I-It’s okay, Natsumi. You’ll get to ask for better dares on your next turn."

            show keitaro talking2 at p5_1
            voice audio.keitaro_v_but1
            k "But here, let me try!"

            show keitaro pain1 at p5_1
            voice audio.keitaro_v_pain1
            k "W-Whoa! Oof!" with vpunch

            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_confident3a
            n "Haha! See, guys? It’s really embarrassing! I’m getting the hang of it!"

            hide yoichi2_swim
            hide yoichi2 sigh1
            show yoichi_swim at p5_5
            show yoichi nyeh1 at p5_5
            voice audio.yoichi_v_agree7a
            yi "Man, I sure am glad I didn’t get that dare. I don’t know how I would have survived."

            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_laugh2
            n "I know, right Yoichi? I didn’t know I was this good at this game!"

            hide yoichi_swim
            hide yoichi nyeh1
            show yoichi2_swim at p5_5
            show yoichi2 sigh1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "You can’t even sense sarcasm, can you…?"
        "Truth.":
            $ working = True
            $ score_hunter += 1
            show keitaro thinking2 at p5_1
            voice audio.keitaro_v_thinking2
            k "I think I’ll be safe for the start and pick truth."

            show natsumi playful1 at p5_3
            voice audio.natsumi_v_keitaro1b
            n "Don't be so sure, Keitaro! I've got a really good one ready for you! "

            show keitaro worry1 at p5_1
            voice audio.keitaro_v_worry2a
            k "O-Oh no…"

            hide natsumi_swim
            hide natsumi playful1
            show natsumi2_swim at p5_3
            show natsumi2 playful1 at p5_3
            voice audio.natsumi_v_conjunction8c
            n "What's the most... "

            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at p5_1
            show keitaro2 worry2 at p5_1
            k "*gulp*"

            hide natsumi2_swim
            hide natsumi2 playful2
            show natsumi_swim at p5_3
            show natsumi confident1 at p5_3
            voice audio.natsumi_v_laugh4d
            n "...embarrassing thing you've ever done in class?! "

            show yoichi2 playful1 at p5_5
            voice audio.yoichi_v_agree6b
            yi "Wow. That's actually not the worst question. Let's hear it, Frogboy. "

            show keitaro2 thinking1 at p5_1
            voice audio.keitaro_v_thinking1
            k "U-Umm... W-Well..."

            show keitaro2 shy1 at p5_1
            voice audio.keitaro_v_well2
            k "This one time in class, I was really tired from spending the night at Hiro's... "

            show keitaro2 shy3 at p5_1
            voice audio.keitaro_v_sigh2
            k "...That I fell asleep in the middle of a lecture! And the next thing I knew, the teacher woke me up for snoring!"

            hide hiro2_swim
            hide hiro2 angry5
            show hiro_swim at p5_4
            show hiro laugh1 at p5_4
            voice audio.hiro_v_laugh3b
            hi "Pfft, that's not all you were doing, Keitaro... Tell them the rest!"

            hide keitaro2_swim
            hide keitaro2 shy3
            show keitaro_swim at p5_1
            show keitaro angry1 at p5_1
            voice audio.keitaro_v_hiro4
            k "H-Hiro!"

            show hiro laugh2 at p5_4
            voice audio.hiro_v_laugh1
            hi "Keitaro wasn't just snoring; he was moaning! He sounded like he was having a really good dream, if you guys know what I mean~"

            show keitaro surprised2 at p5_1
            voice audio.keitaro_v_hiro6
            k "A-Ahh... Hiro! You didn't have to tell them that part!"

            hide yoichi2_swim
            hide yoichi2 playful1
            show yoichi_swim at p5_5
            show yoichi laugh3 at p5_5
            voice audio.yoichi_v_happy1
            yi "GAHAHA! I knew you were a shameless perv, Frogboy!"

            show hunter2 laugh2 at p5_2
            voice audio.hunter_v_laugh2
            hu "*giggles* K-Keitaro, that sounds really embarrassing..."

            show natsumi laugh1 at p5_3
            voice audio.natsumi_v_laugh2
            n "Haha! See, guys? Hunter thinks it's really funny! I am getting the hang of it!"

            show natsumi confused1 at p5_3
            voice audio.natsumi_v_but3
            n "But I’m really curious. What did the moan sound like exactly?"

            show natsumi thinking1 at p5_3
            voice audio.natsumi_v_thinking3a
            n "Did it go like-"

            show natsumi sigh1 at p5_3
            voice audio.natsumi_v_cringe1c
            n "Nnnh…"

            show natsumi laugh2 at p5_3
            n "Or was it more of like an-"

            show natsumi tired1 at p5_3
            voice audio.natsumi_v_sigh4
            n "Aah… "

            show hiro laugh3 at p5_4
            hide hunter2_swim
            hide hunter2 laugh3
            show hunter_swim at p5_2
            show hunter laugh2 at p5_2
            voice audio.hunter_v_laugh4
            hu "Pff…"

            hide yoichi_swim
            hide yoichi laugh3
            show yoichi2_swim at p5_5
            show yoichi2 tired2 at p5_5
            voice audio.yoichi_v_annoyed5a1
            yi "*facepalm*"
        "Dare!":
            $ working = True
            $ score_hunter += 1
            show keitaro grin1 at p5_1
            voice audio.keitaro_v_scheming1b
            k "Dare!"

            show natsumi talking1 at p5_3
            voice audio.natsumi_v_agree5a
            n "Alright! I’ve got the perfect one…! "

            show natsumi laugh2 at p5_3

            n "I hope you’re ready Keitaro. This one is really going to be embarrassing!"

            show keitaro worry2 at p5_1
            k "*gulp*"

            show natsumi confident1 at p5_3
            voice audio.natsumi_v_keitaro1b
            n "Alright then, Keitaro! I dare you..."

            hide natsumi_swim
            hide natsumi confident1
            show natsumi2_swim at p5_3
            show natsumi2 playful1 at p5_3
            voice audio.natsumi_v_laugh4d
            n "…to draw a flower on your face for everyone to see!"
            n "With this impermanent marker, of course!"

            show yoichi2 sigh1 at p5_5
            voice audio.yoichi_v_sigh2
            yi "*sigh*"

            show keitaro laugh2 at p5_1
            voice audio.keitaro_v_laugh2
            k "Haha! Sure thing, Natsumi!"

            hide keitaro_swim
            hide keitaro laugh2
            with dissolve

            hide hunter2_swim
            hide hunter2 talking2
            show hunter_swim at p5_2
            show hunter surprised3 at p5_2
            voice audio.hunter_v_keitaro4
            hu "W-Wah, Keitaro. Are you really going to do it?"

            voice audio.keitaro_v_agree3
            k "I already am, Hunter! "

            hide natsumi2_swim
            hide natsumi2 playful1
            show natsumi_swim at p5_3
            show natsumi talking4 at p5_3
            voice audio.natsumi_v_surprised1
            n "Oh, Keitaro! I think you're doing it all wrong."

            show natsumi talking1 at p5_3

            n "Here. Let me borrow the marker. I'll show you how."

            hide natsumi_swim
            hide natsumi talking1
            with dissolve

            voice audio.natsumi_v_confident3c
            n "See the curves around the petals I'm doing, Keitaro?"
            n "And this is the stem... and then the tip!"

            voice audio.keitaro_v_thinking1
            k "U-Umm... Natsumi… Are you sure?"

            show keitaro2_swim at p5_1
            show keitaro2 awkward1 at p5_1
            show keitaro_marker2 at p5_1
            show natsumi_swim at p5_3
            show natsumi laugh1 at p5_3
            show natsumi_marker1 at p5_3
            with dissolve

            voice audio.natsumi_v_laugh2
            n "There! All done!"

            hide hiro2_swim
            hide hiro2 angry5
            show hiro_swim at p5_4
            show hiro laugh2 at p5_4
            voice audio.hiro_v_laugh3b
            hi "PFFFT!"

            hide hunter_swim
            hide hunter surprised3
            show hunter2_swim at p5_2
            show hunter2 worry1 at p5_2
            voice audio.hunter_v_panic4
            hu "O-Oh, no…!"

            hide yoichi2_swim
            hide yoichi2 sigh1
            show yoichi_swim at p5_5
            show yoichi laugh1 at p5_5
            voice audio.yoichi_v_happy4
            yi "GAHAHAHAHA!!!"

            show natsumi confused3 at p5_3
            voice audio.natsumi_v_confused3f
            n "Huh? What's everybody laughing about?"

            show yoichi laugh2 at p5_5
            voice audio.yoichi_v_happy3
            yi "You drew a big, old dick on your face, Mr. Perfect! HAHAHA!!!"

            show hiro laugh1 at p5_4
            voice audio.hiro_v_laugh1
            hi "Hahaha! You sure you didn’t do this on purpose, Natsumi?!"

            show natsumi confused1 at p5_3
            voice audio.natsumi_v_agree4a
            n "Of course, I did it on purpose! This flower is exactly what I drew to get my art badge from Scoutmaster Yoshi!"

            show hiro laugh3 at p5_4
            voice audio.hiro_v_laugh2
            hi "That didn’t help at all! Hahaha!!"

            show yoichi laugh4 at p5_5
            voice audio.yoichi_v_happy5
            yi "WAHAHA!!! I can’t with this idiot!!!"

            show hunter2 laugh2 at p5_2
            voice audio.hunter_v_laugh1
            hu "Hahaha! S-Sorry, Natsumi…! I can’t help it! It’s just-!"

            show natsumi sad2 at p5_3
            voice audio.natsumi_v_worry4d
            n "Oh no, not you too, Hunter…"

            show keitaro2 laugh2 at p5_1
            voice audio.keitaro_v_laugh1
            k "Haha, here, Natsumi. Let's get these off our faces."

            hide keitaro2_swim
            hide keitaro2 laugh2
            hide keitaro_marker2
            hide natsumi_marker1
            show keitaro_swim at p5_1
            show keitaro laugh2 at p5_1
            show natsumi worry2 at p5_3
            with dissolve

    hide yoichi_swim
    hide yoichi laugh4
    show yoichi2_swim at p5_5
    show yoichi2 sigh1 at p5_5
    voice audio.yoichi_v_sigh3
    yi "I seriously still can't believe this loser... He used up his turn making fun of himself instead!"

    hide keitaro_swim
    hide keitaro laugh2
    hide keitaro surprised2
    hide keitaro smile2
    hide keitaro pain1
    show keitaro2_swim at p5_1
    show keitaro2 talking2 at p5_1
    voice audio.keitaro_v_well1
    k "Well, Natsumi did try his best at least! His ideas weren't that bad~"

    show yoichi2 playful3 at p5_5
    voice audio.yoichi_v_hah1
    yi "Pfft, of course YOU'D say that. You're just as lame as him! "
    yi "I bet you can't come up with anything better than he did!"

    hide keitaro2_swim
    hide keitaro2 talking2
    show keitaro_swim at p5_1
    show keitaro pout1 at p5_1
    voice audio.keitaro_v_hmph1
    k "Hmph! Alright then. It's my turn! Truth or dare, Yoichi?"

    hide yoichi2_swim
    hide yoichi2 playful3
    show yoichi_swim at p5_5
    show yoichi confident3 at p5_5
    voice audio.yoichi_v_hah2
    yi "Hah! You're doing me, Frogboy? Guess I get off easy then~"
    yi "I'm no chicken, so I pick dare!"

    show keitaro grin1 at p5_1
    voice audio.keitaro_v_scheming1d
    k "Hehe, are you sure~? There are no takebacks!"

    show yoichi confident2 at p5_5
    voice audio.yoichi_v_rush4f1
    yi "Pfft, do your worst, Frogboy!"

    show keitaro talking1 at p5_1
    voice audio.keitaro_v_agree5a
    k "Alright, you asked for it~ I dare you to..."

    show keitaro playful1 at p5_1
    k "…give Natsumi a big hug for a full minute!"

    show yoichi surprised1 at p5_5
    voice audio.yoichi_v_question1c1
    yi "W-What?! What kind of lame-ass dare is that?"

    show natsumi compassion1 at p5_3
    voice audio.natsumi_v_aww1
    n "Awww, that sounds so sweet! I've never been able to get Yoichi to hug me!"

    show yoichi angry1 at p5_5
    voice audio.yoichi_v_insult6a1
    yi "And you never will! There's no way I'm rubbing up against this loser!"

    show hiro talking1 at p5_4
    voice audio.hiro_v_wait1
    hi "Wait. Weren't you the one who said that you could handle anything Keitaro threw at you, Wolfboy?"

    show hiro laugh1 at p5_4
    voice audio.hiro_v_laugh2
    hi "I didn't realize you’d get so scared over a little hug~"

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr2
    yi "GRAH! Fine! But you just wait, Frogboy! I'll get you back for this!"

    show yoichi_swim at p5_4
    show yoichi angry4 at p5_4
    show hiro_swim at p5_5
    show hiro laugh1 at p5_5
    with move

    show natsumi smile2 at p5_3
    voice audio.natsumi_v_aww1
    n "Aww, Yoichi! You're so warm and cuddly~! I thought you'd be a lot rougher and harder with all those muscles of yours."

    show yoichi angry2 at p5_4
    voice audio.yoichi_v_rage6
    yi "S-Shut the hell up, Mr. Perfect..."

    show natsumi relief1 at p5_3
    voice audio.natsumi_v_dontworry1
    n "Is this still awkward for you, Yoichi? Don't worry. I'll just hug back!"

    show natsumi_swim at right3
    show natsumi relief1 at right3
    with move

    hide yoichi_swim
    hide yoichi angry2
    show yoichi_swim_blush1 at p5_4
    show yoichi pain1 at p5_4
    voice audio.yoichi_v_surprised2d
    yi "GRAH! Let go of me, you weirdo!" with vpunch

    show hiro laugh2 at p5_5
    voice audio.hiro_v_laugh1
    hi "Hahaha! Serves you right, Wolfboy!"

    hide hunter2_swim
    hide hunter2 shy2
    hide hunter2 laugh2
    show hunter_swim at p5_2
    show hunter laugh2 at p5_2
    voice audio.hunter_v_laugh1
    hu "Hehe, I've never seen Yoichi blush like that..."

    show hiro playful1 at p5_5
    voice audio.hiro_v_hey2
    hi "Hey Wolfboy, want me to join in too? You just look so huggable now~"

    show yoichi angry4 at p5_4
    voice audio.yoichi_v_grr1
    yi "GRRR! Shut it, Torch-head!"
    yi "Has it been a minute yet, dammit?!"

    show keitaro laugh2 at p5_1
    voice audio.keitaro_v_laugh2
    k "Haha, alright. You can let go now, Yoichi~"

    show natsumi_swim at p5_3
    show natsumi normal1 at p5_3
    with move

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_relief2
    yi "UGH! Finally!"

    show hiro laugh2 at p5_5
    voice audio.hiro_v_aww1e2
    hi "Aww, such a good dog, listening to Keitaro's orders~ "
    hi "Want me to get you a treat~?"

    hide yoichi_swim_blush1
    hide yoichi angry1
    show yoichi_swim at p5_4
    show yoichi rage1 at p5_4
    voice audio.yoichi_v_hiro3
    yi "THAT'S IT! I was gonna take it out on Frogboy, but now, it's on, Torch-head!"
    yi "TRUTH OR DARE!"

    show yoichi playful1 at p5_4
    voice audio.yoichi_v_teasing1
    yi "But you better pick dare, or else I'll kick your ass!!"

    show hiro angry1 at p5_5
    voice audio.hiro_v_agree3h
    hi "Grr… Fine! I choose dare! I mean, what could this stupid Wolfboy possibly ask that I can’t do?"

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "I dare you to strip."

    show hiro panic2 at p5_5
    voice audio.hiro_v_panic1
    hi "WHAT?! That’s ridiculous! I’m not doing that!"

    show keitaro worry1 at p5_1
    voice audio.keitaro_v_yoichi5
    k "Y-Yoichi… isn’t that too much…?"

    hide hunter_swim
    hide hunter laugh2
    show hunter2_swim at p5_2
    show hunter2 thinking1 at p5_2
    voice audio.hunter_v_thinking2
    hu "That’s just straight up bullying…"

    show yoichi angry1 at p5_4
    voice audio.yoichi_v_confident5c1
    yi "SEE?! This is why I thought the game was frikking lame! "

    hide natsumi_swim
    hide natsumi normal1
    show natsumi2_swim at p5_3
    show natsumi2 talking2 at p5_3
    voice audio.natsumi_v_unsure1c
    n "W-Well… the rules did state that—"

    hide hiro_swim
    hide hiro panic2
    show hiro2_swim at p5_5
    show hiro2 annoyed4 at p5_5
    voice audio.hiro_v_ugh2
    hi "UGH… FINE! I’m not gonna be ‘that guy,’ okay?"

    hide hiro2_swim
    hide hiro2 annoyed4
    show hiro2_naked at p5_5
    show hiro2 pout1 at p5_5
    with dissolve

    voice audio.hiro_v_hmph2
    hi "T-There! Happy now?!"

    show hunter2 shy2 at p5_2
    hu "*gulp*"

    hide keitaro_swim
    hide keitaro worry1
    show keitaro2_swim at p5_1
    show keitaro2 awkward1 at p5_1
    voice audio.keitaro_v_thinking2
    k "Umm…"

    show natsumi2 awkward1 at p5_3
    n "..."

    show yoichi laugh5 at p5_4
    voice audio.yoichi_v_happy5
    yi "BWAHAHAHAHAHA! You actually did it, Torch-head!"

    show hiro2 angry2 at p5_5
    voice audio.hiro_v_hey3
    hi "H-Hey! This is part of the game! And it just means I’m a good sport, you know!"

    show yoichi talking2 at p5_4
    voice audio.yoichi_v_keitaro2
    yi "Quick, Frogboy! Take a picture of his tiny wiener!"

    show keitaro2 worry1 at p5_1
    voice audio.keitaro_v_surprised6
    k "I…"

    hide hiro2_naked
    hide hiro2 angry2
    show hiro_naked at p5_5
    show hiro angry1 at p5_5
    voice audio.hiro_v_hey2
    hi "Hey! No fair! Only one dare at a time!"

    show yoichi compassion4 at p5_4
    voice audio.yoichi_v_happy3
    yi "HAHAHA!!! This is priceless!"

    show hiro pout3 at p5_5
    voice audio.hiro_v_hmph2
    hi "What are you laughing so hard for, Wolfboy? Are you that happy to see my dick?"

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "Hah! You wish! Why would I be happy to see that sad baby carrot?"

    show natsumi2 awkward3 at p5_3
    voice audio.natsumi_v_hiro4
    n "U-Umm… You really didn’t have to go full nude, Hiro… Yoichi did just tell you to ‘strip’ after all. You could’ve left your underwear on. "

    show hiro angry5 at p5_5
    voice audio.hiro_v_hey1
    hi "Hey! It’s not like you guys haven’t seen this! I mean, we’ve all taken a bath together, haven’t we?"

    show hunter2 shy4 at p5_2
    voice audio.hunter_v_denial4
    hu "But it’d be awkward to continue the game with you being the only one naked..."

    show keitaro2 talking2 at p5_1
    voice audio.keitaro_v_hiro7
    k "H-Here, Hiro. Put it back on. "

    show hiro pout1 at p5_5
    voice audio.hiro_v_hmph2
    hi "Alright, fine! "

    hide hiro_naked
    hide hiro pout1
    show hiro_swim at p5_5
    show hiro angry4 at p5_5
    with dissolve

    voice audio.hiro_v_angry3
    hi "Grrr!! Just wait ‘til I get back at you, Wolfboy!"

    show yoichi laugh1 at p5_4
    voice audio.yoichi_v_happy3
    yi "Gahaha! This game is a lot more fun than I thought."

    show hiro playful1 at p5_5
    voice audio.hiro_v_natsumi1
    hi "Hey, Natsumi! It's my turn now, right?"

    show natsumi2 talking1 at p5_3
    voice audio.natsumi_v_agree3a
    n "Ah, why yes, Hiro. It i-"

    show hiro playful3 at p5_5
    voice audio.hiro_v_boastful1
    hi "OKAY! I PICK WOLFBOY! I DARE YOU TO STRIP TOO! ALL OF IT! NAKED!"

    show hunter2 thinking1 at p5_2
    voice audio.hunter_v_thinking1
    hu "I-I don’t think that’s possible… You have to pick someone other than the one who picked you."

    show yoichi playful3 at p5_4
    voice audio.yoichi_v_hah2
    yi "HA! Joke's on you, Torch-head! Bleh~!"
    yi "And besides, you have to ask, \"truth or dare\" first, you dumbass!"

    show hiro angry1 at p5_5
    voice audio.hiro_v_panic1
    hi "No fair! You guys are cheating!"

    show yoichi talking2 at p5_4
    voice audio.yoichi_v_insult3
    yi "You’re the one who wanted to play this, idiot!"

    show hiro talking2 at p5_5
    voice audio.hiro_v_annoyed2
    hi "Alright, fine! "

    show hiro talking1 at p5_5
    voice audio.hiro_v_hunter3
    hi "…Hunter! I choose you!"

    show hunter2 surprised1 at p5_2
    voice audio.hunter_v_confused1
    hu "W-What? M-Me?"

    show hiro talking2 at p5_5
    voice audio.hiro_v_agree4e
    hi "Yeah! Truth or dare? "

    show hunter2 thinking2 at p5_2
    voice audio.hunter_v_doubt1
    hu "U-Uhh… I… don’t want to strip, so I pick ‘truth’…"

    show hiro confident2 at p5_5
    voice audio.hiro_v_agree3a
    hi "Alright!"

    show hiro talking2 at p5_5
    voice audio.hiro_v_sooo4
    hi "So, Hunter! Tell us the truth~ Do you have a crush on Keitaro? "

    hide hunter2_swim
    hide hunter2 thinking2
    show hunter_swim at p5_2
    show hunter surprised1 at p5_2
    voice audio.hunter_v_surprised4b2
    hu "W-Wha…!"

    show keitaro2 worry1 at p5_1
    voice audio.keitaro_v_hiro5
    k "H-Hiro! Isn’t that too personal to ask?"

    show hiro confused1 at p5_5
    voice audio.hiro_v_hey3
    hi "Hey, you guys asked me to strip! Things are personal now! "
    hi "And besides, don’t think I haven’t noticed Keitaro spending more time with Hunter more than with me, his best friend!"

    show hiro talking2 at p5_5
    voice audio.hiro_v_conjunction2c
    hi "Not that there’s anything wrong with that! I just really wanna know!"

    hide keitaro2_swim
    hide keitaro2 worry1
    show keitaro_swim at p5_1
    show keitaro awkward2 at p5_1
    show keitaro_sweat1 at p5_1
    voice audio.keitaro_v_hiro3
    k "Hiro! Hunter and I are hanging out a lot more because—"

    show hiro angry1 at p5_5
    voice audio.hiro_v_hey1
    hi "Hey! I asked Hunter, not you, Keitaro."

    hide hunter_swim
    hide hunter surprised1
    show hunter2_swim at p5_2
    show hunter2 shy3 at p5_2
    voice audio.hunter_v_conjunction4a1
    hu "W-Well… Uhh…"

    show hunter2 shy2 at p5_2
    voice audio.hunter_v_i1
    hu "I-I…"

    hide hunter2_swim
    hide hunter2 shy2
    show hunter_swim_blush2 at p5_2
    show hunter pain2 at p5_2
    show hunter_sweat1 at p5_2
    voice audio.hunter_v_wait2
    hu "I have to go to the bathroom!!"

    hide hunter_swim_blush2
    hide hunter pain2
    hide hunter_sweat1
    with dissolve

    show keitaro_swim at p4_1
    show keitaro worry1 at p4_1
    show keitaro_sweat1 at p4_1
    show natsumi2_swim at p4_2
    show natsumi2 worry1 at p4_2
    show yoichi_swim at p4_3
    show yoichi grin1 at p4_3
    show hiro_swim at p4_4
    show hiro angry1 at p4_4
    with move

    voice audio.hiro_v_hey3
    hi "Hey! That’s not fair! He can’t just run out on a question!"

    show yoichi laugh1 at p4_3
    voice audio.yoichi_v_happy3
    yi "Gahaha! Did you guys see Twinkerbell’s face? He was as red as a tomato!"

    hide keitaro_swim
    hide keitaro worry1
    hide keitaro_sweat1
    show keitaro2_swim at p4_1
    show keitaro2 worry2 at p4_1
    voice audio.keitaro_v_thinking2
    k "U-Um... if you guys don't mind, I'll just go check on Hunter real quick!"

    show hiro angry2 at p4_4
    voice audio.hiro_v_hey4
    hi "H-Hey, what about our game-"

    hide keitaro2_swim
    hide keitaro2 worry2
    with dissolve

    show natsumi2_swim at left
    show natsumi2 worry1 at left
    show yoichi_swim at center
    show yoichi laugh1 at center
    show hiro_swim at right
    show hiro angry2 at right
    with move

    hide hiro_swim
    hide hiro angry2
    show hiro2_swim at right
    show hiro2 sigh1 at right
    voice audio.hiro_v_sigh3c
    hi "*sigh*"

    show natsumi2 shy2 at left
    voice audio.natsumi_v_worry4b
    n "Poor Hunter must’ve been holding that in this whole time!"

    hide yoichi_swim
    hide yoichi laugh1
    show yoichi2_swim at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_confused1
    yi "You seriously fell for that excuse, Mr. Perfect?"

    hide natsumi2_swim
    hide natsumi2 shy2
    show natsumi_swim at left
    show natsumi surprised2 at left
    voice audio.natsumi_v_surprised1
    n "Oh! Does that mean Hunter ran away because he was actually embarrassed by Hiro’s question?!"

    show yoichi2 annoyed2 at center
    voice audio.yoichi_v_sarcastic2
    yi "DUH! "

    hide natsumi_swim
    hide natsumi surprised2
    show natsumi2_swim at left
    show natsumi2 talking2 at left
    voice audio.natsumi_v_thinking1
    n "Then that means Hunter really has a crush on-"

    hide yoichi2_swim
    hide yoichi2 annoyed2
    show yoichi_swim at center
    show yoichi annoyed1 at center
    voice audio.yoichi_v_unimpressed2
    yi "No shit, Sherlock! Took you long enough to figure that out!"

    hide natsumi2_swim
    hide natsumi2 talking2
    show natsumi_swim at left
    show natsumi talking4 at left
    voice audio.natsumi_v_conjunction8a
    n "So you guys knew that all this time? How come I never saw it that way?"

    hide hiro2_swim
    hide hiro2 sigh1
    show hiro_swim at right
    show hiro talking1 at right
    voice audio.hiro_v_rush4
    hi "Come on. You can’t deny the way he and Keitaro are always acting now."
    hi "I just wanna know if they’re together or not!"

    show yoichi annoyed3 at center
    voice audio.yoichi_v_annoyed2
    yi "Pfft! Why would you care who they’re into?!"

    show natsumi compassion2 at left
    voice audio.natsumi_v_unsure2
    n "W-Well, maybe we shouldn’t snoop too much into it. I’m sure the two of them will share what’s going on between them with us when they’re ready!"

    show hiro talking2 at right
    voice audio.hiro_v_agree1
    hi "I guess you’re right… Well, we might as well keep playing while we wait for them to get back."

    show yoichi talking2 at center
    voice audio.yoichi_v_agree8b2
    yi "Good, then it’s my turn again! Torch-head! Pick dare!!"

    show hiro surprised1 at right
    voice audio.hiro_v_panic1
    hi "Eh?! You can’t choose for me!!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_beach_sunset with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound sfxloop_wavesnight loop

    show hunter_swim at center
    show hunter sigh2 at center
    voice audio.hunter_v_sigh3
    hu "*sigh* I did it again… I freaked out and ran away…"
    hu "Why did I do that anyway…? All Hiro did was ask me was if I had a crush on Keitaro…"

    show hunter shy3 at center
    voice audio.hunter_v_mnn1a3
    hu "…with Keitaro sitting right next to me…"
    hu "Maybe they think there’s something else going on between Keitaro and me…?"

    hide hunter_swim
    hide hunter sad2
    show hunter2_swim at center
    show hunter2 worry1 at center
    voice audio.hunter_v_panic4
    hu "Oh, no! And I ran away from them… Now, they’re going to suspect me even more!"
    hu "M-Maybe they saw us doing ‘it’ yesterday… that would be so embarrassing!!"

    hide hunter2_swim
    hide hunter2 worry1
    show hunter_swim at center
    show hunter sad6 at center
    voice audio.hunter_v_sigh3
    hu "T-They’ll get the wrong idea! I don’t want them to think I made Keitaro do ‘that’ with me just because we’re really close friends…!"

    show hunter_swim at left2
    show hunter sad6 at left2
    with move

    show keitaro_swim at right
    show keitaro talking2 at right
    with dissolve

    voice audio.keitaro_v_hunter2
    k "Hunter! There you are! "

    show keitaro_swim at right2
    show keitaro worry1 at right2
    with move

    voice audio.keitaro_v_compassion5
    k "You suddenly ran away! Are you okay?"

    show hunter surprised1 at left2
    voice audio.hunter_v_keitaro1
    hu "K-Keitaro!"

    show hunter compassion5 at left2
    voice audio.hunter_v_imfine1
    hu "Yes, I’m fine! I just really needed a bathroom break! H-Haha…!"

    show keitaro sad1 at right2
    k "{i}(He obviously got flustered because of what Hiro asked him… What should I say…?){/i}"

    $ shuffle_menu()
    $ working = False
    menu:
        k "{i}(He obviously got flustered because of what Hiro asked him… What should I say…?){fast}{/i}"
        "Do you really have a crush on me?":
            $ working = True
            $ score_hunter -= 2
            hide keitaro_swim
            hide keitaro sad1
            show keitaro2_swim at right2
            show keitaro2 compassion3 at right2
            voice audio.keitaro_v_hunter4
            k "Do you really have a crush on me, Hunter?"

            hide hunter_swim
            hide hunter compassion5
            show hunter_swim_blush1 at left2
            show hunter surprised1 at left2
            voice audio.hunter_v_surprised3e
            hu "Wah! Keitaro!"

            show keitaro2 worry1 at right2
            voice audio.keitaro_v_denial5
            k "I mean… that’s the reason you got so flustered and ran away, right?"

            show hunter sigh3 at left2
            voice audio.hunter_v_i1
            hu "I..."

            voice audio.hunter_v_err1b
            hu "Uhh…"

            hide keitaro2_swim
            hide keitaro2 worry1
            show keitaro_swim at right2
            show keitaro talking1 at right2
            voice audio.keitaro_v_well1
            k "Well, Hunter! You don’t really have to answer that!"
        "Explosive diarrhea.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro_swim
            hide keitaro sad1
            show keitaro2_swim at right2
            show keitaro2 thinking1 at right2
            voice audio.keitaro_v_thinking5a
            k "That must've been a huge dump, huh?"

            show hunter worry1 at left2
            voice audio.hunter_v_surprised4b1
            hu "A-Ah, yeah... I mean, NO!"

            show hunter sad2 at left2
            voice audio.hunter_v_conjunction2c
            hu "H-Honestly, I just made that up so I didn't have to answer Hiro’s question…"
        "Are you sure that's why you ran away?":
            $ working = True
            hide keitaro_swim
            hide keitaro sad1
            show keitaro2_swim at right2
            show keitaro2 confused3 at right2
            voice audio.keitaro_v_unsure4a
            k "Are you sure that's why you ran away, Hunter?"
            k "Or is there something you're not telling me?"

            show hunter sad2 at left2
            voice audio.hunter_v_conjunction4e
            hu "W-Well..."

            show hunter sigh2 at left2
            voice audio.hunter_v_sigh3
            hu "*sigh*"

            show hunter sad2 at left2
            voice audio.hunter_v_conjunction2c
            hu "Honestly, I was just making an excuse so I didn't have to answer Hiro’s question…"
        "I would've been nervous too.":
            $ working = True
            $ score_hunter += 1
            show keitaro compassion3 at right2
            voice audio.keitaro_v_compassion8
            k "It’s okay, Hunter. I know exactly why you ran away."
            k "I would’ve been nervous to answer that kind of question in front of everyone else too."

            show hunter compassion3 at left2
            voice audio.hunter_v_gratitude2
            hu "Thank you for understanding that, Keitaro…"

    hide hunter_swim_blush1
    hide hunter sigh3
    show hunter_swim at left2
    show hunter sad2 at left2
    voice audio.hunter_v_apology6a4
    hu "I’m sorry again for running away like that...! I really didn’t mean to this time!"
    hu "I was worried I’d say something that would make things awkward for you in front of everyone."

    show hunter shy2 at left2
    voice audio.hunter_v_thinking1
    hu "I just didn’t want them to think that I liked you more than everyone else here."

    hide keitaro2_swim
    hide keitaro2 confused3
    hide keitaro2 thinking1
    show keitaro_swim at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_compassion7
    k "Of course, Hunter! I completely understand!"

    show hunter compassion3 at left2
    voice audio.hunter_v_denial4
    hu "But I think I’m ready to go back now! I was actually really having fun with our game so far!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh2
    k "Haha! Looks like Hiro really got you, huh?"

    show hunter laugh1 at left2
    voice audio.hunter_v_agree4b2
    hu "Y-Yeah, haha!"

    show keitaro confused1 at right2
    voice audio.keitaro_v_thinking3
    k "I can tell him to ask you something else instead, if that'll help!"

    show hunter smile1 at left2
    voice audio.hunter_v_agree3a2
    hu "Sure, Keitaro!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Okay then! Let’s g-"

    show hunter_swim at p5_1
    show hunter surprised4 at p5_1
    show keitaro_swim at p5_2
    show keitaro awkward1 at p5_2
    with move

    show seto_sleep at p5_4
    show seto talking2 at p5_4
    show felix_sleep at p5_5
    show felix normal1 at p5_5
    with dissolve

    voice audio.seto_v_felix4
    s "I told you, Felix! You can’t do that!"

    show felix sad5 at p5_5
    voice audio.felix_v_sad1
    f "But… I’m just so uncomfortable with how we’re staying here…"
    f "Is it too much to ask for a little comfort from our vacation here?"

    show seto sigh1 at p5_4
    voice audio.seto_v_sigh4
    s "I don’t understand. What kind of ‘comfort’ are you looking for? I’m pretty sure everyone else is comfortable with their stay here. "
    s "I mean, sure having no games to play or internet really sucks… but even I would say it's fun out here!"

    show felix worry1 at p5_5
    voice audio.felix_v_unwell1
    f "I told you I just need an air-conditioned place where I can cool off! Staying in the tents always makes me feel so hot and sweaty."

    show seto confused2 at p5_4
    voice audio.seto_v_doubt2a
    s "So, your solution is to hire a limo service to take you to the nearest five-star hotel?"

    show felix talking3 at p5_5
    voice audio.felix_v_agree1a
    f "W-Why not…?"

    show seto sigh2 at p5_4
    voice audio.seto_v_sigh4
    s "*sigh* I told you it won’t be long ‘til night-time. Then it’ll be as cold and airy as you like!"

    show felix angry2 at p5_5
    voice audio.felix_v_disagree2a
    f "No, Seto! I want it now! It’s been hot all day!"

    show seto annoyed2 at p5_4
    voice audio.seto_v_annoyed1a
    s "Tsk. Whatever, Felix! I’m going back to our tent! Stay here outside if that’s what you really want!"

    hide seto_sleep
    hide seto angry2
    with dissolve

    show felix shy2 at p5_5
    f "..."

    show hunter_swim at left
    show hunter worry1 at left
    show keitaro_swim at center
    show keitaro worry1 at center
    show felix_sleep at right
    show felix sad5 at right
    with move

    hide keitaro_swim
    hide keitaro worry1
    show keitaro2_swim at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_felix5
    k "Felix? Is everything alright?"

    hide hunter_swim
    hide hunter worry1
    show hunter2_swim at left
    show hunter2 thinking1 at left
    voice audio.hunter_v_thinking1
    hu "You and Seto seemed like you were arguing quite a bit…"

    show felix sad8 at right
    voice audio.felix_v_sigh3
    f "Y-Yeah… Seto’s been a bit more impatient with me lately…"
    f "I don’t understand… all I want is to be comfortable… "

    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "W-What’s the matter? Haven’t you gotten used to our stay here?"

    show felix talking5 at right
    voice audio.felix_v_denial2b
    f "N-Not really. I mean, I do think a lot of things can be improved…"
    f "There are no real toilets, no showers, no sinks… And we go to bed in those hot and sweaty tents all night!"

    show felix talking1 at right
    voice audio.felix_v_conjunction3b1
    f "Plus, there’s not much to do here… All we ever do is sit around and have outdoor activities."
    f "It’s like they’re only interested in making us do everything ourselves!"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_well2
    k "W-Well… this is an adventure camp. We’re supposed to learn and have all sorts of new experiences while we’re here."

    show felix talking1 at right
    voice audio.felix_v_agree1b
    f "I know, but I just can’t understand why Seto doesn’t sympathize with how terrible I feel when I know this isn't exactly his comfort zone either! "
    f "Why was he so annoyed with me?"

    $ shuffle_menu()
    $ working = False
    menu:
        f "Why was he so annoyed with me?{fast}"
        "Stop acting like a spoiled brat.":
            $ working = True
            $ score_hunter -= 1
            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro worry1 at center
            voice audio.keitaro_v_felix5
            k "Felix, you have to learn to deal with times when things don’t go the way you want them."

            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking1
            k "Complaining so much won’t help anyone. "

            hide hunter2_swim
            hide hunter2 thinking1
            show hunter_swim at left
            show hunter thinking2 at left
            voice audio.hunter_v_thinking2
            hu "I think what Keitaro is trying to say is that if you complain about every little thing, you might come off as 'insensitive' to everyone around you. "
            hu "If you’re willing to accept that some things won’t always be the way you want them to be, you’ll be able look past the bad and see all the good."

            show hunter smile1 at left
            voice audio.hunter_v_conjunction4b1
            hu "I’m sure Seto just wants you to take it easy and enjoy things as they are. That’s why he can’t help but get frustrated when you spend so much time complaining."
            hu "He thinks of you as his friend after all."

            show felix worry1 at right
            voice audio.felix_v_doubt1
            f "D-Do you really think that’s the case…?"

            show hunter smile2 at left
            voice audio.hunter_v_agree4c
            hu "I know it is!"

            show hunter smile1 at left
            voice audio.hunter_v_conjunction2c
            hu "In my case, I’ve let my own insecurities get in the way of spending time with my friends while I’m here before."
            hu "But now that I know they just want to be with me, I feel more confident just spending time with them."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro compassion3 at center
            voice audio.keitaro_v_hunter5
            k "Hunter…"

            show felix talking6 at right
            voice audio.felix_v_agree1b
            f "You’re right, Hunter… I guess I didn’t see how Seto was spending the whole day just trying to get me to have fun…"
            f "It’s no wonder he got frustrated with me."

            show hunter talking1 at left
            voice audio.hunter_v_felix2
            hu "You should go and apologize to him. I’m sure he’ll forgive you."
            hu "He’ll be happy to know that you realized that he was only taking care of you!"

            show felix talking3 at right
            voice audio.felix_v_agree5a
            f "Y-You’re right! I need to go and find Seto!"

            voice audio.felix_v_gratitude1b
            f "Thank you Keitaro, Hunter. I’ll see you guys later!"
        "You were expecting too much.":
            $ working = True
            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro worry1 at center
            voice audio.keitaro_v_felix5
            k "Felix, it’s a little absurd to expect all of these things when you know we’re camping outdoors."

            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking1
            k "Complaining so much won’t help anyone. "

            hide hunter2_swim
            hide hunter2 thinking1
            show hunter_swim at left
            show hunter thinking2 at left
            voice audio.hunter_v_thinking2
            hu "I think what Keitaro is trying to say is that if you complain about every little thing, you might come off as 'insensitive' to everyone around you. "
            hu "If you’re willing to accept that some things won’t always be the way you want them to be, you’ll be able look past the bad and see all the good."

            show hunter smile1 at left
            voice audio.hunter_v_conjunction4b1
            hu "I’m sure Seto just wants you to take it easy and enjoy things as they are. That’s why he can’t help but get frustrated when you spend so much time complaining."
            hu "He thinks of you as his friend after all."

            show felix worry1 at right
            voice audio.felix_v_doubt1
            f "D-Do you really think that’s the case…?"

            show hunter smile2 at left
            voice audio.hunter_v_agree4c
            hu "I know it is!"

            show hunter smile1 at left
            voice audio.hunter_v_conjunction2c
            hu "In my case, I’ve let my own insecurities get in the way of spending time with my friends while I’m here before."
            hu "But now that I know they just want to be with me, I feel more confident just spending time with them."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro compassion3 at center
            voice audio.keitaro_v_hunter5
            k "Hunter…"

            show felix talking6 at right
            voice audio.felix_v_agree1b
            f "You’re right, Hunter… I guess I didn’t see how Seto was spending the whole day just trying to get me to have fun…"
            f "It’s no wonder he got frustrated with me."

            show hunter talking1 at left
            voice audio.hunter_v_felix2
            hu "You should go and apologize to him. I’m sure he’ll forgive you."
            hu "He’ll be happy to know that you realized that he was only taking care of you!"

            show felix talking3 at right
            voice audio.felix_v_agree5a
            f "Y-You’re right! I need to go and find Seto!"

            voice audio.felix_v_gratitude1b
            f "Thank you Keitaro, Hunter. I’ll see you guys later!"
        "Maybe you're missing the point.":
            $ working = True
            $ score_hunter += 1
            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro worry1 at center
            voice audio.keitaro_v_felix5
            k "Felix, maybe you’re missing the point here…"

            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking1
            k "I think the only reason he got annoyed is because you were overlooking the fact that he just wanted to spend time with you."

            show felix worry1 at right
            voice audio.felix_v_reasoning4
            f "B-But shouldn't we both have the things we want? How else can we have any fun?"

            hide hunter2_swim
            hide hunter2 thinking1
            show hunter_swim at left
            show hunter talking2 at left
            voice audio.hunter_v_conjunction4b1
            hu "Well, you can't have everything you want all the time. You really just have to make the best out of every situation you're in."
            hu "Even if things aren’t the best they could be, you should still be able to have fun with your friends."

            show felix sad1 at right
            f "..."

            show hunter thinking2 at left
            voice audio.hunter_v_thinking2
            hu "I think Keitaro is right…"
            hu "Sometimes you have to listen to your friends to understand what will make them happy."

            show hunter talking2 at left

            hu "It’s so easy to get lost in your own thoughts when you’re upset… that you can forget that others really care about you."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro compassion3 at center
            voice audio.keitaro_v_hunter5
            k "Hunter…"

            show hunter smile2 at left
            voice audio.hunter_v_confident1
            hu "Trust me, Felix. When I first came to Camp Buddy, I thought it would be fine for me to be alone without talking to anyone."

            show hunter talking2 at left

            hu "But after I met Keitaro, I started to realize that everyone just wanted to be my friend and spend time with me."
            hu "I just couldn’t see that because I was so convinced that I wasn’t worth spending time with…"

            show hunter smile2 at left
            voice audio.hunter_v_laugh2
            hu "B-But I’m not like that anymore! And I’m really having the time of my life here at camp now!"
            hu "For the first time, I have real friends I can rely on."

            show hunter talking2 at left
            voice audio.hunter_v_conjunction4b1
            hu "And I think you should give yourself and Seto that chance, too."

            show felix surprised4 at right
            f "...!"

            show hunter smile1 at left
            voice audio.hunter_v_confident3
            hu "I’m sure Seto just wants you to take it easy and enjoy things as they are. That’s why he can’t help but get frustrated when you spend so much time complaining."
            hu "He thinks of you as his friend after all."

            show felix sad4 at right
            voice audio.felix_v_apology2
            f "I-I didn’t realize my attitude was stopping me from having a great time with Seto…"
            f "I must have been pushing him away this whole time…"

            show felix angry1 at right
            voice audio.felix_v_angry3b
            f "I feel so stupid! I have to go and apologize to him!"

            show felix talking3 at right
            voice audio.felix_v_gratitude1b
            f "Thank you, Hunter and Keitaro. I really appreciate your help."

            show felix talking4 at right
            voice audio.felix_v_goodbye2b
            f "I’ll go and talk to Seto right away!"
        "He only wanted to have fun with you.":
            $ working = True
            $ score_hunter += 2
            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro worry1 at center
            voice audio.keitaro_v_felix5
            k "Felix… Did you consider that maybe Seto only wanted to have fun with you?"

            hide keitaro_swim
            hide keitaro worry1
            show keitaro2_swim at center
            show keitaro2 thinking1 at center
            voice audio.keitaro_v_thinking1
            k "I think the only reason he got annoyed is because you were complaining about every little thing instead of showing him how much you enjoy spending time with him."

            show felix surprised3 at right
            f "...!"

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro talking1 at center
            voice audio.keitaro_v_well1
            k "Even though Seto doesn’t have his gadgets, he still tries to have fun without worrying about what he doesn’t have right now."
            k "If he can have fun with you even when he doesn’t have everything he wants, don’t you think you could try and do the same?"

            show felix sad1 at right
            f "..."

            hide hunter2_swim
            hide hunter2 thinking1
            show hunter_swim at left
            show hunter thinking2 at left
            voice audio.hunter_v_thinking2
            hu "I think Keitaro is right…"
            hu "Sometimes you have to listen to your friends to understand what will make them happy."

            show hunter talking2 at left

            hu "It’s so easy to get lost in your own thoughts when you’re upset… that you can forget that others really care about you."

            hide keitaro2_swim
            hide keitaro2 thinking1
            show keitaro_swim at center
            show keitaro compassion3 at center
            voice audio.keitaro_v_hunter5
            k "Hunter…"

            show hunter smile2 at left
            voice audio.hunter_v_confident1
            hu "Trust me, Felix. When I first came to Camp Buddy, I thought it would be fine for me to be alone without talking to anyone."

            show hunter talking2 at left

            hu "But after I met Keitaro, I started to realize that everyone just wanted to be my friend and spend time with me."
            hu "I just couldn’t see that because I was so convinced that I wasn’t worth spending time with…"

            show hunter smile2 at left
            voice audio.hunter_v_laugh2
            hu "B-But I’m not like that anymore! And I’m really having the time of my life here at camp now!"
            hu "For the first time, I have real friends I can rely on."

            show hunter talking2 at left
            voice audio.hunter_v_conjunction4b1
            hu "And I think you should give yourself and Seto that chance, too."

            show felix surprised4 at right
            f "...!"

            show hunter smile1 at left
            voice audio.hunter_v_confident3
            hu "I’m sure Seto just wants you to take it easy and enjoy things as they are. That’s why he can’t help but get frustrated when you spend so much time complaining."
            hu "He thinks of you as his friend after all."

            show felix sad4 at right
            voice audio.felix_v_apology2
            f "I-I didn’t realize my attitude was stopping me from having a great time with Seto…"
            f "I must have been pushing him away this whole time…"

            show felix angry1 at right
            voice audio.felix_v_angry3b
            f "I feel so stupid! I have to go and apologize to him!"

            show felix talking3 at right
            voice audio.felix_v_gratitude1b
            f "Thank you, Hunter and Keitaro. I really appreciate your help."

            show felix talking4 at right
            voice audio.felix_v_goodbye2b
            f "I’ll go and talk to Seto right away!"

    hide felix_sleep
    hide felix talking4
    hide felix talking3
    with dissolve

    show hunter_swim at left2
    show hunter smile1 at left2
    show keitaro_swim at right2
    show keitaro compassion3 at right2
    with move

    voice audio.keitaro_v_hunter4
    k "Hunter… That was really thoughtful of you to do for Felix."

    show hunter surprised3 at left2
    voice audio.hunter_v_surprised1
    hu "O-Oh!! I-I might have gotten a bit carried away…"

    show keitaro talking2 at right2
    voice audio.keitaro_v_disagree3c
    k "No, I don’t think you did at all!"
    k "I think that was exactly what Felix needed to hear."

    hide hunter_swim
    hide hunter surprised3
    show hunter2_swim at left2
    show hunter2 compassion3 at left2
    voice audio.hunter_v_compassion2b
    hu "To be honest, I just really see a lot of myself in him…"
    hu "I know what it feels like to wrap yourself up in a cocoon and not let anyone else in…"

    hide hunter2_swim
    hide hunter2 compassion3
    show hunter_swim at left2
    show hunter talking2 at left2
    voice audio.hunter_v_denial4
    hu "But if Seto is trying to get Felix to come out of his shell, just like you did for me, he should do his best to try and meet Seto halfway!"

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "I'm glad to be hearing these things from you, Hunter."
    k "It’s so great to see you learning from your own experiences and using that to help others."

    show hunter compassion2 at left2
    voice audio.hunter_v_gratitude2
    hu "T-Thank you, Keitaro…"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush1
    k "Should we head back to our tent now? They must be all waiting for us!"

    show hunter surprised3 at left2
    voice audio.hunter_v_surprised2
    hu "Oh, right! Let’s go, Keitaro!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_night_tent with fade
    $ location = location_beach
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesnight loop
    play bgsound2 bonfire loop

    show hunter_swim at p5_1
    show hunter normal1 at p5_1
    show keitaro_swim at p5_2
    show keitaro talking1 at p5_2
    show natsumi_sleep at p5_3
    show natsumi normal1 at p5_3
    show hiro_sleep at p5_4
    show hiro normal1 at p5_4
    show yoichi_sleep at p5_5
    show yoichi normal1 at p5_5
    voice audio.keitaro_v_greeting1
    k "Hey, guys! We’re back!"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_hah1
    yi "Finished with your not-so-quick quickie, lovebirds?"

    show hiro angry1 at p5_4
    voice audio.hiro_v_agree4e
    hi "Yeah! You guys totally ditched us back there!"

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at p5_1
    show hunter2 worry1 at p5_1
    voice audio.hunter_v_apology6c2
    hu "A-Ah, I’m sorry Hiro… It's just, I was a little embarrassed by what you asked earlier…"

    show natsumi talking4 at p5_3
    voice audio.natsumi_v_surprised1b
    n "Oh, don’t worry about that, Hunter! We figured that was the case, anyway!"

    show keitaro confused3 at p5_2
    voice audio.keitaro_v_surprised6
    k "How come you guys are out here, though? Did something happen?"

    show natsumi talking2 at p5_3
    voice audio.natsumi_v_unsure1
    n "Ah well, Scoutmaster Yoshi asked us for a little help setting up around this area for tonight’s dinner~!"

    show yoichi annoyed6 at p5_5
    voice audio.yoichi_v_annoyed2
    yi "I bet these two already knew there were gonna be chores and just got a head start."

    hide hunter2_swim
    hide hunter2 worry1
    show hunter_swim at p5_1
    show hunter talking1 at p5_1
    voice audio.hunter_v_disagree2
    hu "I promise that wasn’t the case, Yoichi. We also bumped into Felix and had a little talk with him."

    show hiro talking2 at p5_4
    voice audio.hiro_v_conjunction2a
    hi "Well, at least you two are back now. And since we still have free time, how about we continue the game where we left off?"

    hide natsumi_sleep
    hide natsumi talking2
    show natsumi2_sleep at p5_3
    show natsumi2 talking4 at p5_3
    voice audio.natsumi_v_disagree3a
    n "I… don’t think we have enough time for that, Hiro… It’ll be dinnertime soon."

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_confused1
    yi "Why? You wanna strip again, Torch-head?"

    show hiro pout1 at p5_4
    voice audio.hiro_v_hmph2
    hi "Hmph! I was the only one who had to do an embarrassing dare! I didn’t even get my payback on Wolfboy!"

    hide natsumi2_sleep
    hide natsumi2 talking4
    show natsumi_sleep at p5_3
    show natsumi talking1 at p5_3
    voice audio.natsumi_v_comeon1
    n "Hunter, Keitaro, you two are still in your swimsuits. Why don’t you two get changed before you two catch a cold?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_rush1
    k "Oh, right! Let’s go, Hunter!"

    show hunter confused3 at p5_1
    voice audio.hunter_v_wait3
    hu "H-Hold on, guys... Isn’t that Taiga over there?"

    show hunter_swim at p7_1c
    show hunter confused3 at p7_1c
    show keitaro_swim at p7_2c
    show keitaro talking1 at p7_2c
    show natsumi_sleep at p7_3c
    show natsumi talking1 at p7_3c
    show hiro_sleep at p7_4c
    show hiro pout1 at p7_4c
    show yoichi_sleep at p7_5c
    show yoichi playful1 at p7_5c
    with move

    show taiga2_sleep at p7_7c
    show taiga2 worry1 at p7_7c
    with dissolve

    hide hunter_swim
    hide hunter confused3
    show hunter2_swim at p7_1c
    show hunter2 thinking1 at p7_1c
    voice audio.hunter_v_suspicious2
    hu "Did he just come out of our tent?"

    show natsumi thinking1 at p7_3c
    voice audio.natsumi_v_thinking1
    n "Maybe he was assigned to clean it? We were all ordered to do chores…"

    show hiro angry3 at p7_4c
    voice audio.hiro_v_suspicious1
    hi "I smell something fishy… "

    show hiro angry1 at p7_4c
    voice audio.hiro_v_taiga5
    hi "Hey! Taiga!"

    show hunter2_swim at p6_1
    show hunter2 thinking1 at p6_1
    show keitaro_swim at p6_2
    show keitaro talking1 at p6_2
    show natsumi_sleep at p6_3
    show natsumi thinking1 at p6_3
    show hiro_sleep at p6_4
    show hiro angry1 at p6_4
    show yoichi_sleep at p6_5
    show yoichi playful1 at p6_5
    show taiga2_sleep at p6_6
    show taiga2 shy1 at p6_6
    with move

    voice audio.taiga_v_surprised4a
    t "Oh, uh… Hi, guys!"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at p6_2
    show keitaro2 confused1 at p6_2
    voice audio.keitaro_v_thinking5a
    k "What were you doing in our tent, Taiga? "

    show hiro angry1 at p6_4
    voice audio.hiro_v_hey1
    hi "You must be up to something again!"

    show taiga2 confused1 at p6_6
    voice audio.taiga_v_panic1
    t "N-No! Of course not…! We’re all friends now, remember?"

    show taiga2 thinking5 at p6_6
    t "I-I was actually just looking for you guys… I figured you’d be in your tent still."

    hide hiro_sleep
    hide hiro angry7
    show hiro2_sleep at p6_4
    show hiro2 annoyed2 at p6_4
    voice audio.hiro_v_sarcastic1
    hi "Oh really?"
    hi "Well, we’re here! So what did you want to talk about?"

    show taiga2 thinking4 at p6_6
    voice audio.taiga_v_i2
    t "I… um…"

    voice audio.taiga_v_conjunction2a
    t "Actually, I wanted to talk to Keitaro alone if that’s alright…"

    show keitaro2 confused2 at p6_2
    voice audio.keitaro_v_oh7
    k "Oh… Me?"


    show hunter2_swim at p7_1a
    show hunter2 thinking1 at p7_1a
    show natsumi_sleep at p7_2a
    show natsumi confused1 at p7_2a
    show hiro2_sleep at p7_3a
    show hiro2 annoyed2 at p7_3a
    show yoichi_sleep at p7_4a
    show yoichi angry1 at p7_4a
    show keitaro2_swim at p7_6a
    show keitaro2 confused2 at p7_6a
    show taiga2_sleep at p7_7a
    show taiga2 thinking3 at p7_7a
    with move

    voice audio.taiga2_v_conjunction3c
    t "It’s just… I’ve been thinking a lot about what you said during the sportsfest…"
    t "About how we should just be friends, and start over…"

    show taiga2 sad3 at p7_7a
    voice audio.taiga_v_i2
    t "I think… you were right. We did get off on the wrong foot…"
    t "Do you think we could really start over?"

    hide keitaro2_swim
    hide keitaro2 confused2
    show keitaro_swim at p7_6a
    show keitaro surprised1 at p7_6a
    voice audio.keitaro_v_doubt1
    k "R-Really? Of course, that’s all I wanted from the start! I knew we could be friends!"

    show taiga2 laugh3 at p7_7a
    voice audio.taiga2_v_gratitude1a2
    t "T-Thanks, Keitaro. I’ll see you guys around then."

    hide keitaro_swim
    hide keitaro surprised1
    show keitaro2_swim at p7_6a
    show keitaro2 confused1 at p7_6a
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure you don’t wanna talk some more?"

    show taiga2 compassion4 at p7_7a
    voice audio.taiga2_v_disagree1a
    t "N-No! It’s alright…"

    hide keitaro2_swim
    hide keitaro2 confused1
    show keitaro_swim at p7_6a
    show keitaro compassion2 at p7_6a
    voice audio.keitaro_v_goodbye1
    k "R-Right! See you later, Taiga!"

    hide taiga2_sleep
    hide taiga2 compassion4
    with dissolve

    show natsumi_sleep at p5_2
    show natsumi confused1 at p5_2
    show hunter2_swim at p5_1
    show hunter2 thinking1 at p5_1
    show yoichi_sleep at p5_4
    show yoichi angry1 at p5_4
    show hiro2_sleep at p5_3
    show hiro2 annoyed2 at p5_3
    show keitaro_swim at p5_5
    show keitaro compassion2 at p5_5
    with move

    voice audio.hunter_v_thinking3
    hu "That was… out of the blue."

    hide hiro2_sleep
    hide hiro2 annoyed2
    show hiro_sleep at p5_3
    show hiro pout1 at p5_3
    voice audio.hiro_v_hmph2
    hi "Hmph! Something really, really feels off about him!"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_4
    show yoichi2 angry2 at p5_4
    voice audio.yoichi_v_thinking1
    yi "That’s what I’ve been telling y'all. That twerp is obviously up to something."

    hide natsumi_sleep
    hide natsumi confused1
    show natsumi2_sleep at p5_2
    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_question1
    n "It’s true that it seems odd that Taiga would change his attitude so drastically…"

    hide keitaro_swim
    hide keitaro compassion2
    show keitaro2_swim at p5_5
    show keitaro2 compassion3 at p5_5
    voice audio.keitaro_v_well2
    k "Well, maybe Taiga is just adjusting to us being friends!"
    k "I’m just glad that Taiga said that – I think we can really get to be friends now!"

    hide hiro_sleep
    hide hiro annoyed2
    show hiro2_sleep at p5_3
    show hiro2 confused2 at p5_3
    voice audio.hiro_v_unimpressed2
    hi "Are you sure, Keitaro…?"

    hide keitaro2_swim
    hide keitaro2 compassion3
    show keitaro_swim at p5_5
    show keitaro laugh1 at p5_5
    voice audio.keitaro_v_agree1
    k "Yes! We just have to forget about the past! Taiga deserves a second chance, after all!"

    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_iguess
    n "I guess Keitaro’s right! There’s no reason to harbor any more bad feelings if Taiga really is sorry for what he did."

    show yoichi2 thinking1 at p5_4
    voice audio.yoichi_v_annoyed5a2
    yi "Of course YOU’D say that, Mr. Perfect."

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p5_2
    show natsumi talking2 at p5_2
    voice audio.natsumi_v_conjunction1
    n "Anyway, Hunter and Keitaro, you two really need to get changed! Sir Aiden will be calling us for dinner soon!"

    show keitaro talking1 at p5_5
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi! We’ll be right back!"

    scene cg black with fade
    k "{i}It’s really nice that Taiga and I were finally able to be friends!{/i}"
    k "{i}I was worried he wouldn’t change after the way he acted at the sportsfest…{/i}"
    k "{i}But I’m glad he was able to let go of that!{/i}"
    k "{i}It's up to me to let go of that as well. Then we can all move forward!{/i}"
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)
    k "{i}As soon as Hunter and I finished changing, we were all called in by the scoutmasters for our delicious dinner. {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_night with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound sfxloop_wavesindoor loop

    show hunter_sleep at left2
    show hunter relief1 at left2
    show keitaro_sleep at right2
    show keitaro relief4 at right2
    voice audio.keitaro_v_relief4
    k "Ah, that was delicious! I’m stuffed!"

    show hunter laugh1 at left2
    voice audio.hunter_v_laugh2
    hu "Hehe, you almost ate as much as Hiro and Yoichi."

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "I couldn’t help it! I haven’t had barbecue in such a long time."
    k "It was really yummy! Sir Aiden really knows how to make a good sauce!"

    show hunter smile1 at left2
    voice audio.hunter_v_conjunction2c
    hu "It was actually my first time having barbecue like that."
    hu "It kind of has a tangy flavor… I really like that."

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh1
    k "Haha! Me too!"

    show hunter talking2 at left2
    voice audio.hunter_v_soo1c
    hu "So, now that we’ve settled down for a bit… What do you want to do, Keitaro? It’s still too early to go bed."

    show keitaro talking2 at right2
    voice audio.keitaro_v_well1
    k "Well, I was actually thinking we could update my journal together, Hunter. Does that sound okay?"

    show hunter smile1 at left2
    voice audio.hunter_v_agree2b
    hu "Of course, Keitaro!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Great! Let’s get to it then!"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day16hunter_afterjournal"
    $ journal_day = 12
    jump journal_start

    label day16hunter_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)

        scene bg_tent_night with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound sfxloop_wavesindoor loop

        show hunter_sleep at left2
        show hunter smile1 at left2
        show keitaro_sleep at right2
        show keitaro talking1 at right2
        voice audio.keitaro_v_agree5d
        k "Alright! It’s all updated now! Thanks for your help, Hunter!"

        show hunter talking1 at left2
        voice audio.hunter_v_agree2b
        hu "Of course, Keitaro! I had fun!"

        show hunter_sleep at left
        show hunter talking1 at left
        show keitaro_sleep at center
        show keitaro talking1 at center
        with move

        show natsumi_sleep at right
        show natsumi talking1 at right
        with dissolve

        voice audio.natsumi_v_greeting2
        n "Hey there, you two!"

        show hunter smile1 at left
        voice audio.hunter_v_greeting1
        hu "Hi, Natsumi! Are you still doing chores outside?"

        show natsumi relief5 at right
        voice audio.natsumi_v_conjunction2
        n "Ah, I just finished them now, actually!"

        show keitaro thinking2 at center
        voice audio.keitaro_v_thinking1
        k "What about Yoichi and Hiro? Why aren’t they back yet?"

        show natsumi talking4 at right
        voice audio.natsumi_v_unsure1
        n "Well, they’re out swimming with Scoutmaster Yoshi! It’s actually the reason I’m here!"
        n "I wanted to tell you guys that Scoutmaster Yoshi invited ‘Cabin One’ members for a night swim!"

        hide hunter_sleep
        hide hunter smile1
        show hunter2_sleep at left
        show hunter2 confused3 at left
        voice audio.hunter_v_confused2
        hu "Didn’t Sir Goro say that we aren’t supposed to swim at night?"

        show natsumi talking2 at right
        voice audio.natsumi_v_unsure2
        n "Well… Scoutmaster Yoshi said it would be our secret! "

        show hunter2 confused1 at left
        voice audio.hunter_v_thinking1
        hu "Hmm, what do you think, Keitaro?"

        show keitaro talking1 at center
        voice audio.keitaro_v_excited4b
        k "I think it sounds fun! We should go too!"

        show natsumi talking1 at right
        voice audio.natsumi_v_agree5a
        n "Great! I’ll let you two get changed then. See you outside in a few minutes!"

        hide natsumi_sleep
        hide natsumi talking1
        with dissolve

        show hunter2_sleep at left2
        show hunter2 confused1 at left2
        show keitaro_sleep at right2
        show keitaro talking1 at right2
        with move

        hide keitaro_sleep
        hide keitaro talking1
        show keitaro2_sleep at right2
        show keitaro2 compassion2 at right2
        voice audio.keitaro_v_laugh4
        k "Looks like we’re getting back in our swimsuits again, huh?"

        show hunter2 laugh1 at left2
        voice audio.hunter_v_laugh1
        hu "Y-Yeah, haha."

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        play sound clotheschanging
        $ renpy.pause (2.0, hard=True)

        scene bg_tent_night with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound sfxloop_wavesindoor loop

        show hunter_swim at left2
        show hunter talking2 at left2
        show keitaro2_swim at right2
        show keitaro2 confused1 at right2
        voice audio.hunter_v_keitaro2
        hu "I’m all changed, Keitaro. Are you ready?"

        show keitaro2 talking2 at right2
        voice audio.keitaro_v_agree2
        k "Almost! But I can’t seem to find my camera…"

        hide hunter_swim
        hide hunter talking2
        show hunter2_swim at left2
        show hunter2 thinking1 at left2
        voice audio.hunter_v_suspicious1
        hu "That’s odd… Isn’t it with the rest of your stuff?"

        show keitaro2 thinking2 at right2
        voice audio.keitaro_v_thinking1
        k "I thought so too… I saw it earlier today when we were playing truth or dare with everyone here!"

        show hunter2 thinking2 at left2
        voice audio.hunter_v_doubt1
        hu "Maybe it got mixed up in somebody else’s things?"

        hide keitaro2_swim
        hide keitaro2 thinking2
        show keitaro_swim at right2
        show keitaro thinking2 at right2
        voice audio.keitaro_v_thinking5a
        k "Hmm… I’m sure it’s just in here somewhere. I know I won’t need it tonight anyways!"
        k "We’re going to be in the water after all."

        hide hunter2_swim
        hide hunter2 thinking2
        show hunter_swim at left2
        show hunter smile1 at left2
        voice audio.hunter_v_agree1b
        hu "That’s right, and it’s dark outside too."

        show keitaro talking1 at right2
        voice audio.keitaro_v_okay1
        k "Okay! "

        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
        k "{i}We spent the next few hours swimming and playing in the water with Scoutmaster Yoshi.{/i}"
        k "{i}It was so much fun!{/i}"
        k "{i}But since I was playing the entire day, I was exhausted by the end. When we all got back to the tent, I fell asleep immediately.{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day17_hunter
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
