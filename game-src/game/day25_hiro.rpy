label day25_hiro:
    $ day = timeline_day25
    $ day_num = "Day 25"
    $ time = timeline_timeday
    $ location = location_cabin
    scene bg_cabin_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop
    play music outdoors loop
    play bgsound birds loop

    show hiro_camp at center
    show hiro talking2 at center
    voice audio.hiro_v_keitaro4
    hi "Rise and shine, Keitaro."

    show hiro_camp at left2
    show hiro talking2 at left2
    with move

    show keitaro2_sleep at right2
    show keitaro2 tired3 at right2
    with dissolve

    voice audio.keitaro_v_mnn1b
    k "Mnnn… It’s so early. What time is it?"

    voice audio.hiro_v_conjunction2a
    hi "Well, I woke up extra early to help Bro-Aiden set up a cookie stall outside!"
    hi "We just finished, so I wanted to fetch you before we started selling the cookies."

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at right2
    show keitaro panic1 at right2
    voice audio.keitaro_v_panic1
    k "Whaaa! You’ve been working without me?! Why didn’t you wake me up earlier?!"

    hide hiro_camp
    hide hiro talking2
    show hiro2_camp at left2
    show hiro2 laugh1 at left2
    voice audio.hiro_v_laugh1
    hi "Ehehe, you seemed so tired from yesterday’s fun that I thought I’d let you sleep a little longer."
    hi "And besides, I was just carrying cookies outside. I can handle that solo no problem!"

    show hiro2 talking2 at left2
    voice audio.hiro_v_conjunction1
    hi "But anyway! You should get dressed; Bro-Aiden is waiting for us outside!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_agree5a
    k "A-Ah! Right! I’ll be really quick!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_campsiteday with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro talking1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show aiden2_camp at right
    show aiden2 normal1 at right
    voice audio.keitaro_v_greeting1
    k "Good morning, Sir Aiden! "

    show aiden2 talking1 at right
    voice audio.aiden_v_greeting2
    a "There’s our sleepyhead! "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left
    show keitaro2 sad2 at left
    voice audio.keitaro_v_apology1
    k "I’m sorry I was so late!"

    show aiden2 talking3 at right
    voice audio.aiden_v_response2
    a "No problem, Keitaro. Hiro and I got the first part covered. Besides, my little chef here insisted that we let you sleep in a little bit. He really cares about you, huh?"

    show aiden2 talking2 at right
    voice audio.aiden_v_conjunction1b
    a "Anyway! Now that you’re here, Keitaro, don’t forget to be nice and perky for our customers today!"

    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left
    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh, by the way, Sir Aiden. I noticed you never came back to the kitchen yesterday. What happened?"

    show aiden2 talking2 at right
    voice audio.aiden_v_apology2
    a "O-Oh, right! I’m really sorry about that!! I ended up leaving you boys with all the remaining work and cleanup!"

    voice audio.aiden_v_sigh1
    a "Once I finished the window, I decided to take a short break on the scoutmaster’s couch, and before I knew it I had fallen asleep."

    hide keitaro_camp
    hide keitaro talking2
    show keitaro2_camp at left
    show keitaro2 worry3 at left
    voice audio.keitaro_v_aww1
    k "Aww, it sounds like you needed some rest too, sir."

    show aiden2 thinking5 at right
    voice audio.aiden_v_thinking3a
    a "Apparently! When I came back to the kitchen you two had already left for the day, and I felt so bad, so I just had to build this stall for us overnight!"

    show cg_fade at truecenter
    show fx_hiro7 at fx_pos with Dissolve(0.25)

    voice audio.keitaro_v_amazed1
    k "Oh, wow! You built this overnight?!"

    voice audio.hiro_v_impressed2
    hi "It looks so cool, bro!"

    voice audio.aiden_v_gratitude2
    a "Haha, thanks boys! I just used some of the spare wood in the shed and threw something together!"

    voice audio.aiden_v_excited1
    a "I figured it’d be better to sell the cookies from a stand so we have somewhere to safely stock them!"

    hide cg_fade
    hide fx_hiro7
    with dissolve

    show hiro talking2 at center
    voice audio.hiro_v_amazed1
    hi "Bro is such a dependable guy! He has so many different skills!"

    show aiden2 compassion2 at right
    voice audio.aiden_v_touch1a
    a "Aww, you two are too nice. Now come on, we need to get this outside so people will know what we’re selling!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop
    play bgsound birds loop

    show keitaro_camp at left
    show keitaro normal1 at left
    show hiro_camp at center
    show hiro normal1 at center
    show aiden2_camp at right
    show aiden2 talking1 at right
    voice audio.aiden_v_agree3d
    a "Alright, this should be a good place to start! You boys just follow my lead."

    show cg_blur at truecenter
    show fx_hirofr1 at fx_pos with Dissolve(0.25)

    voice audio.aiden_v_atyourservice2
    a "We are officially open for business!"

    voice audio.hiro_v_excited3
    hi "Oh, boy! I really hope we get as many customers as Scoutmaster Yoshi and Yoichi did!"

    voice audio.keitaro_v_oh3
    k "Ah! Here comes a lady now!"

    hide fx_hirofr1
    show fx_hirofr2 at fx_pos
    voice audio.aiden_v_greeting2
    a "Step right up and try our amazing Buddy Cookies! Twelve unique flavors all in all! Feast your eyes on these delectable treats that will truly make your taste buds crave for more!"

    ol "Oh, I didn’t know your camp had started selling cookies. Aren’t you the place where that infamous incident happened last year?"

    voice audio.aiden_v_surprised2b
    a "Do you mean the 'famous' Camp Buddy? The one and only camp standing strong among the rest!"
    a "Just like these Buddy Cookies! Unique and guaranteed to be better than any cookie you’ve ever tasted!"

    ol "You're quite the talker, aren’t you?"

    voice audio.aiden_v_agree1a
    a "Of course! Would you like to try some free samples?"

    ol "Well, I guess it wouldn’t hurt to try one..."

    hide fx_hirofr2
    show fx_hirofr3 at fx_pos
    ol "Oh my~ These are excellent!"

    voice audio.aiden_v_gottawork1
    a "We take care to put extra love into each and every bite, all for your pleasure~"
    ol "Ohoho, did you bake all these yourself?"

    voice audio.aiden_v_conjunction2a
    a "I can’t take all the credit. I had some of our amazing scouts here to help me!"
    ol "Well, I do love me a man who can cook! Do you come with the cookies?"

    voice audio.aiden_v_thinking3a
    a "Nope, but you'll be able to feel the presence and love of our chefs with a box of our Buddy Cookies. They will always taste freshly baked from the oven and served by yours truly."
    ol "Hihihi! Then I’ll take a box!"

    voice audio.aiden_v_amazed2
    a "Awesome! That'll be ten bucks! "
    ol "Ten bucks? Isn’t that a tad expensive…?"

    voice audio.aiden_v_conjunction5a
    a "We’re actually having an exclusive offer, today only. "

    voice audio.aiden_v_excited2
    a "Each cookie is normally two bucks each, but we’re selling them as a dozen for just ten bucks! It’s a huge discount, don’t you think?"

    hide fx_hirofr3
    show fx_hirofr4 at fx_pos
    ol "Hmm… If you put it that way, I suppose it’s a great deal!"

    voice audio.aiden_v_surprised2b
    a "Oh, absolutely! And you know what? Since you’re such a fine young lady, how about I throw in an extra cookie for each box you purchase?"
    ol "Oooh~ Young lady, eh? I’ll take two boxes then. My kids will love these."

    voice audio.aiden_v_sad1
    a "Aww, just two? How about one more for you? A hardworking mother such as yourself deserves a little treat every once in a while~"
    ol "Oh, you~ Okay! I’ll take three boxes then!"

    voice audio.aiden_v_amazed2
    a "Awesome! Three cookie boxes for our beautiful customer over here~ And here are the extra cookies just like I promised~ *wink*"

    voice audio.aiden_v_gratitude1
    a "Pleasure doing business with you, ma’am!"

    hide cg_blur
    hide fx_hirofr4
    with dissolve

    show keitaro amazed2 at left
    voice audio.keitaro_v_amazed1
    k "Woooow, Sir Aiden is a natural! We didn’t have to say a word!"

    show hiro laugh1 at center
    voice audio.hiro_v_laugh2
    hi "Hehe, I think that old lady was into you, bro."

    hide aiden2_camp
    hide aiden2 talking1
    show aiden_camp at right
    show aiden confident2 at right
    voice audio.aiden_v_thinking3a
    a "You just gotta woo the customer, boys. Make sure that they feel special and welcome, and they’ll be happy to buy from you no matter what you’re trying to sell them!"
    a "I learned that back during my high school days~"

    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh4
    k "I guess you really can do everything, sir. With you leading us, I bet we’ll sell out of cookies in no time!"

    hide aiden_camp
    hide aiden confident2
    show aiden2_camp at right
    show aiden2 confident3 at right
    voice audio.aiden_v_scheming2
    a "Oh, no no! I’m not going to do all the selling! This is a group effort, after all. "
    a "I want the two of you to sell a few boxes as well!"

    show keitaro panic2 at left
    voice audio.keitaro_v_question4
    k "W-What?! I don’t think I can sell cookies anywhere near as well as you, Sir Aiden…"

    show aiden2 laugh1 at right
    voice audio.aiden_v_laugh2
    a "Haha, just relax and talk to them naturally, little bro! Look! Here come two potential buyers now!"

    show cg_blur at truecenter
    show fx_hirofr5 at fx_pos with Dissolve(0.25)

    voice audio.aiden_v_encourage3
    a "Go get ‘em, Keitaro!"

    voice audio.keitaro_v_panic2
    k "Waaahhh…."

    bl "Are you selling some food? Me and my friend are starving! We just got back from baseball practice!"

    voice audio.keitaro_v_aah2
    k "H-Hello... W-Would you like s-some Body Quickies… err… I mean… Buddy Cookies?"

    bl "What?"

    voice audio.keitaro_v_aah2
    k "C-Cookies! Do you want some cookies?!"

    voice audio.hiro_v_aiden1
    hi "B-Bro-Aiden, Keitaro is shaking like a leaf... maybe you should take over and help him out?"

    voice audio.aiden_v_disagree2
    a "Nah! He can handle this! He’s just getting into the swing of it!"

    bl "Is this guy alright? He looks like he's seen a ghost."
    rh "I dunno… Maybe we should go grab some ice cream instead?"

    voice audio.keitaro_v_wait2
    k "W-Wait! Don’t go! H-Here, take a free sample!"

    rh "Oh boy! Free?"

    voice audio.keitaro_v_agree2
    k "Yes! Please take whichever one you like!"
    k "..."

    rh "Okay! I’ll take this one… this one… and that box!"

    voice audio.keitaro_v_aah1
    k "Ahh! P-Please don’t take all of them! It's just supposed to be a sample!"
    rh "What? I thought you said it was all free…?"

    voice audio.keitaro_v_well1
    k "W-Well, the sample is, but…"
    rh "Then it's not free, is it?"

    voice audio.keitaro_v_thinking4c
    k "Huhuhu!"

    hide fx_hirofr5
    show fx_hirofr6 at fx_pos
    bl "Ohh, this is super yummy! You gotta try this, dude!"
    rh "Wow, you’re right! I don’t think I’ve ever had cookies so good!"

    voice audio.keitaro_v_doubt1
    k "R-Really? They’re only ten bucks! P-Please buy a box!"
    rh "Waah... Ten bucks? I don’t have that kind of money right now…"
    rh "Aww~ I really wanted to eat these cookies…"
    bl "I’ll buy them for you!"
    bl "We'll take one please."

    voice audio.keitaro_v_gratitude1
    k "Here you go! Thank you for your patronage!"

    hide cg_blur
    hide fx_hirofr6
    with dissolve

    hide aiden2_camp
    hide aiden2 laugh1
    show aiden_camp at right
    show aiden compassion4 at right
    voice audio.aiden_v_scheming2
    a "See? I told you Keitaro could do it!"

    hide hiro_camp
    hide hiro laugh1
    show hiro2_camp at center
    show hiro2 confused1 at center
    voice audio.hiro_v_conjunction2c
    hi "It kinda looked like he’d given up halfway through, though…"
    hi "I guess we’re just lucky that second guy wanted the cookies so bad."

    hide aiden_camp
    hide aiden compassion4
    show aiden2_camp at right
    show aiden2 laugh2 at right
    voice audio.aiden_v_laugh2
    a "Hehe! So how was your first customer, Keitaro?"

    hide keitaro_camp
    hide keitaro panic2
    show keitaro2_camp at left
    show keitaro2 tired1 at left
    voice audio.keitaro_v_thinking4a
    k "Huhuhu…. Sir Aiden, why did you have to shove me out there?"
    k "I almost gave away all of our samples!"

    hide aiden2_camp
    hide aiden2 laugh2
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_compassion2a
    a "It’s all part of learning the business, dude! Practice, and you’ll get better!"

    hide hiro2_camp
    hide hiro2 confused1
    show hiro_camp at center
    show hiro confident3 at center
    voice audio.hiro_v_surprised1a
    hi "Oh, can I try next?! I wanna see if I can sell some!"

    hide keitaro2_camp
    hide keitaro2 tired1
    show keitaro_camp at left
    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh4
    k "Hiro is so much more eager to sell than I am…"

    show aiden laugh1 at right
    voice audio.aiden_v_laugh2
    a "Haha, you’re up next, little chef! Knock ‘em out of the park!"

    show cg_blur at truecenter
    show fx_hirofr7 at fx_pos with Dissolve(0.25)

    voice audio.aiden_v_satisfied2
    a "Oho, looks like we have a whole group of customers this time!"

    voice audio.keitaro_v_panic3
    k "Waahhh… there’s so many! Can you handle them all, Hiro?!"

    voice audio.hiro_v_confident2
    hi "Just watch and learn, Keitaro! I’ll get them all to buy a box!"

    hide fx_hirofr7
    show fx_hirofr8 at fx_pos
    hi "Hey, guys! We’ve got some really cool cookies for sale here! Crunchy goodness in twelve amazing flavors!"

    hb "Ohhhh, they’re selling cookies! I love cookies~"
    cb "Come on, Jirou. We just ate five minutes ago…"
    nb "But we didn’t have dessert, Avan! You can’t just forget about sweets, you know."
    fb "Hngh… Remember what happened last time some random dude offered me food?"
    ji "But these cookies do look really good, Yuuto! I wanna try them all!"

    voice audio.hiro_v_surprised1a
    hi "Oh, we have some free samples here! Why don’t you try some?"

    hide fx_hirofr8
    show fx_hirofr9 at fx_pos
    ji "Yummmm! These are so good!"
    co "These are the best cookies I’ve ever had! Can we buy a box please?!"
    ha "*sigh* I guess there really is no stopping you two… Fine, but just one box, alright?"
    yt "W-Wait… wasn’t there some funky stuff about this place in the news last year?"
    ha "Camp Buddy? Yeah that does sound familiar… "
    ji "A camp? That sounds like fun!"

    voice audio.hiro_v_agree1
    hi "Oh, it is! There are lots of different, exciting activities all summer long! In fact, I actually learned how to bake these cookies from one of our camp scoutmasters!"
    yt "Wah! What did you put in these… poison, laxatives? Or is this just the news from last year getting to me…"

    voice audio.hiro_v_nah2
    hi "That was the old Camp Buddy – we’re the new and improved camp. I promise!"
    hi "I’ve had fun every minute since I joined!"

    co "He does look really happy! And these cookies are really good, so they must be having fun learning a lot over there!"
    ji "I wanna learn to cook too! Maybe we should join!"
    ha "Hmmm… I don’t know…"
    ji "Come on. We don’t have anything to do this summer! Besides, our previous club didn’t end on the best terms either…"
    co "Eh? You were in a previous club?"
    ha "Ahaha, you can ignore Jirou! It’s nothing…"
    yt "Hmm… You guys have a volleyball court?! I can play all summer!"

    voice audio.hiro_v_agree4c
    hi "Of course! We learn all kinds of stuff here! You name it! We have it!"
    hi "And if you’re interested in joining, Camp Buddy is always taking in new scouts! We’ll gladly welcome you all as a part of our family any time!"

    ha "Do you have some sort of brochure we can look at?"

    voice audio.hiro_v_agree2f
    hi "Sure we do! They were also made by our scouts in one of our activities! I’m sure you’ll find there’s something for everyone there."

    hide fx_hirofr9
    show fx_hirofr10 at fx_pos
    ha "W-Wow… You do have all sorts of activities here!"
    co "Now, I kind of want to join too!"
    ha "Me too! I’m sure there are plenty of people who want to join a camp like this!"

    voice audio.hiro_v_thinking1
    hi "Actually, it’s been difficult gathering new recruits lately… The media blew last year’s incident way out of proportion, and it really damaged the camp’s reputation…"
    hi "It’s pretty sad, actually… The real Camp Buddy is full of fun and adventure. Nothing at all like they’ve been saying in the news."

    voice audio.hiro_v_laugh2
    hi "Everyone here is like a big family, and we accept everyone no matter what! I’m just one of the scouts trying his best to show the world that Camp Buddy is great!"
    hi "That’s why I’m selling these cookies – I really want to help the camp stay open so that new, eager scouts can learn just like I did!"

    ji "Aww, you guys! We should help them out!"
    ji "Let’s buy all their cookies!"
    yt "Wah, okay! Can I pay you in back rubs? That’s basically money."
    yt "Okay, maybe it’s not… but please just lemme have cookies!"
    co "Awww, then let’s at least buy a box each! We all think they’re super good anyway!"
    ha "*sigh* There really is no arguing with you three… We’ll take four boxes, please."

    voice audio.hiro_v_happy1
    hi "Awesome! You guys are doing a great thing! Our camp would love to have great people like you join~"

    ji "I’ll be sure to come and see what it’s like, Mr. Raccoon Guy! Thanks so much for all the info!"

    voice audio.hiro_v_response1
    hi "You’re welcome! I’ll look forward to seeing you all soon~"

    hide cg_blur
    hide fx_hirofr10
    with dissolve

    show aiden surprised1 at right
    voice audio.aiden_v_impressed2
    a "Wooow, you sold four boxes all at once? Way to go, little chef!"

    show keitaro laugh1 at left
    voice audio.keitaro_v_laugh4
    k "And he may have gotten some new campers too! They seemed really interested in joining Camp Buddy."

    show hiro smile2 at center
    voice audio.hiro_v_laugh2
    hi "Hehe, like you said bro, you just gotta woo the customer!"

    hide aiden_camp
    hide aiden surprised1
    show aiden2_camp at right
    show aiden2 talking2 at right
    voice audio.aiden_v_happy1
    a "Yeah, I saw how you used that pity technique of yours. It’s no wonder Keitaro can never resist those puppy eyes of yours!"

    hide keitaro_camp
    hide keitaro laugh1
    show keitaro2_camp at left
    show keitaro2 shy4 at left
    voice audio.keitaro_v_annoyed1
    k "H-Hey!"

    hide aiden2_camp
    hide aiden2 talking2
    show aiden_camp at right
    show aiden talking1 at right
    voice audio.aiden_v_conjunction1b
    a "Anyway, we’re doing great today! If we keep this up, we’ll sell out in no time!"
    a "I’ve got a good feeling about this."

    show hiro confident2 at center
    voice audio.hiro_v_confident2
    hi "As long as Keitaro’s here, I’ll keep selling as hard as I can!"

    hide keitaro2_camp
    hide keitaro2 shy4
    show keitaro_camp at left
    show keitaro talking1 at left
    voice audio.keitaro_v_agree4c
    k "Me too! Let’s keep working hard!"

    show aiden talking3 at right
    voice audio.aiden_v_agree3c
    a "Alright boys, good to hear that you’re fired up, 'cause we’re just getting started~"
    a "It’s gonna be a long week!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)


    $ persistent.sx_unlocked.append("Fundraiser Montage")
    play music greatest_memories_electric loop
    scene montage_bg with fade
    show fx_montage1h with Dissolve(0.25)
    voice audio.keitaro_vsh10_line1
    k "{i}Just like Sir Aiden said, we got busier than ever over the next days!{/i}"
    voice audio.keitaro_vsh10_line2
    k "{i}Before I knew what was happening, our booth was flocked with customers.{/i}"
    voice audio.keitaro_vsh10_line3
    k "{i}We sold box after box, and whenever we closed down the booth we went straight back to making more cookies!{/i}"
    voice audio.keitaro_vsh10_line4
    k "{i}It got so busy that we couldn’t even take turns selling anymore – all of us were selling at once!{/i}"

    show fx_montage2h with Dissolve(0.25)
    voice audio.keitaro_vsh10_line5
    k "{i}Of course we weren’t the only ones busy during the week!{/i}"
    voice audio.keitaro_vsh10_line6
    k "{i}Yoichi and Scoutmaster Yoshi helped us sell cookies and handed out posters door to door!{/i}"

    show fx_montage3h with Dissolve(0.25)
    voice audio.keitaro_vsh10_line7
    k "{i}Apparently, Yoichi had a lot of trouble talking to strangers, which made Scoutmaster Yoshi’s job difficult.{/i}"
    voice audio.keitaro_vsh10_line8
    k "{i}But he eventually got the hang of it, and their door to door campaign was a success too!{/i}"

    show fx_montage4hy with Dissolve(0.25)
    voice audio.keitaro_vsh10_line9
    k "{i}Hunter’s group managed to finish making all of their posters, and then went around town hanging them up for everyone to see!{/i}"
    voice audio.keitaro_vsh10_line10
    k "{i}There were businesses all over that let them put up the advertisements - I’m pretty sure the whole town will get a chance to see them!{/i}"

    show fx_montage5hy with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11a
    k "{i}Poor Hunter was so tired after everything, though… Eduard really pushed him to make sure everything turned out perfect!{/i}"

    show fx_montage6 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11b
    k "{i}Oh! We also got to watch the virtual tour Natsumi, Seto and Lee were making!{/i}"
    voice audio.keitaro_vsh10_line12
    k "{i}They posted it online, for all of Seto’s followers to see!{/i}"

    show fx_montage7 with Dissolve(0.25)
    voice audio.keitaro_vsh10_line13
    k "{i}The video actually turned out to be hilarious… It wasn’t what I was expecting at all!{/i}"
    voice audio.keitaro_vsh10_line14
    k "{i}I couldn’t believe how popular Seto was online – because of his influence, the video went viral and was shared everywhere!{/i}"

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

    jump day30_hiro
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
