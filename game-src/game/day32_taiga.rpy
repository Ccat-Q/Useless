label day32_taiga:
    $ day = timeline_day32
    $ location = location_cabin
    $ time = timeline_timeday
    scene bg_cabin_taiga_gloom with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show taiga2_sleep at center
    show taiga2 sad4 at center
    t "..."

    show taiga2_sleep at right2
    show taiga2 sad4 at right2
    with move

    show keitaro2_sleep at left2
    show keitaro2 tired3 at left2
    with dissolve

    voice audio.keitaro_v_mnn1a
    k "Nnn… "

    hide keitaro2_sleep
    hide keitaro2 tired3
    show keitaro_sleep at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh3
    k "O-Oh, Taiga…! You’re awake."

    show taiga2 sad1 at right2
    t "..."

    hide keitaro_sleep
    hide keitaro talking2
    show keitaro2_sleep at left2
    show keitaro2 thinking2 at left2
    k "{i}(It looks like he’s still upset about yesterday… Maybe I should try to distract him a little…){/i}"

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_taiga3
    k "A-Are we having an activity today? "

    show taiga2 talking2 at right2
    voice audio.taiga2_v_disagree1b
    t "No."

    show keitaro2 thinking2 at left2
    voice audio.keitaro_v_thinking1
    k "What about Eduard and Lee?"

    show taiga2 worry1 at right2
    voice audio.taiga2_v_conjunction3c
    t "They’re out having lunch."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_isee1
    k "I-I see…! "

    show taiga2 sad1 at right2
    t "..."

    show keitaro2 sad3 at left2
    k "{i}(I wish Taiga would just tell me what’s on his mind already… It hurts to see him like this…){/i}"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_taiga7
    k "I-I know you’re still thinking about yesterday… And if you want to talk about it, I-"

    hide taiga2_sleep
    hide taiga2 sad1
    show taiga3_sleep at right2
    show taiga sad2 at right2
    voice audio.taiga2_v_keitaro3b
    t "Kieran wouldn’t want us to make a big deal out of this."
    t "We’re only a few days ‘til the camp term ends, so let’s make it count."

    show taiga sad3 at right2
    voice audio.taiga2_v_goodbye2c
    t "I’ll go and get ready."

    hide taiga3_sleep
    hide taiga sad3
    with dissolve

    show keitaro2_sleep at center
    show keitaro2 sigh3 at center
    with move

    voice audio.keitaro_v_sigh4
    k "*sigh* Taiga’s pretending like everything’s fine, but I can tell he’s hiding how he really feels…"
    k "After all this time, I can’t believe he still doesn’t trust me with his thoughts…"

    show keitaro2 thinking2 at center
    voice audio.keitaro_v_thinking5a
    k "Eduard and Lee mentioned to me last night that Kieran departed suddenly last year as well…"
    k "And now that I know they were a couple and Kieran has feelings for Taiga still, that must have been what they talked about yesterday…"

    show keitaro2 worry3 at center
    voice audio.keitaro_v_worry2b
    k "It feels like the term’s going to end without Taiga telling me the truth about him and Kieran… "
    k "This is so frustrating… "

    show keitaro2 sad5 at center
    k "..."

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking2
    k "At this rate, the only way to find out is to read Taiga’s journal again…"
    k "There has to be some clue in there that will let me understand and help him…"

    show keitaro2_sleep at left
    show keitaro2 confused2 at left
    with move

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    play sound bagrustle
    $ renpy.pause (2.0, hard=True)
    voice audio.keitaro_v_letssee1
    k "…Here it is. "
    k "Let’s see…"

    play sound pageflip
    $ renpy.pause (2.0, hard=True)
    show keitaro2 confused1 at left
    voice audio.keitaro_v_surprised6
    k "Huh…? Wait a minute… "

    show cg_fade at truecenter
    show fx taiga18 at fx_pos
    with dissolve

    voice audio.keitaro_v_doubt1
    k "That’s it…? The journal ends here…?"
    k "I don’t understand… Did Taiga stop writing after the sportsfest incident…? "

    voice audio.keitaro_v_thinking5a
    k "I-I guess it makes sense that he didn’t, knowing that it was a really bad day for him…"
    k "Not to mention his breakup with Kieran probably took place not long after it too…"

    voice audio.keitaro_v_worry2b
    k "Looks like I’ll never know what really happened back then…"

    $ renpy.pause (1.0, hard=True)
    voice audio.keitaro_v_surprised7
    k "No, wait… The page next to it seems like it was torn off… "

    play music where_am_i loop
    hide cg_fade
    hide fx taiga18
    show taiga3_camp at right
    show taiga surprised1 at right
    voice audio.taiga_vst15_line1
    t "Keitaro?!" with vpunch

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at left
    show keitaro panic1 at left
    voice audio.keitaro_vst15_line1
    k "G-Gah! T-Taiga…!!"

    show taiga3_camp at left
    show taiga confused3 at left
    with move

    show taiga3_camp at right
    show taiga confused3 at right
    with move

    hide taiga3_camp
    hide taiga confused3
    show taiga_camp at right
    show taiga confused3 at right
    voice audio.taiga_vst15_line2
    t "What are you doing with my journal?!"

    show keitaro panic2 at left
    voice audio.keitaro_vst15_line2
    k "W-Wait, I-I can explain!"

    show taiga surprised4 at right
    hide keitaro_sleep
    hide keitaro panic2
    show keitaro2_sleep at left
    show keitaro2 worry3 at left
    voice audio.keitaro_vst15_line3
    k "I-I was worried about what happened between you and Kieran…!"

    voice audio.keitaro_vst15_line4
    k "I wanted to help you, but I couldn’t do anything without understanding the situation…"

    show keitaro2 worry1 at left
    voice audio.keitaro_vst15_line5
    k "I figured that if I knew the truth then I might-"

    show taiga angry2 at right
    voice audio.taiga_vst15_line3
    t "And you thought reading my journal would be a good idea?!"

    voice audio.taiga_vst15_line4
    t "You have a journal too! You knew what I put in there wasn't meant for anyone else to see!"

    show taiga angry3 at right
    voice audio.taiga_vst15_line5
    t "How the hell did you think going behind my back would help me?! "

    $ shuffle_menu()
    $ working = False
    menu:
        t "How the hell did you think going behind my back would help me?! {fast}"
        "I didn't mean to.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot += 1
            show keitaro2 sad4 at left
            voice audio.keitaro_vst15_line6a
            k "I didn’t mean to…"

            show taiga angry2 at right
            voice audio.taiga_vst15_line6a
            t "BULLSHIT! If I hadn’t caught you, you would’ve kept doing this!"

            show keitaro2 worry3 at left
            voice audio.keitaro_vst15_line7a
            k "But you weren’t going to tell me the truth either…"

            show taiga annoyed2 at right
            voice audio.taiga_vst15_line7a
            t "What the fuck, Keitaro?! Do you hear yourself right now?!"

            voice audio.taiga_vst15_line8ab
            t "Why can’t you see what you did was wrong?!"

            show keitaro2 sad5 at left
            k "..."

            show keitaro2 sad2 at left
            voice audio.keitaro_vst15_line8ab
            k "Y-You’re right… I should’ve kept my hands to myself…"
        "I had no choice.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop += 1
            hide keitaro2_sleep
            hide keitaro2 worry1
            show keitaro_sleep at left
            show keitaro sad5 at left
            voice audio.keitaro_vst15_line6b
            k "B-But I had no choice, Taiga..!"

            voice audio.keitaro_vst15_line7b
            k "There was no way I could've known all the things you've hidden from me...! "

            show taiga angry2 at right
            voice audio.taiga_vst15_line6b
            t "What the fuck, Keitaro?! I opened up to you as much as I could!"

            voice audio.taiga_vst15_line8ab
            t "Why can’t you see what you did was wrong?!"

            hide keitaro_sleep
            hide keitaro sad5
            show keitaro2_sleep at left
            show keitaro2 sad5 at left
            k "..."

            show keitaro2 sad2 at left
            voice audio.keitaro_vst15_line8ab
            k "Y-You’re right… I should’ve kept my hands to myself…"
        "I'm sorry.":
            $ working = True
            $ score_taiga += 1
            $ score_taigabot += 1
            show keitaro2 sad4 at left
            voice audio.keitaro_vst15_line6c
            k "I-I don’t know what else to say but I’m sorry…"

            show keitaro2 worry1 at left
            voice audio.keitaro_vst15_line7cd
            k "What I’ve done was wrong no matter what… I should’ve kept my hands to myself…"
        "It never changed anything.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            show keitaro2 sad4 at left
            voice audio.keitaro_vst15_line6d
            k "The journal never changed how I saw you, but…"

            show keitaro2 worry1 at left
            voice audio.keitaro_vst15_line7cd
            k "What I’ve done was wrong no matter what… I should’ve kept my hands to myself…"

    voice audio.keitaro_vst15_line9
    k "I shouldn’t have tried to justify what I’ve done either… "

    show keitaro2 sad4 at left
    voice audio.keitaro_vst15_line10
    k "It’s really my fault… I’m sorry, Taiga…"

    hide taiga_camp
    hide taiga angry2
    hide taiga annoyed2
    hide taiga confused3
    show taiga3_camp at right
    show taiga angry5 at right
    voice audio.taiga_vst15_line9
    t "How long…"

    show keitaro2 confused2 at left
    voice audio.keitaro_vst15_line11
    k "H-Huh…?"

    show taiga annoyed4 at right
    voice audio.taiga_vst15_line10
    t "How long have you been doing this, Keitaro…?"

    $ renpy.pause (1.0, hard=True)
    show keitaro2 sad2 at left
    voice audio.keitaro_vst15_line12
    k "I-I…"

    hide taiga3_camp
    hide taiga annoyed4
    show taiga_camp at right
    show taiga angry2 at right
    voice audio.taiga_vst15_line11
    t "ANSWER ME!!!" with vpunch

    show keitaro2 shy1 at left
    voice audio.keitaro_vst15_line13
    k "E-Ever since I moved in here…"

    hide taiga_camp
    hide taiga angry2
    show taiga3_camp at right
    show taiga awkward3 at right
    t "..."

    show taiga shy3 at right
    voice audio.taiga_vst15_line12
    t "So… all those times that you were being nice to me… was it just out of pity…?"

    show taiga sad2 at right
    voice audio.taiga_vst15_line13
    t "You kept saying how people weren’t seeing the good in me, but all you did was look at my past the whole time… What does that make me now then?!"

    show keitaro2 worry2 at left
    k "..."

    show taiga sad6 at right
    voice audio.taiga_vst15_line14
    t "I can’t believe you would do this, Keitaro… Here I thought you actually saw through me…"

    voice audio.taiga_vst15_line15
    t "And I fell for all of it! I never should’ve trusted you in the first place!"

    hide taiga3_camp
    hide taiga sad6
    with dissolve

    show keitaro2 sad5 at left
    k "..."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}The anger and disappointment I saw in his eyes showed me how hurt he truly was…{/i}"
    k "{i}I have betrayed Taiga’s trust at his weakest point…{/i}"
    k "{i}What have I done…?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_forest_gloom with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop

    show taiga3_camp at center
    show taiga annoyed3 at center
    voice audio.taiga_v_angry3c2
    t "Damn it!!"
    t "Fuck this stupid thing!!! "

    play sound mudsplash
    show taiga angry3 at center
    t "*throws journal into the mud* " with vpunch

    show taiga pain3 at center
    voice audio.taiga_v_rage2
    t "Why did I even hold on to this fucking journal to begin with?!"
    t "I should’ve torn up everything when I had the chance!"

    show taiga3_camp at right2
    show taiga angry2 at right2
    with move

    show yoshinori_camp at left2
    show yoshinori confused3 at left2
    with dissolve

    voice audio.yoshinori_v_taiga2
    yo "T-Taiga? What are you doing out here?"

    hide taiga3_camp
    hide taiga angry2
    show taiga2_camp at right2
    show taiga2 sad4 at right2
    t "..."

    show yoshinori confused4 at left2
    voice audio.yoshinori_v_confused4a
    yo "Is that…? "

    show yoshinori_camp at left3
    show yoshinori confused4 at left3
    with move

    yo "*picks up the dirty journal*"

    show yoshinori_camp at left2
    show yoshinori sad1 at left2
    with move

    voice audio.yoshinori_v_taiga1
    yo "What’s going on, Taiga…?"

    show taiga2 sigh1 at right2
    voice audio.taiga_v_sigh3
    t "Nothing… Just leave me alone…"

    show yoshinori_camp at center
    show yoshinori sad2 at center
    with move

    voice audio.yoshinori_v_disagree2
    yo "You’re obviously not okay, Taiga… I’m not going to leave you here knowing that."

    show taiga2 sad4 at right2
    t "*sniff*"

    show yoshinori sad1 at center
    yo "..."

    show yoshinori sigh2 at center
    voice audio.yoshinori_v_sigh2
    yo "You know… it’s okay to cry, Taiga…"

    show taiga2 sad5 at right2
    t "..."

    show yoshinori thinking1 at center
    voice audio.yoshinori_v_thinking2
    yo "I used to think that I shouldn’t cry either, because I was afraid of how everyone would see me…"
    yo "A lot of people were looking up to and counting on me, I didn’t want them to think that I was weak."

    show yoshinori shy3 at center
    voice audio.yoshinori_v_conjunction3a
    yo "So, I kept all of my problems to myself for the longest time… Doing my best to fix them by myself without anyone’s help."

    show taiga2 sad1 at right2
    t "..."

    show yoshinori sad2 at center
    voice audio.yoshinori_v_but1
    yo "But someone once told me that crying does not make anyone less of a person…"
    yo "It just shows that you have a heart that feels emotions, and that is what makes us alive and human."

    show taiga2 sad3 at right2
    voice audio.taiga2_v_yoshinori4b
    t "W-Why are you saying all this to me…?"

    show yoshinori shy3 at center
    voice audio.yoshinori_v_request1
    yo "I’ve known you for over a year, Taiga… You’re more than just a scout to me..."
    yo "You might be a strong person, but you have your limits too, just like everyone else…"

    show yoshinori sigh2 at center
    voice audio.yoshinori_v_request4b2
    yo "So please don’t carry that burden alone anymore… You’ve already endured enough."

    show taiga2 sad4 at right2
    t "..."

    show taiga2 sad5 at right2
    t "*sniff* *sniff*"

    show yoshinori_camp at right4
    show yoshinori sad3 at right4
    with move

    voice audio.yoshinori_v_taiga3
    yo "Taiga…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_campsite_gloom with fade
    $ location = location_campsite
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show keitaro_camp at center
    show keitaro worry1 at center
    voice audio.keitaro_v_worry2b
    k "This is bad… I've been looking everywhere, and I can't find Taiga...!"
    k "I should’ve gone after him as soon as he walked out of the cabin!"

    show keitaro sigh2 at center
    voice audio.keitaro_v_sigh4
    k "I can’t believe I just sat there thinking how much I screwed things up…!"

    show keitaro_camp at left
    show keitaro worry2 at left
    with move

    show eduard_camp at center
    show eduard worry2 at center
    show lee_camp at right
    show lee worry1 at right
    with dissolve

    voice audio.eduard_v_keitaro4
    e "K-Keitaro!"

    show keitaro confused3 at left
    voice audio.keitaro_v_eduard4
    k "E-Eduard, Lee…! H-Have you two seen Taiga?"

    show lee worry2 at right
    voice audio.lee_v_agree1c
    l "Y-Yes, in fact, we were on our way to tell you…!"

    show eduard worry1 at center
    voice audio.eduard_v_scared5
    e "We just saw him coming back from the forest… I’ve never seen him look so miserable…!"

    show keitaro worry3 at left
    voice audio.keitaro_v_apology1
    k "I-It’s my fault…! He found out that I’ve been reading his journal behind his back..."

    show eduard surprised2 at center
    voice audio.eduard_v_surprised2c
    e "YOU DID WHAT?!"

    show lee sad3 at right
    voice audio.lee_v_sigh3
    l "That explains everything now… He was already upset to begin with this morning… "

    show keitaro sad4 at left
    voice audio.keitaro_v_aah3
    k "I-I know what I did was wrong, that’s why I need to talk to him now…!"

    show eduard worry2 at center
    voice audio.eduard_v_keitaro7
    e "We were gonna ask you to reach out to him, because we knew you were the one he trusted the most…"

    show lee thinking1 at right
    voice audio.lee_v_thinking3a1
    l "But now we find out you were the reason for his despair... Is it still a good idea for you to go after him…?"

    $ shuffle_menu()
    $ working = False
    menu:
        l "But now we find out you were the reason for his despair... Is it still a good idea for you to go after him…?{fast}"
        "I don't deserve to be forgiven.":
            $ working = True
            $ score_taiga -= 2
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at left
            show keitaro2 worry1 at left
            voice audio.keitaro_v_well2
            k "I don’t deserve to be forgiven after what I did…"

            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left
            show keitaro worry3 at left
            voice audio.keitaro_v_but1
            k "…But I still need to talk with Taiga!"

            show lee talking3 at right
            voice audio.lee_v_conjunction2b
            l "Regardless of your actions, you must prove to him that you are truly regretful of what you've done. "

            show eduard talking2 at center
            voice audio.eduard_v_agree1d
            e "T-That's true... You're the only one who can make this right, Keitaro..."
        "I'm afraid to hurt him even more.":
            $ working = True
            $ score_taiga -= 1
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at left
            show keitaro2 worry1 at left
            voice audio.keitaro_v_well2
            k "I-I’m afraid that I’ll hurt him even more…"

            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left
            show keitaro worry3 at left
            voice audio.keitaro_v_but1
            k "…But I still need to talk with Taiga!"

            show lee talking3 at right
            voice audio.lee_v_conjunction2b
            l "Regardless of your actions, you must prove to him that you are truly regretful of what you've done. "

            show eduard talking2 at center
            voice audio.eduard_v_agree1d
            e "T-That's true... You're the only one who can make this right, Keitaro..."
        "I can't let it end like this.":
            $ working = True
            $ score_taiga += 1
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at left
            show keitaro2 sad2 at left
            voice audio.keitaro_v_mnn1a
            k "I don’t want things to end like this between us… "
            k "I need to apologize to Taiga again…!"
        "I have to make things right.":
            $ working = True
            $ score_taiga += 2
            show keitaro worry1 at left
            voice audio.keitaro_v_conjunction2c
            k "I have to make things right!"

            voice audio.keitaro_v_confident1
            k "I’ll do whatever it takes to make it up to Taiga!"


    hide keitaro2_camp
    hide keitaro2 sad2
    show keitaro_camp at left
    show keitaro worry3 at left
    voice audio.keitaro_v_aah3
    k "So please tell me where he is…!"

    show lee talking3 at right
    voice audio.lee_v_sigh3
    l "We witnessed Taiga heading towards the pier..."

    show eduard compassion2 at center
    voice audio.eduard_v_encourage1a
    e "We’re counting on you, Keitaro… "

    show keitaro sad5 at left
    voice audio.keitaro_v_gratitude3b
    k "Thank you, Eduard and Lee…! I’ll go to him right way!"

    $ persistent.gamebeat = True

    if score_taiga <= 0:
        jump day32_taigawe
    elif score_taiga > 0 and score_taiga < 50:
        jump day32_taigabe
    elif score_taiga > 49 and score_taiga <90:
        jump day32_taigage
    elif score_taiga >= 90:
        jump day32_taigape
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
