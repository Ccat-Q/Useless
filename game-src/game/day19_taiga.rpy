label day19_taiga:
    $ day = timeline_day19
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop
    play bgsound birds loop

    show yoshinori_camp at center
    show yoshinori talking1 at center
    voice audio.yoshinori_v_goodmorning1a
    yo "Wake up, scouts! It’s time for an activity!"

    show yoshinori_camp at p5_1
    show yoshinori normal1 at p5_1
    with move

    show keitaro2_sleep at p5_2
    show keitaro2 tired1 at p5_2
    show taiga3_sleep at p5_3
    show taiga tired1 at p5_3
    show eduard_sleep at p5_4
    show eduard normal3 at p5_4
    show lee_sleep at p5_5
    show lee tired1 at p5_5
    with dissolve

    voice audio.keitaro_v_greeting5d
    k "Mnnn… Good morning, sir…"

    show taiga confused1 at p5_3
    voice audio.taiga2_v_confused1a
    t "We’re having another activity today?"

    show yoshinori laugh1 at p5_1
    voice audio.yoshinori_v_agree2a
    yo "Of course! We’ve been on such a roll lately, we decided it would be best to keep everyone engaged!"
    yo "After all, it’s not a summer camp without activities! Haha!"

    show eduard sigh1 at p5_4
    voice audio.eduard_v_sigh2
    e "*sigh* I just hope it’s not something that involves going out… I’ve had enough sun the past few days…"

    show yoshinori confident1 at p5_1
    voice audio.yoshinori_v_happy1
    yo "Don’t worry, today’s activity is indoor themed, but I’ll let Yuri explain the details so I don’t spoil her fun!"

    hide taiga3_sleep
    hide taiga confused1
    show taiga2_sleep at p5_3
    show taiga2 thinking2 at p5_3
    voice audio.taiga2_v_thinking2a
    t "Hmm… so it’s a Yuri-themed event huh…?"

    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_rush2
    yo "Now, you boys hurry and get ready! We’ll assemble in the mess hall in fifteen minutes!"

    hide keitaro2_sleep
    hide keitaro2 tired4
    show keitaro_sleep at p5_2
    show keitaro talking1 at p5_2
    voice audio.keitaro_v_yessir1a
    k "Yes, sir! We’ll be there!"

    show yoshinori surprised1 at p5_1
    voice audio.yoshinori_v_surprised4a
    yo "Oh, and before I go, Aiden told me to give you this, Keitaro!"

    show yoshinori_camp at p5_2
    show yoshinori surprised1 at p5_2
    with move

    show yoshinori_camp at p5_1
    show yoshinori normal1 at p5_1
    with move

    show keitaro surprised1 at p5_2
    voice audio.keitaro_v_surprised1b
    k "Wah, my camera! It’s fixed already?"

    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_agree3a
    yo "Yep! Aiden was able to repair it with just a few of the parts he had around here!"

    show taiga2 compassion2 at p5_3
    voice audio.taiga2_v_impressed3b
    t "Whew… I’m really glad he could fix it."

    show keitaro excited2 at p5_2
    voice audio.keitaro_v_gratitude1
    k "And it was so fast too! Thank you, Scoutmaster Yoshi!"

    show yoshinori talking2 at p5_1
    voice audio.yoshinori_v_response1
    yo "A-Ah, it’s the least I could do since it was my fault it got broken in the first place… "
    yo "And you shouldn't thank me! Taiga retrieved it, while Aiden fixed it!"

    show keitaro laugh1 at p5_2
    voice audio.keitaro_v_laugh6
    k "Haha, I’ll be sure to tell Sir Aiden then, sir!"

    show yoshinori talking1 at p5_1
    voice audio.yoshinori_v_conjunction7b
    yo "Great! Anyway, I’m going to go and wake the other cabins up – I’ll see you boys soon!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show keitaro_sleep at p4_1
    show keitaro normal1 at p4_1
    show taiga2_sleep at p4_2
    show taiga2 compassion2 at p4_2
    show eduard_sleep at p4_3
    show eduard talking1 at p4_3
    show lee_sleep at p4_4
    show lee normal1 at p4_4
    with move

    voice audio.eduard_v_celebrate10a
    e "Finally, an indoor activity! My nails could use a break from all that nature~"

    show lee talking1 at p4_4
    voice audio.lee_v_agree1c
    l "Indeed! I was beginning to tire of perspiring every day in the wretched heat. An activity inside will be a welcome change."

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at p4_1
    show keitaro2 thinking1 at p4_1
    voice audio.keitaro_v_thinking5a
    k "I wonder what it is though? It’s not very often Ms. Yuri leads our activities."

    hide taiga2_sleep
    hide taiga2 compassion2
    show taiga3_sleep at p4_2
    show taiga talking6 at p4_2
    voice audio.taiga_v_conjunction2a
    t "Well, knowing her, it’s probably something to satisfy her… interests. Remember the ‘knowledge test?’"

    show keitaro2 laugh1 at p4_1
    voice audio.keitaro_v_laugh4
    k "Ehehe, that’s a good point…"

    show eduard talking2 at p4_3
    voice audio.eduard_v_conjunction2a
    e "Anyway, I’ll go ahead and start preparing. I still have to fix my hair—it’s a little unfabulous, and we can’t have that!"

    show lee talking3 at p4_4
    voice audio.lee_v_conjunction2b
    l "I’ll join you, Eduard. I find the chemical composition of the hair conditioner you lent me to be very satisfying, and I wish to apply it on myself again."

    show eduard talking2 at p4_3
    voice audio.eduard_v_agree3a
    e "Yeah, yeah."

    hide eduard_sleep
    hide eduard talking2
    hide lee_sleep
    hide lee talking3
    with dissolve

    show keitaro2_sleep at left2
    show keitaro2 normal1 at left2
    show taiga3_sleep at right2
    show taiga normal1 at right2
    with move

    hide keitaro2_sleep
    hide keitaro2 normal1
    show keitaro_sleep at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_taiga1
    k "Oh, Taiga. It seems like you and Scoutmaster Yoshi are back to normal now, huh?"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah… I was worried he wouldn’t forgive me so easily, but I’m really grateful that he did…"

    show keitaro compassion3 at left2
    voice audio.keitaro_v_aww1
    k "Aww, I bet Scoutmaster Yoshi was just as nervous. But I’m glad you guys were able to work things out~"

    hide taiga3_sleep
    hide taiga talking5
    show taiga2_sleep at right2
    show taiga2 worry1 at right2
    voice audio.taiga_v_conjunction4a2
    t "I am a little bit nervous though… If we’re doing a group activity later, then I bet everyone else will be around…"
    t "Including your friends… "

    show keitaro awkward2 at left2
    voice audio.keitaro_v_oh4
    k "Oh…"

    show taiga2 sad1 at right2
    voice audio.taiga2_v_thinking1d
    t "You know they always think I’m up to no good. Just having them see me around you already gets on their nerves… It’s definitely gonna be awkward for the first little while… "

    $ shuffle_menu()
    $ working = False
    menu:
        t "You know they always think I’m up to no good. Just having them see me around you already gets on their nerves… It’s definitely gonna be awkward for the first little while… {fast}"
        "I'll convince them for you!":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot -= 1
            show keitaro grin1 at left2
            voice audio.keitaro_v_dontworry1
            k "Don’t worry, Taiga! I’ll convince them that you’re different!"
            k "I’m sure they’ll listen to me after all!"

            hide taiga2_sleep
            hide taiga2 sad1
            show taiga3_sleep at right2
            show taiga talking2 at right2
            voice audio.taiga2_v_gratitude1a2
            t "Thanks, Keitaro, but… I can't let you do everything for me."
            t "You’ve already done enough for me, so I want to do my part to show them how I’ve started to change."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5a
            k "Alright, Taiga. I understand! I’ll be here to support you either way!"
        "I know you're scared.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop -= 1
            show keitaro sad1 at left2
            voice audio.keitaro_v_thinking1
            k "I-I know facing them is kinda scary... I can come with you if you want, though."

            hide taiga2_sleep
            hide taiga2 sad1
            show taiga3_sleep at right2
            show taiga talking2 at right2
            voice audio.taiga2_v_gratitude1a2
            t "Thanks, Keitaro, but… I can't let you do everything for me."
            t "You’ve already done enough for me, so I want to do my part to show them how I’ve started to change."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree5a
            k "Alright, Taiga. I understand! I’ll be here to support you either way!"
        "I know my friends pretty well.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro talking2 at left2
            voice audio.keitaro_v_conjunction2c
            k "I know my friends pretty well. They'll hear you out at least."

            hide taiga2_sleep
            hide taiga2 sad1
            show taiga3_sleep at right2
            show taiga compassion2 at right2
            voice audio.taiga2_v_gratitude2a1
            t "Thanks, Keitaro."
        "You can do it.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_taiga2
            k "You can do it, Taiga! It's been going well so far with everyone else you've talked to."
            k "Before you know it, everyone at camp will be friends with you!"

            hide taiga2_sleep
            hide taiga2 sad1
            show taiga3_sleep at right2
            show taiga compassion2 at right2
            voice audio.taiga2_v_gratitude2a1
            t "Thanks, Keitaro."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction1a
    k "Anyway, why don’t we get changed? We don’t wanna keep Eduard and Lee waiting!"

    show taiga laugh1 at right2
    voice audio.taiga2_v_laugh1a
    t "Haha, trust me, with those two, we’ll be done way before them."

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show aiden_camp at left
    show aiden normal1 at left
    show yoshinori_camp at center
    show yoshinori talking1 at center
    show yuri_camp at right
    show yuri normal1 at right
    voice audio.yoshinori_v_goodmorning1c2
    yo "Good morning, everyone! I’m glad to see you all look well rested after our hike back yesterday!"

    show yoshinori talking3 at center
    voice audio.Yoshinori_v_conjunction1b
    yo "As I mentioned already, since we’ve been spending so much time outdoors the last few days, we thought we would let everyone enjoy a nice, relaxing indoor activity!"
    yo "This activity will be hosted by Scoutmaster Yuri, so I’ll let her explain it!"

    show yuri talking1 at right
    voice audio.yuri_v_gratitude4a1
    yu "Thank you, Yoshi~ Here at Camp Buddy, we only get to spend our time together during the summer, so we miss out on all the other holidays throughout the year."
    yu "But I thought to myself, why should these holidays only be celebrated on their specific days? We can celebrate them here too, if we want!"

    show yuri excited1 at right
    voice audio.yuri_v_excited3
    yu "So, for today’s activity, we’ll be engaging in a Valentine’s Day-inspired activity by baking cookies for a special someone!"
    yu "Aiden and I will help you make and decorate them, and then it’s up to you to determine who you want to receive it! "

    show yuri talking3 at right
    voice audio.yuri_v_conjunction5d1
    yu "You all might be wondering what the purpose of this activity is, and the answer is simple! "
    yu "I want to see who’s the most compatible for when I’m writing my fanfic-"

    hide yoshinori_camp
    hide yoshinori talking3
    show yoshinori2_camp at center
    show yoshinori2 angry2 at center
    show yoshinori_anger at center
    voice audio.yoshinori_v_yuri5b
    yo "Y-Yuri! N-No!"

    hide yoshinori_anger
    show yoshinori2 panic1 at center
    voice audio.yoshinori_v_panic2a
    yo "A-Ah, what she meant was to further express the appreciation you have for your fellow campers!"
    yo "It will mean a great deal to the person you decide to bake for, because you’ll have designed and made the cookie with them in mind! "

    hide yoshinori2_camp
    hide yoshinori2 panic1
    show yoshinori_camp at center
    show yoshinori talking3 at center
    voice audio.yoshinori_v_conjunction8a
    yo "Also, culinary arts are part of the curriculum, so this is the perfect time to tackle it!"

    show aiden confident2 at left
    voice audio.aiden_v_confident1
    a "I’ll be standing by to help you guys out with whatever you need! I’ve got all kinds of frostings and sprinkles ready for you, so get creative!"

    show yoshinori talking1 at center
    voice audio.yoshinori_v_conjunction6a
    yo "You all have the whole day to bake as many cookies for as many recipients as you want, so take your time and enjoy this activity!"

    show yuri talking1 at right
    voice audio.yuri_v_celebrate1
    yu "And don’t forget to give your cookie to that special someone personally when you’re done! Make sure to say something nice to them too~"
    yu "After all, a cookie tastes sweeter with a compliment on top!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoshinori talking1 at center
    voice audio.yoshinori_v_goodbye3a
    yo "That will be all! You may get started!"

    hide aiden_camp
    hide aiden confident2
    hide yoshinori_camp
    hide yoshinori talking1
    hide yuri_camp
    hide yuri talking1
    with dissolve

    play music warm_touch loop
    show hunter_camp at p8_1a
    show hunter normal1 at p8_1a
    show yoichi2_camp at p8_2a
    show yoichi2 thinking2 at p8_2a
    show hiro_camp at p8_3a
    show hiro excited1 at p8_3a
    show natsumi_camp at p8_4a
    show natsumi normal1 at p8_4a
    show keitaro_camp_camera at p8_5a
    show keitaro normal1 at p8_5a
    show taiga2_camp at p8_6a
    show taiga2 awkward1 at p8_6a
    show eduard_camp at p8_7a
    show eduard normal1 at p8_7a
    show lee_camp at p8_8a
    show lee normal1 at p8_8a
    with dissolve

    voice audio.hiro_v_celebrate2
    hi "Oooh! A baking activity! Now we’re talking!"

    show natsumi laugh1 at p8_4a
    voice audio.natsumi_v_laugh2
    n "Haha, looks like you’re in your element, Hiro."

    show hiro talking2 at p8_3a
    voice audio.hiro_v_agree1
    hi "You got that right~! And I already know who I’m giving my cookie to!"

    show yoichi2 talking5 at p8_2a
    voice audio.yoichi_v_conjunction1e
    yi "Well, you better make a lot because one cookie won’t be enough for me."

    show hiro angry2 at p8_3a
    voice audio.hiro_v_panic3
    hi "What?! I was talking about giving them to Keitaro, you stupid Wolfboy!"

    show natsumi talking2 at p8_4a
    voice audio.natsumi_v_unsure1d
    n "I kinda want to try a cookie you make too, Hiro. You’re the most talented cook among us after all."

    show hunter talking4 at p8_1a
    voice audio.hunter_v_agree4c1
    hu "Me too…"

    show hiro talking2 at p8_3a
    voice audio.hiro_v_doubt2
    hi "You guys really think so…? Well I guess I can cook one for each of you…"

    hide yoichi2_camp
    hide yoichi2 talking5
    show yoichi_camp at p8_2a
    show yoichi talking2 at p8_2a
    voice audio.yoichi_v_hiro1
    yi "Make that five for me. Got that, Torch-head?!"

    show hiro angry3 at p8_3a
    voice audio.hiro_v_ugh2
    hi "Ughh… I shouldn’t have opened my mouth."

    show hunter confused3 at p8_1a
    voice audio.hunter_v_hiro7a
    hu "What kind of cookie are you guys planning to make, by the way?"

    show natsumi talking1 at p8_4a
    voice audio.natsumi_v_idea1
    n "I was planning on making an oatmeal raisin cookie! It’s the healthy choice, plus it’s not going to be too sugary."

    hide yoichi_camp
    hide yoichi talking2
    show yoichi2_camp at p8_2a
    show yoichi2 annoyed1 at p8_2a
    voice audio.yoichi_v_annoyed5b1
    yi "Geez, I hope I’m not Mr. Perfect’s ‘special person.’"

    show natsumi grin1 at p8_4a
    voice audio.natsumi_v_confident1
    n "But I was planning on giving it to you, Yoichi! I promise it’ll be delicious! "

    show hunter talking2 at p8_1a
    voice audio.hunter_v_natsumi3
    hu "I-I wouldn’t mind having a cookie from you, Natsumi."

    show natsumi compassion1 at p8_4a
    voice audio.natsumi_v_aww1
    n "Aww, that’s sweet of you, Hunter! I’ll be happy to make you one!"
    n "I did receive my baking badge, and it was for making oatmeal raisin cookies before too!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p8_2a
    show yoichi playful3 at p8_2a
    voice audio.yoichi_v_agree9a1
    yi "Yeah, because the judges were old farts."

    show natsumi confused1 at p8_4a
    voice audio.natsumi_v_unsure1b
    n "W-Well, what would you have baked?"

    hide yoichi_camp
    hide yoichi playful3
    show yoichi2_camp at p8_2a
    show yoichi2 confused3 at p8_2a
    voice audio.yoichi_v_unsure2
    yi "Do I look like I know how to bake, Mr. Perfect?"

    show hiro confused1 at p8_3a
    voice audio.hiro_v_thinking1
    hi "I might go for something classic and make a chocolate chip one!"

    show hunter amazed1 at p8_1a
    voice audio.hunter_v_wow1
    hu "Wah… That sound yummy too… "
    hu "I’ve read lots of different recipe books, and there is a fruit-flavored one I’ve always wanted to try."

    show hiro talking2 at p8_3a
    voice audio.hiro_v_keitaro7
    hi "How about you, Keitaro? What do you plan to make?"

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at p8_5a
    show keitaro2 talking2 at p8_5a
    voice audio.keitaro_v_well1
    k "Oh, me? I don’t know much about baking… Maybe something simple would be good!"
    k "But I’ll be taking a picture of everyone’s cookies after for sure~!"

    show hiro surprised1 at p8_3a
    voice audio.hiro_v_surprised1a
    hi "Wah! I just realized you have your camera back!"

    hide keitaro2_camp_camera
    hide keitaro2 talking2
    show keitaro_camp_camera at p8_5a
    show keitaro talking1 at p8_5a
    voice audio.keitaro_v_agree2
    k "Yeah! I just got it this morning! Sir Aiden did a great job fixing it!"

    show natsumi laugh1 at p8_4a
    voice audio.natsumi_v_laugh1
    n "Hahaha! There’s really nothing Sir Aiden can’t do!"

    show hunter laugh1 at p8_1a
    voice audio.hunter_v_laugh3
    hu "Now I’m kinda excited to make mine look good! It’s like working on a piece of art!"

    show yoichi2 annoyed2 at p8_2a
    voice audio.yoichi_v_annoyed5a2
    yi "Blech, if you’re gonna use paint on your cookies, then don’t give me any, Twinkerbell!"

    show hiro angry2 at p8_3a
    voice audio.hiro_v_insult1
    hi "Stupid Wolfboy, cooking is art too! Weren’t you listening when the scoutmasters told us to design it?"

    show keitaro laugh3 at p8_5a
    voice audio.keitaro_v_laugh6
    k "Haha, I’m just glad everyone seems to be excited about today’s activity!"

    show hiro talking2 at p8_3a
    voice audio.hiro_v_conjunction2a
    hi "Well, I sure am, especially for your cookie, Keitaro! Whatever you’re baking, I’m sure I’m gonna love it!"

    show yoichi2 confused3 at p8_2a
    voice audio.yoichi_v_confused1
    yi "What makes you think he’s gonna give one to you, dumbass?"

    show hiro angry1 at p8_3a
    voice audio.hiro_v_hey1
    hi "I know so! Keitaro is-"

    hide yoichi2_camp
    hide yoichi2 confused3
    show yoichi_camp at p8_2a
    show yoichi nyeh1 at p8_2a
    voice audio.yoichi_v_nyeh1a1
    yi "\"-iS mY bEsTfrieND.\" Yeah, yeah, you said that like a thousand times already!"

    show natsumi talking1 at p8_4a
    voice audio.natsumi_v_conjunction1
    n "Haha, anyway, I guess we should get started~ "

    show hiro confused1 at p8_3a
    voice audio.hiro_v_thinking1
    hi "Maybe we can all stay at one station? One fits all of us and I can help you guys if you’re having trouble!"

    show hunter talking4 at p8_1a
    voice audio.hunter_v_laugh1
    hu "It’s so fun to have Hiro around for a cooking activity. It’s like having a mini Sir Aiden to help us out."

    show yoichi laugh1 at p8_2a
    voice audio.yoichi_v_happy1
    yi "Just poke me if you need a taste tester."

    show natsumi talking2 at p8_4a
    voice audio.natsumi_v_keitaro1a
    n "Feel free to join us, Keitaro! "

    hide hunter_camp
    hide hunter talking4
    hide yoichi_camp
    hide yoichi laugh1
    hide hiro_camp
    hide hiro confused1
    hide natsumi_camp
    hide natsumi talking2
    with dissolve

    show keitaro_camp_camera at p4_1
    show keitaro normal1 at p4_1
    show taiga2_camp at p4_2
    show taiga2 awkward1 at p4_2
    show eduard_camp at p4_3
    show eduard annoyed1 at p4_3
    show lee_camp at p4_4
    show lee normal1 at p4_4
    with move

    voice audio.eduard_v_annoyed5b
    e "Ugh! Thanks for the invite! Hmph!"
    e "Guess we’ll just work on our own then. I happen to have this GREAT idea for an edible, sequin-covered cookie! Come on, Lee, you can help!"

    show lee talking2 at p4_4
    voice audio.lee_v_amazed2
    l "I can make the base! Cooking is essentially a branch of chemistry too."

    hide eduard_camp
    hide eduard annoyed1
    hide lee_camp
    hide lee talking2
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro normal1 at left2
    show taiga2_camp at right2
    show taiga2 awkward1 at right2
    with move

    hide taiga2_camp
    hide taiga2 awkward1
    show taiga3_camp at right2
    show taiga talking6 at right2
    voice audio.taiga_v_heh6
    t "Heh… Looks like everyone’s really excited, huh? "

    hide keitaro_camp_camera
    hide keitaro normal1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_agree4b
    k "Ah, yeah…! I got a little carried away talking with my friends, though."

    show taiga relief2 at right2
    voice audio.taiga2_v_laugh1b
    t "Haha, that’s okay. I already expected them to ignore me."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_apology2
    k "I-I’m sorry about that…"

    show taiga compassion2 at right2
    voice audio.taiga2_v_compassion2b
    t "Don’t worry, I get it. I know they’re trying to avoid fighting with me again."
    t "I always end up either lashing out or walking away whenever I talk with them, so it makes sense."

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_taiga6
    k "Taiga…"

    show taiga talking5 at right2
    voice audio.taiga2_v_compassion3c
    t "Hey, it’s alright! There's no way they'd change how they see me without any reason!"
    t "Which is why I had an idea for today’s activity!"

    hide keitaro2_camp_camera
    hide keitaro2 worry3
    show keitaro_camp_camera at left2
    show keitaro confused1 at left2
    voice audio.keitaro_v_oh7
    k "Oh? What is it?"

    show taiga talking4 at right2
    voice audio.taiga2_v_conjunction3a
    t "I was actually planning to make a cookie for all of the campers I wanna make up to this summer. Yoshi said we could make as many as we want after all."

    $ shuffle_menu()
    $ working = False
    menu:
        t "I was actually planning to make a cookie for all of the campers I wanna make up to this summer. Yoshi said we could make as many as we want after all.{fast}"
        "That's a really thoughtful idea.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "Wow! That’s a really thoughtful idea, Taiga!"

            show taiga talking5 at right2
            voice audio.taiga2_v_impressed2a
            t "I’m glad you think so. "
            t "I thought that maybe it would be a good way to start a conversation with them."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! I agree with you!"
        "I'm sure they'd appreciate that.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro talking1 at left2
            voice audio.keitaro_v_compliment1
            k "I’m sure they’d appreciate that, Taiga!"

            show taiga talking2 at right2
            voice audio.taiga2_v_agree3c
            t "I sure hope so."
            t "I thought that maybe it would be a good way to start a conversation with them."

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! I agree with you!"
        "Kinda like a peace offering?":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot -=1
            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh…! Kinda like a peace offering?"

            hide taiga3_camp
            hide taiga talking4
            show taiga2_camp at right2
            show taiga2 thinking4 at right2
            voice audio.taiga2_v_thinking1d
            t "Hmm… Not really. I’m not expecting much out of it."
            t "I just thought that it would be a good excuse to start a conversation with them."

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree4a
            k "But I support it either way!"
        "Sounds like a bribe.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop -= 1
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "I dunno… Sounds like you’re bribing them with gifts."

            show taiga surprised1 at right2
            voice audio.taiga_v_surprised4c
            t "Ack…! You think so?"
            t "I just thought that it would be a good excuse to start a conversation with them."

            show keitaro talking2 at left2
            voice audio.keitaro_v_agree4a
            k "But I support it either way!"

    hide taiga3_camp
    hide taiga talking2
    hide taiga surprised1
    hide taiga talking5
    show taiga2_camp at right2
    show taiga2 thinking5 at right2
    voice audio.taiga2_v_thinking1c
    t "Although… I have one problem…"
    t "I haven’t really tried baking a cookie before…"

    show taiga2 worry1 at right2
    voice audio.taiga2_v_conjunction1c
    t "In fact, I know I’m pretty bad at cooking in general… "

    hide taiga2_camp
    hide taiga2 worry1
    show taiga3_camp at right2
    show taiga shy1 at right2
    voice audio.taiga2_v_request2b
    t "S-So I was thinking… If you’re not that busy… Maybe uhh…"

    show keitaro excited1 at left2
    voice audio.keitaro_v_excited4a
    k "Hahaha, I’d love to do the activity with you, Taiga!"

    show taiga amazed at right2
    voice audio.taiga2_v_doubt1b
    t "G-Gah…! Really?"

    show keitaro excited2 at left2
    voice audio.keitaro_v_agree4c
    k "Yeah! Though I’m not that good at baking either… but I’m sure we can follow the recipe or even ask for a scoutmaster’s help if we get stuck!"

    show taiga talking5 at right2
    voice audio.taiga2_v_gratitude1a1
    t "T-Thanks, Keitaro! "

    show keitaro smile1 at left2
    voice audio.keitaro_v_response1
    k "It’s my pleasure, Taiga!"

    show taiga excited1 at right2
    voice audio.taiga2_v_rush2c
    t "Let’s get started then!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}Taiga was suddenly very excited for the activity… I didn’t expect him to go this far out of the way for my friends.{/i}"
    k "{i}Either way, it’s a good start to making up with them!{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Once we got into the kitchen, Sir Aiden gave us both aprons and guided us on what we needed to do to start baking!{/i}"
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_kitchen_day with fade
    $ location = location_kitchen
    show screen location
    show screen timeline
    show screen quick_menu
    play music greatest_memories_casual loop

    show keitaro_apron at left2
    show keitaro talking1 at left2
    show taiga2_apron at right2
    show taiga2 normal2 at right2
    voice audio.keitaro_v_agree5e
    k "Okay! I think the dough is finally ready!"

    show taiga2 annoyed2 at right2
    voice audio.taiga2_v_annoyed1c
    t "Ugh that took forever… We tried like five different kinds already, and just now got the consistency right…"
    t "Meanwhile, everyone else has already started baking—we’re way behind."

    show keitaro talking2 at left2
    voice audio.keitaro_v_well1
    k "Well, the hard part is done now, so we just need to cut the dough and prepare it for baking!"

    hide taiga2_apron
    hide taiga2 annoyed2
    show taiga3_apron at right2
    show taiga normal3 at right2
    voice audio.taiga2_v_agree1c
    t "Guess you’re right – I’m actually kind of excited for this part, too. "

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Haha, you really like working with your hands, don’t you?"

    show taiga talking4 at right2
    voice audio.taiga2_v_agree3b
    t "Yeah! It’s gonna be more like crafting now."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "Oh, speaking of which, what's your idea for the cookie designs?"

    show taiga thinking2 at right2
    voice audio.taiga2_v_thinking1e
    t "I hope you don’t think this is too much work, but…. I was thinking of making a custom design for each one."

    show keitaro talking1 at left2
    voice audio.keitaro_v_compliment1b
    k "That sounds good! I’m sure they’ll appreciate how personalized you made them!"

    show taiga worry1 at right2
    voice audio.taiga_v_conjunction2c
    t "W-Well, that’s another thing… Other than Eduard and Lee, I don’t really know much about your friends…"
    t "It would be nice if I could base them off the stuff they like or what they’re interested in."

    show keitaro excited1 at left2
    voice audio.keitaro_v_oh8
    k "Oh! I can help you with that! I know them pretty well, so I should be able to come up with something for each of them!"

    show taiga talking5 at right2
    voice audio.taiga2_v_impressed1c
    t "Sweet! Thanks, Keitaro – you’ve been a lifesaver today!"

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking3
    k "Did you have any initial ideas for the overall design?"

    show taiga confused1 at right2
    voice audio.taiga2_v_thinking1c
    t "My first idea was to try and make them shaped like their faces, but I know I can’t do that… I don’t have that kind of artistic talent…"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "Hmm… Yeah… That would take a lot of time to cut and decorate too."

    show taiga confused2 at right2
    voice audio.taiga2_v_thinking2b
    t "How about something related to their hobbies? That might be simpler to execute…"

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, that gives me an idea! Instead of making a cookie that represents something they like… how about we base it on their personalities and favorite colors?"
    k "Kinda like the animal badges on their uniforms!"

    show taiga amazed2 at right2
    voice audio.taiga2_v_impressed3c
    t "Hey that’s perfect, Keitaro! We could even have them individually flavored based on their favorites too!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4c
    k "Yeah, that’s a nice touch! I know what flavors they like!"

    show taiga excited3 at right2
    voice audio.taiga2_v_excited1b
    t "Alright! I’m all pumped up now! Let’s get these done, we’ve got a lot to do!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}As I told Taiga about the other campers’ interests, he began eagerly cutting out shapes to mold them into everyone’s favorite animals.{/i}"
    k "{i}Taiga was really motivated to work on this… I’ve never seen him look so determined and happy before!{/i}"
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    play sound ovending

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside_fast loop

    show yoshinori_camp at left2
    show yoshinori smile1 at left2
    show yuri_camp at right2
    show yuri normal1 at right2
    voice audio.yoshinori_v_impressed2
    yo "Mmmmm~ It smells delicious in here! Great work, everyone!"
    yo "I believe that everyone has been able to finish baking and decorating their cookies, so we’re ready to move on to the next stage of the activity!"

    show yuri talking1 at right2
    voice audio.yuri_v_agree1b
    yu "That’s right, Yoshi! Now that you’ve baked those cookies, it’s time to give them to the special person you made it for!"
    yu "Make sure to say something sweet when you give it away too~ I wouldn’t mind hearing a few love confessions, hihi~!"

    hide yuri_camp
    hide yuri talking1
    hide yoshinori_camp
    hide yoshinori smile2
    with dissolve

    show keitaro_camp_camera at left2
    show keitaro smile1 at left2
    show taiga2_camp at right2
    show taiga2 worry3 at right2
    with dissolve

    voice audio.taiga2_v_relief2a
    t "*gulp* I-I guess it’s time to give these out then?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4c
    k "Hehe, yep! They turned out really cute too!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh4
    k "I’m sure everyone will love them!"

    hide taiga2_camp
    hide taiga2 worry3
    show taiga3_camp at right2
    show taiga compassion1 at right2
    voice audio.taiga_v_gratitude2a
    t "T-Thanks, Keitaro. Wish me luck. I’ll start with Eduard and Lee."

    show keitaro talking1 at left2
    voice audio.keitaro_v_happy2
    k "You can do it, Taiga!"

    show cg_blur at truecenter
    show fx taiga8_1 at fx_pos with dissolve
    k "{i}(Taiga headed over to Eduard and Lee, who were just finishing exchanging cookies…){/i}"
    k "{i}(He handed the two of them their own custom-made cookies: a glitter-covered flamingo for Eduard and a snake with glasses for Lee.){/i}"
    k "{i}(The two were touched that Taiga made something for them, and Taiga told them both how much he appreciated their friendship, and he would keep working to be nicer to them from now on.){/i}"
    k "{i}(Lee stuttered about how happy he was to receive something from Taiga, while Eduard even blew him a kiss!){/i}"

    show fx taiga8_2 at fx_pos with Dissolve(0.25)
    k "{i}(The two of them hadn’t missed the chance to make Taiga a cookie as well, expressing how much they appreciate him!){/i}"
    k "{i}(Taiga happily took the cookies from them, motivated and relieved that his first giveaways had gone so well!){/i}"

    show fx taiga8_3 at fx_pos with Dissolve(0.25)
    k "{i}(After handing out his first cookies, Taiga decided to approach Seto and Felix next.){/i}"
    k "{i}(Just like Eduard and Lee, they had just finished giving each other a cookie. They seemed a little embarrassed and surprised when Taiga came over.){/i}"
    k "{i}(At first, they were suspicious of Taiga’s motives, thinking that he was trying to do something sneaky, but then Taiga explained that he wanted to start over with them.){/i}"
    k "{i}(Seeing Seto easily forgive Taiga made Felix do the same, although he admitted they hadn’t made a cookie for him.){/i}"
    k "{i}(Taiga said that they didn’t need to, and that he was just excited to become friends with them!){/i}"

    show fx taiga8_4 at fx_pos with Dissolve(0.25)
    k "{i}(Feeling confident since his first half of cookies had went so well, Taiga was ready to go and try and speak with my friends…){/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_messhall_day_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music warm_touch loop

    show yoichi2_camp at p4_1
    show yoichi2 normal2 at p4_1
    show hiro_camp at p4_2
    show hiro angry3 at p4_2
    show natsumi_camp at p4_3
    show natsumi surprised1 at p4_3
    show hunter_camp at p4_4
    show hunter worry2 at p4_4
    voice audio.hiro_v_rage2
    hi "What the hell, Wolfboy?! That was supposed to be for Keitaro! Why the hell did you eat it?!"

    show yoichi2 annoyed3 at p4_1
    voice audio.yoichi_v_apology3
    yi "Hmph, it’s not my fault. You’re the one who made them taste good, dummy."

    show hiro angry1 at p4_2
    voice audio.hiro_v_panic3
    hi "You already had three!"

    hide yoichi2_camp
    hide yoichi2 annoyed1
    show yoichi_camp at p4_1
    show yoichi talking1 at p4_1
    voice audio.yoichi_v_conjunction1e
    yi "And I asked for five. So, where’s the rest?"

    show natsumi sigh1 at p4_3
    voice audio.natsumi_v_sigh4
    n "I can’t believe these two have been arguing nonstop for the past hour…"

    show hunter sigh1 at p4_4
    voice audio.hunter_v_sigh1
    hu "Sometimes their energy surprises me… and they don’t run out of things to say."

    show yoichi_camp at p6_3
    show yoichi normal1 at p6_3
    show hiro_camp at p6_4
    show hiro normal1 at p6_4
    show natsumi_camp at p6_5
    show natsumi normal1 at p6_5
    show hunter_camp at p6_6
    show hunter normal1 at p6_6
    with move

    show taiga3_camp at p6_1
    show taiga normal3 at p6_1
    show keitaro_camp_camera at p6_2
    show keitaro talking1 at p6_2
    with dissolve

    voice audio.keitaro_v_guys1d
    k "Hey, guys!"

    show hiro talking2 at p6_4
    voice audio.hiro_v_keitaro1
    hi "Oh, Keitaro! Perfect timing!"

    show hiro_camp at p6_3
    show hiro talking2 at p6_3
    show yoichi_camp at p6_4
    show yoichi angry1 at p6_4
    with move

    voice audio.yoichi_v_hey2
    yi "H-Hey! Watch it, Torch-head!"

    show hiro grin1 at p6_3
    voice audio.hiro_v_boastful3b
    hi "Here you go, Keitaro! We made you a box of cookies! All of us made one cookie in there!"

    show natsumi smile1 at p6_5
    voice audio.natsumi_v_laugh4a
    n "We thought it would be fun to package it nicely too!"

    show keitaro compassion3 at p6_2
    voice audio.keitaro_v_aww1
    k "Awww, thanks, you guys! That’s really sweet! "

    show yoichi talking2 at p6_4
    voice audio.yoichi_v_confident3
    yi "Hehe, try that big cookie. I made that one."

    show hiro annoyed2 at p6_3
    voice audio.hiro_v_annoyed1
    hi "Just a little warning, that red topping on it isn’t jam."

    show yoichi confused2 at p6_4
    voice audio.yoichi_v_confused1
    yi "How was I supposed to know that was ketchup?! They all look the same. Plus, it doesn’t taste that bad, it’s just like a sandwich!"

    hide hunter_camp
    hide hunter normal1
    show hunter2_camp at p6_6
    show hunter2 worry2 at p6_6
    voice audio.Hunter_v_sad2
    hu "Hngh… I think my tummy’s turning…"

    show keitaro talking1 at p6_2
    voice audio.keitaro_v_gratitude1
    k "Aww, thank you all so much! You guys are the sweetest!"
    k "They’re all so cute together—I don’t even want to eat them!"

    show hiro laugh2 at p6_3
    voice audio.hiro_v_laugh1
    hi "Haha, you should take a picture before you do! You’ll be able to remember them all that way!"
    hi "Even Wolfboy’s monstrosity."

    show keitaro laugh1 at p6_2
    voice audio.keitaro_v_agree5a
    k "Of course!"

    play sound camerashot
    show keitaro smile2 at p6_2
    voice audio.keitaro_v_laugh4
    k "I’ll have to add this to my album, haha!" with flash

    show keitaro_camp_camera at p6_1
    show keitaro normal1 at p6_1
    show taiga3_camp at p6_2
    show taiga normal1 at p6_2
    with move

    hide taiga3_camp
    hide taiga normal1
    show taiga2_camp at p6_2
    show taiga2 worry1 at p6_2
    voice audio.taiga2_v_thinking1d
    t "Uhh… Guys?"

    show taiga2 worry3 at p6_2
    show hiro annoyed3 at p6_3
    show yoichi confused1 at p6_4
    show natsumi confused1 at p6_5
    show hunter2 confused2 at p6_6
    voice audio.taiga_v_i1
    t "I-I… uh, made you some cookies too! "

    show cg_fade at truecenter
    show fx taiga9 at fx_pos with dissolve
    voice audio.taiga_v_conjunction4a2
    t "Keitaro helped me figure out what you guys would like, and I tried my best to make them into the shapes of your favorite animals!"

    voice audio.taiga_v_yoichi9
    t "We even made them your favorite flavors too! A s'more-flavored wolf cookie for Yoichi…"

    voice audio.taiga_v_hiro8
    t "…A pumpkin-spice raccoon cookie for Hiro…"

    voice audio.taiga_v_natsumi3
    t "…A mint chocolate chip beetle cookie for Natsumi…"

    voice audio.taiga_v_hunter2
    t "…And a lemon-flavored bunny for Hunter!"

    hide cg_fade
    hide fx taiga9
    with dissolve

    hide yoichi_camp
    hide yoichi confused1
    show yoichi2_camp at p6_4
    show yoichi2 angry2 at p6_4
    show hiro angry1 at p6_3
    show natsumi worry2 at p6_5
    show hunter2 worry2 at p6_6
    all "..."

    hide taiga2_camp
    hide taiga2 worry3
    show taiga3_camp at p6_2
    show taiga worry1 at p6_2
    voice audio.taiga2_v_conjunction3a
    t "I-I know we started off on the wrong foot with me being mean to you guys, especially Keitaro…"
    t "So, for that, I wanted to say so-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show keitaro awkward1 at p6_1
    show yoichi2 confused3 at p6_4
    voice audio.yoichi_v_confused1
    yi "You think we were born yesterday or something?"

    show hiro angry3 at p6_3
    voice audio.hiro_v_annoyed2
    hi "We totally can see what you’re trying to do here, Taiga. And it’s not working."

    show natsumi worry3 at p6_5
    voice audio.natsumi_v_scared2
    n "What bothers me is you went so far as to drag Keitaro into this… It’s like you’re using him to get back on our good side…"

    show hunter2 worry1 at p6_6
    voice audio.hunter_v_apology6a6
    hu "I-I'm sorry, but this seems suspicious to me too... Even after everything, it's a little too sudden..."

    show hiro angry1 at p6_3
    voice audio.hiro_v_agree4e
    hi "Yeah! Just because Keitaro’s camera’s fixed now doesn’t change just how much of a jerk you’ve been!"

    show taiga sad3 at p6_2
    voice audio.taiga_v_i3
    t "I-I know that, I just thought-"

    show yoichi2 angry3 at p6_4
    voice audio.yoichi_v_rage3
    yi "Save it, we don’t wanna hear any of your bullshit excuses. So, scram and take your cookies with you. You probably put poison in them anyway…"

    show keitaro worry1 at p6_1
    voice audio.keitaro_v_guys1b
    k "G-Guys…!"

    hide taiga3_camp
    hide taiga sad3
    show taiga2_camp at p6_2
    show taiga2 worry3 at p6_2
    voice audio.taiga2_v_keitaro1d
    t "K-Keitaro, no."

    play music winter_wolf_slow loop
    voice audio.taiga_v_i2
    t "I-I get why you guys think that way… But I finally understand why you all wanted to protect Keitaro so much back then… "
    t "Ever since we started spending time together, I saw how much he looks out for everyone, even someone like me."
    t "Making these cookies with him, I've seen just how much he got to know all of you, even in just a week..."

    show taiga2 sad2 at p6_2
    voice audio.taiga2_v_conjunction2c
    t "He made me realize that it might not be too late for me to change my ways and learn about you all too…"

    show yoichi2 annoyed3 at p6_4
    show hiro annoyed1 at p6_3
    hide natsumi_camp
    hide natsumi worry3
    show natsumi2_camp at p6_5
    show natsumi2 worry2 at p6_5
    show hunter2 worry2 at p6_6
    all "..."

    show taiga2 sad3 at p6_2
    voice audio.taiga2_v_apology1c
    t "I-I’m sorry. I didn’t mean to ramble about all that… We’re all supposed to have fun with this activity."
    t "I’m glad that I got the chance to make these and give them to all of you!"

    show taiga2 worry3 at p6_2
    voice audio.taiga2_v_determined3b
    t "I know you guys can’t forgive me right away, but I’m not giving up…!"

    show taiga2 compassion5 at p6_2
    voice audio.taiga2_v_goodbye2c
    t "N-Now, I’ll leave you guys alone…!"

    hide taiga2_camp
    hide taiga2 compassion5
    with dissolve

    $ shuffle_menu()
    $ working = False
    menu:
        t "N-Now, I’ll leave you guys alone…!{fast}"
        "Assholes.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop += 1
            show keitaro worry1 at p6_1
            voice audio.keitaro_v_guys1c
            k "You guys don't have to be such jerks to him…"
        "That was a little too far.":
            $ working = True
            $ score_taiga -= 1
            $ score_taigabot +=1
            show keitaro sad2 at p6_1
            voice audio.keitaro_v_guys1c
            k "That was a little too far, guys…"
        "...":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro_camp_camera
            hide keitaro worry1
            show keitaro2_camp_camera at p6_1
            show keitaro2 sad1 at p6_1
            k "..."
        "I'll go check on Taiga.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop +=1
            show keitaro sigh3 at p6_1
            voice audio.keitaro_v_sigh4
            k "I’ll go check on Taiga…"

    hide keitaro_camp_camera
    hide keiatro sigh3
    hide keitaro sad2
    hide keitaro worry1
    hide keitaro2_camp_camera
    hide keitaro2 angry3
    hide keitaro2 sad1
    with dissolve

    show hiro_camp at p4_1
    show hiro pout1 at p4_1
    show yoichi2_camp at p4_2
    show yoichi2 annoyed2 at p4_2
    show natsumi2_camp at p4_3
    show natsumi2 worry2 at p4_3
    show hunter2_camp at p4_4
    show hunter2 worry1 at p4_4
    with move

    hide hiro_camp
    hide hiro pout1
    show hiro2_camp at p4_1
    show hiro2 pout1 at p4_1
    all "..."

    show natsumi2 worry3 at p4_3
    voice audio.natsumi_v_guys1b2
    n "Do you guys think we were too harsh to Taiga just now…?"

    voice audio.yoichi_v_annoyed4
    yi "Tch. That twerp had it coming. Did he seriously think we were gonna accept his bribe then call it even?"

    hide hiro2_camp
    hide hiro2 pout1
    show hiro_camp at p4_1
    show hiro annoyed2 at p4_1
    voice audio.hiro_v_suspicious1
    hi "Yeah! For all we know this is just one of his schemes!"
    hi "He’s probably trying to suck up to the scoutmasters and convince them he’s changed, then he’ll stab us in the back!"

    show hunter2 worry2 at p4_4
    voice audio.hunter_v_unsure2
    hu "But it doesn’t make sense for him to make these cookies for us… He would’ve made them for the scoutmasters instead if he was really trying to impress them…"

    show natsumi2 confused2 at p4_3
    voice audio.natsumi_v_unsure1c
    n "Now that I think about it, Keitaro would’ve stopped him too if that’s what he was really up to, instead of helping him…"

    show yoichi2 angry3 at p4_2
    voice audio.yoichi_v_annoyed5a2
    yi "Or maybe the twerp’s just trying to get Frogboy pissed off at us!"

    hide hiro_camp
    hide hiro annoyed2
    show hiro2_camp at p4_1
    show hiro2 sigh2 at p4_1
    voice audio.hiro_v_thinking3a
    hi "Hmm… Maybe they have a point, Wolfboy… We did see how upset Keitaro was after everything we said."

    show natsumi2 sigh1 at p4_3
    voice audio.natsumi_v_sigh2
    n "W-Well, I have to admit, we got carried away… We almost sounded worse than Taiga when he was a bully…"

    show hunter2 talking3 at p4_4
    voice audio.hunter_v_conjunction4b1
    hu "I didn’t expect to hear all that from him though… For once, he sounded like he meant everything he said…"

    show hunter2 worry2 at p4_4
    show natsumi2 worry2 at p4_3
    show yoichi2 pout1 at p4_2
    show hiro2 pout1 at p4_1
    all "..."

    show hiro2 sigh3 at p4_1
    voice audio.hiro_v_sigh3a
    hi "*sigh* I-I guess we overreacted…"

    show hiro2 sad4 at p4_1
    voice audio.hiro_v_thinking2a
    hi "Maybe we should-"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    yi "*munch* *munch*"

    play music fireside_fast loop
    hide hiro2_camp
    hide hiro2 sad4
    show hiro_camp at p4_1
    show hiro panic1 at p4_1
    voice audio.hiro_v_panic1
    hi "What the hell, Wolfboy?! Are you eating the cookie Taiga made?!"

    hide yoichi2_camp
    hide yoichi2 pout1
    show yoichi_camp at p4_2
    show yoichi annoyed1 at p4_2
    voice audio.yoichi_v_what1
    yi "*muffled* What? It’s pretty good. Not as good as yours, though."

    show hiro angry5 at p4_1
    voice audio.hiro_v_rage1
    hi "You ate the one he made for me too?! And I thought you said it’s poisoned?!"

    show yoichi pout1 at p4_2
    voice audio.yoichi_v_disagree2
    yi "*munch* *munch* Nope, guess not. But this one is worse than the s'mores flavor."

    show hiro angry4 at p4_1
    voice audio.hiro_v_angry3
    hi "Grr, that one was supposed to be mine, you stupid Wolfboy!"

    show natsumi2 tired1 at p4_3
    voice audio.natsumi_v_sigh3
    n "*sigh* There they go again…"

    show hunter2 thinking2 at p4_4
    hu "..."

    voice audio.hunter_v_thinking3
    hu "I’m still thinking about what Taiga said… Do you think he was being genuine?"

    show natsumi2 worry3 at p4_3
    voice audio.natsumi_v_scared1
    n "I’m really not sure… It felt like he was though…"

    show hunter2 worry2 at p4_4
    voice audio.hunter_v_conjunction4a1
    hu "We let Keitaro stay with Taiga, trusting his plans to change him… but now that it seemed to be working, we’re being stubborn about it…"

    show hunter2 sigh2 at p4_4
    voice audio.hunter_v_sigh5a1
    hu "I can’t shake the feeling that we might be wrong this time…"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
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
    play music red_tiger_slow loop
    play bgsound birds loop

    show taiga3_camp at right2
    show taiga thinking2 at right2
    show keitaro_camp_camera at left
    show keitaro worry3 at left
    voice audio.keitaro_v_taiga2
    k "T-Taiga…!"

    show keitaro_camp_camera at left2
    show keitaro worry3 at left2
    with move

    hide keitaro_camp_camera
    hide keitaro worry1
    show keitaro2_camp_camera at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_apology1
    k "I-I’m sorry for the way my friends acted…! T-They didn’t mean to-"

    show taiga talking4 at right2
    voice audio.taiga2_v_compassion3a
    t "It’s alright, Keitaro. I honestly expected them to react like that."
    t "And I’m just getting some fresh air out here too. It was getting really hot and humid in there, hehe…"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_isee1
    k "O-Oh, I see…"

    show taiga compassion2 at right2
    voice audio.taiga2_v_compassion2b
    t "H-Hey, don’t worry…! I’m not upset about it! And I meant what I told them, too."

    show taiga talking6 at right2
    voice audio.taiga2_v_determined3a
    t "I still wanna prove to them that I’ve changed, but it’s gonna take time… I just have to be patient!"

    voice audio.taiga2_v_determined2b
    t "If I try harder the next time, then maybe I can still get along with everyone this summer!"

    hide keitaro2_camp_camera
    hide keitaro2 sad4
    show keitaro_camp_camera at left2
    show keitaro talking1 at left2
    voice audio.keitaro_v_compliment1b
    k "I’m so glad you think that way, Taiga. "
    k "They really aren’t mean people, so it’ll just take a little time… like you said!"

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction1c
    k "A-Anyway, before the activity is over… I wanted to give you this!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show cg_fade at truecenter
    show fx taiga10 at fx_pos with dissolve

    play music fireside_fast loop
    voice audio.taiga2_v_confused1b
    t "H-Huh?! When did you have the time to make this?!"

    voice audio.keitaro_v_laugh6
    k "Haha, I worked on it while you were so wrapped up decorating the other cookies!"

    voice audio.keitaro_v_conjunction2a
    k "I was worried you’d see me, but I guess I still managed to surprise you!"

    voice audio.taiga2_v_laugh2b
    t "I-Is this supposed to be me? Hahaha! This is hilarious!"

    voice audio.keitaro_v_hey2
    k "H-Hey! I did my best! I’m not very good at art though…"

    voice audio.taiga2_v_gratitude1a2
    t "N-No, it looks great! Thanks, Keitaro."

    hide cg_fade
    hide fx taiga10
    with dissolve

    show taiga compassion1 at right2
    voice audio.taiga_v_dummy10
    t "You really didn’t have to make me one though… Helping me was more than enough, dummy."
    t "But I guess we both had a similar idea."

    show taiga3_camp at left2
    show taiga compassion1 at left2
    with move

    show taiga3_camp at right2
    show taiga talking5 at right2
    with move

    voice audio.taiga2_v_here1b
    t "Here."

    show cg_fade at truecenter
    show fx taiga11 at fx_pos
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! Is this-"

    voice audio.taiga2_v_laugh1c
    t "I-I made you one too…"

    voice audio.keitaro_v_amazed2
    k "Wah! This is so cute, Taiga! You even made a frog one! "

    voice audio.taiga2_v_agree3c
    t "Yeah, I noticed that you liked frog stuff, so I figured I’d try that for your cookie…"

    voice audio.keitaro_v_aww1
    k "Awww~! Thank you so much!"

    hide cg_fade
    hide fx taiga11
    with dissolve

    show taiga talking2 at right2
    voice audio.taiga2_v_conjunction1b
    t "Yours looks better than mine though… I kinda feel bad eating it."

    show keitaro talking2 at left2
    voice audio.keitaro_v_disagree2
    k "No way! Yours look like a professional baker made it! And it must taste better too!"

    show taiga talking4 at right2
    voice audio.taiga_v_dummy8
    t "Psshhh! We both used the same dough, you dummy. You’re just trying to flatter me."

    show taiga talking3 at right2
    voice audio.taiga_v_conjunction2a
    t "A-Anyway, we’ve already said enough cheesy stuff for today, and I’m exhausted… I can only do so much nice stuff at one time."

    show keitaro talking1 at left2
    voice audio.keitaro_v_okay1
    k "Haha! Okay, okay! Since we’re done with the activity, let’s do something else!"

    show taiga talking5 at right2
    voice audio.taiga2_v_agree3b
    t "Oh, yeah, technically we’re done for the day."

    show taiga thinking1 at right2
    voice audio.taiga_v_thinking3b
    t "So, what do you want to do? "

    $ shuffle_menu()
    $ working = False
    menu:
        t "So, what do you want to do? {fast}"
        "Take a walk.":
            $ working = True
            $ sidequest_lee = True
            show keitaro thinking2 at left2
            voice audio.keitaro_v_thinking3
            k "Let’s take a walk around the campgrounds! It’s a beautiful day, after all~"

            show taiga talking4 at right2
            voice audio.taiga2_v_agree2a
            t "Sure, that sounds good to me. "

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush2
            k "Alright! Let’s go!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_campfence_day with fade
            $ location = location_training
            show screen location
            show screen timeline
            show screen quick_menu
            play music red_tiger_casual loop
            play bgsound birds loop

            show keitaro_camp_camera at left2
            show keitaro relief4 at left2
            show taiga3_camp at right2
            show taiga normal2 at right2
            voice audio.keitaro_v_relief5a
            k "Fwah, it’s so nice out here… I’m surprised we haven’t seen anyone else outside on a day like today."

            show taiga thinking1 at right2
            voice audio.taiga2_v_thinking2a
            t "They must all still be busy doing the activity or something."

            voice audio.lee_v_laugh1
            l "Another roll of one! You will be defeated at this rate, noble priest!"

            voice audio.eduard_v_annoyed5a
            e "UGH! This is the stupidest game ever! Why are we still playing?!"

            hide keitaro_camp_camera
            hide keitaro relief4
            show keitaro2_camp_camera at left2
            show keitaro2 confused3 at left2
            voice audio.keitaro_v_surprised6
            k "Huh? Did you hear that?"

            show taiga talking1 at right2
            voice audio.taiga2_v_agree3b
            t "Yeah, it sounded like Eduard and Lee… What are they doing over here?"

            show keitaro2_camp_camera at p6_1
            show keitaro2 normal1 at p6_1
            show taiga3_camp at p6_2
            show taiga normal1 at p6_2
            with move

            show eduard_camp at p6_5
            show eduard annoyed1 at p6_5
            show lee_camp at p6_6
            show lee talking2 at p6_6
            with dissolve

            voice audio.lee_v_eduard11
            l "No, Eduard! You cannot take a round to ‘primp your hair!’ It is inadvisable in this sort of game!"

            show eduard annoyed1 at p6_5
            voice audio.eduard_v_disagree3
            e "I already told you, no way am I looking nasty in any world, fake or not~"

            show keitaro2_camp_camera at p4_1
            show keitaro2 normal1 at p4_1
            show taiga3_camp at p4_2
            show taiga normal1 at p4_2
            show eduard_camp at p4_3
            show eduard annoyed1 at p4_3
            show lee_camp at p4_4
            show lee normal1 at p4_4
            with move

            hide keitaro2_camp_camera
            hide keitaro2 normal1
            show keitaro_camp_camera at p4_1
            show keitaro talking1 at p4_1
            voice audio.keitaro_v_greeting4a
            k "Hey, guys! What are you up to?"

            show lee talking1 at p4_4
            voice audio.lee_v_taiga4
            l "Oh! Taiga and Keitaro, what fortuitous timing! Perhaps you would like to engage in the game Eduard and I are partaking in!"

            show eduard talking3 at p4_3
            voice audio.eduard_v_conjunction1c
            e "Wait, if they’re here, that means I’m off the hook, right? They can be your playmates now!"

            show lee talking2 at p4_4
            voice audio.lee_v_disagree3a
            l "No! It would be one hundred percent more entertaining with more participants! I insist that you all stay and play!"

            show taiga confused2 at p4_2
            voice audio.taiga_v_confused2a
            t "What are you guys even playing, Lee? That’s a lot of dice."

            show eduard talking4 at p4_3
            voice audio.eduard_v_agree6a
            e "I know, right?! It’s way too complicated!! "
            e "And it’s boring—he keeps describing what we’re doing instead of actually showing me!"

            show eduard talking3 at p4_3
            voice audio.eduard_v_conjunction3a
            e "Shouldn’t there be like, pictures of the dragons and stuff?"

            show lee talking2 at p4_4
            voice audio.lee_v_conjunction2a
            l "It requires you to be imaginative!! You must picture the scenario inside your head and construct the world I am describing!"

            show eduard annoyed1 at p4_3
            voice audio.eduard_v_sarcastic1
            e "Like I said, a book."

            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at p4_1
            show keitaro2 thinking1 at p4_1
            voice audio.keitaro_v_thinking3
            k "S-So, what’s this game called?"

            show lee talking1 at p4_4
            voice audio.lee_v_conjunction3a1
            l "It’s Heroes and Hardons! I am currently serving as gamemaster, while Eduard is failing as an adventurer."
            l "If you two would like to join, I have actually already crafted characters for you both based on your personalities!"

            show lee talking2 at p4_4
            voice audio.lee_v_conjunction2b
            l "In fact, I have one for everyone here at camp!"

            show lee_camp at p4_2
            show lee normal1 at p4_2
            with move

            show lee_camp at p4_4
            show lee normal1 at p4_4
            with move

            hide keitaro2_camp_camera
            hide keitaro2 thinking1
            show keitaro_camp_camera at p4_1
            show keitaro amazed1 at p4_1
            voice audio.keitaro_v_amazed2
            k "Oh wow, there are a lot of numbers here… And it looks like I’m an… archer? That sounds cool!"

            hide taiga3_camp
            hide taiga confused2
            show taiga_camp at p4_2
            show taiga annoyed2 at p4_2
            voice audio.taiga_v_lee4
            t "I’m a barbarian… What the hell, Lee? What are you trying to say?"

            show lee talking1 at p4_4
            voice audio.lee_v_agree2a
            l "As I stated, I picked classes based on your personalities! You are both most suited for these roles, while Eduard here is most appropriately a priest!"

            show eduard annoyed1 at p4_3
            voice audio.eduard_v_doubt3
            e "I don’t even know how to take that… Why wasn’t I a prince, or better yet, a queen?"

            show lee talking3 at p4_4
            voice audio.lee_v_disagree4c1
            l "But you are a vital role to your party! You provide them with their healing and well-being!"

            show eduard annoyed2 at p4_3
            voice audio.eduard_v_annoyed4b
            e "Hmph. I would have still been better as something flashier."

            show keitaro thinking2 at p4_1
            voice audio.keitaro_v_thinking5a
            k "So how do we play, Lee?"

            show lee talking2 at p4_4
            voice audio.lee_v_conjunction2b
            l "Well, at the moment, Eduard is currently besieged by a slime monster. Your goal is to defeat it!"

            hide taiga_camp
            hide taiga annoyed2
            show taiga3_camp at p4_2
            show taiga confused2 at p4_2
            voice audio.taiga2_v_thinking2b
            t "So how do we-"

            play music slime_battle
            show cg_fade at truecenter
            show fx taiga_sq_lee1 at fx_pos with dissolve
            voice audio.lee_v_scheming2
            l "THE DARING ADVENTURERS FIND THEIR PATH BLOCKED BY A HORRIBLE SLIME MONSTER! Ever alert, they are prepared to strike back swiftly and deadly!" with vpunch

            voice audio.keitaro_v_thinking3
            k "U-Umm, so what do we do?"

            show fx taiga_sq_lee2 at fx_pos with dissolve
            voice audio.lee_v_conjunction2c
            l "It is your turn to inflict damage upon the monster! Strike quickly and attempt to defeat it!"

            voice audio.keitaro_v_agree5c
            k "O-Okay… So I guess I shoot it with my bow?"

            voice audio.lee_v_amazed2
            l "Excellent choice! Now roll this dice and tell me the result!"

            play sound dice
            voice audio.keitaro_v_letssee1
            k "Let’s see…"

            voice audio.keitaro_v_oh3
            k "I got a 12!"

            show fx taiga_sq_lee3 at fx_pos with flash
            voice audio.lee_v_thinking1
            l "As expected, that is an average roll! You do manage to successfully strike the creature; however, it seems like pointed physical attacks are ineffective to the slime!"
            l "Your damage is not enough to defeat it!"

            voice audio.keitaro_v_but1
            k "B-But I’m an archer... What else could I have done...?"

            voice audio.lee_v_teasing1
            l "You should’ve thought about using Elemental Arrows!"

            voice audio.keitaro_v_denial6
            k "W-Wait, I had those?"

            voice audio.lee_v_agree1c
            l "It's all about imagination here, Keitaro! "
            l "Moving on! It's the enemy's turn!"
            l "The creature strikes back! You suffer 5 damage from its poisonous tentacles!"

            show fx taiga_sq_lee4 at fx_pos with flash
            voice audio.keitaro_v_oh3
            k "Oh... cool!"

            voice audio.keitaro_v_pain1
            k "Oww!!"

            voice audio.taiga2_v_wait1c
            t "W-Wait, why can’t we all just attack it at the same time? If this was real, I wouldn’t let the enemy have a chance to attack me."

            voice audio.keitaro_v_unsure1
            k "I guess it’s part of the fun, Taiga."

            voice audio.lee_v_agree1b
            l "That's right! It's easier to imagine the scenarios in our heads if we take turns! Just like a real video game!"

            voice audio.lee_v_eduard6
            l "NEXT! It is Eduard’s turn! Eduard, choose your action!"

            show fx taiga_sq_lee5 at fx_pos with dissolve
            voice audio.eduard_v_agree3b
            e "Okay, I use my bleach and baking soda to get rid of all that goo!"

            voice audio.lee_v_sigh2
            l "*sigh* I’ve already explained to you, Eduard, there is no such thing in this alternate universe!!"
            l "You are a priest; therefore, your job is to cast holy magic and heal your party!"

            voice audio.eduard_v_annoyed5b
            e "Ughhh fineeeee. I guess I’ll heal Keitaro or whatever."

            play sound dice
            voice audio.lee_v_scared4a
            l "Oh no! You have only managed to roll a 5, which is not enough! Your magic fails you!"

            show fx taiga_sq_lee6 at fx_pos with dissolve
            voice audio.eduard_v_annoyed6b
            e "This is so lameeeeee! Can we just be done already?!"

            voice audio.lee_v_disagree4a3
            l "Not yet! It's Taiga's turn this time!"
            l "Oh brave barbarian, show us your power!"

            show fx taiga_sq_lee7 at fx_pos with dissolve
            voice audio.taiga2_v_agree2a
            t "O-Okay I guess…? I’ll hit it with my axe?"

            play sound dice
            voice audio.lee_v_taigaisthebest2
            l "U-Unbelievable! Taiga has rolled the ever-elusive 20! This is an extremely rare occurrence!"

            voice audio.taiga2_v_doubt1a
            t "I-Is it really that big of a deal?"

            show fx taiga_sq_lee8 at fx_pos with flash
            voice audio.lee_v_agree1c
            l "Indeed! You have scored a critical hit on this monster, slicing it in two and defeating it! Another victory for Taiga!"

            show fx taiga_sq_lee9 at fx_pos with dissolve
            voice audio.eduard_v_impressed2
            e "Way to go, Taiga! You saved us from having to keep playing this game!"

            voice audio.keitaro_v_laugh6
            k "Haha, great work, Taiga! You beat it~"

            voice audio.taiga2_v_guys2b
            t "I-It was just a lucky roll, come on guys…"

            hide cg_fade
            hide fx taiga_sq_lee9
            with dissolve

            show lee talking1 at p4_4
            voice audio.lee_v_rush1
            l "Indeed, but the scene has been set, and there are many adventures still to be had! Come, I have many more for you all to partake in!"

            show eduard annoyed1 at p4_3
            voice audio.eduard_v_annoyed5a
            e "Ughhh more?! I thought we were done!"

            show keitaro laugh1 at p4_1
            voice audio.keitaro_v_laugh6
            k "Haha, I don’t mind playing more~ I’m having fun!"

            show taiga talking5 at p4_2
            voice audio.taiga2_v_agree2b
            t "Sure, we can keep going. I’m curious to try some of these other things on this sheet."

            show lee talking2 at p4_4
            voice audio.lee_v_amazed2
            l "Excellent! Then as your party proceeds…."

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene cg black with fade
            k "{i}We kept playing Lee’s game with him for the rest of the afternoon, learning the rules and having fun the whole time.{/i}"
            k "{i}Lee seemed so happy to have us all playing with him, and he was grateful that we were willing to try his hobbies.{/i}"
            k "{i}Eventually, the sun started to set, and we had to pack up his game to play some other time…{/i}"
        "Take a nap.":
            $ working = True
            $ sidequest_eduard = True
            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at left2
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking3
            k "How about we take a nap? All that baking made me kinda sleepy~"

            show taiga talking4 at right2
            voice audio.taiga2_v_agree3c
            t "Yeah, lying down actually sounds nice… "

            hide keitaro2_camp_camera
            hide keitaro2 thinking2
            show keitaro_camp_camera at left2
            show keitaro talking1 at left2
            voice audio.keitaro_v_rush2
            k "Alright! Let’s go!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_cabin_taiga_day with fade
            $ location = location_cabin
            show screen location
            show screen timeline
            show screen quick_menu
            play music red_tiger_casual loop
            play bgsound birds loop

            show keitaro_camp_camera at left2
            show keitaro relief4 at left2
            show taiga3_camp at right2
            show taiga normal1 at right2
            voice audio.keitaro_v_relief5a
            k "Fwah, the bed looks so nice and cozy~ I can’t wait to lie down!"

            hide taiga3_camp
            hide taiga normal1
            show taiga2_camp at right2
            show taiga2 compassion2 at right2
            voice audio.taiga2_v_agree3b
            t "Me too… A-And you know…"

            show keitaro smile1 at left2
            voice audio.keitaro_v_thinking5b
            k "Hmm? What is it?"

            hide taiga2_camp
            hide taiga2 compassion2
            show taiga2_camp_blush1 at right2
            show taiga2 talking2 at right2
            voice audio.taiga2_v_conjunction3a
            t "W-Well, we only have to use one bed if you want…"

            show keitaro talking2 at left2
            voice audio.keitaro_v_oh3
            k "Oh! Well if you-"

            play sound crash
            hide taiga2_camp_blush1
            hide taiga2 talking2
            show taiga3_camp at right2
            show taiga surprised2 at right2
            show keitaro surprised2 at left2
            voice audio.eduard_v_panic2
            e "LEE! What did you do to me?! I asked for CHIC not FREAK!" with vpunch

            voice audio.lee_v_scared4b
            l "I-I can fix it! I swear!"

            hide keitaro_camp_camera
            hide keitaro surprised2
            show keitaro2_camp_camera at left2
            show keitaro2 confused3 at left2
            voice audio.keitaro_v_surprised6
            k "I-Is that Eduard and Lee? It sounds like they’re in the bathroom."

            show taiga thinking3 at right2
            voice audio.taiga_v_thinking3a
            t "I didn’t realize they were back. And what the hell are they fussing about in there?"

            hide keitaro2_camp_camera
            hide keiatro2 confused3
            show keitaro_camp_camera at left2
            show keitaro laugh2 at left2
            voice audio.keitaro_v_laugh6
            k "Haha, I’m not sure, but it might be best if we go and see~"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_bathroom2_day with fade
            $ location = location_bathroom
            show screen location
            show screen timeline
            show screen quick_menu
            play music red_tiger_fast loop

            show taiga3_camp at p4_1
            show taiga normal1 at p4_1
            show keitaro_camp_camera at p4_2
            show keitaro talking1 at p4_2
            show eduard_bald2 at p4_3
            show eduard_hair2 at p4_3
            show eduard surprised1 at p4_3
            show lee_camp at p4_4
            show lee panic1 at p4_4
            voice audio.keitaro_v_greeting2
            k "Hey guys, what-"

            show keitaro surprised2 at p4_2
            show taiga surprised2 at p4_1
            voice audio.taiga_v_whatthe4
            t "Eduard?! What the hell?!"

            show eduard worry2 at p4_3
            voice audio.eduard_v_taiga2
            e "TAIGA?! NO!! This is my worst nightmare!!"
            e "To be seen in such an unfabulous state by you! I can’t even bear to go on living!"

            show eduard pain1 at p4_3
            voice audio.eduard_v_lee2
            e "Lee! Smash me against the mirror and end my suffering!!"

            show lee surprised1 at p4_4
            voice audio.lee_v_surprised4b
            l "W-What?! No! I refuse to execute such an order!"

            show eduard worry1 at p4_3
            voice audio.eduard_v_scared5
            e "It’s YOUR fault that I’m in this state to begin with!! The least you can do is end my humiliation!!"

            show keitaro worry1 at p4_2
            voice audio.keitaro_v_compassion4
            k "W-What happened in here? And why is your hair like that, Eduard?"

            show eduard annoyed1 at p4_3
            voice audio.eduard_v_annoyed5a
            e "Ugh, I’ve been trying for weeks to find a new style that suits me, but I can’t do it by myself!"
            e "I had this beautiful perm in mind, but LEE messed it up!!"

            show lee worry2 at p4_4
            voice audio.lee_v_denial1
            l "I-It’s not my fault! I read the instructions you gave me and completed them as precisely as possible!!"

            show eduard angry5 at p4_3
            voice audio.eduard_v_sad3
            e "That’s exactly the problem!! You just followed the directions! You didn’t show any pizzazz or style!! "
            e "That’s why I look like a nightmare!"

            show eduard pain1 at p4_3
            voice audio.eduard_v_pain4
            e "*sobs*"

            show keitaro_camp_camera at left1
            show keitaro worry1 at left1
            with move

            hide keitaro_camp_camera
            hide keitaro worry1
            show keitaro2_camp_camera at left1
            show keitaro2 awkward1 at left1
            voice audio.keitaro_v_thinking2
            k "T-Taiga… I think we should help Eduard out…"

            show taiga sigh1 at p4_1
            voice audio.taiga2_v_annoyed1c
            t "*sigh* Fine… "

            show keitaro2_camp_camera at p4_2
            show keitaro2 normal1 at p4_2
            with move

            show eduard tired1 at p4_3
            voice audio.eduard_v_surprised1a
            e "*sob* I’m a monster…!!"

            hide taiga3_camp
            hide taiga sigh1
            show taiga2_camp at p4_1
            show taiga2 thinking1 at p4_1
            voice audio.taiga2_v_thinking1e
            t "S-So, Eduard… How do you want us to fix it?"

            show eduard confused3 at p4_3
            voice audio.eduard_v_doubt3
            e "*sniff* Really? You’d help me fix this atrocity?"

            show keitaro2 compassion3 at p4_2
            voice audio.keitaro_v_agree6b
            k "O-Of course! We don’t know much about hair, but we can try and help!"

            hide taiga2_camp
            hide taiga2 thinking1
            show taiga3_camp at p4_1
            show taiga talking6 at p4_1
            voice audio.taiga2_v_agree3b
            t "Yeah, just tell us what you need us to do."

            show eduard talking1 at p4_3
            voice audio.eduard_v_celebrate10a
            e "Oh yassssss! I can finally have the hair of my dreams, especially with Taiga’s help!"
            e "As you can see, I have curlers, straighteners, dyes, hairdryers, shampoo, conditioner, and more!"
            e "Use them all, make me fab-u-lous!"

            hide taiga3_camp
            hide taiga talking6
            show taiga2_camp at p4_1
            show taiga2 shy7 at p4_1
            voice audio.taiga2_v_request2a
            t "W-Why don’t you try first, Keitaro? I need to uh… plan my style out."

            hide keitaro2_camp_camera
            hide keitaro2 compassion3
            show keitaro_camp_camera at p4_2
            show keitaro confused3 at p4_2
            voice audio.keitaro_v_surprised6
            k "W-What? Me? But I’m not sure I can-"

            show eduard worry1 at p4_3
            voice audio.eduard_v_rush5e
            e "COME ON! You can’t do worse than Lee here did, after all!"

            show lee angry2 at p4_4
            voice audio.lee_v_angry5a2
            l "Grrr… I informed you already that I did my best!"

            show eduard angry6 at p4_3
            voice audio.eduard_v_annoyed2
            e "Well, your best was terrible~"

            hide keitaro_camp_camera
            hide keitaro confused3
            show keitaro2_camp_camera at p4_2
            show keitaro2 worry1 at p4_2
            voice audio.keitaro_v_agree5c
            k "*gulp* O-Okay then… I guess I’ll give it a try?"

            scene cg black with fade
            voice audio.keitaro_v_thinking5a
            k "Hmmm… A little bit of hair gel here…"
            k "And the straightener over here…"

            voice audio.keitaro_v_okay1
            k "Okay! I think I’m done?"

            scene bg_bathroom2_day with fade
            show taiga2_camp at p4_1
            show taiga2 grin1 at p4_1
            show keitaro2_camp_camera at p4_2
            show keitaro2 worry1 at p4_2
            show eduard_bald3 at p4_3
            show eduard_hair3 at p4_3
            show eduard angry4 at p4_3
            show lee_camp at p4_4
            show lee surprised1 at p4_4
            voice audio.eduard_v_panic4
            e "What. Did. You. Do?"

            voice audio.taiga2_v_laugh2c
            t "P-Pfft…"

            show eduard talking4 at p4_3
            voice audio.eduard_v_insult1b
            e "You made my hair look like Lee, you tasteless ninny! I am not fit for a bowl cut!"

            show lee angry1 at p4_4
            voice audio.lee_v_angry5d1
            l "H-Hey! My hair is perfectly symmetrical! Keitaro did not even achieve close to the level of detail in mine!"

            show keitaro2 sad2 at p4_2
            voice audio.keitaro_v_apology1
            k "I-I’m sorry, Eduard! I had no idea how to use anything other than the straightener and hair gel…"

            show eduard annoyed1 at p4_3
            voice audio.eduard_v_annoyed5b
            e "Ugh, as expected of you! We may be friends now, but your fashion sense is still atrocious!"

            show eduard pain1 at p4_3
            voice audio.eduard_v_taiga3
            e "Taiga! You’ll be the one to save the day here! Please rescue me from this helmet hairdo!"

            show taiga2 shy7 at p4_1
            voice audio.taiga_v_conjunction4a2
            t "W-Well, I don’t think I…"

            hide keitaro2_camp_camera
            hide keitaro2 sad2
            show keitaro_camp_camera at p4_2
            show keitaro pout1 at p4_2
            voice audio.keitaro_v_hey1
            k "Hey! I did it too, now it’s your turn, Taiga! You had time to get ready!"

            hide taiga2_camp
            hide taiga2 shy7
            show taiga3_camp at p4_1
            show taiga sigh1 at p4_1
            voice audio.taiga2_v_agree2b
            t "O-Okay, I guess… If you guys are sure…"

            show eduard laugh1 at p4_3
            voice audio.eduard_v_request1d
            e "Yesss! Treat me with those fine hands of yours!"

            scene cg black with fade
            voice audio.taiga2_v_agree1c
            t "Alright… Shampoo away the gel…"

            voice audio.taiga2_v_thinking2b
            t "You should try this clay I’m using…"
            t "...Then shape it up like this."

            scene bg_bathroom2_day with fade
            show keitaro_camp_camera at p4_1
            show keitaro amazed1 at p4_1
            show taiga3_camp at p4_2
            show taiga talking5 at p4_2
            show eduard_camp2 at p4_3
            show eduard normal1 at p4_3
            show lee_camp at p4_4
            show lee normal1 at p4_4
            voice audio.taiga2_v_thinking1d
            t "There. What do you think?"

            show eduard talking2 at p4_3
            voice audio.eduard_v_taiga9
            e "D-Did you just give me your hairstyle, Taiga?"

            hide keitaro_camp_camera
            hide keitaro amazed1
            show keitaro2_camp_camera at p4_1
            show keitaro2 playful1 at p4_1
            voice audio.keitaro_v_laugh6
            k "Hehe, I guess that’s the style he’s most used to making."

            show taiga talking2 at p4_2
            voice audio.taiga2_v_hey1e
            t "H-Hey! It was a lot of work to get this right!"

            show lee thinking1 at p4_4
            voice audio.lee_v_thinking2a
            l "Hmmm… I am curious how you achieved such a physics-defying state with Eduard’s hair. "
            l "Even his curls have given way to the molding of your hands!"

            show eduard compassion4 at p4_3
            voice audio.eduard_v_compassion1b
            e "Aww, I like it though! It makes me look sharp and handsome~"
            e "I feel like a prince! Thank you, my dear Taiga~"

            hide taiga3_camp
            hide taiga talking2
            show taiga2_camp at p4_2
            show taiga2 talking3 at p4_2
            voice audio.taiga2_v_doubt1a
            t "C-Come on Eduard, it’s not that big of a deal…"

            show eduard_camp2 at center
            show eduard laugh1 at center
            with move

            voice audio.eduard_v_laugh2
            e "Ohoho~ Look at us! We’re the two most handsome campers here!"

            hide taiga2_camp
            hide taiga2 talking3
            show taiga_camp at p4_2
            show taiga annoyed2 at p4_2
            voice audio.taiga_v_eduard20
            t "E-Eduard! Get off!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene cg black with fade
            k "{i}It was fun getting to try and style Eduard’s hair… And he seemed like he was extra happy to have us there to help.{/i}"
            k "{i}Eduard really admires Taiga, so I think having Taiga spend time with him means a lot.{/i}"
            k "{i}We left Ed and Lee shortly after Taiga finished and took the nap we had been planning originally…{/i}"
        "Help clean up.":
            $ working = True
            $ sidequest_yoshinori = True
            show keitaro talking1 at left2
            voice audio.keitaro_v_idea1
            k "Let’s go help clean up! I bet there’s a lot to do after the activity today!"
            k "I’m sure Scoutmaster Yoshi and Sir Aiden could use the help!"

            show taiga talking4 at right2
            voice audio.taiga2_v_agree2a
            t "Sure, I don’t mind. "

            show keitaro talking2 at left2
            voice audio.keitaro_v_rush1
            k "Alright! Let’s go!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_kitchen_day with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show taiga3_camp at p4_1
            show taiga normal1 at p4_1
            show keitaro_camp_camera at p4_2
            show keitaro talking1 at p4_2
            show yoshinori_camp at p4_3
            show yoshinori serious1 at p4_3
            show yoshinori_sweat1 at p4_3
            show aiden_apron at p4_4
            show aiden normal1 at p4_4
            voice audio.keitaro_v_greeting2
            k "Good afternoon, sir!"

            show yoshinori talking2 at p4_3
            voice audio.yoshinori_v_surprised4a
            yo "Oh, hello boys! What brings you here?"

            show taiga worry3 at p4_1
            voice audio.taiga2_v_relief2b
            t "We came to help you guys, but holy shit it’s hot in here…!"

            show yoshinori angry2 at p4_3
            voice audio.yoshinori_v_taiga4
            yo "Taiga! Language!"

            show taiga worry1 at p4_1
            voice audio.taiga2_v_apology1a
            t "S-Sorry, but it’s true… How can you stand this, Aiden?!"

            show aiden laugh2 at p4_4
            voice audio.aiden_v_laugh1
            a "Haha, exactly how you see it! It’s nice and breezy when you wear something like this!"
            a "You guys should try it sometime!"

            show yoshinori angry2 at p4_3
            voice audio.yoshinori_v_aiden6
            yo "Aiden, don’t encourage the campers to strip like you do! That’s inappropriate! "

            show aiden playful4 at p4_4
            voice audio.aiden_v_scheming2
            a "Hehe, you guys will have to excuse Yoshi~ He’s a little grumpy thanks to all the heat!"

            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at p4_2
            show keitaro2 talking2 at p4_2
            voice audio.keitaro_v_agree4b
            k "And it looks like there's a lot of work left too..."

            show yoshinori tired2 at p4_3
            voice audio.yoshinori_v_agree2b
            yo "Yes… Washing all these dishes and utensils manually is tougher than I thought."

            show aiden laugh1 at p4_4
            voice audio.aiden_v_laugh1
            a "Haha, imagine doing that every single day."

            show yoshinori sigh1 at p4_3
            voice audio.yoshinori_v_sigh1
            yo "*sigh* We should invest in a dishwasher at some point…"

            hide keitaro2_camp_camera
            hide keitaro2 talking2
            show keitaro_camp_camera at p4_2
            show keitaro talking2 at p4_2
            voice audio.keitaro_v_well1
            k "Well, we really don’t mind helping out!"

            show yoshinori talking3 at p4_3
            voice audio.yoshinori_v_agree6e
            yo "A-Alright… I suppose we could use the help."
            yo "Thank you both for volunteering. "

            show taiga thinking2 at p4_1
            voice audio.taiga2_v_thinking2a
            t "Just tell us what we can do, and we’ll get right to it."

            show yoshinori talking2 at p4_3
            voice audio.yoshinori_v_conjunction8b
            yo "I think Aiden and I have the dish washing handled, but if you both could work on drying them, that would save us a lot of time."

            show taiga talking5 at p4_1
            voice audio.taiga2_v_agree2b
            t "Okay."

            show yoshinori_camp at p4_1
            show yoshinori_sweat1 at p4_1
            show yoshinori talking2 at p4_1
            show aiden_apron at p4_2
            show aiden normal1 at p4_2
            show keitaro_camp_camera at p4_3
            show keitaro normal1 at p4_3
            show taiga3_camp at p4_4
            show taiga normal1 at p4_4
            with move

            voice audio.yoshinori_v_conjunction7b
            yo "So, did you boys have fun with the activity today?"

            show keitaro talking1 at p4_3
            voice audio.keitaro_v_yessir1a
            k "Yes, sir! We did! We actually made quite a lot of cookies, haha~"

            show aiden laugh1 at p4_2
            voice audio.aiden_v_amazed1
            a "Yeah, I saw that! You have a serious knack for crafts, little dude!"

            show taiga talking6 at p4_4
            voice audio.taiga2_v_agree3a
            t "Y-Yeah it was fun… I like when we have activities like that."

            show yoshinori laugh1 at p4_1
            voice audio.yoshinori_v_laugh1
            yo "Haha, I’m glad you enjoyed the activity, Taiga! I’ll have to make more crafting opportunities for you!"
            yo "And seeing you volunteer to help here shows how you're starting to work together with everyone now!"

            show aiden talking2 at p4_2
            voice audio.aiden_v_conjunction5a
            a "We needed the help too~ Just look at Yoshi!"
            a "He’s covered in sweat and soap water! I keep telling him to take his shirt off, but he won’t do it!"

            hide yoshinori_camp
            hide yoshinori_sweat1
            hide yoshinori laugh1
            show yoshinori2_camp at p4_1
            show yoshinori_sweat2 at p4_1
            show yoshinori2 worry1 at p4_1
            voice audio.yoshinori_v_disagree2
            yo "O-Of course not! I-If Sir Goro were to see me out of uniform, he’d disapprove for sure!"
            yo "And besides, there’s campers here now, Aiden! "

            hide aiden_apron
            hide aiden talking2
            show aiden2_apron at p4_2
            show aiden2 tired4 at p4_2
            voice audio.aiden_v_rush4c
            a "Aww, come on, Yoshi! We were just at the beach all week! It’s nothing they haven’t seen before!"
            a "Besides, my butt’s exposed and they don’t care!"

            show taiga talking2 at p4_4
            voice audio.taiga_v_aiden4
            t "Yeah. Your ass is kinda old news, Aiden. "

            show aiden2 laugh1 at p4_2
            voice audio.aiden_v_laugh2
            a "Haha! See?"

            hide yoshinori_sweat2
            hide yoshinori2_camp
            hide yoshinori2 worry1
            show yoshinori_camp at p4_1
            show yoshinori_sweat1 at p4_1
            show yoshinori talking2 at p4_1
            voice audio.yoshinori_v_conjunction5a
            yo "Regardless, I have a duty as a scoutmaster to uphold a proper image for these scouts!"

            hide aiden2_apron
            hide aiden2 laugh1
            show aiden_apron at p4_2
            show aiden playful3 at p4_2
            voice audio.aiden_v_agree3n
            a "You leave me no choice then…"

            show aiden_apron at p4_1
            show aiden playful3 at p4_1
            with move

            $ renpy.music.stop(channel='music', fadeout = 2.0)
            show cg_fade at truecenter
            show fx taiga_sq_yoshinori1 at fx_pos with dissolve
            play music red_tiger_fast loop

            voice audio.aiden_v_playful1
            a "And pop! Out comes those pecs! "

            show fx taiga_sq_yoshinori2 at fx_pos with dissolve
            voice audio.yoshinori_v_aiden7
            yo "A-Aiden! What are you doing?!"

            voice audio.aiden_v_scheming2
            a "Cooling you down, of course! Doesn’t that feel much better?"

            hide cg_fade
            hide fx taiga_sq_yoshinori2
            hide yoshinori_camp
            hide yoshinori_sweat1
            hide yoshinori talking2
            show yoshinori_pants at p4_1
            show yoshinori annoyed1 at p4_1
            with dissolve

            show aiden_apron at p4_2
            show aiden playful3 at p4_2
            with move

            voice audio.yoshinori_v_annoyed2
            yo "A-Aiden! What did you do that for?!"

            hide aiden_apron
            hide aiden playful3
            show aiden2_apron at p4_2
            show aiden2 talking1 at p4_2
            voice audio.aiden_v_compassion2b
            a "Calm down, Yoshi. It’s really not that big of a deal~"

            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at p4_3
            show keitaro2 talking1 at p4_3
            voice audio.keitaro_v_yessir1b
            k "Y-Yeah, sir, it’s really alright! Your shirt was soaked anyway…"

            hide yoshinori_pants
            hide yoshinori annoyed1
            show yoshinori2_pants at p4_1
            show yoshinori2 worry1 at p4_1
            voice audio.yoshinori_v_but2
            yo "B-But if Sir Goro-"

            show aiden2 relief2 at p4_2
            voice audio.aiden_v_compassion1a
            a "Oh, don’t worry about Gramps! I’m sure he’d like to see-"

            hide yoshinori2_pants
            hide yoshinori2 worry1
            show yoshinori_pants at p4_1
            show yoshinori angry2 at p4_1
            voice audio.yoshinori_v_aiden7
            yo "A-AIDEN…!!"

            show aiden2 laugh1 at p4_2
            voice audio.aiden_v_laugh2
            a "Hahaha! You know I’m just messing with you!"

            show taiga annoyed2 at p4_4
            voice audio.taiga2_v_annoyed1d
            t "Jeez, will it make you feel better if we do it too? "

            hide taiga3_camp
            hide taiga annoyed2
            show taiga3_camp3 at p4_4
            show taiga annoyed2 at p4_4
            with dissolve

            t "See? It doesn't matter."

            show yoshinori surprised1 at p4_1
            voice audio.yoshinori_v_taiga5
            yo "N-Not you too, Taiga!!"

            hide aiden2_apron
            hide aiden2 laugh1
            show aiden_apron at p4_2
            show aiden talking1 at p4_2
            voice audio.aiden_v_agree3m
            a "That’s the spirit, Taiga! Now you too, Keitaro!"

            hide keitaro2_camp_camera
            hide keitaro2 talking1
            show keitaro_camp_camera at p4_3
            show keitaro worry3 at p4_3
            voice audio.keitaro_v_denial6
            k "W-Wait, but I’m not even-"

            show aiden_apron at p4_3
            show aiden grin1 at p4_3
            with move

            hide keitaro_camp_camera
            hide keitaro worry3
            show keitaro2_camp3 at p4_3
            show keitaro2 sigh1 at p4_3
            with dissolve

            show aiden_apron at p4_2
            show aiden grin1 at p4_2
            with move

            voice audio.keitaro_v_sigh5
            k "…wet."

            show aiden talking1 at p4_2
            voice audio.aiden_v_offer1b
            a "There, your camera’s out of the way too! We don’t want it getting wet again after it just got fixed~"

            show keitaro2 worry1 at p4_3
            voice audio.keitaro_v_agree4a
            k "T-That’s true…"

            show taiga talking4 at p4_4
            voice audio.taiga2_v_confused1a
            t "Huh, it is less hot in here now. Guess it works."

            hide keitaro2_camp3
            hide keitaro2 worry1
            show keitaro2_camp3_blush1 at p4_3
            show keitaro2 thinking2 at p4_3
            voice audio.keitaro_v_thinking5a
            k "I-I'm not sure about that..."

            hide aiden_apron
            hide aiden talking2
            show aiden2_apron at p4_2
            show aiden2 playful3 at p4_2
            voice audio.aiden_v_idea2
            a "You should try it all the way! In fact, I have some spare aprons over here-"

            show yoshinori annoyed1 at p4_1
            voice audio.yoshinori_v_annoyed4b2
            yo "N-NO! The scouts are NOT wearing aprons like that!"

            show aiden2 talking1 at p4_2
            voice audio.aiden_v_agree3d
            a "Haha, alright, alright! I’ll settle for this then!"

            show yoshinori sigh1 at p4_1
            voice audio.yoshinori_v_sigh1
            yo "*sigh* If anyone else comes in here and see us, how would I even begin to explain…?"

            show yoshinori awkward3 at p4_1
            show aiden2 laugh1 at p4_2
            show keitaro2 laugh1 at p4_3
            show taiga laugh1 at p4_4
            all "Hahaha!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene cg black with fade
            k "{i}Taiga and I began to help out with the chores all while chatting with our scoutmasters.{/i}"
            k "{i}Sir Aiden’s antics always seem to brighten Scoutmaster Yoshi up… And seeing Taiga working hard made him proud too.{/i}"
            k "{i}It was fun getting to interact with them all like that the whole afternoon!{/i}"
        "Nothing.":
            $ working = True
            $ sidequest_goro = True
            hide keitaro_camp_camera
            hide keitaro talking1
            show keitaro2_camp_camera at left2
            show keitaro2 thinking2 at left2
            voice audio.keitaro_v_thinking5a
            k "Hmm… I don’t have any ideas, really."

            show taiga talking2 at right2
            voice audio.taiga2_v_conjunction3a
            t "Well, I was thinking we could-"

            voice audio.yuri_v_laugh1b1
            yu "And thus, their sweet and sugary exchange of love is going to be followed by a series of ‘intimate’ activities…"

            show taiga talking3 at right2
            voice audio.taiga2_v_thinking1c
            t "Did you hear something, Keitaro?"

            show keitaro2 talking2 at left2
            voice audio.keitaro_v_agree4a
            k "Y-Yeah, is that-"

            voice audio.yuri_v_laugh2c3
            yu "Oh the possibilities are endless… Will our two lovebirds end up in the cabin and indulge in each other’s sweet embrace…?"
            yu "…Or will they have to wash off each other’s naked bodies in the shower after a long day of being covered in sweat and burning passion in the spirit of Valentine?"

            hide taiga3_camp
            hide taiga talking3
            show taiga_camp at right2
            show taiga angry2 at right2
            voice audio.taiga2_v_hey1h
            t "H-Hey…! We know you’re out there, Yuri!"

            play music red_tiger_fast loop
            show keitaro2_camp_camera at left
            show keitaro2 worry1 at left
            show taiga_camp at center
            show taiga angry2 at center
            show yuri2_camp at right
            show yuri2 fangirl1 at right
            voice audio.yuri_v_surprised3c1
            yu "Wah! I’ve been exposed! I’m only observing how this blossoming relationship is unfolding, so please don’t mind me!" with vpunch

            hide taiga_camp
            hide taiga angry2
            show taiga2_camp at center
            show taiga2 annoyed2 at center
            voice audio.taiga_v_worry1d
            t "Y-You make it kinda hard to do that, sneaking up on us like that and whispering a bunch of stuff…"

            show yuri2 fangirl4 at right
            voice audio.yuri_v_omg1c
            yu "But this is such a wonderful turn of events! Out of all the possible bachelor candidates here, never have I considered Keitaro would be compatible with an explosive and angsty boyfriend!"

            hide taiga2_camp
            hide taiga2 annoyed2
            show taiga_camp_blush1 at center
            show taiga shy3 at center
            voice audio.taiga2_v_hey1h
            t "Hey, are you talking about me?! A-Also, what the hell do you mean boyfriend?! "

            show yuri2 fangirl13 at right
            voice audio.yuri_v_kyaa1
            yu "Kyaaa! Then you two are friends with benefits?! I can work with that!"

            show taiga confused3 at center
            voice audio.taiga_v_what10
            t "W-Work with what…?!"

            show keitaro2 compassion3 at left
            voice audio.keitaro_v_compassion10
            k "S-She’s talking about fanfics, Taiga… Don’t worry, they’re harmless…"

            show yuri2 fangirl2 at right
            voice audio.yuri_v_ishipyou2
            yu "Such defensiveness is a strong symptom of the ‘tsundere’ complex! Who knew the fiery Taiga had this side in him?! Keitaro made the perfect choice!"

            show taiga angry2 at center
            voice audio.taiga_v_disagree3
            t "S-Shut up already..!!"

            hide keitaro2_camp_camera
            hide keitaro2 compassion3
            show keitaro_camp_camera at left
            show keitaro panic2 at left
            voice audio.keitaro_v_aah2
            k "A-Ah, Ms. Yuri, please excuse us...! I just realized I forgot something in the mess hall! "

            show keitaro_camp_camera at left2
            show keitaro talking2 at left2
            with move

            show taiga surprised2 at center
            voice audio.keitaro_v_rush3b
            k "C-Come with me, Taiga…!"

            hide keitaro_camp_camera
            hide keitaro talking2
            hide taiga_camp_blush1
            hide taiga surprised2
            with moveoutleft

            show yuri2 fangirl16 at right
            voice audio.yuri_v_kyaa2
            yu "KYAAAA! And the hero took him by the hand, running off into the sunset~! From lovey-dovey to hanky-panky!!"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_kitchen_day with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music warm_touch loop

            show taiga3_camp at left2
            show taiga awkward1 at left2
            show keitaro2_camp_camera at right2
            show keitaro2 tired2 at right2
            voice audio.keitaro_v_pant1a
            k "*pant* *pant* I think we lost her."

            show taiga confused2 at left2
            voice audio.taiga2_v_thinking1d
            t "W-Why are we back here though…?"

            show keitaro2 talking2 at right2
            voice audio.keitaro_v_well2
            k "W-Well, I thought Ms. Yuri would snoop on us if we went to our cabin instead…"

            hide taiga3_camp
            hide taiga thinking1
            show taiga2_camp at left2
            show taiga2 sigh1 at left2
            voice audio.taiga_v_sigh1
            t "*sigh* I got carried away with all her teasing… I guess I’m not used to her doing that to me… I didn’t mind it when she did it to others…"

            hide keitaro2_camp_camera
            hide keitaro2 talking2
            show keitaro_camp_camera at right2
            show keitaro laugh1 at right2
            voice audio.keitaro_v_laugh6
            k "Haha, don’t worry, Taiga, I get it. At least we have some time alone here-"

            show taiga2_camp at center
            show taiga2 normal2 at center
            show keitaro_camp_camera at right
            show keitaro surprised1 at right
            with move

            show goro2_camp2 at left
            show goro2 surprised1 at left
            with dissolve

            voice audio.goro_v_confused3a
            g "What are you two doing in here...?!"

            show keitaro_camp_camera at p6_6
            show keitaro panic2 at p6_6
            voice audio.keitaro_v_goro2
            k "W-WAH! Sir Goro?!" with vpunch

            show goro2 confused3 at left
            voice audio.goro_v_wait3a
            g "A-Aren’t you two supposed to be finished with your activity already?! A-And you should know this kitchen is for staff only!"

            hide taiga2_camp
            hide taiga2 sigh1
            show taiga3_camp at center
            show taiga talking2 at center
            voice audio.taiga_v_worry1d
            t "T-The bigger question is… What are you wearing…?"

            show goro2 panic1 at left
            voice audio.goro_v_surprised
            g "I-It’s not what it looks like!"

            show taiga confused1 at center
            voice audio.taiga2_v_thinking1b
            t "And that dough… Are you making a cookie?"

            show goro2 talking8 at left
            voice audio.goro_v_ignored1
            g "I-I’m simply assessing our food supply, that’s all!"

            show keitaro_camp_camera at right
            show keitaro confused3 at right
            with move

            voice audio.keitaro_v_goro3
            k "O-Oh, are you trying to make someone a cookie for the activity too, Sir Goro? "

            show taiga talking5 at center
            voice audio.taiga2_v_surprised1c
            t "Lemme guess, that one’s for Yuri, right?"

            show goro2 confused3 at left
            voice audio.goro_v_confused3a
            g "H-How did you know?!"

            show taiga talking4 at center
            voice audio.taiga2_v_conjunction3b
            t "Well, she’s your daughter. I would bet she made one for you too."

            show goro2 talking8 at left
            voice audio.goro_v_conjunction4c
            g "S-She did, and I felt irresponsible not being able to give her one in return."
            g "But what did she expect? Baking was never a traditional camp activity…!"
            g "Cooking something over a fire, or in a cast iron pot, I can do that. But this is a whole different thing."

            show goro2 sigh2 at left
            voice audio.goro_v_sigh3
            g "*sigh* Maybe I should just let it be… "

            show taiga talking4 at center
            voice audio.taiga2_v_idea1a
            t "Want us to help you? We did a lot of baking today anyway, so a little more wouldn’t hurt."

            show keitaro talking1 at right
            voice audio.keitaro_v_oh3
            k "Oh! Taiga is really good at it too, sir! "

            show goro2 talking4 at left
            voice audio.goro_v_agree3a
            g "I-I see… I suppose I could use your help then, as long as it’s not an inconvenience for you two."

            show taiga talking5 at center
            voice audio.taiga2_v_compassion3b
            t "Nah, it’s fine."

            show taiga3_camp at left
            show taiga talking2 at left
            show goro2_camp2 at center
            show goro2 normal1 at center
            with move

            voice audio.taiga_v_thinking3c
            t "Here, let me take care of the molding…"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene cg black with fade
            k "{i}We helped Sir Goro bake a few batches of cookies, guiding him on what to do and then how to decorate them.{/i}"
            k "{i}Eventually, we had one that was perfect for Ms. Yuri!{/i}"
            hide screen location
            hide screen timeline
            hide screen quick_menu
            scene cg black with fade
            $ renpy.pause (2.0, hard=True)

            scene bg_kitchen_day with fade
            $ location = location_kitchen
            show screen location
            show screen timeline
            show screen quick_menu
            play music greatest_memories_casual loop

            show taiga3_camp at left
            show taiga compassion1 at left
            show keitaro_camp_camera at center
            show keitaro smile1 at center
            show goro2_camp2 at right
            show goro2 talking6 at right
            voice audio.goro_v_amazed2a
            g "This is excellent! You two really saved me here."

            show keitaro talking1 at center
            voice audio.keitaro_v_agree4c
            k "Of course, sir! I had fun!"

            show taiga talking5 at left
            voice audio.taiga2_v_impressed2b
            t "Me too. Practicing some more designs was cool."

            show goro2 talking2 at right
            voice audio.goro_v_conjunction4a
            g "Well then, if you’ll excuse me, I’ll get this wrapped up and bring it over to my daughter. I’ll be sure to mention that you both helped as well."

            show keitaro talking1 at center
            voice audio.keitaro_v_agree5a
            k "Oh, right! We’ll leave you to it then, sir!"

            show goro2 talking3 at right
            voice audio.goro_v_gratitude2
            g "Thank you again. Please enjoy the rest of your afternoon!"

            hide taiga3_camp
            hide taiga talking5
            hide keitaro_camp_camera
            hide keitaro talking1
            with dissolve

            show goro2 talking4 at right
            voice audio.goro_v_thinking1b
            g "Now, where was that leftover dough…?"
            g "And how do I shape it into a bear…?"

            $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
            $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
            $ renpy.music.stop(channel='music', fadeout = 2.0)
            scene cg black with fade
            k "{i}It was nice to see how much Sir Goro cared about Ms. Yuri. I was glad to see how close they are as a family.{/i}"
            k "{i}Sir Goro also seemed happy that Taiga volunteered to help him right away… He must be glad to see how much Taiga’s changed too!{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}After a while, Taiga and I both got hungry, and decided to grab some dinner…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_messhall_sunset_crowd with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound messhall loop

    show taiga3_camp at left2
    show taiga normal1 at left2
    show keitaro_camp_camera at right2
    show keitaro relief4 at right2
    voice audio.keitaro_v_relief1
    k "Fwah, it smells so good in here! I think Sir Aiden made pizza tonight~"

    show taiga talking4 at left2
    voice audio.taiga2_v_impressed3a
    t "Hell yeah, pizza sounds great. I hope he made a barbecue chicken one! "
    t "It’s been a long day and I’m starving!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh6
    k "Haha, I guess we only really had cookies for breakfast and lunch today."

    show taiga talking5 at left2
    voice audio.taiga2_v_agree2b
    t "Alright, I’ll go get in queue for us while you save us a table."

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree5a
    k "Okay, Taiga!"

    show taiga3_camp at left
    show taiga normal1 at left
    with move

    show taiga3_camp at p6_5
    show taiga surprised2 at p6_5
    show keitaro_camp_camera at p6_6
    show keitaro surprised2 at p6_6
    with move

    show yoichi2_camp at p6_1
    show yoichi2 normal2 at p6_1
    show natsumi2_camp at p6_2
    show natsumi2 normal2 at p6_2
    show hunter2_camp at p6_3
    show hunter2 normal2 at p6_3
    show hiro2_camp at p6_4
    show hiro2 sad2 at p6_4
    with dissolve

    voice audio.hiro_v_taiga3
    hi "H-Hey, Taiga."
    t "...!"

    show natsumi2 worry3 at p6_2
    voice audio.natsumi_v_apology1
    n "Sorry to interrupt you, but we were hoping we could talk a little."

    hide taiga3_camp
    hide taiga surprised2
    show taiga2_camp at p6_5
    show taiga2 talking3 at p6_5
    voice audio.taiga2_v_agree2c
    t "S-Sure, what is it…?"

    show hunter2 talking2 at p6_3
    voice audio.hunter_v_conjunction4b1
    hu "Well… It was about earlier today..."

    show taiga2 worry2 at p6_5
    t "..."

    play music red_tiger_slow loop
    show natsumi2 sad1 at p6_2
    voice audio.natsumi_v_thinking2b
    n "We realized how mean it was to accuse you of so many things when you were just trying to give us each a gift…"

    show hunter2 talking3 at p6_3
    voice audio.hunter_v_agree4a1
    hu "Yeah… It was rude and uncalled for. We should have trusted that you had good intentions."

    show yoichi2 annoyed3 at p6_1
    voice audio.yoichi_v_annoyed4
    yi "Tch… I was expecting you to lash out when we said all that stupid stuff to you too, but you didn’t."

    show hiro2 sad4 at p6_4
    voice audio.hiro_v_agree4d
    hi "Yeah… We acted like jerks and that wasn’t fair to you at all."

    show hiro2 shy2 at p6_4
    show hiro_sweat2 at p6_4
    voice audio.hiro_v_apology1
    hi "So… we wanna say we’re sorry…"

    hide taiga2_camp
    hide taiga2 worry2
    show taiga3_camp at p6_5
    show taiga awkward3 at p6_5
    t "...!"

    show keitaro compassion3 at p6_6
    voice audio.keitaro_v_guys1e2
    k "G-Guys…"

    hide natsumi2_camp
    hide natsumi2 sad1
    show natsumi_camp at p6_2
    show natsumi sad2 at p6_2
    voice audio.natsumi_v_apology2a
    n "Keitaro was right about you all along, Taiga. We apologize that we were too stubborn to believe that from the start…"

    show taiga shy4 at p6_5
    voice audio.taiga2_v_conjunction3c
    t "N-No, I really get it, you guys…! None of us can deny how much of a jerk I was, especially to Keitaro."
    t "You guys were only looking out for your friend and I just kept giving you reasons to hate me."

    show taiga sad6 at p6_5
    voice audio.taiga2_v_conjunction1b
    t "To be honest, I still don’t know how Keitaro saw through me… "
    t "…If it wasn’t for him, I probably wouldn’t have realized my mistakes."

    hide hunter2_camp
    hide hunter2 talking3
    show hunter_camp at p6_3
    show hunter sad2 at p6_3
    voice audio.hunter_v_conjunction4d1
    hu "Whenever we were worried for Keitaro, he always tried to reassure us about what he sees in you…"

    hide hiro_sweat2
    hide hiro2_camp
    hide hiro2 shy2
    show hiro_camp at p6_4
    show hiro sad2 at p6_4
    voice audio.hiro_v_thinking2c
    hi "I gotta admit, it was pretty tough to sit still and watch him go through all of it… "

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p6_1
    show yoichi talking1 at p6_1
    voice audio.yoichi_v_agree9c
    yi "Frogboy was like a broken record, telling us over and over to trust that he knew what he was doing."

    hide keitaro_camp_camera
    hide keitaro compassion3
    show keitaro2_camp_camera at p6_6
    show keitaro2 compassion1 at p6_6
    voice audio.keitaro_v_well2
    k "W-Well… there were times when I felt unsure too… But knowing that you guys always supported me helped me a lot…"

    show taiga sad5 at p6_5
    voice audio.taiga2_v_apology1a
    t "I’m really sorry I caused all this trouble for you guys…"
    t "There’s no excuse for the bad things I’ve done, and all I can really do now is apologize and try to make up for it."

    show natsumi compassion1 at p6_2
    voice audio.natsumi_v_compassion6a
    n "Apology accepted, Taiga."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show taiga compassion1 at p6_5
    t "..."

    show yoichi angry1 at p6_1
    voice audio.yoichi_v_hey2
    yi "Hey! Who said you could speak for all of us, Mr. Perfect?!"

    play music red_tiger_fast loop
    show hiro angry3 at p6_4
    voice audio.hiro_v_insult1
    hi "That’s what we all agreed to do before we came here, you stupid Wolfboy!"

    show yoichi annoyed1 at p6_1
    voice audio.yoichi_v_agree3c
    yi "Then Dynamite here has gotta accept our apology first!"

    hide taiga3_camp
    hide taiga compassion1
    show taiga2_camp at p6_5
    show taiga2 confused1 at p6_5
    voice audio.taiga2_v_confused1c
    t "D-Dynamite…?"

    show keitaro2 laugh1 at p6_6
    voice audio.keitaro_v_oh4
    k "O-Oh, it’s probably Yoichi’s nickname for you, Taiga. He gives them to people he gets along with!"

    show yoichi angry1 at p6_1
    voice audio.yoichi_v_rage3
    yi "Shut up, Frogboy!"

    hide hunter_camp
    hide hunter sad2
    show hunter2_camp at p6_3
    show hunter2 sigh2 at p6_3
    voice audio.hunter_v_sigh5b2
    hu "*sigh* They sure know how to ruin a moment…"

    hide keitaro2_camp_camera
    hide keitaro2 laugh1
    show keitaro_camp_camera at p6_6
    show keitaro laugh1 at p6_6
    voice audio.keitaro_v_laugh6
    k "Hahaha! You should get used to this from now on, Taiga. They’re always like this."

    show natsumi laugh2 at p6_2
    voice audio.natsumi_v_surprised1a
    n "Oh, I just had an idea to celebrate our new friendship! Why don’t we all have dinner together for the first time?"

    hide taiga2_camp
    hide taiga2 confused1
    show taiga3_camp at p6_5
    show taiga surprised4 at p6_5
    voice audio.taiga2_v_doubt1c
    t "R-Really?"

    show hiro grin3 at p6_4
    voice audio.hiro_v_agree4c
    hi "Yeah, I don’t mind! I heard from Keitaro that you can eat almost as much as me! "

    show taiga shy3 at p6_5
    voice audio.taiga2_v_keitaro5b
    t "K-Keitaro…?! You told them that?!"

    hide keitaro_camp_camera
    hide keitaro laugh1
    show keitaro2_camp_camera at p6_6
    show keitaro2 compassion2 at p6_6
    voice audio.keitaro_v_well2
    k "Ahehe… Well…"

    hide yoichi_camp
    hide yoichi angry1
    show yoichi2_camp at p6_1
    show yoichi2 annoyed3 at p6_1
    voice audio.yoichi_v_annoyed4
    yi "Psh, I don’t believe it. If he eats so much, then why’s he so skinny? Just like his name, Dynamite."

    show taiga playful1 at p6_5
    voice audio.taiga2_v_thinking1e
    t "I wouldn’t be too sure about that, Yoichi. I bet I'd beat you easily!"

    hide yoichi2_camp
    hide yoichi2 annoyed3
    show yoichi_camp at p6_1
    show yoichi playful3 at p6_1
    voice audio.yoichi_v_hah1
    yi "Hah! Is that a challenge?! ‘Cause you’re gonna regret it!"

    show hiro playful2 at p6_4
    voice audio.hiro_v_scheming1
    hi "Fight all you want, we all know who eats the most around here~"

    hide hunter2_camp
    hide hunter2 sigh2
    show hunter_camp at p6_3
    show hunter worry2 at p6_3
    voice audio.hunter_v_panic1
    hu "Uh-oh… I think something just started here."

    show yoichi playful1 at p6_1
    voice audio.yoichi_v_agree8c2
    yi "You’re on, Torch-head! You and Dynamite are both gonna burn out way before I do!"

    show taiga playful2 at p6_5
    voice audio.taiga_v_scheming8
    t "Hehe, we’ll see about that…!"

    hide taiga3_camp
    hide taiga playful2
    with moveoutleft

    show hiro excited2 at p6_4
    voice audio.hiro_v_excited1
    hi "Oh boy, dinnertime!"

    hide hiro_camp
    hide hiro excited2
    with moveoutleft

    show yoichi angry1 at p6_1
    voice audio.yoichi_v_hey2
    yi "HEY! Who said you two could start already?!"

    hide yoichi_camp
    hide yoichi angry1
    with moveoutleft

    show natsumi_camp at left
    show natsumi confused2 at left
    show hunter_camp at center
    show hunter worry2 at center
    show keitaro2_camp_camera at right
    show keitaro2 normal1 at right
    with move

    hide natsumi_camp
    hide natsumi confused2
    show natsumi2_camp at left
    show natsumi2 confused2 at left
    voice audio.natsumi_v_confused3a
    n "W-What just happened…?"

    show hunter laugh1 at center
    voice audio.hunter_v_laugh1
    hu "I guess they're starting to get along..."

    hide keitaro2_camp_camera
    hide keitaro2 normal1
    show keitaro_camp_camera at right
    show keitaro laugh2 at right
    voice audio.keitaro_v_laugh6
    k "Hahaha! That's what we've always wanted, right?"

    voice audio.yoichi_v_hey2
    yi "DYNAMITE! That one's mine!!" with vpunch

    voice audio.taiga_v_yoichi3
    t "W-Watch it, Yoichi!"

    voice audio.hiro_v_agree4e
    hi "Yeah, go get your own food, you stupid Wolfboy!!"

    show natsumi2 sigh2 at left
    voice audio.natsumi_v_sigh2
    n "*sigh* Don’t tell me I have another troublemaker to deal with now…?"

    show keitaro laugh1 at right
    voice audio.keitaro_v_laugh6
    k "Hahaha!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}It was nice finally getting to spend time with everyone... I'm relieved that my friends were willing to give Taiga a chance!{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}As soon as we finished dinner, we all headed to our respective cabins and lodged for the night.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ time_transition_sunset_to_night()

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop
    play music time_to_get_some_rest loop

    show keitaro_sleep at left2
    show keitaro talking1 at left2
    show taiga3_sleep at right2
    show taiga normal1 at right2
    voice audio.keitaro_v_relief2
    k "Alright! I’m done with tonight’s entry!"

    show taiga thinking2 at right2
    voice audio.taiga2_v_thinking2a
    t "It’s been a while since I last saw you touch your journal, Keitaro."

    show keitaro talking2 at left2
    voice audio.keitaro_v_conjunction2a
    k "Well… I actually forgot to bring it with us when we went to the beach and I haven’t updated it since then."

    show taiga talking3 at right2
    voice audio.taiga2_v_thinking1f
    t "Wait... Hasn't a lot of stuff happened in the last few days?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree4b
    k "Yeah, haha! But no worries, it’s only been a few days, I still remember everything we did!"

    show taiga talking4 at right2
    voice audio.taiga2_v_agree2b
    t "R-Right… No wonder you were writing for hours."

    show keitaro grin1 at left2
    voice audio.keitaro_v_compassion11
    k "Haha, don’t worry, it was pretty relaxing! How about you though, aren’t you gonna do something tonight? "

    show taiga talking3 at right2
    voice audio.taiga2_v_disagree1c
    t "Nah, after that eating contest with Hiro and Yoichi, I just wanna chill."

    voice audio.eduard_v_taiga11
    e "Taigaaaaaa~! I’m waiting for you to shampoo my hairrrr~~~"

    voice audio.lee_v_eduard5
    l "E-Eduard…! The water is not yet at the exact temperature Taiga prefers…! His first-ever shower with us deserves only the best! "

    show taiga annoyed2 at right2
    voice audio.taiga2_v_annoyed1b
    t "Ugh… Those two won’t let me catch a break…"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Haha, they’re making the most out of the new you, huh?"

    show taiga talking2 at right2
    voice audio.taiga2_v_disagree2b
    t "Just ‘cause I’m being nice doesn’t mean that I have to do a bunch of stuff for them!"

    show keitaro playful1 at left2
    voice audio.keitaro_v_scheming1b
    k "Hehe, well at least you got to spend time with everyone today!"

    show taiga talking3 at right2
    voice audio.taiga2_v_agree3c
    t "Yeah, it's been so long since I've hung out with so many people like that."

    show taiga talking5 at right2
    voice audio.taiga2_v_conjunction1a
    t "It reminded me of my first days here at Camp Buddy. To think that I’m finally getting a chance to enjoy it again is just so unbelievable."
    t "I’m gonna make sure your friends won’t regret giving me this chance to make it up to them!"

    hide keitaro_sleep
    hide keitaro playful1
    show keitaro2_sleep at left2
    show keitaro2 playful1 at left2
    voice audio.keitaro_v_laugh4
    k "That was cheesy, Taiga."

    hide taiga3_sleep
    hide taiga talking5
    show taiga_sleep at right2
    show taiga surprised1 at right2
    voice audio.taiga2_v_surprised2c
    t "Gah! I was being serious, you idiot!"

    hide keitaro2_sleep
    hide keitaro2 playful1
    show keitaro_sleep at left2
    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh6
    k "Hahaha! I’m just messing with you!"

    show taiga annoyed4 at right2
    voice audio.taiga_v_dumbass5
    t "Screw you, you dumbass! I’m gonna go get a shower!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Taiga! I’ll just tidy up our room a little bit while you guys are in there."

    hide taiga_sleep
    hide taiga annoyed4
    show taiga3_sleep at right2
    show taiga talking4 at right2
    voice audio.taiga2_v_goodbye2b
    t "Yeah, yeah. Catch you later. "

    hide taiga3_sleep
    hide taiga talking4
    with dissolve

    show keitaro_sleep at center
    show keitaro normal1 at center
    with move

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at center
    show keitaro2 relief1 at center
    voice audio.keitaro_v_relief4
    k "Whew… Taiga’s bunk sure is messy all the time…"

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "I guess he still has a habit of throwing his dirty laundry everywhere."

    hide keitaro2_sleep
    hide keitaro2 thinking1
    show keitaro_sleep at center
    show keitaro playful1 at center
    voice audio.keitaro_v_laugh4
    k "Oh well, I need to do laundry tomorrow, so I might as well pick all this up for him!"

    show keitaro surprised1 at center
    k "...!"

    show keitaro talking2 at center
    voice audio.keitaro_v_surprised6
    k "H-Huh? Isn’t this…?"

    show cg_fade at truecenter
    show fx taiga7_2 at fx_pos with dissolve

    voice audio.keitaro_v_oh4
    k "Oh, this looks like the bracelet that the scoutmaster gave us the other day…"

    voice audio.keitaro_v_thinking5a
    k "I’m pretty sure I have both our bracelets kept with me… and this looks pretty old too."

    voice audio.keitaro_v_oh3
    k "W-Wait… Didn’t Scoutmaster Yoshi say that he gave Taiga and Kieran one of these last year…?"

    hide cg_fade
    hide fx taiga7_2
    with dissolve

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at center
    show keitaro2 thinking2 at center
    voice audio.keitaro_v_thinking2
    k "Speaking of which… Taiga never really told me anything about him… even after all the things he said to me about last year…"
    k "He’s still not even mentioned Kieran once…"

    show keitaro2 worry1 at center
    voice audio.keitaro_v_unsure1
    k "Now I’m really curious… Is he is hiding something from me still…?"

    show keitaro2 thinking1 at center
    k "..."

    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh4
    k "Kinda makes me wonder about… his journal…"
    k "M-Maybe I’ll just take a quick peek while he is in the bathroom."

    jump day19_taiga_jmg3

label day19_taiga_afterjrnl:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_taiga_night lightson with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound night loop

    show keitaro_sleep at left
    show keitaro surprised1 at left
    show taiga3_towel at right2
    show taiga normal1 at right2
    voice audio.keitaro_v_surprised1b
    k "*gasp*"

    show keitaro_sleep at left2
    show keitaro worry1 at left2
    with move

    show taiga surprised1 at right2
    voice audio.taiga2_v_hey1b
    t "Oh, I thought you were gonna clean, Keitaro?"

    hide keitaro_sleep
    hide keitaro worry1
    show keitaro2_sleep at left2
    show keitaro2 awkward2 at left2
    voice audio.keitaro_v_well2
    k "A-Ahh…! W-Well… "

    show keitaro2_sleep at p4_1
    show keitaro2 awkward2 at p4_1
    show taiga3_towel at p4_2
    show taiga normal1 at p4_2
    with move

    show lee_sleep at p4_3
    show lee normal1 at p4_3
    show eduard_sleep at p4_4
    show eduard talking1 at p4_4
    with dissolve

    voice audio.eduard_v_boastful1
    e "I feel fabulouuuusssss~! Thanks for the full-body scrub, Taiga~! It was the best!"

    show lee talking2 at p4_3
    voice audio.lee_v_conjunction2b
    l "It was probably the most physical contact I’ve ever gotten in my puny nerdy existence…"

    hide taiga3_towel
    hide taiga normal1
    show taiga_towel at p4_2
    show taiga annoyed2 at p4_2
    voice audio.taiga_v_lee1
    t "Phrasing, Lee! Don’t give Keitaro the wrong idea here!"

    hide taiga_towel
    hide taiga annoyed2
    show taiga3_towel at p4_2
    show taiga talking4 at p4_2
    voice audio.taiga2_v_conjunction2b
    t "Anyway, Keitaro. You must be tired too. We can just clean up together tomorrow!"

    show keitaro2 talking2 at p4_1
    voice audio.keitaro_v_sure1
    k "A-Ah, yes, sure! Tomorrow sounds good…!"

    show taiga talking5 at p4_2
    voice audio.taiga2_v_agree1b
    t "I’ll get into something comfortable and go to bed. You should too! It’s already late anyways!"

    hide keitaro2_sleep
    hide keitaro2 talking2
    show keitaro_sleep at p4_1
    show keitaro talking1 at p4_1
    show keitaro_sweat1 at p4_1
    voice audio.keitaro_v_greeting6a
    k "R-Right! Good night, Taiga…!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}There’s still something missing from this story… And I keep getting interrupted every time I try and read the journal…{/i}"
    k "{i}But it seems like Taiga and Kieran were starting to fall apart as camp went on… And they seemed like such close friends at the beginning…{/i}"
    k "{i}Why do I feel like something bad is going to happen in the next entries? I’ll have to check again later and see…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day20_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
