label day50_natsumipe:
    $ day = timeline_day63
    $ day_num = "Day 63"
    $ time = timeline_timeday
    $ location = location_keitaroroom
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Almost a month later…"
    scene bg_keitaroroom_day with fade
    play music outdoors loop
    play bgsound birds loop

    show keitaro2_sleep at center
    show keitaro2 tired1 at center
    voice audio.keitaro_v_yawn1c
    k "*yawn* It’s been so quiet ever since the camp term ended…."

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Even though we all still keep in touch from time to time, I still kinda miss waking up to seeing everyone at camp…"
    k "With Hunter reading his books, Hiro and Yoichi arguing… and Natsumi asking everyone to get ready…"

    show keitaro2 sad2 at center
    voice audio.keitaro_v_aww1
    k "Aww… I miss them so much…"

    play sound phone

    hide keitaro2_sleep
    hide keitaro2 sad2
    show keitaro_sleep at center
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised7
    k "E-Eh…? Who could this be…?"

    show keitaro surprised1 at center
    voice audio.keitaro_v_oh3
    k "Oh, it’s Natsumi!"

    play sound phonebutton
    show keitaro talking1 at center
    voice audio.keitaro_v_greeting1
    k "Hello, Natsumi~"

    voice audio.natsumi_v_keitaro3
    n "Hey, Keitaro! I’ve missed you so much!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh2
    k "Haha, but we just met up a couple of days ago!"

    voice audio.natsumi_v_thinking2a
    n "Is it okay if I come over today?"

    hide keitaro_sleep
    hide keitaro laugh1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking1
    k "Umm… I guess it’s okay. But why, though?"

    voice audio.natsumi_v_aww1
    n "Aww, don’t you miss me?"

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro panic1 at center
    voice audio.keitaro_v_aah2
    k "A-Ack..! Of course I do!"

    voice audio.natsumi_v_laugh1
    n "Haha! I’m just kidding, Keitaro~ I actually have some news to tell you! But I really wanted to tell you in person!"

    show keitaro talking1 at center
    voice audio.keitaro_v_sure1
    k "Oh, sure, Natsumi! But let me clean up a bit and—"

    voice audio.natsumi_v_agree5a
    n "Okay, great! I’ll be there right away!"

    play sound phonebutton
    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… I wonder what Natsumi needs to tell me so badly that he'd want to come over all of a sudden."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro thinking2 at center
    voice audio.keitaro_v_well1
    k "Well, I guess I just have to wait for him to find out."

    show keitaro smile2 at center
    voice audio.keitaro_v_laugh4
    k "Good thing it’s the weekend and I don’t have any plans for today. It’d be nice to have his company~"
    k "I guess I better start cleaning before he—"

    play sound doorbell
    bs "Keitaro! Your friend is here! I’ll let him in, okay?"

    hide keitaro_sleep
    hide keitaro smile2
    show keitaro2_sleep at center
    show keitaro2 worry1 at center
    voice audio.keitaro_v_question4
    k "W-What…? That can’t be him…"

    show keitaro2_sleep at left2
    show keitaro2 worry1 at left2
    with move

    show natsumi2_casual at right2
    show natsumi2 talking1 at right2
    with dissolve

    voice audio.natsumi_v_greeting1
    n "Hi, Keitaro! "

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_surprised6
    k "H-How did you… "

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_unsure1
    n "Well, I wanted to surprise you… but when I was in front of your house, I figured I’d ask for your permission first before coming in~"

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "W-Wouldn’t that spoil the surprise then…?"

    show natsumi2 thinking2 at right2
    voice audio.natsumi_v_agree3b
    n "R-Right… I should’ve thought this through… "

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at left2
    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha! That part of you is never gonna change, is it, Natsumi?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_conjunction1b
    k "Anyway, what did you wanna surprise me with?"

    hide natsumi2_casual
    hide natsumi2 talking2
    show natsumi_casual at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_unsure1d
    n "A-Ah, right! Well… I got these for you!"

    show cg_fade at truecenter
    show fx_natsumi8 at fx_pos with dissolve

    voice audio.natsumi_v_laugh2
    n "It’s been exactly one month since we became an official couple!"

    voice audio.keitaro_v_amazed1
    k "Oh, w-wow. You kept track…?"

    voice audio.natsumi_v_yeah1
    n "Yeah! So, I decided to get you some chocolates and flowers! "

    voice audio.natsumi_v_laugh1
    n "I heard sweets and plant genitals are the most romantic gifts you can give a loved one for some reason~!"

    voice audio.keitaro_v_aww1
    k "Aww~ Haha, you’re adorable, Natsumi. It’s really sweet of you to do this~"

    voice audio.keitaro_v_well1
    k "You know, nobody’s ever really given me anything like this before… You’re the first ever!"

    voice audio.keitaro_v_gratitude2
    k "Thank you so much for the gifts!"

    hide cg_fade
    hide fx_natsumi8
    with dissolve

    show keitaro_sleep at center
    show keitaro smile1 at center
    with move


    k "*chu*"

    hide natsumi_casual
    hide natsumi talking1
    show natsumi2_casual_blush1 at right2
    show natsumi2 compassion1 at right2
    voice audio.natsumi_v_aww1
    n "A-Ah… I’m really glad you like it, Keitaro."

    show keitaro_sleep at left2
    show keitaro normal1 at left2
    with move

    hide natsumi2_casual_blush1
    hide natsumi2 compassion1
    show natsumi_casual at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_gratitude1
    n "Thank you again for letting me come over!"
    n "Both of us have been quite busy with school so we barely see each other during the weekdays."

    show keitaro confused1 at left2
    voice audio.keitaro_v_confused1
    k "What are you talking about, Natsumi? We’ve been seeing each other every other day after our classes."

    show natsumi talking2 at right2
    voice audio.natsumi_v_agree3a
    n "Yeah, I know~ But when we meet, it’s just for around an hour or so… And sometimes we’re even with Hiro too."

    hide natsumi_casual
    hide natsumi talking2
    show natsumi2_casual at right2
    show natsumi2 compassion2 at right2
    voice audio.natsumi_v_unsure1b
    n "It doesn’t really give me the Keitaro-time I need, you know~"

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at left2
    show keitaro2 confused2 at left2
    voice audio.keitaro_v_surprised6
    k "K-Keitaro-time…?"

    hide natsumi2_casual
    hide natsumi2 compassion2
    show natsumi_casual at right2
    show natsumi grin1 at right2
    voice audio.natsumi_v_yeah1
    n "Yeah! That’s what I call our time together! You can call it Natsumi-time too if you want to~ "

    show keitaro2 compassion1 at left2
    show keitaro_sweat2 at left2
    voice audio.keitaro_v_thinking1
    k "Um…"

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "Anyway! That’s actually not the only reason I came~ "
    n "I kinda wanted to invite you for an activity outside too!"

    hide keitaro2_sleep
    hide keitaro2 compassion1
    hide keitaro_sweat2
    show keitaro_sleep at left2
    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, what kind of ‘activity’ did you have in mind?"

    show natsumi talking2 at right2
    voice audio.natsumi_v_unsure1d
    n "Well, my brother and I were talking last night, and he mentioned that he got free tickets to a beach festival~"

    hide natsumi_casual
    hide natsumi talking2
    show natsumi2_casual at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_doubt3
    n "I was wondering if you’d like to go with me."

    show natsumi2 talking1 at right2
    n "Aside from swimming, there’s going to be some cool shops by the shore! And at night, we can go see a fireworks show too!"

    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed1
    k "Oh, wow! That’s sounds really fun, Natsumi! I’d love to go! "

    hide natsumi2_casual
    hide natsumi2 talking1
    show natsumi_casual at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_happy2b
    n "That’s great! But just so you know, the event is happening today!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_surprised8
    k "W-Wah! T-Today? I’m not prepared…!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, guess you pretty much ambushed me, huh?"

    show keitaro talking2 at left2
    voice audio.keitaro_v_agree5a
    k "Alright then. Let me just get packed and ready, then we can leave right after! "

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree6a
    n "Awesome! I get to have you for the entire weekend!"
    n "I’ll go call my brother now and tell him you agreed! "

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure!"

    play bgsound sfxloop_cardriving loop
    scene cg black with fade
    k "{i}Once we were ready, I met up with Naoto, and he drove us straight to the beach!{/i}"
    k "{i}I was actually really happy Natsumi asked me out on this date so suddenly.{/i}"
    k "{i}This was the first time he’d invited me to something as special as this!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play bgsound sfxloop_cardriving
    $ renpy.pause (3.0, hard=True)
    $ renpy.music.stop(channel='bgsound', fadeout = 1.0)

    scene bg_beach_festival_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music coastal_groove loop
    play bgsound crowd loop
    play bgsound2 sfxloop_wavesday loop

    show naoto_casual at left
    show naoto normal1 at left
    show keitaro_casual at center
    show keitaro amazed1 at center
    show natsumi_casual at right
    show natsumi normal1 at right
    voice audio.keitaro_v_amazed1
    k "Wow! It’s so lively out here! "

    show naoto laugh2 at left
    voice audio.naoto_v_laugh2b
    na "Haha, yeah! Wait ‘til it gets dark! It’ll be even better then! "

    show natsumi talking1 at right
    voice audio.natsumi_v_gratitude1
    n "Thanks so much for bringing us here, Naoto! I appreciate it so much!"

    show naoto grin1 at left
    voice audio.naoto_v_response2b
    na "No problem! Now, you two go ahead and have some fun! "

    hide keitaro_casual
    hide keitaro amazed1
    show keitaro2_casual at center
    show keitaro2 talking1 at center
    voice audio.keitaro_v_oh3
    k "Oh, you’re not coming with us?"

    show naoto talking1 at left
    voice audio.naoto_v_conjunction1a
    na "I’ve got a couple buddies coming over, so I’ll wait for them here. You guys just let me know if you need anything!"

    show naoto laugh1 at left
    voice audio.naoto_v_rush1d
    na "And besides, this is your day, you guys! I know you wanna spend some lovey-dovey couple time together~!"

    hide keitaro2_casual
    hide keitaro2 talking1
    show keitaro_casual_blush1 at center
    show keitaro panic1 at center
    voice audio.keitaro_v_aah3
    k "Ack…!"

    show naoto talking1 at left
    voice audio.naoto_v_goodbye1a
    na "I’ll see you guys later, alright?"

    show natsumi talking1 at right
    voice audio.natsumi_v_agree5a
    n "Okay, big bro! Thank you so much again! "

    show naoto talking1 at left
    voice audio.naoto_v_agree2a
    na "Sure! See you later!"

    hide naoto_casual
    hide naoto talking1
    with dissolve

    show keitaro_casual_blush1 at left2
    show keitaro panic1 at left2
    show natsumi_casual at right2
    show natsumi normal1 at right2
    with move

    hide keitaro_casual_blush1
    hide keitaro panic1
    show keitaro_casual at left2
    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed2
    k "Wow, looks like you and your brother are getting along so much better now."

    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Haha, yeah. Ever since we left camp, we’ve gotten a lot closer… He’s been teaching me to a lot of interesting things whenever he has the chance!"
    n "Also, since he’s a scoutmaster now too, he has work at camp he always tells me about."

    hide keitaro_casual
    hide keitaro amazed2
    show keitaro2_casual at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, that makes me wonder! How is Camp Buddy?"

    hide natsumi_casual
    hide natsumi laugh2
    show natsumi2_casual at right2
    show natsumi2 talking2 at right2
    voice audio.natsumi_v_unsure1
    n "Ah, well, it's not as crowded as it was during the summer, but Naoto said they're all really busy setting up the new facilities and interviewing new staff."

    hide keitaro2_casual
    hide keitaro2 talking2
    show keitaro_casual at left2
    show keitaro excited2 at left2
    voice audio.keitaro_v_excited2
    k "That’s great! I’m really excited to go back to be honest! We’ll be meeting a lot of new people!"
    k "And get back together with our friends too!"

    hide natsumi2_casual
    hide natsumi2 talking2
    show natsumi_casual at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Haha, we’ve still got a long way ‘til the next term! In the meantime, let’s just enjoy our time here at the beach!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah! There’s tons of things we can do here!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_rush2
    n "Let’s get in our swimwear then!"

    show keitaro excited1 at left2
    voice audio.keitaro_v_agree5d
    k "Alright! "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_festival_day with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music beachside_day loop
    play bgsound crowd loop
    play bgsound2 sfxloop_wavesday loop

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show natsumi_swim at right2
    show natsumi compassion3 at right2
    voice audio.natsumi_v_aww1
    n "Aww, I always love seeing you in those cute shorts of yours."

    show keitaro smile2 at left2
    voice audio.keitaro_v_laugh4
    k "And you look really slick in your suit as always~! "

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction1
    n "It’s been a while since we last wore these together actually."

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha yeah, the last time was when Sir Goro took us to that beach back at camp. "

    show keitaro compassion1 at left2
    k "Man… It’s all coming back to me now… So much happened on that trip, huh Natsumi?"

    show natsumi surprised2 at right2
    voice audio.natsumi_v_surprised1
    n "Oh, like that time we did ‘it’ in the water? We could do that again here if we get the chance!"

    hide keitaro_swim
    hide keitaro compassion1
    show keitaro_swim_blush1 at left2
    show keitaro panic1 at left2
    voice audio.keitaro_v_aah2
    k "Ack… I was talking more about the photo incident… But I guess I don’t mind doing that again with you…"

    hide keitaro_swim_blush1
    hide keitaro panic1
    show keitaro_swim at left2
    show keitaro panic1 at left2
    show natsumi talking1 at right2
    voice audio.natsumi_v_dontworry1
    n "Haha! Don’t worry, Keitaro! I’m gonna make sure this day is only fun for us!"

    show keitaro_swim at left
    show keitaro surprised1 at left
    show natsumi_swim at center
    show natsumi surprised1 at center
    with move

    show naoto_swim at right
    show naoto talking1 at right
    with dissolve

    voice audio.naoto_v_greeting1b
    na "Hey, you guys! "

    show natsumi talking1 at center

    n "Oh! Hey, Naoto! Did you manage to meet with your friends?"

    show naoto talking1 at right
    voice audio.naoto_v_agree3a
    na "Haha, yeah! We’re all just a little busy in our corner over there. "

    show naoto laugh1 at right
    voice audio.naoto_v_laugh2a
    na "I’m just passing by to check if you two were still having fun."

    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh2
    n "We’re doing great, Naoto. We just came out of the dressing room, though. We haven’t really tried anything around out yet."

    show naoto talking1 at right
    voice audio.naoto_v_conjunction1b
    na "Well, it’s getting more crowded here by the minute! You guys better get moving before the lines get too long~"

    show natsumi laugh2 at center
    voice audio.natsumi_v_agree5a
    n "Haha, we will, big bro!"

    show keitaro talking1 at left
    voice audio.keitaro_v_laugh1
    k "That’s some really nice swimwear by the way, Naoto~ "

    show naoto talking1 at right
    voice audio.naoto_v_surprised1a2
    na "Oh, you like it? "

    show keitaro talking1 at left
    voice audio.keitaro_v_agree2
    k "Yeah, it looks a lot like Natsumi’s! "

    show naoto grin1 at right
    voice audio.naoto_v_agree2a
    na "Of course! We’re brothers! We’ve got a lot of similar tastes, right Natsumi?"

    show natsumi talking1 at center
    voice audio.natsumi_v_agree3a
    n "Yeah! We share a lot of things in common, like how we both love swimming and even our favorite colors! It’s been like that ever since we were little."

    show naoto talking2 at right
    voice audio.naoto_v_surprised1b
    na "Oh, before I forget, there is something I had to tell you, Natsumi."

    show naoto thinking1 at right
    voice audio.naoto_v_thinking1a
    na "I got a call from Yoshi a while ago."

    hide natsumi_swim
    hide natsumi talking1
    show natsumi2_swim at center
    show natsumi2 confused2 at center
    voice audio.natsumi_v_worry1
    n "S-Scoutmaster Yoshi? What happened?"

    show naoto talking2 at right
    voice audio.naoto_v_conjunction1a
    na "Well, he actually reported about how the staff hiring was going today."
    na "Even though there are a lot of new scoutmasters next year, the camp does still have enough resources and space to hire a few more."

    show naoto talking1 at right
    voice audio.naoto_v_conjunction2c
    na "He remembered your request back then and was asking me if you were still interested in being an assistant scoutmaster for the next term!"

    show natsumi2 confused2 at center
    voice audio.natsumi_v_doubt1
    n "H-Huh…? R-Really?"

    show naoto laugh1 at right
    voice audio.naoto_v_agree3a
    na "Yeah! Isn’t that great news?!"

    show keitaro amazed1 at left
    voice audio.keitaro_v_amazed2
    k "Oh wow, Natsumi! I’m so happy for you!"

    show naoto thinking3 at right
    voice audio.naoto_v_thinking2a
    na "If you want, you can call Yoshi right now and tell him that you’re up for it!"

    show natsumi2 talking2 at center
    voice audio.natsumi_v_but4
    n "Thanks, Naoto. But..."

    show natsumi2 thinking3 at center
    show keitaro surprised1 at left
    voice audio.natsumi_v_i2
    n "I… I’ll have to decline the offer."

    show naoto surprised3 at right
    voice audio.naoto_v_question2b
    na "What?! But isn’t that you’ve always wanted? "
    na "If you’re worried about your schedule, it’s actually set up so that it won’t interrupt with your studies! "

    show naoto thinking2 at right
    voice audio.naoto_v_thinking1c
    na "You could have a job there as a part-timer off-season and be a full-time staff every summer! Isn’t that great?"

    show natsumi2 talking2 at center
    voice audio.natsumi_v_conjunction2
    n "I-It’s not about that, Naoto."
    n "I’ve done a lot of thinking since the term ended… And I understand why Scoutmaster Yoshi couldn’t offer me the position back then. "

    hide natsumi2_swim
    hide natsumi2 talking2
    show natsumi_swim at center
    show natsumi serious1 at center
    voice audio.natsumi_v_denial3c
    n "I realized I wanted to be a scoutmaster for the wrong reasons."
    n "And I proved to myself that there were still so many things I needed to learn. I really wasn’t sure I was ready for it yet."

    show naoto compassion3 at right
    voice audio.naoto_v_natsumi12
    na "Natsumi…"

    show natsumi surprised2 at center
    voice audio.natsumi_v_surprised2
    n "Don’t get me wrong! I still want to be a scoutmaster someday, but I want to be confident that I’m doing it for the right reasons when that time comes!"
    n "Also, one of the biggest reasons I’m turning this down is because of my friends…!"

    show natsumi smile1 at center
    voice audio.natsumi_v_conjunction7
    n "When I come back next term to Camp Buddy, I want to enjoy my time with everyone as a scout!"
    n "I don’t want my goals to distract me from what really matters. Spending time with people I love!"

    show natsumi compassion2 at center
    voice audio.natsumi_v_but4
    n "But I still plan to help the camp in any way I can, and I know I can do that even if I’m not a scoutmaster!"

    show naoto compassion1 at right
    voice audio.naoto_v_natsumi12
    na "Haha… I can’t believe I’m hearing all of this from you, Natsumi. You’ve really grown up now, huh?"

    show natsumi talking1 at center
    voice audio.natsumi_v_unsure1b
    n "Well… I owe it all to you guys and the camp. I really have learned to be a better person."

    show naoto laugh1 at right
    voice audio.naoto_v_laugh1e
    na "Hahaha! I couldn’t be prouder of my li’l bro!"
    na "Now, enough with all this mushy stuff! I gotta leave you two to have fun for the rest of the day! "

    show naoto talking1 at right
    voice audio.naoto_v_goodbye1a
    na "Let’s meet up when the fireworks pop up tonight!"

    show natsumi talking1 at center
    voice audio.natsumi_v_agree5a
    n "Alright!"

    scene cg black with fade
    k "{i}After talking with Naoto, Natsumi and I spent the rest of the day together just having fun with everything the beach festival had in store!{/i}"

    scene bg_natsumifx
    k "{i}There were so many booths and games to choose from! And we wanted to at least try all of them once.{/i}"

    show fx_natsumi9a at fx_pos with dissolve
    k "{i}(But there was this one water gun booth that had a cute frog plushie that I wanted so bad!){/i}"
    k "{i}(Natsumi did his best to win it for me! He said that it was the perfect souvenir to remember this date by!){/i}"
    k "{i}(Natsumi almost spent too much for the booth! But he tried and tried again, until he finally hit the bullseye!){/i}"
    k "{i}(I was so happy when the booth owner handed the prize over to us. Natsumi really was the best!){/i}"

    show fx_natsumi9b at fx_pos with dissolve
    k "{i}(Before we ran out of money for the games, Natsumi and I went to get something to eat!){/i}"
    k "{i}(We tried a lot of the food stalls together until our hands were filled with snacks!){/i}"
    k "{i}(While eating, we talked about all the times in camp we shared a table for a meal with everyone.){/i}"
    k "{i}(We also caught up on the stuff that happened after the camp, like our studies, and already made plans to go out like this together again.){/i}"
    k "{i}(It wasn’t long until we felt full from all the food and decided to take a dip and spend some time in the water.){/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_day_to_sunset()

    scene bg_beach4_sunset with fade
    $ time = timeline_timeday
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesnight loop

    show natsumi_swim at left2
    show natsumi relief4 at left2
    show keitaro_swim at right2
    show keitaro normal2 at right2
    voice audio.natsumi_v_relief2
    n "Whew~ It’s so nice to just float around in the water, huh Keitaro~?"

    show keitaro relief4 at right2
    voice audio.keitaro_v_relief5a
    k "Yeah, this is so relaxing…! It’s really no wonder you enjoy swimming so much."

    show natsumi amazed1 at left2
    voice audio.natsumi_v_impressed2
    n "And I noticed you’ve really gotten the hang of this too! I’m really impressed."

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree2
    k "Of course! I did learn from the best swimmer I’ve met!"

    hide natsumi_swim
    hide natsumi amazed1
    show natsumi2_swim at left2
    show natsumi2 confused2 at left2
    voice audio.natsumi_v_confused3a
    n "H-Huh? Someone taught you how to swim too?"

    show keitaro talking2 at right2
    voice audio.keitaro_v_disagree2
    k "No, silly! You’re the one who taught me! It was around the time we went to the beach together during the camp term."

    hide natsumi2_swim
    hide natsumi2 confused2
    show natsumi_swim at left2
    show natsumi laugh2 at left2
    voice audio.natsumi_v_agree3b
    n "Oh, that’s right! Hahaha! "

    show keitaro smile2 at right2
    voice audio.keitaro_v_laugh4
    k "And you know I wouldn’t get private swimming lessons from anyone but you~"

    show natsumi playful1 at left2
    voice audio.natsumi_v_laugh5a
    n "Well, you know… We did something else really fun and private that day too."

    show keitaro compassion2 at right2
    voice audio.keitaro_v_laugh4
    k "Pffft! Y-You’re still bringing that up?"

    show natsumi laugh1 at left2
    voice audio.natsumi_v_agree4a
    n "Why shouldn’t I? It was one of the most unforgettable experiences that I ever had with you at the camp!"

    show natsumi playful1 at left2
    voice audio.natsumi_v_lovetodo2
    n "Ehehe… Just thinking about it makes me wanna do it with you again~"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Haha, it’s really funny whenever I hear you flirt like that, Natsumi."

    hide natsumi_swim
    hide natsumi playful1
    show natsumi2_swim at left2
    show natsumi2 tired2 at left2
    voice audio.natsumi_v_annoyed4a
    n "H-Hey! I’m doing my best here, and it has been a while you know! I already miss the feeling…"

    show keitaro playful1 at right2
    voice audio.keitaro_v_well1
    k "Well… just because I think it’s funny doesn’t mean I don’t think it’s cute too~"

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "Hmm… But I wanted to sound sexy, though. "

    hide keitaro_swim
    hide keitaro playful1
    show keitaro2_swim at right2
    show keitaro2 talking1 at right2
    voice audio.keitaro_v_thinking1
    k "U-Umm… But you’re already sexy even if you don’t try."
    k "I mean… I’m not sure if you’ve noticed but I’ve been staring at your body all day."

    hide natsumi2_swim
    hide natsumi2 thinking1
    show natsumi2_swim_blush1 at left2
    show natsumi2 surprised1 at left2
    voice audio.natsumi_v_annoyed3d
    n "Hngh…!"

    hide keitaro2_swim
    hide keitaro2 talking1
    show keitaro2_swim_blush1 at right2
    show keitaro2 grin1 at right2
    voice audio.keitaro_v_well2
    k "And to be honest, I’ve been thinking of you a lot this way ever since the camp term ended."

    show keitaro2 compassion3 at right2
    k "It’d be really nice to get some quality time with you again…"

    show natsumi2 compassion1 at left2
    voice audio.natsumi_v_keitaro5
    n "Keitaro… I… I kinda have a situation down here…"

    hide keitaro2_swim_blush1
    hide keitaro2 compassion3
    show keitaro_swim_blush1 at right2
    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh1
    k "Hahaha! You dork!"

    show natsumi2 shy2 at left2
    voice audio.natsumi_v_unsure1
    n "Well, it’s your fault for teasing me like that."

    show keitaro wink1 at right2
    voice audio.keitaro_v_rush2
    k "Come on. Let’s go and take care of that somewhere else~"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Natsumi and I left the crowds and found a private spot by the rocks, stripping off our suits as soon as we were sure nobody could see…{/i}"
    k "{i}I laid down on the sand, spreading my legs for Natsumi as he positioned himself on top of me. We were both so ready for this again…{/i}"


    $ foreplay_bg = "beach4"
    $ character = "Keitaro"
    $ char1 = "Keitaro"
    $ char2 = "Natsumi"
    $ label_afterforeplay = "afterforeplay_day50_natsumi"
    $ foreplay_costume_char1 = "naked"
    $ foreplay_costume_char2 = "naked"
    jump foreplay

    label afterforeplay_day50_natsumi:

        hide screen foreplay_options
        hide screen text_screen
        scene cg black with fade
        show screen location
        show screen timeline
        show screen quick_menu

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
        play bgsound sfxloop_wavesnight loop
        play music seagaze loop

        jump day50_natsumi_12

    label day50_aftersx_natsumi:

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (2.0, hard=True)

        scene bg_beach4_sunset with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound birds loop
        play music beachside_night loop
        play bgsound sfxloop_wavesnight loop

        show keitaro_swim at left2
        show keitaro relief4 at left2
        show natsumi_swim at right2
        show natsumi relief1 at right2
        voice audio.keitaro_v_relief4
        k "Whew, that was amazing, Natsumi… "

        show natsumi compassion1 at right2
        voice audio.natsumi_v_agree8d
        n "Yeah, it’s been so long. I really missed doing that with you, Keitaro."
        n "And for some reason doing it on the beach made it feel a little bit hotter for me than it does the other times."

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh2
        k "Haha, I guess, you like doing it more in the water, huh? "

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh3
        n "Yeah, I guess! Hahaha!"

        show keitaro normal1 at left2
        k "..."

        show natsumi normal1 at right2
        n "..."

        show natsumi relief4 at right2
        voice audio.natsumi_v_exhale1b
        n "Haa~ I wish this moment would last forever…"
        n "You and me alone watching the sunset… It’s really romantic."

        show keitaro compassion3 at left2
        voice audio.keitaro_v_agree4a
        k "Yeah, I never want to forget this time."
        $ renpy.pause (1.0, hard=True)

        hide natsumi_swim
        hide natsumi relief4
        show natsumi2_swim at right2
        show natsumi2 thinking1 at right2
        voice audio.natsumi_v_keitaro4
        n "By the way, Keitaro… I was wondering…"

        hide keitaro_swim
        hide keitaro compassion3
        show keitaro2_swim at left2
        show keitaro2 confused2 at left2
        voice audio.keitaro_v_question1
        k "Yes?"

        show natsumi2 thinking2 at right2
        voice audio.natsumi_v_confused2b
        n "…Why didn’t you stop me from turning down the scoutmaster’s offer earlier?"

        hide keitaro2_swim
        hide keitaro2 confused2
        show keitaro_swim at left2
        show keitaro worry2 at left2
        voice audio.keitaro_v_well2
        k "Well… why would I, Natsumi? It was your decision! And I respect why you had to do it."
        k "Seeing you so confident when you declined the position, that just proved how much you‘ve changed."

        show keitaro talking1 at left2
        voice audio.keitaro_v_conjunction2b
        k "You’ve learned how to take things step by step and more importantly, you know your priorities a lot better now."
        k "At this point, I think you finally understand what’s really good for you. "

        hide natsumi2_swim
        hide natsumi2 thinking2
        show natsumi_swim at right2
        show natsumi laugh1 at right2
        voice audio.natsumi_v_ithinkso2
        n "Hehe… I think so too, Keitaro!"

        show natsumi talking2 at right2
        voice audio.natsumi_v_but4
        n "But let me tell you the biggest reason why I didn’t want to be a scoutmaster yet…"

        hide keitaro_swim
        hide keitaro talking1
        show keitaro2_swim at left2
        show keitaro2 confused1 at left2
        voice audio.keitaro_v_confused1
        k "W-What is it?"

        show natsumi serious1 at right2
        hide keitaro2_swim
        hide keitaro2 confused1
        show keitaro_swim_blush1 at left2
        show keitaro compassion1 at left2
        voice audio.natsumi_v_unsure1b
        n "If I became a scoutmaster, that would mean I’ll have less time to spend with you like I usually do."
        n "And I can’t have that. Especially with all the new campers who are definitely going to have a crush on you!"

        show keitaro smile2 at left2
        voice audio.keitaro_v_laugh4
        k "Pffft!"

        show natsumi talking3 at right2
        voice audio.natsumi_v_conjunction5
        n "You know how much you did for me at camp last term, right?! I’m sure there are a few guys who started liking you as more than just a friend."
        n "With three times the people at camp next year, I think I have to start being more careful!"

        hide keitaro_swim_blush1
        hide keitaro smile2
        show keitaro_swim at left2
        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh2
        k "Hahaha! I actually thought you were serious for a second!"

        show keitaro smile1 at left2
        voice audio.keitaro_v_laugh4
        k "You’re such an adorable dork, Natsumi. Please don’t ever change!"

        show natsumi talking1 at right2
        voice audio.natsumi_v_dontworry1
        n "Don’t worry, Keitaro. I won’t. "
        n "Not if this is the Natsumi that can bring out that cute smile on your face."

        show keitaro pout1 at left2
        voice audio.keitaro_v_okay1
        k "Okay, now that was cheesy!"

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh2
        n "Hahaha!"

        show keitaro excited1 at left2
        voice audio.keitaro_v_oh3
        k "Oh! Natsumi, look! They’re setting up the fireworks! "

        show natsumi talking1 at right2
        voice audio.natsumi_v_rush3
        n "Let’s head back to the shore, then! My brother is probably waiting for us now!"
        n "We should get changed too. It’s going to get a lot colder at night."

        show keitaro talking1 at left2
        voice audio.keitaro_v_agree5a
        k "Alright, Natsumi!"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ time_transition_sunset_to_night()

        scene bg_beach_festival_night with fade
        $ location = location_beach
        show screen location
        show screen timeline
        show screen quick_menu
        play music beachside_day loop
        play bgsound sfxloop_wavesnight loop

        show naoto_casual at left
        show naoto talking1 at left
        show natsumi_casual at center
        show natsumi normal1 at center
        show keitaro_casual at right
        show keitaro normal1 at right
        voice audio.naoto_v_surprised1a2
        na "Oh! There you guys are! I was waiting for you two! "

        show natsumi talking1 at center
        voice audio.natsumi_v_greeting1
        n "Ah, we just had to get changed before meeting up with you, big bro! "

        show naoto talking2 at left
        voice audio.naoto_v_conjunction1a
        na "Well, the fireworks are about to start! You guys are right on time!"
        na "So? Did you two have a good time together?"

        show natsumi talking1 at center
        voice audio.natsumi_v_agree4a
        n "We sure did, right Keitaro?"

        show keitaro talking1 at right
        voice audio.keitaro_v_agree2
        k "Y-Yeah…!"

        show naoto talking1 at left
        voice audio.naoto_v_keitaro1
        na "Keitaro, tell me if my brother is being a dork, alright? I’ll give him a little scolding."

        show keitaro compassion1 at right
        voice audio.keitaro_v_compassion10
        k "It’s okay, Naoto. I actually like that about him, haha!"

        hide natsumi_casual
        hide natsumi talking1
        show natsumi2_casual at center
        show natsumi2 thinking1
        voice audio.natsumi_v_thinking2a
        n "I don’t know if I should be happy or embarrassed about that."

        show naoto compassion3 at left
        voice audio.naoto_v_compassion1d1
        na "Aww, look at you two! I’m so jealous! Makes me wanna be in a relationship too!"
        na "Maybe I should try one of those dating apps~"

        play bgsound fireworks loop
        show keitaro excited2 at right
        voice audio.keitaro_v_oh3
        k "Oh! Guys! The fireworks are starting!" with flash

        hide natsumi2_casual
        hide natsumi2 thinking1
        show natsumi_casual at center
        show natsumi amazed1 at center
        voice audio.natsumi_v_impressed1
        n "W-Wow… They’re so beautiful! " with flash

        show naoto surprised2 at left
        voice audio.naoto_v_surprised1a1
        na "Oh, crap! I forgot my camera! Wait, wait! I’ll be right back!"

        hide naoto_casual
        hide naoto surprised2
        with moveoutleft

        show natsumi_casual at left2
        show natsumi normal1 at left2
        show keitaro_casual at right2
        show keitaro laugh2 at right2
        with move

        voice audio.keitaro_v_laugh3
        k "Hehe, he really is your brother, Natsumi."

        show natsumi_casual at left3
        show natsumi compassion1 at left3
        with move

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        hide keitaro_casual
        hide keitaro laugh2
        show keitaro2_casual at right2
        show keitaro2 thinking1 at right2
        voice audio.keitaro_v_thinking5b
        k "…Hmm?"

        show natsumi compassion4 at left3
        voice audio.natsumi_v_keitaro5
        n "I’m really happy we’re together…"

        play music greatest_memories loop
        show cg_fade at truecenter
        show fx_natsumi10 at fx_pos with dissolve

        voice audio.natsumi_v_iloveyou1d
        n "I love you so much, Keitaro…"

        voice audio.keitaro_v_iloveyou2b
        k "I… love you too, Natsumi."

        scene cg white with dissolve
        k "{i}We both sat there watching the fireworks with sparkles in our eyes…{/i}"
        k "{i}That night was the most memorable night I had with Natsumi so far. He and I got closer than ever before… {/i}"

        scene cg black with fade
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.pause (1.0, hard=True)
        k "{i}Through the school year, we always kept in touch. We didn’t let a week pass by without seeing each other…{/i}"
        k "{i}We would go out on dates, visit each other’s places – sometimes we’d even go out just to take pictures and swim together!{/i}"
        k "{i}With so much going on between us, time passed by really quickly! {/i}"
        k "{i}And before I knew it, the school year had ended and it was summertime again!{/i}"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        hide screen location
        hide screen timeline
        hide screen quick_menu
        scene cg black with fade
        $ renpy.pause (3.0, hard=True)

        scene bg_entrance_day with fade
        $ day = timeline_day01
        $ day_num = "Day 01"
        $ location = location_entrance
        show screen location
        show screen timeline
        show screen quick_menu
        play bgsound birds loop
        play music greatest_memories_casual loop
        play bgsound birds loop

        show natsumi_camp at left2
        show natsumi normal1 at left2
        show naoto_camp2 at right2
        show naoto talking1 at right2
        voice audio.naoto_v_lilbro1
        na "Ready for this year’s term, li’l bro?"

        show natsumi talking1 at left2
        voice audio.natsumi_v_agree4a
        n "Of course! Now that you’re a scoutmaster, I can’t wait to see how you’ll be leading all of us!"
        n "You’d better watch your back, Naoto. Because I’ll be watching your every move~!"

        show naoto laugh1 at right2
        voice audio.naoto_v_laugh1c
        na "I almost feel a little intimidated! Hahaha!"

        show natsumi_camp at p5_4
        show natsumi normal1 at p5_4
        show naoto_camp2 at p5_5
        show naoto normal1 at p5_5
        with move

        show keitaro_camp_camera at p5_1
        show keitaro talking1 at p5_1
        with dissolve

        voice audio.keitaro_v_guys1b
        k "Hey, guys! I’m here!"

        show natsumi_camp at center
        show natsumi talking1 at center
        show naoto_camp2 at right
        show naoto normal1 at right
        show keitaro_camp_camera at left
        show keitaro normal1 at left
        with move

        voice audio.natsumi_v_keitaro1a
        n "There you are, Keitaro!"

        show keitaro talking1 at left
        voice audio.keitaro_v_greeting2
        k "Hello, Natsumi! Naoto!"

        show natsumi laugh1 at center
        voice audio.natsumi_v_laugh2
        n "Haha, let me guess… you woke up late again?"

        hide keitaro_camp_camera
        hide keitaro talking1
        show keitaro2_camp_camera at left
        show keitaro2 talking2 at left
        voice audio.keitaro_v_agree2
        k "Y-Yeah… for some reason my alarm clock didn’t buzz in today…"

        hide natsumi_camp
        hide natsumi laugh1
        show natsumi2_camp at center
        show natsumi2 thinking1 at center
        voice audio.natsumi_v_thinking3a
        n "Or maybe you just slept through it?"

        hide keitaro2_camp_camera
        hide keitaro2 talking2
        show keitaro_camp_camera at left
        show keitaro talking2 at left
        voice audio.keitaro_v_rush3c
        k "Oh, come on, Natsumi. I’m not really used to waking myself up, you know!"

        hide natsumi2_camp
        hide natsumi2 thinking1
        show natsumi_camp at center
        show natsumi talking1 at center
        voice audio.natsumi_v_unsure1d
        n "Well, that’ll change from now on!"

        show natsumi grin1 at center
        voice audio.natsumi_v_dontworry1
        n "Since we’re back at the camp, I’ll be waking you up every morning now!"

        show naoto worry1 at right
        voice audio.naoto_v_but1c
        na "But you’ve started waking up later than usual recently, li’l bro. I even had to lift your lazy butt off the bed!"

        show natsumi panic1 at center
        voice audio.natsumi_v_annoyed4d
        n "H-Hey, Naoto! Don’t embarrass me like that in front of Keitaro!"

        show naoto_camp2 at center
        show naoto playful1 at center
        show natsumi_camp at right
        show natsumi panic1 at right
        with move

        voice audio.naoto_v_keitaro7
        na "*whispering* You know, Natsumi got a haircut yesterday and kept asking me nonstop if he looked good enough for you – he must’ve been really excited to impress you, huh?"

        show naoto_camp2 at right
        show naoto laugh1 at right
        show natsumi_camp at center
        show natsumi panic1 at center
        with move

        hide natsumi_camp
        hide natsumi panic1
        show natsumi2_camp at center
        show natsumi2 annoyed2 at center
        voice audio.natsumi_v_shh1a
        n "D-Don’t you have to be inside by now, Naoto? You can’t be late on your first day as a scoutmaster!"

        show naoto talking4 at right
        voice audio.naoto_v_surprised1a2
        na "Oh, you’re right, Natsumi! "

        show naoto talking1 at right
        voice audio.naoto_v_goodbye1a
        na "I’ll go ahead, guys! See you inside!"

        hide naoto_camp2
        hide naoto talking1
        with dissolve

        show keitaro_camp_camera at left2
        show keitaro normal1 at left2
        show natsumi2_camp at right2
        show natsumi2 sigh1 at right2
        with move

        voice audio.natsumi_v_sigh3
        n "*sigh* Sorry about that, Keitaro. I guess some things between brothers just never change."

        hide natsumi2_camp
        hide natsumi2 sigh2
        show natsumi_camp at right2
        show natsumi compassion1 at right2
        voice audio.natsumi_v_conjunction1
        n "Anyway! I really miss seeing you in your camp uniform! "

        show keitaro talking1 at left2
        voice audio.keitaro_v_agree2
        k "Me too, Natsumi! It’s really been a while, huh?"

        show natsumi talking1 at right2
        voice audio.natsumi_v_surprised4e
        n "Yeah! And I see you brought your camera too!"

        show keitaro laugh1 at left2
        voice audio.keitaro_v_laugh2
        k "Of course! I’m gonna make sure I take twice the number of pictures this summer!"

        show natsumi laugh1 at right2
        voice audio.natsumi_v_laugh2
        n "Things are definitely gonna shake up a little more because of all the new improvements and people we’ll meet this term."

        show keitaro grin1 at left2
        voice audio.keitaro_v_conjunction1b
        k "And the fact that we’re going in as a couple will be interesting for sure too~"

        show natsumi_camp at p4_2
        show natsumi normal1 at p4_2
        show keitaro_camp_camera at p4_1
        show keitaro normal1 at p4_1
        with move

        show yuuto_casual at p4_3
        show yuuto normal1 at p4_3
        show avan_casual at p4_4
        show avan normal1 at p4_4
        with dissolve


        yt "Hey!"



        ha "Hello, there! It’s been a while!"

        show keitaro talking1 at p4_1
        voice audio.keitaro_v_greeting1
        k "Oh, hello!"

        show keitaro thinking2 at p4_1
        voice audio.keitaro_v_thinking5a
        k "Hmmm... You guys look so familiar…"



        yt "How could you forget us?!? We’re like your best friends? Well not really… but I pretend we are…"




        yt "I am Dr. Shiba and this is Mr. Splish Splash. But you can call us Yuuto and Avan!"

        show natsumi surprised1 at p4_2
        voice audio.natsumi_v_surprised1
        n "Oh, now I remember you guys! Keitaro, we met them during our fundraising activity at the cyber café!"

        show keitaro talking1 at p4_1
        voice audio.keitaro_v_agree2
        k "Ah, right! I’m so glad you guys decided to join this summer!"



        ha "Haha well, right after you guys told us about Camp Buddy, we were really intrigued."



        ha "I've never tried attending summer camps before, but Yuuto here just kept bugging me to enroll here with him."



        yt "Oh, come on! Once you found out you could get out of your bathtub and into a real pool, you were basically signed up."



        yt "Besides... I’ve been waiting to play with my new Shiba floatie forever. It’s adorable!"



        ha "Don’t give them the wrong idea, Yuuto. They might think you actually came here just for that."



        ha "Although, I have to admit the swimming pool here was the one thing that really got my attention. "



        ha "Public pools can get so crowded during summertime, so it’d be really cool if I could practice my swimming in peace. "



        yt "Avan! They’re gonna fall asleep if you keep talking about swimming. Remember what happened last time…? The old guy at the farmer's market…"



        ha "H-Hey…! You were pretty much the same way when you heard about their volleyball court."



        yt "Well it’ll be nice to have someone actually hit the ball back to me… You’re never any fun!"



        ha "*sigh* Please don’t mind him."



        yt "When do we get those fun costumes? If everyone one at camp wears the same thing, I can do whatever I want, and no one will know it’s me!"

        show natsumi talking4 at p4_2
        voice audio.natsumi_v_surprised2
        n "Oh, the uniforms will be distributed after the first assembly when everyone’s formally welcomed."

        show keitaro talking2 at p4_1
        voice audio.keitaro_v_agree1
        k "Yeah, I remember them giving those to us on the first day too! "



        yt "That’s so cool! Do you think it would be weird if we get there a year early? Then we will be first to meet all the new campers! I hear there’s tons!"



        ha "You’re such a weirdo sometimes… "



        yt "To the lockers!"

        hide yuuto_casual
        hide yuuto normal1
        with moveoutleft



        ha "H-Hey, Yuuto! I thought we were gonna go to the pool first! "



        ha "Please excuse me, you two! I’ll see you guys inside!"

        hide avan_casual
        hide avan normal1
        with moveoutleft

        show natsumi_camp at left2
        show natsumi excited1 at left2
        show keitaro_camp_camera at right2
        show keitaro excited1 at right2
        with move

        voice audio.natsumi_v_keitaro1
        n "Did you hear that, Keitaro? There are hundreds of new recruits!"

        voice audio.keitaro_v_amazed4
        k "Y-Yeah, I can’t believe it!"

        show natsumi laugh3 at left2
        voice audio.natsumi_v_excited1
        n "Our friends must already be waiting for us inside too! "

        show keitaro excited1 at right2
        voice audio.keitaro_v_agree3
        k "I know! I can’t wait to see everyone again!"

        show natsumi grin1 at left2
        voice audio.natsumi_v_comeon3
        n "Let’s go together!!! "

        hide keitaro excited1
        hide natsumi talking1
        hide natsumi_camp
        hide keitaro_camp_camera
        hide screen location
        hide screen timeline
        hide screen quick_menu

        show cg natsumi11 with dissolve

        $ renpy.music.stop(channel='music', fadeout = 5.0)
        voice audio.keitaro_vs27_line1
        k "It’s time for a new adventure in Camp Buddy!!!"

        window hide

        show cg natsumi11:
            yalign 1.0 xalign 0.5
            linear 10 yalign 0.0

        $ renpy.music.stop(channel='music', fadeout = 9.0)
        $ renpy.pause(9, hard=True)
        scene cg white with dissolve
        $ renpy.pause(5, hard=True)

        $ persistent.routes_completed.append("natsumi")
        $ renpy.save_persistent()

        scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
