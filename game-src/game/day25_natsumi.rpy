label day25_natsumi:
    $ day = timeline_day25
    $ day_num = "Day 25"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show keitaro_sleep at center
    show keitaro sigh1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn*"

    show keitaro_sleep at right2
    show keitaro normal1 at right2
    with move

    show natsumi_camp at left2
    show natsumi talking1 at left2
    with dissolve

    voice audio.natsumi_v_greeting3b
    n "Good morning, Keitaro! How are you feeling?"

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "I’m feeling great, Natsumi! All that bed rest really helped a lot~"

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh4
    k "Oh, I just noticed! It looks like everyone’s already outside… and you’re already in your uniform!"

    show natsumi talking4 at left2
    voice audio.natsumi_v_agree3b
    n "Ah, yes. They all woke up early for their campaign activities."

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha, they all told me to stay here with you to make sure you’re feeling better."
    n "I found out your fever was gone when I checked your temperature earlier, so I figured I would get dressed while waiting for you to wake up. "

    show keitaro talking1 at right2
    voice audio.keitaro_v_isee1
    k "Oh, I see! What’s the schedule today for our activity?"

    hide natsumi_camp
    hide natsumi laugh1
    show natsumi2_camp at left2
    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "Hmm… I was actually gonna go meet with Seto and Lee to check on the video. We were supposed to meet up in the mess hall to talk about it."

    show keitaro excited1 at right2
    voice audio.keitaro_v_agree5a
    k "I’m coming with you then!"

    show natsumi2 talking2 at left2
    voice audio.natsumi_v_unsure3
    n "Are you sure, Keitaro? You just got out of a fever."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, it’s fine, Natsumi! I’m all better now! Besides, I kinda wanna see how the video turned out. "

    hide natsumi2_camp
    hide natsumi2 talking2
    show natsumi_camp at left2
    show natsumi worry1 at left2
    voice audio.natsumi_v_thinking2a
    n "I just don’t want to overwork you so soon."

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "Well, there shouldn’t be anything too hard for me to do since the filming’s already done. "

    show natsumi laugh1 at left2
    voice audio.natsumi_v_laugh2
    n "Haha, you have a point. Alright then, go get dressed, and I’ll wait for you."

    show keitaro smile1 at right2
    voice audio.keitaro_v_okay1
    k "Okay, Natsumi!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound messhall loop

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show natsumi2_camp at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmm… They’re not here. "

    show keitaro thinking2 at left2
    voice audio.keitaro_v_unsure3
    k "Maybe they’re all doing their activities already. We’re the last to get here after all."

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking2
    k "How about we go get some breakfast while we wait, Natsumi?"

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_compliment1a
    n "Ah, that sounds like a great idea, Keitaro!"

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "And since you’ve been taking care of me since yesterday, how about I get us breakfast?"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at right2
    show natsumi2 confused2 at right2
    voice audio.natsumi_v_confused3e
    n "Eh? You don’t have to…!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush3b
    k "Come on. I insist! It’s the least I could do! You were working so hard yesterday."

    hide natsumi2_camp
    hide natsumi2 confused2
    show natsumi_camp at right2
    show natsumi compassion5 at right2
    voice audio.natsumi_v_gratitude2
    n "Haha, alright, alright. Looks like I won’t be able to convince you otherwise.. Thank you very much!"
    n "I’ll just go and get a table for us then!"

    show keitaro smile1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi! "

    hide natsumi_camp
    hide natsumi compassion5
    with dissolve

    show keitaro_camp at center
    show keitaro normal1 at center
    with move

    voice audio.keitaro_v_letssee1
    k "Okay, let’s see…"

    voice audio.aiden_v_point1c
    mys_aiden "I told you to get more help. There are things the three of us can’t handle on our own, you know."

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at center
    show keitaro2 confused2 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh…? That’s…"

    show keitaro2_camp at p5_5
    show keitaro2 confused1 at p5_5
    with move

    show aiden_camp at p5_1
    show aiden normal2 at p5_1
    show yoshinori_camp at p5_2
    show yoshinori thinking1 at p5_2
    with dissolve

    voice audio.yoshinori_v_thinking1
    yo "I know, Aiden. By the looks of things, the entire staff was outside yesterday, leaving the camp almost completely unattended."

    show aiden thinking1 at p5_1
    voice audio.aiden_v_conjunction2a
    a "Well, facts are facts, you need more people. Luckily, Natsumi’s brother is here to volunteer."
    a "This craziness is just a taste of what next year is gonna be like. If this fundraising is a success, we’ve gotta prepare for maybe even three times the campers. "

    show yoshinori talking1 at p5_2
    voice audio.yoshinori_v_agree2b
    yo "Yes. And that essentially means expanding the camp and more staff. I’ll try to relay that to Sir Goro later today. "

    show aiden talking1 at p5_1
    voice audio.aiden_v_gratitude2
    a "Thanks, Yoshi… Even with Naoto here, we don’t have enough hands to go around. Hopefully Gramps sees that too!"

    show yoshinori laugh2 at p5_2
    voice audio.yoshinori_v_laugh1
    yo "Haha, I’m sure he does. Now, if anyone needs me, I’ll be helping Yoichi practice for our door-to-door activity outside."

    show aiden talking2 at p5_1
    voice audio.aiden_v_agree2b
    a "Sure, Yoshi! "

    hide yoshinori_camp
    hide yoshinori laugh2
    with dissolve

    show aiden_camp at left2
    show aiden normal1 at left2
    show keitaro2_camp at right2
    show keitaro2 normal1 at right2
    with move

    hide keitaro2_camp
    hide keitaro2 normal1
    show keitaro_camp at right2
    show keitaro talking1 at right2
    voice audio.keitaro_v_greeting5a
    k "Good morning, Sir Aiden!"

    show aiden talking2 at left2
    voice audio.aiden_v_surprised2b
    a "Oh, hey, Keitaro! Looks like you’re up and about today. All thanks to our trusty Natsumi, I bet."

    show keitaro talking2 at right2
    voice audio.keitaro_v_yessir1b
    k "Ah, yes sir! Natsumi took great care of me yesterday! But thanks for looking out for me too!"

    hide aiden_camp
    hide aiden talking2
    show aiden2_camp at left2
    show aiden2 talking1 at left2
    voice audio.aiden_v_response2
    a "No problem~!"

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at left2
    show aiden talking2 at left2
    voice audio.aiden_v_conjunction1b
    a "Anyway, you’ll have the usual? "

    show keitaro talking1 at right2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! One for Natsumi too!"

    show aiden tasty1 at left2
    voice audio.aiden_v_atyourservice2
    a "Coming right up!"

    show keitaro confused1 at right2
    voice audio.keitaro_v_thinking2
    k "If you don’t mind me asking, sir… What were you and Scoutmaster Yoshi talking about a while ago?"

    show aiden talking2 at left2
    voice audio.aiden_v_conjunction5a
    a "Ah, it’s nothing too big! Yoshi and I just have a lot on our plates right now."
    a "With just us four scoutmasters around, all this fundraising work really has us tuckered out by now."

    show aiden thinking1 at left2
    voice audio.aiden_v_thinking1
    a "I couldn’t even stay in camp yesterday to take care of you because I had to go outside for the campaign. "
    a "Who knows what would’ve happened if Natsumi wasn’t here?"

    show aiden tired4 at left2
    voice audio.aiden_v_unwell1
    a "And with us planning to get even more recruits next year, I dunno how we’ll be able to handle everything then!"

    show aiden talking2 at left2
    a "So, we were thinking about hiring some more staff!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_isee1
    k "Oh, I see…"

    show aiden confused2 at left2
    voice audio.aiden_v_conjunction2a
    a "Well, it’s really something for us scoutmasters to work out! We’re already lucky enough that we have all you scouts helping out! "

    show aiden talking1 at left2
    voice audio.aiden_v_conjunction1a
    a "Anyway, here you go~ Two meals for my two lovebirds~"

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro_camp_blush1 at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_aiden1
    k "S-Sir Aiden…! "

    hide aiden_camp
    hide aiden talking1
    show aiden2_camp at left2
    show aiden2 laugh2 at left2
    voice audio.aiden_v_laugh1
    a "Hahaha, I kid, I kid! Enjoy your meal!"

    show aiden2 talking3 at left2
    voice audio.aiden_v_goodbye1
    a "I gotta head back to the kitchen and bake some more cookies to sell! Seeya! "

    hide aiden2_camp
    hide aiden2 talking3
    with dissolve

    show keitaro_camp_blush1 at center
    show keitaro normal1 at center
    with move

    hide keitaro_camp_blush1
    hide keitaro normal1
    show keitaro_camp at center
    show keitaro thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… It looks like this fundraising campaign really is just the first step. I wonder how else we can help…"

    show keitaro awkward2 at center
    voice audio.keitaro_v_aah2
    k "Ah! I guess I gotta get this food to the table before it gets cold first!"

    show keitaro_camp at left2
    show keitaro awkward2 at left2
    with move

    show natsumi_camp at right2
    show natsumi normal1 at right2
    with move

    voice audio.keitaro_v_natsumi1
    k "Got our meals, Natsumi!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_gratitude1
    n "Thanks, Keitaro! Let’s eat!"

    show keitaro_camp at left3
    show keitaro thinking2 at left3
    show natsumi_camp at right3
    show natsumi confused1 at right3
    with move

    k "..."

    voice audio.natsumi_v_compassion3
    n "Hmm? Is something the matter, Keitaro? You look a little bothered."
    n "You’re not feeling sick again right now, are you?"

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at left3
    show keitaro2 talking2 at left3
    voice audio.keitaro_v_oh3
    k "O-Oh! I’m fine, Natsumi!"

    show keitaro2 thinking1 at left3
    voice audio.keitaro_v_well1
    k "I was just thinking about what Sir Aiden told me earlier."

    hide natsumi_camp
    hide natsumi confused1
    show natsumi2_camp at right3
    show natsumi2 confused1 at right3
    voice audio.natsumi_v_confused3e
    n "Ah, what did you guys talk about?"

    show keitaro2 thinking1 at left3
    voice audio.keitaro_v_thinking5a
    k "Hmm… About the camp needing more staff in case the campaign succeeds and we get a lot of new recruits next year. And I was thinking…"

    $ shuffle_menu()
    $ working = False
    menu:
        k "Hmm… About the camp needing more staff in case the campaign succeeds and we get a lot of new recruits next year. And I was thinking…{fast}"
        "The camp might be in big trouble.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 worry1 at left3
            voice audio.keitaro_v_well2
            k "The camp could be in bigger trouble…"
            k "Unless they find people who are interested in being a scoutmaster."

            show natsumi2 talking4 at right3
            voice audio.natsumi_v_surprised2
            n "Oh… Do you think I could maybe apply for the position next term?"

            hide natsumi2_camp
            hide natsumi2 talking4
            show natsumi_camp at right3
            show natsumi thinking1 at right3
            voice audio.natsumi_v_thinking2a
            n "I never thought of it before, but maybe I’m qualified for it!"

            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_thinking5a
            k "Hmm… But would that be possible? I mean, none of us have finished our studies yet."
        "We could help out with that too.":
            $ working = True
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_unsure2
            k "Maybe we could help out with that too."

            show natsumi2 confused1 at right3
            voice audio.natsumi_v_question1
            n "You mean like applying for a work position here?"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left3
            show keitaro talking1 at left3
            voice audio.keitaro_v_agree2
            k "Yeah…! Especially you, Natsumi. I think the camp could really use someone like you for its next terms!"

            hide natsumi2_camp
            hide natsumi2 confused1
            show natsumi_camp at right3
            show natsumi amazed1 at right3
            voice audio.natsumi_v_impressed1
            n "Wow… I’ve never thought of that before, Keitaro!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left3
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_thinking5a
            k "Although, I know the idea might seem early since none of us have graduated from school yet. "
        "You could take things to the next level.":
            $ working = True
            $ score_natsumi += 1
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_unsure2
            k "Maybe you could take things to the next level, Natsumi."

            show natsumi2 confused1 at right3
            voice audio.natsumi_v_confused3a
            n "What do you mean…?"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left3
            show keitaro talking1 at left3
            voice audio.keitaro_v_well1
            k "I know this sounds like a crazy idea, but I think the camp could really use someone like you for its next terms!"

            show natsumi2 talking4 at right3
            voice audio.natsumi_v_surprised1
            n "You mean like… apply as a scoutmaster?"

            show keitaro talking1 at left3
            voice audio.keitaro_v_agree2
            k "Yeah! You’re hardworking, talented, and most importantly, you care a lot about the camp! I can’t think of anyone else who’d be better for the job than you!"

            hide natsumi2_camp
            hide natsumi2 talking4
            show natsumi_camp at right3
            show natsumi amazed1 at right3
            voice audio.natsumi_v_impressed2
            n "Wow… I’ve never thought of that before, Keitaro! I’m glad you think I’m qualified for that!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left3
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_thinking5a
            k "Although, I know the idea might seem early since none of us have graduated from school yet. "
        "You could apply as a scoutmaster.":
            $ working = True
            $ score_natsumi += 2
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_unsure2
            k "Maybe you could apply as a scoutmaster, Natsumi."

            show natsumi2 confused1 at right3
            voice audio.natsumi_v_confused3a
            n "Me…? A scoutmaster…?"

            hide keitaro2_camp
            hide keitaro2 thinking1
            show keitaro_camp at left3
            show keitaro talking1 at left3
            voice audio.keitaro_v_well1
            k "I know that sounds like a crazy idea, but I think the camp could really use someone like you for its next terms!"

            show keitaro talking1 at left3
            voice audio.keitaro_v_agree3
            k "Yeah! You’re hardworking, talented, and most importantly, you care a lot about the camp! I can’t think of anyone else who’d be better for the job than you!"

            hide natsumi2_camp
            hide natsumi2 confused1
            show natsumi_camp at right3
            show natsumi amazed1 at right3
            voice audio.natsumi_v_impressed2
            n "Wow… I’ve never thought of that before, Keitaro! I’m glad you think I’m qualified for that!"

            hide keitaro_camp
            hide keitaro talking1
            show keitaro2_camp at left3
            show keitaro2 thinking1 at left3
            voice audio.keitaro_v_thinking5a
            k "Although, I know the idea might seem early since none of us have graduated from school yet. "

    show natsumi amazed1 at right3
    voice audio.natsumi_v_but4
    n "But it’s still a possibility, though! The camp needs help during the summer mostly, and that’s when I’m available anyway! "

    voice audio.natsumi_v_conjunction7
    n "In fact, I could join the next term as an assistant scoutmaster or even a part-time helper!"
    n "Ever since the camp lost a lot of its staff because of what happened last year, I’ve noticed just how much work there was for our four scoutmasters to manage."

    show natsumi talking1 at right3
    voice audio.natsumi_v_conjunction4
    n "It’s why I’m always so eager to help out, but it never crossed my mind that I could do so much more!"
    n "I’d love to come back next year as a scoutmaster!"

    show natsumi laugh1 at right3
    voice audio.natsumi_v_laugh1
    n "Haha! I can just imagine myself in a scoutmaster uniform too! It’ll look so cool!"

    hide keitaro2_camp
    hide keitaro2 thinking1
    show keitaro_camp at left3
    show keitaro talking1 at left3
    voice audio.keitaro_v_well1
    k "Well, it’d fit you really well, Natsumi. That’s for sure!"
    k "Although, I guess I have to start getting used to calling you Scoutmaster Natsumi soon, huh?"

    show natsumi grin1 at right3
    voice audio.natsumi_v_excited1
    n "Haha! I’m really excited! I never thought that I’d actually have the opportunity to be a scoutmaster! "
    n "I should ask Scoutmaster Yoshi about it when I get the chance!"

    show keitaro talking2 at left3
    voice audio.keitaro_v_unsure2
    k "Maybe it’s best if we wait until all the fundraising activities and the campaign have finished, though!"

    hide natsumi_camp
    hide natsumi grin1
    show natsumi2_camp at right3
    show natsumi2 normal1 at right3
    voice audio.natsumi_v_agree3b
    n "Hmm. You’re right. That’s our top priority right now."
    n "I’m definitely going to do my best in our campaign and once we’re done, we can ask Scoutmaster Yoshi about it~!"
    k "{i}(It’s really nice to see Natsumi so motivated just from the idea of being a scoutmaster like this.){/i}"
    k "{i}(And knowing him, he’ll probably do whatever he can to make it happen as well.){/i}"

    show keitaro_camp at center
    show keitaro normal1 at center
    show natsumi2_camp at right
    show natsumi2 normal1 at right
    with move

    show lee_camp at left
    show lee talking1 at left
    with dissolve

    voice audio.lee_v_greeting3
    l "Morning’s greetings, my fellow groupmates!"

    hide natsumi2_camp
    hide natsumi2 normal1
    show natsumi_camp at right
    show natsumi talking4 at right
    voice audio.natsumi_v_surprised1
    n "Oh, there you are, Lee! Where’s Seto and Naoto? Weren’t we supposed to meet up here?"

    show lee talking3 at left
    voice audio.lee_v_apology2
    l "I apologize for us being so tardy. We ran into some trouble finalizing the video back at the office."

    show keitaro confused1 at center
    voice audio.keitaro_v_surprised6
    k "What kind of trouble, Lee?"

    show lee thinking1 at left
    voice audio.lee_v_thinking2
    l "Hmm… It would be best if you both went there to witness it firsthand. Seto will be able to elaborate on our dilemma with better efficiency, I believe."

    show keitaro talking1 at center
    voice audio.keitaro_v_agree5a
    k "Alright! We’re done with our meals anyway! Let’s go!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_office_day with fade
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop

    show seto_camp at p4_1
    show seto normal1 at p4_1
    show natsumi_camp at p4_2
    show natsumi normal1 at p4_2
    show keitaro_camp at p4_3
    show keitaro normal1 at p4_3
    show lee_camp at p4_4
    show lee talking3 at p4_4
    voice audio.lee_v_greeting2
    l "Seto, I’ve brought Keitaro and Natsumi from the mess hall! "

    show seto talking3 at p4_1
    voice audio.seto_v_greeting1b
    s "Oh, hey guys! Sorry we weren’t able to meet up. I would’ve come sooner if this computer wasn’t being literally the slowest thing ever."

    show natsumi confused1 at p4_2
    voice audio.natsumi_v_seto1
    n "What’s wrong with it, Seto?"

    show seto talking1 at p4_1
    voice audio.seto_v_conjunction3a
    s "Well, I’m done editing it, and it’s ready to be uploaded…"
    s "But this dial-up connection is really just slowing us down… I mean, I didn’t even know anyone still had this kind of thing. "

    show keitaro thinking2 at p4_3
    voice audio.keitaro_v_thinking5a
    k "So, you’re saying we can’t upload the video because the connection isn’t working?"

    show seto sigh1 at p4_1
    voice audio.seto_v_sigh1
    s "Well, it is… It’s just SUPER slow. Nowhere fast enough to upload a high-def version of our ad."

    hide natsumi_camp
    hide natsumi confused2
    show natsumi2_camp at p4_2
    show natsumi2 thinking1 at p4_2
    voice audio.natsumi_v_thinking3a
    n "I guess that makes sense since this camp’s in a rural area…"

    show seto confused3 at p4_1
    voice audio.seto_v_conjunction2c
    s "The file’s almost one gigabyte in size! It’ll take us a whole week to upload it at this speed."

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction2b
    l "That’s not to mention our social media and website prerequisites as well."
    l "Do we have any alternative proposals to upload the video then…? "

    hide natsumi2_camp
    hide natsumi2 thinking1
    show natsumi_camp at p4_2
    show natsumi thinking1 at p4_2
    voice audio.natsumi_v_thinking2a
    n "How about we go to an internet café outside? Those places usually have faster connection speeds, right?"

    show seto talking3 at p4_1
    voice audio.seto_v_agree2c
    s "That’s a good idea, Natsumi! We can upload it from there in no time!"

    show seto surprised2 at p4_1
    voice audio.seto_v_surprised3d
    s "Oh! Maybe we can set up our Buttreon there too!"

    hide keitaro_camp
    hide keitaro thinking2
    show keitaro2_camp at p4_3
    show keitaro2 confused2 at p4_3
    voice audio.keitaro_v_surprised6
    k "W-What’s a Buttreon…?"

    show seto thinking1 at p4_1
    voice audio.seto_v_thinking2a
    s "Ah, it’s kinda like this crowdfunding website where people donate to different projects they wanna see from creators."
    s "It’d be perfect if we can make one for Camp Buddy and link it from there."

    show lee thinking1 at p4_4
    voice audio.lee_v_thinking2a
    l "Although, I do have one more concern, do any of you have an idea of where we might even find an internet café?"

    show natsumi talking1 at p4_2
    voice audio.natsumi_v_idea1
    n "I know one around the block near my place! I think we can go there!"

    show keitaro2 thinking1 at p4_3
    voice audio.keitaro_v_thinking1
    k "W-Wait. Shouldn’t we ask the scoutmasters before going out first?"

    show seto thinking1 at p4_1
    voice audio.seto_v_agree2c
    s "Oh, right. We can’t just head out of the camp on our own."

    show natsumi talking2 at p4_2
    voice audio.natsumi_v_unsure1d
    n "Well, I’m sure they’d count on me to supervise. But I’ll go and ask Scoutmaster Yoshi permission just to be sure."
    n "Meanwhile, you guys can prepare all the stuff we need to bring!"

    show seto smile1 at p4_1
    voice audio.seto_v_agree4a
    s "Okay! I’ll put everything in a flash drive! It’ll be ready when you guys get back!"

    show lee talking2 at p4_4
    voice audio.lee_v_agree3a4
    l "Alright then. You should find Scoutmaster Yoshi right by the campgrounds. I believe he’s having a discussion there with the president."

    show natsumi grin1 at p4_2
    voice audio.natsumi_v_agree5a
    n "Alright, Lee. See you guys!"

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
    play music camping_time loop

    show naoto_camp at p4_1
    show naoto normal1 at p4_1
    show goro_camp at p4_2
    show goro normal1 at p4_2
    show yoshinori_camp at p4_3
    show yoshinori normal1 at p4_3
    show natsumi_camp at p4_4
    show natsumi talking1 at p4_4
    voice audio.natsumi_v_greeting3b
    n "Good day, sirs! I hope I’m not interrupting anything!"

    show natsumi talking4 at p4_4
    voice audio.natsumi_v_surprised1
    n "Oh… You’re here too, Naoto!"

    show yoshinori talking2 at p4_3
    voice audio.yoshinori_v_natsumi1
    yo "Ah, hello, Natsumi. We were just discussing some potential work opportunities for next year’s term!"

    hide natsumi_camp
    hide natsumi talking1
    show natsumi2_camp at p4_4
    show natsumi2 confused1 at p4_4
    voice audio.natsumi_v_question1
    n "Work opportunities…?"

    show goro talking2 at p4_2
    voice audio.goro_v_agree6
    g "Ah, yes. To accommodate the amount of potential recruits in case our campaign is successful, I’ve proposed that we permanently increase our workforce."

    show naoto talking1 at p4_1
    voice audio.naoto_v_conjunction3a
    na "Anyway, what brings you here, li’l bro? Seto and Lee told me all that’s left to do is upload the video and set up the website. Is it done?"

    hide natsumi2_camp
    hide natsumi2 confused1
    show natsumi_camp at p4_4
    show natsumi talking2 at p4_4
    voice audio.natsumi_v_conjunction2
    n "Ah, that’s actually what I came here for. It seems the internet connection here at camp isn’t fast enough to upload anything or work with anything online."
    n "I was wondering if our team could go out of camp to visit a nearby internet café, so we can finish the remaining tasks for our activity."

    show goro talking3 at p4_2
    voice audio.goro_v_agree3a
    g "That’s fine, but do you have someone to supervise you boys? "

    show yoshinori talking1 at p4_3
    voice audio.yoshinori_v_goro1
    yo "I don’t think that’s needed, sir! We can definitely count on Natsumi here to guide his group safely."

    show naoto talking1 at p4_1
    voice audio.naoto_v_goro1
    na "I can accompany them, Mr. Goro! "

    hide natsumi_camp
    hide natsumi talking2
    show natsumi2_camp at p4_4
    show natsumi2 talking4 at p4_4
    voice audio.natsumi_v_confident1
    n "Y-You don’t have to, Naoto. I can manage it. They need you here more."

    show naoto grin1 at p4_1
    voice audio.naoto_v_confident1a1
    na "Don’t worry, bro! I’m done with all my tasks for today~ Besides, Yuri’s in charge of camp maintenance today."

    show goro talking2 at p4_2
    voice audio.goro_v_agree3b
    g "Then please accompany them, Mr. Naoto."

    show naoto talking1 at p4_1
    voice audio.naoto_v_yessir1a
    na "Yes, sir!"

    show goro talking7 at p4_2
    voice audio.goro_v_conjunction1a
    g "Now if you all don’t mind, I have an errand to run. I’m scheduled to meet with a potential sponsor today. "

    hide goro_camp
    hide goro talking7
    show goro2_camp at p4_2
    show goro2 talking2 at p4_2
    voice audio.goro_v_encourage4
    g "Best of luck to everyone’s activities!"

    hide goro2_camp
    hide goro2 talking2
    with dissolve

    show yoshinori thinking1 at p4_3
    voice audio.yoshinori_v_thinking1
    yo "I’ll have to take my leave as well, you two. Yoichi’s already waiting for me for our door-to-door activities."

    show yoshinori smile1 at p4_3
    voice audio.yoshinori_v_compassion1a
    yo "We’ll talk some other time, Naoto! And let me know if there’s anything I can help you with, Natsumi!"

    hide natsumi2_camp
    hide natsumi2 talking4
    show natsumi_camp at p4_4
    show natsumi talking1 at p4_4
    voice audio.natsumi_v_agree7a
    n "Y-Yes, sir! And thank you for giving us permission!"

    hide yoshinori_camp
    hide yoshinori thinking1
    with dissolve

    show naoto_camp at left2
    show naoto normal1 at left2
    show natsumi_camp at right2
    show natsumi normal1 at right2
    with move

    hide natsumi_camp
    hide natsumi normal1
    show natsumi2_camp at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking2a
    n "Umm… Naoto? What were you talking about with the scoutmasters just now?"

    show naoto talking4 at left2
    voice audio.naoto_v_surprised1b
    na "Oh, nothing! Let’s gather everyone, shall we?"

    show natsumi2 talking1 at right2
    voice audio.natsumi_v_agree6a
    n "Okay!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show seto_camp at p5_1
    show seto normal1 at p5_1
    show seto_headphone1 at p5_1
    show keitaro_camp at p5_2
    show keitaro normal1 at p5_2
    show naoto_camp at p5_3
    show naoto talking1 at p5_3
    show natsumi_camp at p5_4
    show natsumi normal1 at p5_4
    show lee_camp at p5_5
    show lee normal1 at p5_5

    voice audio.naoto_v_greeting1b
    na "So, we’re out for an adventure today! Are you guys ready?"

    show seto amazed1 at p5_1
    voice audio.seto_v_amazed1
    s "Oh, cool! I didn’t know you’d tag along today, Naoto!"

    show lee talking2 at p5_5
    voice audio.lee_v_conjunction2b
    l "I assume it’s because the scoutmasters wouldn’t allow us to leave camp without supervision."

    show natsumi thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "Are we sure we didn’t forget anything?"

    show keitaro talking1 at p5_2
    voice audio.keitaro_v_agree2
    k "Yeah! Everything’s in the flash drive now!"

    show naoto talking1 at p5_3
    voice audio.naoto_v_agree1c2
    na "Alright then! Let’s march!"

    scene bg_natsumifx
    show fx_natsumifr2_1 at fx_pos with dissolve
    $ location = location_town

    voice audio.keitaro_v_laugh4
    k "It’s been a while since we’ve been out of the camp, huh Natsumi?"

    voice audio.natsumi_v_agree3a
    n "I know what you mean, Keitaro. It’s really nice of the scoutmasters to let us leave on such short notice too."

    voice audio.keitaro_v_laugh2
    k "Hehe, yeah~ It feels good to have a change of scenery for a little while!"

    voice audio.natsumi_v_laugh1
    n "Haha, it’s not too different for me! My house is right down the road from here~"

    voice audio.keitaro_v_oh3
    k "Oh, maybe we could drop by today!"

    voice audio.naoto_v_keitaro1
    na "I doubt that, Keitaro! The cyber café’s across another block. But I guess we could if we had some spare time."

    voice audio.seto_v_amazed3
    s "Gah! I’m really excited! It’s been so long since I last touched a real computer!"

    voice audio.seto_v_excited1
    s "I’ve never really tried playing games with a lot of people around either! This is gonna be fun!"

    voice audio.lee_v_thinking2a
    l "Seto, we’re to use this time at the internet café for our activity, not for video gaming tomfoolery."

    voice audio.seto_v_laugh2d
    s "Hehe~ Not if I can help it!"

    voice audio.naoto_v_rush1a
    na "Ah, it looks like we’re here! Let’s go inside!~"

    $ location = location_cafe
    hide fx_natsumifr2_1
    show fx_natsumifr2_2 at fx_pos
    voice audio.keitaro_v_amazed2
    k "Oh, wow! It’s so crowded here! "

    voice audio.lee_v_agree1c
    l "And quite chaotic as well… Far too many neanderthals playing their video games around here."

    voice audio.natsumi_v_laugh1
    n "Haha, this place is the same as ever."

    voice audio.seto_v_laugh2a
    s "Ah, I’m totally in my element here!"

    hide fx_natsumifr2_2
    show fx_natsumifr2_3 at fx_pos
    ol "Can I help you boys with something?"

    voice audio.naoto_v_surprised1b
    na "Oh! Yes, please! We need the fastest computer and connections you have so we can upload the digital ad for our summer camp! "
    na "And another computer to set up our Buttreon account as well. "

    ol "B-Butt…reon…?"

    voice audio.natsumi_v_panic1
    n "A-Ah… What he means is, we’ll be renting two computers please."

    ol "Alright. But will it be okay if you’re seated separately? It’s quite crowded today as you can see."

    voice audio.natsumi_v_response2
    n "It’s no problem!"

    ol "Great. You may use the vacant slots, and I’ll be right here to time you in. Just let me know if there’s anything else you’ll need!"

    hide fx_natsumifr2_3
    show fx_natsumifr2_4 at fx_pos
    voice audio.natsumi_v_agree5a
    n "Alright, we’ll split into two groups. Seto, you’ll be in charge of setting up the website and other social media pages."

    voice audio.seto_v_agree5a
    s "Gotcha! Lee, you go with me since I’ll need your notes for the posts we’ll be making!"

    voice audio.lee_v_agree3a2
    l "Understood."

    voice audio.natsumi_v_conjunction8c
    n "Keitaro and I can upload the video on LewdTube!"

    voice audio.keitaro_v_oh3
    k "Oh! And we can browse over the pictures you guys took yesterday for what we can use on the website."

    voice audio.naoto_v_laugh1e
    na "Haha, it looks like you guys got it all taken care of! I guess I’ll just talk with the owner here for a while~!"

    hide fx_natsumifr2_4
    show fx_natsumifr2_5 at fx_pos
    voice audio.natsumi_v_here
    n "You guys can take this spot! Keitaro and I will work in the other one!"

    voice audio.seto_v_agree3b
    s "Sure thing, just send me the link for the video as soon as it’s uploaded! "

    voice audio.seto_v_surprised3d
    s "Oh, and don’t forget the pictures you want on the website too! I can embed them on the pages right away! "

    voice audio.keitaro_v_agree5a
    k "Alright, Seto! Good luck!"

    hide fx_natsumifr2_5
    show fx_natsumifr2_6 at fx_pos
    voice audio.seto_v_agree5d
    s "Okay, we’re logged in now!"

    voice audio.seto_v_thinking1b
    s "And I’ve got accounts registered for the camp on all my social media sites."

    voice audio.seto_v_thinking3b
    s "We’ll need the images from Keitaro to customize each page, though. So, I guess we should work on the website and update all the info for now!"

    voice audio.lee_v_impressed1
    l "Wow, I’m astounded by your familiarity of the online world, Seto…"
    l "My eyes can barely keep up with how you navigate through all these different programs too."

    voice audio.seto_v_doubt1c
    s "What? I’m just opening different tabs. Haha."

    hide fx_natsumifr2_6
    show fx_natsumifr2_7 at fx_pos
    mb "Hmm…"
    voice audio.lee_v_thinking2
    l "Seto… I’m slightly perturbed. That boy beside you has been observing the both of us for quite a time now. "

    voice audio.seto_v_thinking2b
    s "J-Just ignore him, Lee. Maybe he’s just curious about what—"

    hide fx_natsumifr2_7
    show fx_natsumifr2_8 at fx_pos
    mb "Hey there, you two~!"

    voice audio.lee_v_greeting3
    l "A-Ah… Well… Umm… Greetings!"

    mb "Nice tunes you got there~"

    voice audio.seto_v_gratitude2
    s "O-Oh? Haha, thanks! I’m just adding them to our little website here."

    mb "Oh, a Buttreon, huh…? Isn’t that like a crowdfunding site? Why are you two making one?"

    voice audio.seto_v_conjunction3a
    s "Well, it’s for our camp, actually. We’re crowdfunding for it! We also made a little promo video our other group is posting in a bit."

    hide fx_natsumifr2_8
    show fx_natsumifr2_9 at fx_pos
    mb "That explains the uniform then~"

    voice audio.seto_v_laugh2c
    s "You interested in donating, dude? The first slot would have your name on it! Hahaha!"

    mb "Oh, man I’d love to! But I’m kinda short on cash right now."

    mb "But I’m really digging your getup, though. Looks dope. Are those headphones included?"

    voice audio.seto_v_disagree1b
    s "Haha, nah. I just like to wear these wherever."

    ra "Sweet. Name’s Rayne by the way. I’m a musician."

    voice audio.seto_v_greeting3b
    s "Nice to meet you! My name is Seto, and this is Lee!"

    ra "Pleasure to meet you guys."

    voice audio.lee_v_conjunction2c
    l "Seto, maybe he’s interested in being a part of Camp Buddy!"

    ra "Camp Buddy? Wait, I know where that is. Just a little out of town, right?"

    voice audio.seto_v_agree1c
    s "Haha, yup~!"

    hide fx_natsumifr2_9
    show fx_natsumifr2_10 at fx_pos
    ra "And here I thought that place shut down last year. I guess not… "

    ra "But hey, I didn’t know they allowed any tech in those summer camps."

    voice audio.seto_v_agree3b
    s "Yeah, they don’t – but I snuck these headphones into camp anyways, hehe. They’re not plugged into anything right now, though."

    voice audio.lee_v_surprised1b
    l "Ack! Are you sure you should be telling him that, Seto…?!"

    hide fx_natsumifr2_10
    show fx_natsumifr2_11 at fx_pos
    ra "Haha, you seem like a cool guy, Seto. "

    voice audio.seto_v_gratitude3
    s "Thanks, man! Wanna collab with me in the camp sometime? Could be fun! "

    ra "Wait, you’re a musician too?"

    voice audio.seto_v_laugh1b
    s "Hahaha, you could say that."

    ra "Cool! I’ll definitely check your camp out~!"

    voice audio.seto_v_agree4b
    s "Sure! Just hit me up when you want to join and I’ll save a spot for you."
    s "Here’s my Dicksword account."

    ra "Thanks! I’ll totally add you. I’ll go tell my friends about it too!"

    voice audio.seto_v_amazed2
    s "Awesome!"

    ra "It was nice meeting you both! Seeya!"

    voice audio.seto_v_goodbye2a
    s "Bye!"

    hide fx_natsumifr2_11
    show fx_natsumifr2_12 at fx_pos
    voice audio.lee_v_amazed2
    l "Wow, just… how did you do that, Seto? "

    voice audio.seto_v_thinking2c
    s "Uh… You mean talk to a person?"

    voice audio.lee_v_conjunction2b
    l "No, well… yes."
    l "You were just so convincing to him! So convincing in fact that he said he would inform all his peers about our camp!"

    voice audio.seto_v_laugh1b
    s "Hahaha! It’s called socializing, Lee. It’s not that hard."
    s "I guess we still got a lot of stuff to do, though. Let’s get back to it!"

    voice audio.lee_v_agree1c
    l "Right!"

    hide fx_natsumifr2_12
    show fx_natsumifr2_13 at fx_pos
    voice audio.keitaro_v_thinking5a
    k "Hmm… The upload’s taking really long, isn’t it, Natsumi?"

    voice audio.natsumi_v_unsure2
    n "I guess it can’t be helped since we’re using a shared connection. Not to mention, we’re uploading the video at the highest quality."

    voice audio.keitaro_v_thinking2
    k "Is this gonna take the whole day?"

    voice audio.natsumi_v_ithinkso1
    n "I think so. It says “3 hours left.”"

    voice audio.natsumi_v_dontworry1
    n "But don’t worry! We can work on the other stuff you suggested while we wait!"

    voice audio.keitaro_v_agree2
    k "Oh, yeah! Let’s choose from the pictures you guys took yesterday! I’m really excited to see them!"

    hide fx_natsumifr2_13
    show fx_natsumifr2_14 at fx_pos
    hb "Aww, man! It’s full!"

    hide fx_natsumifr2_14
    show fx_natsumifr2_15 at fx_pos
    hb "I want to play some games already! "
    nb "Yeah, me too!"
    hb "I’m gonna beat Yuuto and show him I’m the better gamer."
    yt "You’re on, Jirou! Just remember, I’m undefeated! Well, minus that time you beat me…"
    cb "Just wait patiently, you guys, and we’ll get our turn. The owner did say there’s gonna be a computer available in ten minutes."

    hide fx_natsumifr2_15
    show fx_natsumifr2_16 at fx_pos
    ji "Ooh, look at those guys! They’re all in uniform~ "
    cb "H-Hey, Jirou! Don’t go pointing at people…! "

    voice audio.natsumi_v_thinking2a
    n "T-Those guys seem to be talking about us…"

    voice audio.keitaro_v_laugh2
    k "Haha, I think they just like our uniforms."

    ji "Oh! Whatchu guys playing over there?"

    cb "P-Please excuse my friend here…."
    cb "*sigh* Jirou, what did I tell you about talking to strangers?"
    ji "But they look so cool, Avan! Look at the cute animal patches on their uniforms! "
    yt "The beetle and the frog patches are so cute!!! Now I want a Shiba patch!"

    hide fx_natsumifr2_16
    show fx_natsumifr2_17 at fx_pos
    voice audio.natsumi_v_laugh2
    n "Hehe, are you guys interested in Camp Buddy?"

    ji "Camp Daddy? "

    voice audio.natsumi_v_agree3a
    n "Camp Buddy! It’s a scout-themed adventure camp! It’s where we got these uniforms!"

    ji "Oh, does that mean you guys sell cookies?! " with vpunch

    voice audio.keitaro_v_aah2
    k "A-Ah… we’re not really selling any of those right now… Our other team is in charge of that."

    nb "Hahaha! Just because they’re boy scouts doesn’t mean they carry around cookies 24/7, Jirou!"
    ji "Aww, that’s too bad! I really wanted something to eat right now, Connor…"

    voice audio.natsumi_v_conjunction2
    n "If you guys want, we actually do have some of our own cookies at our camp! Why don’t you guys visit, so you can see what we have to offer?"
    n "We have some brochures here for you to check out too!"

    ha "Oh… Thanks, I guess…"

    voice audio.keitaro_v_surprised6
    k "Y-You brought a brochure, Natsumi…? "

    voice audio.natsumi_v_yeah1
    n "Haha, yeah. Since we were going out into town, I thought I might as well grab one from Ms. Yuri and Hunter."

    ji "Ooh! Lemme see! Lemme see!"

    hide fx_natsumifr2_17
    show fx_natsumifr2_18 at fx_pos
    co "Huh… This brochure looks familiar…"
    co "Wait. I think I remember now! Isn’t Camp Buddy that place that was in the news last year?"
    yt "They probably force them to stay at camp until they can find a replacement. "
    yt "Wah, I like my life! Spare me, take Avan instead!"

    voice audio.natsumi_v_unsure1b
    n "We won’t deny that our camp has gone through some tough times ever since the media blew an incident out of proportion. "
    n "And I’ll admit, it put our camp in some rough times… "

    hide fx_natsumifr2_18
    show fx_natsumifr2_19 at fx_pos
    voice audio.natsumi_v_but4
    n "But we can assure you, things have changed for Camp Buddy this year! It’s a more amazing place than ever before! "

    voice audio.keitaro_v_agree3
    k "Yes, that’s true! I’ve been having a lot of fun ever since I joined and met so many new friends. "

    co "He does look really happy! They must be having a great time in there!"
    yt "They’re probably forced to smile. Don’t let their adorable animal patches fool you!"
    yt "Let’s see what evil things they make these poor campers do in this brochure…"

    hide fx_natsumifr2_19
    show fx_natsumifr2_20 at fx_pos
    yt "Wait, what, a volleyball court? This looks super fun! M-Maybe it’s worth signing up…"
    ha "Whoa. You changed your mind that fast? We shouldn’t make rash decisions like this, you know."
    ji "Come on, Avan! We don’t have anything to do next summer! Besides, our previous club didn’t end on the best terms anyways…"
    co "Eh? You were in a club before?"
    ha "Ah, you can ignore Jirou! It’s nothing…"
    ha "I’m curious though, does your camp have swimming activities? If so, then I’m interested!"

    voice audio.keitaro_v_agree2
    k "We do! Our swimming pool at the camp’s obstacle course is pretty big too! "
    yt "Hear that, Avan? Swimming pool!"

    voice audio.natsumi_v_laugh2
    n "Everyone in Camp Buddy is like a big family, and we accept everyone no matter what! "
    n "We’re trying our best to show the world that Camp Buddy is a great place to be!"

    voice audio.natsumi_v_conjunction2
    n "That’s why we’re out here now. We’re actually posting our virtual tour we filmed onsite."
    n "I really want to help the camp stay open so that new scouts can learn many new life skills and have fun, just like I am!"
    yt "Avan and I sure know how to have ‘fun’! This is gonna be awesome! "

    hide fx_natsumifr2_20
    show fx_natsumifr2_21 at fx_pos
    ha "*sigh* Yuuto. I don’t think that was the kind of help they’re asking for."
    co "What can we do for your camp, anyway? "

    voice audio.keitaro_v_well1
    k "Well, the camp is looking for potential recruits. That’s why we’re setting up this virtual tour to attract lots of new people online."

    yt "Wah, I wanna meet all these new recruits! Sign us up!"
    ha "Yuuto! Why are you deciding for everyone?! "
    yt "Party pooper… Did you hear them say ‘pool’? All you ever wanna do is swim…"
    ha "Umm…"
    co "Hahaha! You’re both so predictable. I guess I might join in too!"
    ji "Ooh! Ooh! If Connor’s joining, then count me in too! "

    voice audio.natsumi_v_happy2a
    n "That’s great news! You can find Camp Buddy on the address on the brochure. Just walk in and you can save yourself a slot for the next summer!"

    yt "Awesome! I’m pumped for next summer already!"
    ha "We’ll be sure to drop by and see what it’s like! Thanks so much for inviting us to join!"
    yt "Catch you guys later!"
    ji "Hey, guys! A booth just opened up! Last one in’s a rotten egg!"
    co "Don’t forget about me, Jirou! I wanna play too! "

    hide fx_natsumifr2_21
    show fx_natsumifr2_22 at fx_pos
    ha "*sigh* That is, if we don’t change our minds as fast as those two. "
    yt "Come on, Avan! Let’s go play too!"

    hide fx_natsumifr2_22
    show fx_natsumifr2_23 at fx_pos
    voice audio.keitaro_v_amazed2
    k "Wow! I can’t believe we were able to convince all of them to join just like that."

    voice audio.natsumi_v_unsure1d
    n "Well, they did seem really interested. And I was already prepared for it if we ever met potential recruits out here in town. "

    voice audio.keitaro_v_agree2
    k "Yeah, it was smart of you to bring a brochure for them, Natsumi!"

    hide fx_natsumifr2_23
    show fx_natsumifr2_24 at fx_pos
    voice audio.naoto_v_greeting1b
    na "Hey, guys! How’s it going over here? "

    voice audio.natsumi_v_surprised1a
    n "Oh, we’re just waiting for the upload to finish, Naoto."

    voice audio.naoto_v_response4a
    na "I see! I’ve got some good news to tell you guys then!"

    voice audio.naoto_v_laugh2d
    na "I was talking to the shop owner and I managed to convince her to let her son enroll in Camp Buddy next year! Isn’t that amazing?"

    voice audio.natsumi_v_surprised4d
    n "Ah! That’s amazing, Naoto!"

    voice audio.keitaro_v_conjunction2b
    k "We actually talked to a group of friends just now, and it looks like they’re really considering joining as well!"

    voice audio.naoto_v_amazed1b
    na "Whoa! That’s even better news! Looks like our trip here turned out a lot better than we could’ve expected! "

    hide fx_natsumifr2_24
    show fx_natsumifr2_25 at fx_pos
    voice audio.seto_v_greeting1b
    s "Hey, guys! We just finished setting up all the social media accounts and made the first virtual tour post!"

    voice audio.lee_v_agree1b
    l "Affirmative! It seems the public’s reception has been more than positive to what we’ve advertised so far."

    voice audio.seto_v_thinking3f
    s "Once we have the video and those images attached, I’m sure we’ll get tons more feedback as well!"

    voice audio.natsumi_v_agree5a
    n "Ah, we should get ready for that then!"

    voice audio.lee_v_conjunction2a
    l "According to Seto, we still have to monitor the website from time to time to keep the pages updated until our promotional period on the Buttreon completes!"

    voice audio.naoto_v_laugh1g
    na "This is just the beginning then! We’ve got a long week ahead of us!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)


    $ persistent.sx_unlocked.append("Fundraiser Montage")
    play music greatest_memories_electric loop
    scene montage_bg with fade
    show fx_montage1n with Dissolve(0.25)
    voice audio.keitaro_vsn10_line1
    k "{i}Just like Seto said, we all had to check on the site and video from time to time to see just how we were doing online. {/i}"

    voice audio.keitaro_vsn10_line2
    k "{i}We were all so curious, we came in every day to check things out!{/i}"

    voice audio.keitaro_vsn10_line3
    k "{i}And the results were amazing! We were all so surprised by just how many people had seen our video and shared it around the world.{/i}"

    voice audio.keitaro_vsn10_line4
    k "{i}In just three days, we already had a million hits! {/i}"

    voice audio.keitaro_vsn10_line5
    k "{i}I don’t know how it happened, but Seto and his online friends even made it into a meme. {/i}"

    voice audio.keitaro_vsn10_line6
    k "{i}It turned out really funny and interesting, and it wasn’t long until our video went viral and trending all over the internet.{/i}"

    voice audio.keitaro_vsn10_line7
    k "{i}I was shocked to find out just how many calls and emails we were getting just because of it!{/i}"

    show fx_montage2 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line5
    k "{i}Of course we weren’t the only ones busy during the week!{/i}"

    voice audio.keitaro_vsy10_line5
    k "{i}Hiro and Sir Aiden’s cookie booth was flooded with customers. They kept selling out cookies and kept baking new batches.{/i}"

    voice audio.keitaro_vsn10_line8
    k "{i}Eventually, the old lady who owned the internet café started selling cookies inside the net café because of us too!{/i}"

    show fx_montage3 with Dissolve(0.25)
    voice audio.keitaro_vsy10_line7
    k "{i}Seeing how adorable the cookies were and how good they tasted, it’s no wonder they were a huge hit!{/i}"

    voice audio.keitaro_vsy10_line8
    k "{i}Who knew guys as manly as Hiro and Sir Aiden would be able to pull off something so cute and sweet a treat!{/i}"

    show fx_montage4hun with Dissolve(0.25)
    voice audio.keitaro_vsn10_line9
    k "{i}Yoichi and Scoutmaster Yoshi pushed to contribute their own fair share of help to the camp through the week too.{/i}"

    voice audio.keitaro_vsu9b_line6
    k "{i}They helped us hang our posters in out-of-the-way areas and handed out brochures while they were going from door to door! {/i}"

    show fx_montage5hun with Dissolve(0.25)
    voice audio.keitaro_vsh10_line7
    k "{i}Apparently, Yoichi had a lot of trouble talking to strangers, which made Scoutmaster Yoshi’s job difficult.{/i}"

    voice audio.keitaro_vsh10_line8
    k "{i}But he eventually got the hang of it, and their door to door was a success too!{/i}"

    show fx_montage6n with Dissolve(0.25)
    voice audio.keitaro_vsy10_line9
    k "{i}Hunter’s group managed to finish making all of their posters and went around town with us hanging them up for everyone to see!{/i}"

    voice audio.keitaro_vsh10_line10
    k "{i}There were businesses all over that let them put up the advertisements - I’m pretty sure the whole town will get a chance to see them!{/i}"

    show fx_montage7n with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11a
    k "{i}Poor Hunter was so tired after everything, though… Eduard really pushed him to make sure everything turned out perfect!{/i}"

    show fx_montage8 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line17
    k "{i}Sir Goro was genuinely happy – it was the first time I had ever seen him smile like that.{/i}"

    voice audio.keitaro_vsh10_line18
    k "{i}I think that look of pride in his own camp suits him a lot better!{/i}"

    show fx_montage9 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line15
    k "{i}After a week of hard work from all of us, we finally reached our goal!{/i}"

    voice audio.keitaro_vsh10_line16
    k "{i}Everyone was so happy! We all worked together and saved the camp!{/i}"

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
    $ time = timeline_timenight

    jump day30_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
