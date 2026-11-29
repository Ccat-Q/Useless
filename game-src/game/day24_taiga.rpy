label day24_taiga:
    $ day = timeline_day24
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music adventure loop
    play bgsound birds loop

    show taiga3_camp at left2
    show taiga normal1 at left2
    show kieran_camp at right2
    show kieran surprised6 at right2
    voice audio.kieran_v_scared2f
    ki "W-Wait - you climbed down the side of a waterfall to fetch his camera?!"

    show taiga talking3 at left2
    voice audio.taiga2_v_agree3c
    t "Yeah, but it wasn’t that steep… I guess it was kinda dangerous though."

    show kieran worry3 at right2
    voice audio.kieran_v_relief1c
    ki "Man, the scoutmasters must have been furious when they caught you."

    hide taiga3_camp
    hide taiga talking3
    show taiga2_camp at left2
    show taiga2 worry2 at left2
    voice audio.taiga2_v_conjunction1c
    t "Well, yeah… I really hit their limit that time."

    show kieran confused1 at right2
    voice audio.kieran_v_thinking1a
    ki "I guess you must’ve really felt bad about it… At least it seems fixed now and everything’s alright?"

    hide taiga2_camp
    hide taiga2 worry2
    show taiga3_camp at left2
    show taiga talking3 at left2
    voice audio.taiga2_v_agree3b
    t "Yeah…! Aiden was able to repair it and things went back to normal not long after that whole thing."

    show taiga3_camp at center
    show taiga smile1 at center
    show kieran_camp at right
    show kieran normal1 at right
    with move

    show keitaro_camp_camera at left
    show keitaro talking1 at left
    with dissolve

    voice audio.keitaro_v_greeting2
    k "Hey guys! I just finished getting dressed."

    show taiga talking4 at center
    voice audio.taiga2_v_greeting2c
    t "Oh, hey, Keitaro! I was just telling Kieran about all the waterfall stuff!"

    hide keitaro_camp_camera
    hide keitaro talking1
    show keitaro2_camp_camera at left
    show keitaro2 awkward1 at left
    voice audio.keitaro_v_isee1
    k "A-Ah, I see…"

    show taiga talking2 at center
    voice audio.taiga2_v_conjunction2c
    t "By the way, Keitaro, you don’t have any pics of Kieran, do you? You should add him to your album!"

    show keitaro2 talking2 at left
    voice audio.keitaro_v_sure2
    k "S-Sure, I don’t mind taking one…! He can keep it as a souvenir too."

    show kieran amazed1 at right
    voice audio.kieran_v_amazed1d
    ki "Oh wow, that sounds nice! I’d love that! Can I have mine taken with you though?"

    hide keitaro2_camp_camera
    hide keiatro2 talking2
    show keitaro_camp_camera at left
    show keitaro confused3 at left
    voice audio.keitaro_v_surprised6
    k "W-With me…?"

    show taiga annoyed4 at center
    voice audio.taiga_v_keiran27
    t "Come on, Kieran. Don’t make this awkward for Keitaro."

    show keitaro talking2 at left
    voice audio.keitaro_v_compassion9
    k "I-It’s fine, Taiga! I’d like to have a picture with Kieran too."

    show taiga talking3 at center
    voice audio.taiga2_v_agree2a
    t "Alright then, gimme that and I’ll take one for you guys!"

    show taiga3_camp at left
    show taiga normal1 at left
    with move

    hide keitaro_camp_camera
    hide keitaro talking2
    show keitaro_camp at left
    show keitaro normal2 at left
    with dissolve

    show taiga3_camp at center
    show taiga talking1 at center
    with move

    voice audio.taiga2_v_request2a
    t "Now scoot over, you two!"

    show taiga3_camp at right
    show taiga normal1 at right
    show kieran_camp at left2
    show kieran smile1 at left2
    with move

    play sound camerashot
    show keitaro surprised1 at left
    voice audio.keitaro_v_surprised1b
    k "W-Wah…!" with flash

    show taiga normal4 at right
    voice audio.taiga2_v_agree1a
    t "There!"

    show kieran_camp at center
    show kieran amazed1 at center
    with move

    voice audio.kieran_v_impressed1b
    ki "Oh, cool…! It’s printing the picture already?"

    show keitaro talking2 at left
    voice audio.keitaro_v_agree2
    k "Ah yeah, it’s an instant camera, Kieran!"

    show taiga3_camp at right2
    show taiga talking4 at right2
    with move

    voice audio.taiga2_v_here1b
    t "Here you go, Kieran."

    show kieran amazed2 at center
    voice audio.kieran_v_amazed1b
    ki "Wow! We look pretty good here, don’t you think?"

    show taiga playful2 at right2
    voice audio.taiga_v_annoyed4a
    t "Psh. Could be better, you two look so awkward."

    show kieran awkward10 at center
    voice audio.kieran_v_conjunction5c
    ki "W-Well… You were supposed to count down before taking the picture…"

    show taiga annoyed2 at right2
    voice audio.taiga_v_confused1b
    t "How was I supposed to know that? I’m not a photographer!"

    show kieran talking3 at center
    voice audio.kieran_v_taiga2a
    ki "Now I really want one with you too, Taiga!"
    ki "Can you take one of us too, Keitaro? Just for a keepsake!"

    show taiga3_camp at right
    show taiga annoyed4 at right
    with move

    hide keitaro_camp
    hide keitaro talking2
    show keitaro_camp_camera at left
    show keitaro normal1 at left
    with dissolve

    voice audio.taiga2_v_annoyed1d
    t "Sheesh, Kieran. That’s not even your film or camera…"

    show keitaro laugh2 at left
    voice audio.keitaro_v_compassion9
    k "Haha, it’s alright, Taiga! I still have a lot more film. "
    k "And Kieran is right, you two should have a picture together. It’s been awhile since you two reunited after all…! "

    show kieran angry3 at center
    voice audio.kieran_v_rush3c
    ki "Come on, Taiga! We’ve never taken a picture of the two of us together!"

    show taiga sigh2 at right
    voice audio.taiga_v_sigh1
    t "*sight* Alright, fine! "

    show keitaro talking2 at left
    voice audio.keitaro_v_hey2a
    k "Okay, huddle up, you two…!"

    show kieran_camp at right2
    show kieran smile1 at right2
    with move

    show taiga smile1 at right
    show keitaro talking1 at left
    voice audio.keitaro_v_saycheese1
    k "Say cheese!"

    play sound camerashot
    with flash
    $ renpy.pause (1.0, hard=True)
    show keitaro amazed2 at left
    voice audio.keitaro_v_goodshot2
    k "That was a good shot! "

    show keitaro laugh1 at left
    k "Haha, you two look good together."

    show kieran_camp at center
    show kieran amazed2 at center
    with move

    voice audio.kieran_v_amazed1d
    ki "Wow… I can’t believe I have two souvenirs already!"

    show kieran smile1 at center
    voice audio.kieran_v_gratitude1h
    ki "I’ll treasure these forever! Thank you, Keitaro!"

    show taiga annoyed2 at right
    voice audio.taiga2_v_rush2c
    t "Now let’s get moving before either of you start talking cheesy. We have a long day ahead of us, after all."

    show keitaro talking1 at left
    voice audio.keitaro_v_agree5a
    k "O-Oh yeah! Scoutmaster Yoshi must be waiting for us! Let me just put my camera away!"

    show kieran talking3 at center
    voice audio.kieran_v_agree8h
    ki "Yeah, you wouldn’t want Taiga to break that again~"

    show taiga annoyed2 at right
    voice audio.taiga_v_keiran27
    t "Fuck you, Kieran. That was a low blow!"

    show keitaro laugh2 at left
    voice audio.keitaro_v_laugh3
    k "Hahaha!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_fixed_day_lumber with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop

    show keitaro_camp at p5_1
    show keitaro normal1 at p5_1
    show kieran_camp at p5_2
    show kieran normal1 at p5_2
    show taiga3_camp at p5_3
    show taiga normal1 at p5_3
    show yoshinori_camp at p5_4
    show yoshinori talking1 at p5_4
    show aiden_camp3 at p5_5
    show aiden normal1 at p5_5
    voice audio.yoshinori_v_goodmorning1a
    yo "Good morning, scouts! "

    show taiga confused2 at p5_3
    voice audio.taiga2_v_thinking2b
    t "Is it me or is there more wood here than yesterday?"

    show yoshinori talking2 at p5_4
    voice audio.yoshinori_v_agree2b
    yo "Ah, yes! Like I said yesterday, I went ahead and prepared the planks we needed!"
    yo "Since we’re almost done here, I figured we might have time to work on the beddings, so I made sure there’s enough wood for that!"

    show kieran talking2 at p5_2
    voice audio.kieran_v_oh1b
    ki "Looks like Sir Aiden is here to help us today too!"

    show yoshinori talking1 at p5_4
    voice audio.yoshinori_v_agree4a
    yo "Yes! Aiden helped me cut all these this morning."
    yo "Anyway, these are the materials we’ll need to assemble the beds! All we have to do is set them all up."

    show aiden tired2 at p5_5
    voice audio.aiden_v_relief1
    a "But man, today is extra hot… Even out here… "

    show yoshinori talking5 at p5_4
    voice audio.yoshinori_v_agree1a
    yo "Yeah… The weather report said it’ll be scorching today, so I hope you guys are prepared."

    show aiden confident3 at p5_5
    voice audio.aiden_v_compassion3b
    a "Don’t worry, I’ve put some nice iced water and juices here in the cooler if you guys need to beat the heat."
    a "And if you’re still hot, let it all hang loose like I do! "

    show taiga playful2 at p5_3
    voice audio.taiga_v_annoyed3b
    t "I’m not even surprised you’re not wearing a shirt. And it’s not like we haven’t seen you in less either."

    show yoshinori talking3 at p5_4
    voice audio.yoshinori_v_conjunction7b
    yo "E-Ehem… Anyway, thanks for the help, Aiden. "

    show aiden talking1 at p5_5
    voice audio.aiden_v_response1
    a "Don’t mention it! I have to get back in the kitchen after all. Hiro’s probably waiting on me!"
    a "You guys have fun today! Seeya!"

    hide aiden_camp3
    hide aiden talking1
    with dissolve

    show keitaro_camp at p4_1
    show keitaro thinking2 at p4_1
    show kieran_camp at p4_2
    show kieran normal1 at p4_2
    show taiga3_camp at p4_3
    show taiga normal1 at p4_3
    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    with move

    voice audio.keitaro_v_thinking5a
    k "So… we’ll be making beds today, sir?"

    show yoshinori talking2 at p4_4
    voice audio.yoshinori_v_agree4a
    yo "Yes! Most of the pieces are already cut into their proper sizes! "
    yo "The overall frame is ready to be assembled and just needs to be nailed together."

    show taiga thinking2 at p4_3
    voice audio.taiga2_v_thinking2a
    t "I looked at the blueprints yesterday too and they seem pretty simple."

    show yoshinori confident1 at p4_4
    voice audio.yoshinori_v_conjunction4a
    yo "I actually designed these beds myself! Here, I made each of you a copy!"

    show yoshinori_camp at p4_3
    show yoshinori excited1 at p4_3
    with move

    show yoshinori_camp at p4_4
    show yoshinori normal1 at p4_4
    with move

    show keitaro amazed1 at p4_1
    voice audio.keitaro_v_amazed2
    k "Wow… I can’t believe you made these, sir. They look so detailed."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_happy3
    yo "Sir Goro had the scouts engaged in woodworking back in my day, so I’m happy I put that into practice!"

    show taiga excited2 at p4_3
    voice audio.taiga2_v_impressed1c
    t "Cool, who knew you had this trick up your sleeve?"

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_laugh1
    yo "Haha! Anyway, since there are four bunk beds per cabin, we can split the work evenly."
    yo "I’ll start with the first bed, and you boys can work as a team on the next one!"
    yo "Think you guys can handle it?"

    show taiga grin1 at p4_3
    voice audio.taiga2_v_agree3b
    t "Yeah! Leave it to us. We’ll get it done."

    show yoshinori talking1 at p4_4
    voice audio.yoshinori_v_impressed4
    yo "Excellent! Just let me know if you have any questions! I’ll be right over here!"

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show keitaro_camp at left
    show keitaro normal1 at left
    show kieran_camp at center
    show kieran normal1 at center
    show taiga3_camp at right
    show taiga normal4 at right
    with move

    voice audio.taiga2_v_rush2b
    t "Let’s get started then? "

    show kieran talking3 at center
    voice audio.kieran_v_agree2b
    ki "Alright! Since you understand the blueprint, you can lead us, Taiga."

    show keitaro talking1 at left
    voice audio.keitaro_v_agree2
    k "Yeah! I’ll go get the tools!"

    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    scene cg black with fade
    k "{i}We began building the bed with Taiga guiding us through the blueprint.{/i}"
    k "{i}The assembly was going smoothly, but it was almost too hot to work, even in the shaded cabin.{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_cabin_fixed_day_lumber with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music old_friend loop

    show keitaro_camp at left
    show keitaro normal2 at left
    show kieran_camp at center
    show kieran relief2 at center
    show taiga3_camp at right
    show taiga normal1 at right
    voice audio.kieran_v_relief1e
    ki "Whew… I know we just started building, but I’m running out of breath really quickly."

    show keitaro talking2 at left
    voice audio.keitaro_v_oh4
    k "Oh… I thought I was the only one feeling like that."

    show taiga talking2 at right
    voice audio.taiga2_v_conjunction3b
    t "Aiden did say today was gonna be hot. "

    show kieran thinking1 at center
    voice audio.kieran_v_thinking6b
    ki "We’re already out of cold drinks… and we’re barely halfway done building the bed."

    show keitaro worry1 at left
    voice audio.keitaro_v_conjunction2c
    k "Also… the hammer is getting slippery since my palms keep sweating."

    show taiga worry1 at right
    voice audio.taiga_v_agree5a
    t "Plus, the sun’s not going anywhere seems like. We haven’t had a single cloud cover us either."

    show keitaro talking3 at left
    voice audio.keitaro_v_agree6a
    k "Yeah… It’s like an oven inside the cabin since we’re not getting any breeze."

    show kieran confused2 at center
    voice audio.kieran_v_conjunction4b
    ki "Hmm… Well, I don’t know about you guys, but I can’t keep working like this."
    ki "I think Sir Aiden was onto something with the whole working half-naked thing."

    show taiga annoyed2 at right
    voice audio.taiga_v_suspicious2
    t "Are you sure that’s not just some pervy excuse to get us all to strip?"

    show kieran angry2 at center
    voice audio.kieran_v_hey5b
    ki "H-Hey! I don’t see you coming up with anything better!"

    show taiga playful2 at right
    voice audio.taiga_v_scheming4
    t "Riiight~"

    show kieran tired5 at center
    voice audio.kieran_v_annoyed1i
    ki "Whatever, Taiga. It’s not like I’m gonna strip naked… I’m just gonna take my shirt off. "

    hide kieran_camp
    hide kieran tired5
    show kieran_camp2 at center
    show kieran relief2 at center
    with dissolve

    show taiga awkward1 at right
    show keitaro awkward1 at left
    voice audio.kieran_v_relief1e
    ki "Fwahh… That’s so much better…"
    ki "You guys should try it - even a little draft helps a lot."

    show kieran laugh1 at center
    voice audio.kieran_v_laugh3a
    ki "Now I know why Sir Aiden does this all the time."

    show taiga sigh2 at right
    voice audio.taiga_v_sigh2
    t "*sigh* Fine. I’m not gonna let you look stupid here as the only one without a shirt."

    hide taiga3_camp
    hide taiga sigh2
    show taiga3_camp3 at right
    show taiga normal2 at right
    with dissolve

    show kieran laugh2 at center
    voice audio.kieran_v_laugh1e
    ki "Hehe, doesn’t that feel good?"

    show taiga thinking3 at right
    voice audio.taiga2_v_agree3c
    t "Yeah, yeah, I guess."

    show taiga confused1 at right
    voice audio.taiga_v_keitaro1c
    t "What about you, Keitaro? Don’t you wanna get comfy?"

    hide keitaro_camp
    hide keitaro talking3
    show keitaro2_camp at left
    show keitaro2 worry2 at left
    voice audio.keitaro_v_well2
    k "A-Ah… Well…"

    show taiga playful2 at right
    voice audio.taiga2_v_here1b
    t "Here, let me help you. "

    show taiga3_camp3 at left
    show taiga grin1 at left
    with move

    hide keitaro2_camp
    hide keitaro2 worry2
    show keitaro_camp3 at left
    show keitaro surprised1 at left
    with dissolve

    show taiga3_camp3 at right
    show taiga grin1 at right
    with move

    voice audio.keitaro_v_surprised1b
    k "W-Wah, Taiga…!"

    show taiga annoyed4 at right
    voice audio.taiga2_v_rush1a
    t "Don’t act so shy. We’ve all seen each other’s dicks."

    show kieran worry4 at center
    voice audio.kieran_v_taiga10c
    ki "S-Shhh, Taiga…! Scoutmaster Yoshi’s right over there…"

    hide keitaro_camp3
    hide keitaro surprised1
    show keitaro2_camp3 at left
    show keitaro2 confused2 at left
    voice audio.keitaro_v_thinking2
    k "A-And is it really okay to work without our shirts on…?"

    show taiga talking1 at right
    voice audio.taiga2_v_annoyed1c
    t "He won’t mind. Don’t make it such a big deal, you two."
    t "Now come on, let’s get back to work."

    show kieran talking3 at center
    voice audio.kieran_v_agree1d
    ki "Alright! I already feel much more energized now too!"

    show taiga thinking2 at right
    voice audio.taiga2_v_thinking2b
    t "Since we finished the first frame, we just need to attach everything onto the base."
    t "I think we can finish this faster by building different parts on our own and assembling them all together in the end."

    hide keitaro2_camp3
    hide keitaro2 confused2
    show keitaro_camp3 at left
    show keitaro talking2 at left
    voice audio.keitaro_v_agree5a
    k "Oh, okay!"

    show taiga excited1 at right
    voice audio.taiga2_v_idea1a
    t "Keitaro and I can work on the legs, and Kieran, you can do the slats that hold the bed!"

    show kieran talking2 at center
    voice audio.kieran_v_agree14g
    ki "Got it!"

    show keitaro_camp3 at p4_1
    show keitaro normal2 at p4_1
    show taiga3_camp3 at p4_2
    show taiga worry1 at p4_2
    show kieran_camp2 at p4_4
    show kieran normal1 at p4_4
    with move

    $ renpy.pause (1.0, hard=True)
    voice audio.taiga2_v_compassion1a
    t "So, Keitaro, what’s bugging you?"

    show keitaro surprised1 at p4_1
    voice audio.keitaro_v_surprised6
    k "Huh?! Where did that come from?!"

    show taiga annoyed4 at p4_2
    voice audio.taiga2_v_sarcastic1b
    t "Come on, you’re so easy to read. You’ve been acting weird since yesterday."
    t "I know you told us nothing’s wrong, but I can tell something’s up, so there’s no use hiding it."

    $ shuffle_menu()
    $ working = False
    menu:
        t "I know you told us nothing’s wrong, but I can tell something’s up, so there’s no use hiding it.{fast}"
        "I was worried about the fundraiser...":
            $ working = True
            $ score_taiga -= 1
            $ score_taigatop +=1
            hide keitaro_camp3
            hide keitaro surprised1
            show keitaro2_camp3 at p4_1
            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_aah2
            k "A-Ah… I’ve just been worried about the fundraiser…"

            show taiga confused1 at p4_2
            voice audio.taiga2_v_doubt1b
            t "Really? Why would you be worried about that?"
            t "Do you not like the activity or something?"

            hide keitaro2_camp3
            hide keitaro2 worry1
            show keitaro_camp3 at p4_1
            show keitaro worry3 at p4_1
            voice audio.keitaro_v_denial7a
            k "N-No, it’s not that!"

            show taiga thinking1 at p4_2
            voice audio.taiga2_v_thinking1d
            t "Then what is it? You don’t have to lie to-"
        "I haven't been sleeping well.":
            $ working = True
            $ score_taigabot += 1
            hide keitaro_camp3
            hide keitaro surprised1
            show keitaro2_camp3 at p4_1
            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_aah2
            k "A-Ah… I just haven’t been sleeping well…"

            show taiga talking2 at p4_2
            voice audio.taiga2_v_agree3a
            t "Yeah, that much is obvious. You’ve been waking up before me, which never happens."
            t "But what’s on your mind that’s making you lose sleep?"

            show keitaro2 confused3 at p4_1
            voice audio.keitaro_v_well2
            k "W-Well-"
        "I'm not used to Kieran yet.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            hide keitaro_camp3
            hide keitaro surprised1
            show keitaro2_camp3 at p4_1
            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_well2
            k "W-Well, I guess I’m just not used to Kieran being around yet…"

            show taiga confused1 at p4_2
            voice audio.taiga2_v_doubt1a
            t "Oh…? I thought you weren’t really shy around new people…"

            show keitaro2 shy1 at p4_1
            voice audio.keitaro_v_denial7a
            k "I-I’m not, the thing is…"
        "I feel a little awkward...":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            hide keitaro_camp3
            hide keitaro surprised1
            show keitaro2_camp3 at p4_1
            show keitaro2 worry1 at p4_1
            voice audio.keitaro_v_well2
            k "W-Well, honestly, I feel a little awkward..."

            show taiga shy1 at p4_2
            voice audio.taiga2_v_thinking1d
            t "It must be because of Kieran, huh…?"

            hide keitaro2_camp3
            hide keitaro2 worry1
            show keitaro_camp3 at p4_1
            show keitaro worry3 at p4_1
            voice audio.keitaro_v_disagree3a
            k "D-Don’t get me wrong, it’s not his fault at all…!"
            k "I guess I’m just-"

    hide keitaro2_camp3
    hide keitaro2 shy1
    show keitaro_camp3 at p4_1
    show keitaro surprised1 at p4_1
    show taiga surprised2 at p4_2
    show kieran pain1 at p4_4
    voice audio.kieran_v_surprised5d
    ki "O-Oww!!" with vpunch

    show taiga3_camp3 at p4_3
    show taiga worry4 at p4_3
    with move

    voice audio.taiga_v_rage1
    t "Crap, your finger is bleeding…"

    show kieran worry4 at p4_4
    voice audio.kieran_v_apology1c
    ki "I-I’m sorry…! I guess I wasn’t paying enough attention…"

    show taiga normal1 at p4_3
    voice audio.taiga2_v_thinking2a
    t "It looks like a small cut… Good thing it’s not too serious."

    show kieran sad1 at p4_4
    ki "..."

    voice audio.taiga2_v_keitaro2c
    t "Keitaro, you have bandages with you, right?"

    show keitaro_camp3 at p4_2
    show keitaro talking2 at p4_2
    with move

    voice audio.keitaro_v_agree4a
    k "A-Ah, yes! I always keep some in my pocket."

    show cg_fade at truecenter
    show fx taiga15 at fx_pos with dissolve

    voice audio.taiga2_v_here1a
    t "Here. This’ll stop the bleeding at least."

    voice audio.kieran_v_gratitude2g
    ki "Thanks, Taiga…"

    voice audio.taiga2_v_hey1d
    t "Be more careful next time, okay?"

    voice audio.kieran_v_agree12f
    ki "I-I will…!"

    hide cg_fade
    hide fx taiga15
    with dissolve

    hide kieran_camp2
    hide kieran sad1
    show kieran_camp2_blush1 at p4_4
    show kieran compassion1 at p4_4
    show yoshinori_camp at p4_1
    show yoshinori talking2 at p4_1
    with dissolve

    voice audio.yoshinori_v_compassion3a
    yo "What’s going on? Everything alright?"

    show kieran talking1 at p4_4
    voice audio.kieran_v_yessir3b
    ki "O-Oh… Y-Yes, sir…"

    show taiga worry1 at p4_3
    voice audio.taiga2_v_conjunction3b
    t "Kieran just had a little accident with the hammer, but Keitaro had a bandage so I just patched it up for him."

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_impressed3
    yo "Ah, I see. Great work being prepared, you two! And Kieran, make sure you’re extra cautious around these tools. "

    hide kieran_camp2_blush1
    hide kieran talking1
    show kieran_camp2 at p4_4
    show kieran talking2 at p4_4
    voice audio.kieran_v_yessir1d
    ki "Y-Yes, sir…!"

    show yoshinori confused2 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "Will you be able to continue work?"

    show kieran talking6 at p4_4
    voice audio.kieran_v_agree12c
    ki "Yes, it’s not a problem, sir! Thanks, guys."

    hide yoshinori_camp
    hide yoshinori confused2
    show yoshinori2_camp at p4_1
    show yoshinori2 laugh1 at p4_1
    voice audio.yoshinori_v_impressed4
    yo "Ah, this is truly a great example of the Buddy Law!"
    yo "Always being ready for anything, helping a buddy in need, and showing a bright smile on your face!"

    hide taiga3_camp3
    hide taiga talking2
    show taiga2_camp3 at p4_3
    show taiga2 annoyed4 at p4_3
    voice audio.taiga2_v_annoyed1d
    t "Ugh, sometimes I forget you’re just as cheesy as Keitaro…"

    hide yoshinori2_camp
    hide yoshinori2 laugh1
    show yoshinori_camp at p4_1
    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_conjunction7b
    yo "Haha, anyways, since everything’s alright, let’s all get back to work!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}We resumed building the beds, with Scoutmaster Yoshi helping this time to make sure there were no more accidents.{/i}"
    k "{i}It took the whole day, but we finally finished all the repairs and construction!{/i}"
    play sound hammer
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ time_transition_day_to_sunset()

    scene bg_cabin_fixed_sunset_beds with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music red_tiger_casual loop

    show keitaro_camp3 at p4_1
    show keitaro normal1 at p4_1
    show taiga3_camp3 at p4_3
    show taiga normal1 at p4_3
    show kieran_camp2 at p4_2
    show kieran amazed2 at p4_2
    show yoshinori_pants at p4_4
    show yoshinori normal1 at p4_4
    voice audio.kieran_v_amazed1c
    ki "Wow! We actually finished building and repairing everything!"

    show taiga talking5 at p4_3
    voice audio.taiga2_v_agree3a
    t "Yeah, this place looks awesome! It’s way better than when we started!"

    show kieran laugh2 at p4_2
    voice audio.kieran_v_laugh1b
    ki "Haha, I’m kinda jealous we aren’t staying in this cabin now."

    show yoshinori laugh1 at p4_4
    voice audio.yoshinori_v_impressed2
    yo "It was a lot of work, but it’s worth it! Good job, everyone!"

    show taiga confident4 at p4_3
    voice audio.taiga_v_heh4
    t "Heh, you couldn’t take the heat and took your shirt off too, huh?"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yoshinori compassion1 at p4_4
    voice audio.yoshinori_v_conjunction8b
    yo "Well, yes… It’s not like anyone else from the camp will barge in here-"

    show keitaro_camp3 at p5_2
    show keitaro surprised2 at p5_2
    show taiga3_camp3 at p5_4
    show taiga surprised5 at p5_4
    show kieran_camp2 at p5_3
    show kieran surprised2 at p5_3
    show yoshinori_pants at p5_5
    show yoshinori surprised2 at p5_5
    with move

    show yuri_camp at p5_1
    show yuri talking1 at p5_1
    with dissolve

    voice audio.yuri_v_greeting1
    yu "Hello boys~ Aiden asked me to deliver some food for- "

    play music red_tiger_fast loop
    hide yuri_camp
    hide yuri talking1
    show yuri2_camp at p5_1
    show yuri2 fangirl1 at p5_1
    voice audio.yuri_v_kyaa1
    yu "KYAAA!!!" with vpunch
    yu "I would’ve visited here much earlier if I’d known that this room was filled with sexy, half-naked workers!"

    show yuri2 fangirl10 at p5_1
    voice audio.yuri_v_omg1a
    yu "I haven’t seen so much skin since our wonderful, heavenly, glorious beach trip!"

    show yoshinori awkward2 at p5_5
    show yoshinori_sweat1 at p5_5
    voice audio.yoshinori_v_greeting3a
    yo "O-Oh… Hello, Yuri."

    show yuri2 fangirl9 at p5_1
    voice audio.yuri_v_icanttake2
    yu "Ahh… What is this delicious banquet I’ve stumbled on?! And I thought I was the one serving the food here!"

    show keitaro_camp3 at p5_1
    show keitaro awkward1 at p5_1
    show yuri2_camp at p5_2
    show yuri2 fangirl4 at p5_2
    with move

    hide keitaro_camp3
    hide keitaro awkward1
    show keitaro2_camp3 at p5_1
    show keitaro2 awkward1 at p5_1
    voice audio.yuri_v_kyaa1
    yu "Starting with our appetizer, we have our dear Keitaro serving that smooth and delectable physique, just the right amount of lightness… a total SNACC!"

    show yuri2_camp at p5_3
    show yuri2 fangirl2 at p5_3
    show kieran_camp2 at p5_2
    show kieran awkward9 at p5_2
    with move

    voice audio.yuri_v_toocute1
    yu "Next comes our enticing recruit - Kieran’s slim frame and gorgeously tanned skin gives off that exotic spice and heat! Truly the best accompaniment to excite your palate!"

    show yuri2_camp at p5_4
    show yuri2 fangirl8 at p5_4
    show taiga3_camp3 at p5_3
    show taiga awkward2 at p5_3
    with move

    voice audio.yuri_v_heavybreathing3
    yu "Going to our main course, the fiery Mr. Akatora serves the juiciness of his muscles glazed and seared to perfection! There’s a generous portion of six-pack abs to enjoy along with his entire MEAL of a body!"

    hide yoshinori_sweat1
    show yoshinori_anger at p5_5
    show yoshinori angry2 at p5_5
    voice audio.yoshinori_v_yuri4
    yo "Y-Yuri! That’s enough…!"

    show yuri2_camp at p5_5
    show yuri2 fangirl14 at p5_5
    show yoshinori_pants at p5_4
    show yoshinori angry2 at p5_4
    show yoshinori_anger at p5_4
    with move

    voice audio.yuri_v_yesplease1b
    yu "Of course, let’s not forget our dessert, Daddy Yoshi! Those marvelous muscles truly spoil you after a wonderful entrée. He’s the total CREAM to your PIE! "

    show yoshinori angry4 at p5_4
    voice audio.yoshinori_v_annoyed2
    yo "GAH! O-Okay, you’re done here, Yuri…!" with vpunch
    yo "We’ll take the food and you can leave."

    hide yoshinori_anger
    show yuri2 fangirl2 at p5_5
    voice audio.yuri_v_takenaway5
    yu "What? Nooo! I’m still enjoying my meal! There aren’t many chances like this!"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show yuri2_camp at p5_1
    show yuri2 fangirl2 at p5_1
    show yoshinori_pants at p5_2
    show yoshinori annoyed2 at p5_2
    show keitaro2_camp3 at p5_3
    show keitaro2 awkward1 at p5_3
    show kieran_camp2 at p5_4
    show kieran awkward1 at p5_4
    show taiga3_camp3 at p5_5
    show taiga awkward2 at p5_5
    with move

    hide yuri2_camp
    hide yuri2 fangirl2
    with moveoutleft

    voice audio.yoshinori_v_gratitude3d
    yo "Thank you for the food, Yuri."

    show yoshinori_pants at p4_1
    show yoshinori sigh1 at p4_1
    show keitaro2_camp3 at p4_2
    show keitaro2 awkward1 at p4_2
    show kieran_camp2 at p4_3
    show kieran awkward1 at p4_3
    show taiga3_camp3 at p4_4
    show taiga awkward2 at p4_4
    with move

    play music red_tiger_casual loop
    voice audio.yoshinori_v_sigh2
    yo "*sigh* You just can’t calm her down when she acts like that."

    show kieran compassion5 at p4_3
    voice audio.kieran_v_laugh4d
    ki "Ehehe, I guess I’ll have to get used to those kinds of spells from her…"

    show taiga relief2 at p4_4
    voice audio.taiga2_v_agree3b
    t "Heh, yeah. Even now, I’m still not used to her antics…"
    t "Back then, I thought that she was a huge pervert… But…"

    hide taiga3_camp3
    hide taiga talking3
    show taiga2_camp3 at p4_4
    show taiga2 thinking6 at p4_4
    t "..."

    show taiga2 annoyed4 at p4_4
    voice audio.taiga2_v_annoyed1a
    t "Nevermind, she is a pervert."

    show yoshinori sad1 at p4_1
    voice audio.yoshinori_v_apology1
    yo "I apologize about that. You all know how she can be when she sees male skin."

    show keitaro2 thinking1 at p4_2
    voice audio.keitaro_v_thinking2
    k "I’ve always wondered about it, but… has Ms. Yuri always been like that, Scoutmaster Yoshi?"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_conjunction8b
    yo "Well… she was already wild since I met her so… yes."
    yo "In fact, she is pretty mild right now… compared to the past where she would uhh…. what was the term…? ‘Ship’ any pair of males that she saw."

    hide taiga2_camp3
    hide taiga2 annoyed4
    show taiga3_camp3 at p4_4
    show taiga playful2 at p4_4
    voice audio.taiga2_v_laugh2a
    t "Hehe, sorry to break it to you, but she still does that."

    show yoshinori sigh1 at p4_1
    voice audio.yoshinori_v_sigh2
    yo "*sigh* "

    show yoshinori compassion1 at p4_1
    voice audio.yoshinori_v_thinking1
    yo "But as troublesome as she can get, there’s nobody else who can make me laugh out loud like she can. "
    yo "I guess without her, my life would be a little less colorful."

    hide keitaro2_camp3
    hide keitaro2 thinking1
    show keitaro_camp3 at p4_2
    show keitaro compassion3 at p4_2
    voice audio.keitaro_v_aww2
    k "That’s the sweetest thing I’ve heard you say about Ms. Yuri, sir…"

    show yoshinori talking3 at p4_1
    voice audio.yoshinori_v_conjunction8b
    yo "Now that I think about it… Yuri has given me a lot of advice in the past. "
    yo "Even though she acts crazy sometimes, she knows when things get serious and handles them like a real, responsible scoutmaster."

    show kieran laugh1 at p4_3
    voice audio.kieran_v_laugh3a
    ki "Haha, I barely know Ms. Yuri, but you guys seem to really like her!"

    show yoshinori talking2 at p4_1
    voice audio.yoshinori_v_conjunction7b
    yo "A-Anyway, why don’t we eat the meal she brought us? Looks like Aiden really went all out making it, after all!"

    show taiga talking4 at p4_4
    voice audio.taiga2_v_agree3b
    t "Oh, hell yeah, I’m starving! And these burgers look real good!"

    show kieran excited2 at p4_3
    voice audio.kieran_v_oh1d
    ki "And there’s even adobo again too! Wow, these trays have everything I could want!"

    show yoshinori grin1 at p4_1
    voice audio.yoshinori_v_agree2a
    yo "Yep! I made sure to tell Aiden to make you boys’ favorites, since I knew we were going to finish this cabin by the end of today!"

    show keitaro relief4 at p4_2
    voice audio.keitaro_v_relief5a
    k "It feels so satisfying looking around at what we accomplished in just three days. "

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_celebrate1
    yo "I honestly thought it would take us all week, but I guess with how productive we’ve been the past couple of days, we’re going at a fast pace!"

    show taiga talking3 at p4_4
    voice audio.taiga2_v_conjunction3a
    t "Well, the job is just starting, though! We still have two more cabins to repair, right?"

    show yoshinori talking1 at p4_1
    voice audio.yoshinori_v_agree1b
    yo "Indeed! The others nearby will need just as many renovations as this one!"
    yo "Once we have all three of these completed, we’ll be able to house more campers than ever!"

    show taiga excited2 at p4_4
    voice audio.taiga2_v_impressed3b
    t "Hell yeah! This was fun, so I’m ready!"

    show keitaro talking1 at p4_2
    voice audio.keitaro_v_agree2
    k "Me too!"

    show kieran excited2 at p4_3
    voice audio.kieran_v_excited2b
    ki "Count me in as well!"

    show yoshinori laugh1 at p4_1
    voice audio.yoshinori_v_encourage2
    yo "That’s the spirit, boys! For now, let’s enjoy our meal and get a full rest tonight!"
    yo "It’s going to be a busy week!"

    $ renpy.music.stop(channel='music', fadeout = 1.0)

    $ persistent.sx_unlocked.append("Fundraiser Montage")
    $ persistent.sx_unlocked.append("Cabin Repairs")
    play music greatest_memories_electric loop
    show montage_bg with fade
    show fx_montage1t with Dissolve(0.25)
    voice audio.keitaro_vst10_line1
    k "{i}Just like Scoutmaster Yoshi said, Taiga, Kieran, and I were busy repairing the other cabins throughout the week.{/i}"

    voice audio.keitaro_vst10_line2
    k "{i}It was tough work, but we all did our best and eventually, all three were ready for new campers! {/i}"

    show fx_montage2t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line5
    k "{i}Of course we weren’t the only ones busy during the week!{/i}"

    voice audio.keitaro_vsy10_line5
    k "{i}Hiro and Sir Aiden’s cookie booth was flooded with customers. They kept selling out cookies and kept baking new batches.{/i}"

    show fx_montage3t with Dissolve(0.25)
    voice audio.keitaro_vsy10_line7
    k "{i}Seeing how adorable the cookies were and how good they tasted, it’s no wonder they were a huge hit!{/i}"

    voice audio.keitaro_vsy10_line8
    k "{i}Who knew guys as manly as Hiro and Sir Aiden would be able to pull off something so cute and sweet a treat!{/i}"

    show fx_montage4t with Dissolve(0.25)
    voice audio.keitaro_vsy10_line9
    k "{i}Hunter’s group managed to finish making all their posters and then went around town with us hanging them up for everyone to see!{/i}"
    voice audio.keitaro_vsh10_line10
    k "{i}There were businesses all over that let them put up the advertisements - I’m pretty sure the whole town will get a chance to see them!{/i}"

    show fx_montage5t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11a
    k "{i}Poor Hunter was so tired after everything… Though Eduard really pushed him to make sure everything turned out perfect!{/i}"

    show fx_montage6t with Dissolve(0.25)
    voice audio.keitaro_vsn10_line9
    k "{i}Yoichi and Scoutmaster Yoshi pushed to contribute their own fair share of help to the camp through the week too.{/i}"

    voice audio.keitaro_vsn10_line10
    k "{i}Every day, they went door to door around town talking to everyone they could about donations and recruits who might be interested in joining.{/i}"

    show fx_montage7t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line7
    k "{i}Apparently, Yoichi had a lot of trouble talking to strangers, which made Scoutmaster Yoshi’s job difficult.{/i}"

    voice audio.keitaro_vsh10_line8
    k "{i}But he eventually got the hang of it, and their door to door was a success too!{/i}"

    show fx_montage8t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line11b
    k "{i}Oh! We also got to watch the virtual tour Natsumi, Seto, and Lee were making!{/i}"
    voice audio.keitaro_vsh10_line12
    k "{i}They posted it online, for all of Seto’s followers to see!{/i}"

    show fx_montage9t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line13
    k "{i}The video actually turned out to be hilarious… It wasn’t what I was expecting at all!{/i}"
    voice audio.keitaro_vsh10_line14
    k "{i}I couldn’t believe how popular Seto was online – because of his influence, the video went viral and was shared everywhere!{/i}"

    show fx_montage10t with Dissolve(0.25)
    voice audio.keitaro_vsh10_line17
    k "{i}Sir Goro was genuinely happy – it was the first time I had ever seen him smile like that.{/i}"
    voice audio.keitaro_vsh10_line18
    k "{i}I think that look of pride in his own camp suits him a lot better!{/i}"

    show fx_montage11t with Dissolve(0.25)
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

    jump day30_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
