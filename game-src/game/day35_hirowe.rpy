label day35_hirowe:
    $ day = timeline_day35
    $ day_num = "Day 35"
    $ time = timeline_timeday
    $ location = location_entrance
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    k "{i}Ever since our talk at the pier, Hiro and I have been a little distant from each other... {/i}"
    k "{i}Before I knew it, it was time for us to leave Camp Buddy, but things never got the chance to settle between us.{/i}"
    k "{i}I had hoped Hiro and I wouldn't part ways like this...{/i}"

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

    show keitaro_casual at center
    show keitaro smile1 at center
    k "{i}(Standing here where everything started, I realize how far I’ve come since joining Camp Buddy.){/i}"
    k "{i}I(Remembering all of the events that happened during my stay here… it all feels just like yesterday.){/i}"

    show keitaro normal1 at center
    k "{i}(Making new friends… Going out on adventures… Doing exciting camp activities… Celebrating and partying like a big family…){/i}"
    k "{i}(It’s amazing what can happen in such a short period of time.){/i}"

    show keitaro compassion2 at center
    k "{i}(I used to feel afraid when I think that I might forget all of these things in the future…){/i}"
    k "{i}(But this place has made me realize that what’s truly important is to enjoy the moment to the fullest with the people around me.){/i}"

    show keitaro_casual at left2
    show keitaro compassion2 at left2
    with move

    show hiro_casual at right2
    show hiro talking1 at right2
    with dissolve

    voice audio.hiro_v_keitaro1
    hi "Hey, Keitaro! Why are you just standing here? Everyone’s already left!"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! I was just thinking about how much fun we had here in Camp Buddy."
    k "Do you think we’ll ever be able to attend Camp Buddy again?"

    hide hiro_casual
    hide hiro talking1
    show hiro2_casual at right2
    show hiro2 awkward3 at right2
    voice audio.hiro_v_conjunction2c
    hi "Well… We both know I can’t next year."

    show keitaro talking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Who knows? Maybe your mom will recover soon!"

    hide hiro2_casual
    hide hiro2 awkward3
    show hiro_casual at right2
    show hiro laugh1 at right2
    voice audio.hiro_v_laugh1
    hi "Haha! I sure hope so!"

    khi "..."

    hide hiro_casual
    hide hiro laugh1
    show hiro2_casual at right2
    show hiro2 sad4 at right2
    voice audio.hiro_v_thinking2c
    hi "U-Umm… Keitaro?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_greeting2
    k "What’s up, Hiro?"

    show hiro2 confused1 at right2
    voice audio.hiro_v_thinking3a
    hi "About the other day… I know I haven’t talked to you much since then…"
    hi "But I’ve been doing a lot of thinking… And I wanted to apologize for the way I acted and the things I said…"

    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "Ah...! P-Please don’t worry about that! I… I’m sorry for what happened back then too…"
    k "I’m sorry if I said some things that might have hurt you…"

    show hiro2 compassion2 at right2
    voice audio.hiro_v_compassion2
    hi "No, it’s alright… I understand why you had to say those things… And I really am over it."
    hi "I just didn’t want our last day here to be awkward is all…"

    hide keitaro_casual
    hide keitaro panic2
    show keitaro2_casual at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "Well… I’m actually more worried about you, Hiro…"
    k "You’re not upset, are you?"

    hide hiro2_casual
    hide hiro2 compassion2
    show hiro_casual at right2
    show hiro talking2 at right2
    voice audio.hiro_v_disagree2
    hi "Of course not! L-Like I said, I’m already over it."

    show hiro laugh2 at right2
    voice audio.hiro_v_laugh2
    hi "I’m actually just relieved you didn’t get mad at me after I lied to you like that."
    hi "That’s the reason I’m apologizing now…"

    hide keitaro2_casual
    hide keitaro2 worry1
    show keitaro_casual at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_hiro7
    k "I told you already, Hiro. I understand why you did that."

    show hiro sad1 at right2
    voice audio.hiro_v_keitaro10
    hi "Keitaro…"

    show hiro compassion3 at right2
    voice audio.hiro_v_gratitude2
    hi "Thank you for always doing your best to understand me!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh4
    k "We’re best friends, remember?"

    show hiro talking2 at right2
    voice audio.hiro_v_agree2e
    hi "R-Right!"

    play sound carbeep
    show hiro surprised1 at right2

    hi "Oh! That’s my ride…!"

    hide keitaro_casual
    hide keitaro kaugh1
    show keitaro2_casual at left2
    show keitaro2 talking2 at left2
    voice audio.keitaro_v_thinking1
    k "Your aunt is taking you straight to the capital?"

    show hiro talking2 at right2
    voice audio.hiro_v_agree4b
    hi "Yeah… It looks like they already moved all our stuff there while I was at camp."

    show keitaro2 compassion3 at left2
    voice audio.keitaro_v_thinking5a
    k "So… I guess this is goodbye for us, huh?"

    voice audio.hiro_v_agree4b
    hi "Yeah…"
    hi "I’m gonna miss you so much, Keitaro."

    hide keitaro2_casual
    hide keitaro2 compassion2
    show keitaro_casual at left2
    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh4
    k "Me too, Hiro."

    play sound carbeep
    show keitaro surprised3 at left2
    k "Now, go! Your aunt is calling for you!"

    show hiro talking2 at right2
    voice audio.hiro_v_thinking3a
    hi "I’ll contact you as soon as I get there, alright?!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_sure1
    k "Sure thing, Hiro!"

    show hiro talking1 at right2
    voice audio.hiro_v_goodbye1
    hi "Bye, Keitaro!"

    voice audio.keitaro_v_goodbye1
    k "Take care!"

    show hiro surprised1 at right2
    voice audio.hiro_v_surprised1a
    hi "Ah… Before I go…"
    hi "I..."

    show hiro talking2 at right2
    voice audio.hiro_v_confident2
    hi "I promise I’ll have enough courage to tell you everything the next time we meet, Keitaro!!!"

    hide hiro_casual
    hide hiro surprised1
    with dissolve

    show keitaro_casual at center
    show keitaro talking1 at center
    with move

    hide keitaro_casual
    hide keitaro talking1
    show keitaro2_casual at center
    show keitaro2 normal1 at center
    k "..."
    k "{i}(I could say the same thing, Hiro…){/i}"

    show keitaro2 compassion1 at center
    k "{i}(I guess, in the end… I couldn’t bring myself to tell you how I feel about you, either…){/i}"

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
    k "{i}I've been so busy with my school life that it’s been rare for me to keep in touch with Hiro or any of the friends I met in Camp Buddy.{/i}"
    k "{i}Unfortunately, Mrs. Akiba’s condition hasn’t improved since then, and Hiro has always been busy taking care of her.{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}I received mail from Camp Buddy right after the school semester ended, inviting me to join again this summer.{/i}"
    k "{i}But I thought to myself…{/i}"
    k "{i}What’s the point of coming back if Hiro won’t be there with me…?{/i}"
    k "{i}Things will never be the same without him…{/i}"
    k "{i}And with that, I decided to decline the offer, and let things stay as they are.{/i}"

    $ renpy.pause (2.0, hard=True)
    k "{i}I guess everything that happened last summer… {/i}"
    k "{i}May have just been the greatest memory I will someday forget…{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg white with dissolve
    $ renpy.pause (3.0, hard=True)

    $ persistent.routes_completed.append("hiro")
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
