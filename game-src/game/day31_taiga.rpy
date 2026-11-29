label day31_taiga:
    $ day = timeline_day31
    $ location = location_campsite
    $ time = timeline_timeday
    scene bg_campfence_gloom with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music old_friend loop
    play bgsound birds loop

    show kieran_camp at center
    show kieran thinking1 at center
    ki "..."

    show kieran shy6 at center
    voice audio.kieran_v_unwell1a
    ki "Turns out I couldn’t get any sleep at all…"

    show kieran tired2 at center
    ki "Hngh… My head is spinning with all these thoughts…"

    show kieran sigh1 at center
    ki "I thought walking around out here would clear my mind, but I just can’t help but feel anxious…"

    show kieran_camp at left2
    show kieran thinking1 at left2
    with move

    show yoshinori_camp at right2
    show yoshinori awkward1 at right2
    with dissolve

    voice audio.yoshinori_v_surprised1a
    yo "Oh, Kieran! You’re up early!"

    show kieran surprised4 at left2
    voice audio.kieran_v_greeting1a
    ki "A-Ah…! Good morning, sir."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "If you’re looking for an activity, don’t worry, there’s not one today!"
    yo "We decided to use these last few days of camp for recreation and to allow the scouts to spend time with each other. "

    hide yoshinori_camp
    hide yoshinori talking1
    show yoshinori2_camp at right2
    show yoshinori2 laugh1 at right2
    voice audio.yoshinori_v_amazed1
    yo "Everyone has been working hard for the fundraiser and is exhausted from last night’s party after all!"

    show kieran compassion1 at left2
    voice audio.kieran_v_isee2f
    ki "T-That’s good to hear, sir."

    hide yoshinori2_camp
    hide yoshinori2 laugh1
    show yoshinori_camp at right2
    show yoshinori compassion1 at right2
    voice audio.yoshinori_v_thinking1
    yo "Time really flew by, didn’t it? I can’t believe we’re almost at the end of this year’s term!"

    show kieran sad3 at left2
    voice audio.kieran_v_agree9c
    ki "O-Oh… That’s right…"

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_compassion3a
    yo "What’s the matter, Kieran? You seem troubled."

    show kieran worry3 at left2
    voice audio.kieran_v_conjunction6c
    ki "A-Ah… I just realized I don’t have much time left… "

    show yoshinori confused4 at right2
    voice audio.yoshinori_v_confused4a
    yo "What for?"

    show kieran worry3 at left2
    voice audio.kieran_v_conjunction9d
    ki "To tell you the truth, I didn’t come back here just to help Camp Buddy… I wanted to settle things with someone…"

    voice audio.kieran_v_apology1m
    ki "I-I’m sorry, sir…! I don’t want my motives for volunteering to sound insincere… "

    hide yoshinori_camp
    hide yoshinori confused4
    show yoshinori2_camp at right2
    show yoshinori2 talking1 at right2
    voice audio.yoshinori_v_whatmatters1
    yo "Please don’t worry about that, Kieran! No matter what your reasons were, you still helped us out in our time of need!"
    yo "I’ve seen just how much effort and care you put into our cause here, so I’d be happy to help with your concerns!"

    hide yoshinori2_camp
    hide yoshinori2 talking1
    show yoshinori_camp at right2
    show yoshinori compassion1 at right2
    voice audio.yoshinori_v_compassion1a
    yo "You’ve always been a part of Camp Buddy, and as your scoutmaster and a friend, I want you to know that I’m here to listen. "

    show kieran compassion1 at left2
    voice audio.kieran_v_gratitude1a
    ki "Ah… Thank you for understanding, sir…"

    show kieran sad2 at left2
    ki "It’s just like you said though… with the fundraiser completed and the term almost over, I realized this might be my last chance…"

    show kieran sigh2 at left2
    voice audio.kieran_v_sigh13
    ki "There are so many questions I want answers to, but I'm so scared of what will happen if I ask them..."

    show yoshinori thinking1 at right2
    voice audio.yoshinori_v_thinking1
    yo "Hmm… That does seem complicated… I know how it feels to be in that position…"

    show kieran confused2 at left2
    voice audio.kieran_v_doubt1b
    ki "R-Really, sir?"

    show yoshinori sad2 at right2
    voice audio.yoshinori_v_agree2b
    yo "Yes… I’m sure you remember the whole incident last year, when the camp was in such a terrible state."

    show kieran worry4 at left2
    voice audio.kieran_v_agree9c
    ki "I-I do… "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "Ever since then, Camp Buddy has been at risk of closing forever, and I’ve never felt so lost before."
    yo "As someone who grew up with this place and worked hard to keep it alive, I thought I was going to lose my purpose."

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction5a
    yo "I was at a crossroad just like you… I had to decide between accepting that Camp Buddy was over, or trying to save it, knowing that there was a chance I would just fail again."
    yo "I will admit, I considered giving up since I was afraid that if I fought so hard, I might end up disappointing everyone at camp, or worse, putting them through something they don’t deserve."

    show yoshinori sigh1 at right2
    voice audio.yoshinori_v_sigh1
    yo "After losing so much, I didn’t want to make things worse than they already were."

    show kieran sad3 at left2
    voice audio.kieran_v_yessir3a
    ki "T-That’s how I feel too, sir…!"

    show kieran worry3 at left2
    voice audio.kieran_v_but1d
    ki "But... I heard from Taiga and Keitaro that there was another sportsfest this year..."
    ki "And with everything that happened before... how did you know that this time would be different?"

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_doubt1
    yo "I didn’t, Kieran. I took a chance, not knowing what’s ahead of me and trusting that things will turn out for the better."
    yo "After all, it wasn’t fair to myself or to everyone that counted on me to expect that it would fail…"

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "That would mean I had given up hope."

    $ renpy.pause (1.0, hard=True)
    show kieran worry2 at left2
    voice audio.kieran_v_conjunction9d
    ki "S-So… you think I should take the riskier path too?"

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_aimforbest1
    yo "Well… it really depends on your situation, but the most important thing is to follow your heart."

    show kieran talking1 at left2
    voice audio.kieran_v_isee3a
    ki "I see…"

    show yoshinori confused2 at right2
    voice audio.yoshinori_v_thinking1
    yo "Think about it this way, Kieran… "
    yo "Don’t you believe there’s much more to lose by not taking a risk at all?"

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "By doing nothing, you’ll only be left wondering about what could’ve been."

    show kieran sad3 at left2
    voice audio.kieran_v_conjunction6c
    ki "Y-You're actually the second person to tell me that... And I think you're both right..."

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction8c
    yo "Well… I think it’s good to understand that in life, there will always be decisions to make that could lead to either failure or success."
    yo "Just like here at Camp Buddy... Almost everyone thought that we were done for after such a hard fall."

    show yoshinori talking3 at right2
    voice audio.yoshinori_v_conjunction6a
    yo "Yet here we are, slowly getting back on our feet! We just have to learn from our mistakes."
    yo "…It also reminds me of your good friend Taiga. We both know how hard he worked to redeem himself from all the trouble he caused back then."

    show kieran surprised1 at left2
    ki "..."

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "Although, he's had a tough time this year as well... He had issues with plenty of the campers, even with me… "
    yo "A huge reason for all these misunderstandings was a lack of communication and patience with each other."

    show yoshinori talking3 at right2
    voice audio.yoshinori_v_conjunction5a
    yo "But look at him now, and he’s more mature than he ever was. He has finally let go of his anger and, most importantly, learned from his past mistakes…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show kieran fear2 at left2
    ki "..."

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_compassion3a
    yo "…A-Are you alright, Kieran?"

    show kieran surprised4 at left2
    voice audio.kieran_v_conjunction9c
    ki "So… all this time, Taiga never told anyone about it...?"

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_confused4a
    yo "H-Huh?"

    show kieran worry3 at left2
    voice audio.kieran_v_conjunction3c
    ki "The riot back at the sportsfest… The one who caused it…"

    $ renpy.pause (2.0, hard=True)
    show yoshinori surprised3 at right2
    show kieran sigh2 at left2
    play music spring_bunny_slow loop
    voice audio.kieran_v_sigh10
    ki "…It was me."

    $ renpy.pause (1.0, hard=True)
    show kieran sad9 at left2
    voice audio.kieran_v_unwell1a
    ki "It was because of my selfishness that I put the whole camp in jeopardy…"

    show yoshinori confused3 at right2
    voice audio.yoshinori_v_confused4a
    yo "W-Wait… You mean the camper that showed up and said he was beat up by Taiga-"

    show kieran sad3 at left2
    voice audio.kieran_v_i2a
    ki "It wasn’t true… I set it all up to put the blame on Taiga…"
    ki "We had personal problems with each other and I ended up framing him to be hated by everyone else…"

    show yoshinori sad1 at right2
    yo "..."

    show kieran shy5 at left2
    voice audio.kieran_v_apology2a
    ki "I didn’t plan for things to end up the way they did... "
    ki "Seeing everyone hurt Taiga thinking he was the bad guy, I was so scared about what I’d done…"

    show yoshinori thinking1 at right2
    voice audio.yoshinori_v_thinking1
    yo "So he was just trying to defend himself… And everyone else was just made to believe it was his fault…"

    show kieran sad1 at left2
    ki "..."

    show yoshinori sigh1 at right2
    voice audio.yoshinori_v_sigh1
    yo "Everything makes sense now…"
    yo "That must be why you left camp early… You must’ve been so afraid…"

    show kieran sad2 at left2
    ki "..."

    show yoshinori sad1 at right2
    voice audio.yoshinori_v_conjunction2a
    yo "Kieran… As unfortunate as this truth is… it’s already in the past."

    $ renpy.pause (1.0, hard=True)
    voice audio.yoshinori_v_but2
    yo "But it’s never too late to make things right…"

    show kieran sad3 at left2
    voice audio.kieran_v_yoshinori5a
    ki "Scoutmaster Yoshi…"

    show yoshinori talking6 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "I can only give you advice, Kieran, and it’s up to you how you take it."
    yo "In the end, it’s still your choice to make. "

    show kieran sad1 at left2
    ki "..."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_cabin_taiga_day with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound birds loop

    show taiga2_sleep at center
    show taiga2 pain1 at center
    voice audio.taiga2_v_annoyed1c
    t "Oh man… My head hurts…"
    t "I really went all out partying last night…"

    hide taiga2_sleep
    hide taiga2 pain1
    show taiga3_sleep at center
    show taiga confused2 at center
    voice audio.taiga2_v_thinking2b
    t "And I guess I’m not the only one… Keitaro’s still passed out over there."

    show taiga3_sleep at left2
    show taiga normal1 at left2
    with move

    show kieran_camp at right2
    show kieran talking2 at right2
    with dissolve

    voice audio.kieran_v_taiga2b
    ki "O-Oh, Taiga…! You’re awake."

    show taiga talking2 at left2
    voice audio.taiga_v_keiran14
    t "Hey, Kieran. You’re up and dressed early, are we having an activity today?"

    show kieran worry3 at right2
    voice audio.kieran_v_disagree1b
    ki "A-Ah, not really…"
    ki "Do you have time to talk though?"

    show taiga confused1 at left2
    voice audio.taiga2_v_agree3c
    t "Yeah, what’s up?"

    show kieran talking1 at right2
    voice audio.kieran_v_request1f
    ki "I mean privately… If that’s okay with you…"

    show taiga talking2 at left2
    voice audio.taiga2_v_agree2b
    t "Uh… Sure. Let me just get changed."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_pier_gloom with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music old_friend_slow loop
    play bgsound windy loop

    show taiga2_camp at left2
    show taiga2 awkward1 at left2
    show kieran_camp at right2
    show kieran awkward1 at right2
    $ renpy.pause (1.0, hard=True)

    scene cg taiga8_1 with fade
    voice audio.taiga_vst12_line1
    t "So, what did you want to talk about, Kieran?"

    show cg taiga8_2 with Dissolve(0.25)
    voice audio.kieran_vst12_line1
    ki "…Why didn’t you tell anyone what really happened at the sportsfest last year? "

    voice audio.taiga_vst12_line2
    t "W-What…? Where did that come from…?"

    voice audio.kieran_vst12_line2
    ki "Scoutmaster Yoshi and everyone else thinks it was your fault…"

    voice audio.kieran_vst12_line3
    ki "So why…?"

    $ renpy.pause (1.0, hard=True)
    show cg taiga8_3 with Dissolve(0.25)
    voice audio.kieran_vst12_line4
    ki "Why did you take the blame…?"

    voice audio.taiga_vst12_line3
    t "I… don’t know…"

    voice audio.taiga_vst12_line4
    t "No matter how it started, I still got into a fight and hurt someone… I had it coming either way…"

    voice audio.taiga_vst12_line5
    t "Come on, Kieran. Is that really what you wanted to talk abou-"

    show cg taiga8_4 with Dissolve(0.25)
    voice audio.kieran_vst12_line5
    ki "You did it to cover up for me, didn’t you, Taiga?!"

    voice audio.kieran_vst12_line6
    ki "You knew that if you told everyone, they would’ve hated me or worse, hurt me instead!"

    voice audio.taiga_vst12_line6
    t "What was I supposed to do then..?"

    voice audio.taiga_vst12_line7
    t "You were already gone, and I was stuck there dealing with all of it."

    voice audio.kieran_vst12_line7
    ki "But you didn’t have to take it all on yourself…! I had already caused you so much pain and yet you still tried to protect me?!"

    voice audio.taiga_vst12_line8
    t "S-So what if I did…? It doesn’t really matter either way… "

    voice audio.kieran_vst12_line8
    ki "O-Of course it does, Taiga! None of that would’ve happened if I hadn’t set you up like that…!"

    voice audio.taiga_vst12_line9
    t "It’s all behind us now… just forget about it, Kieran…"

    show cg taiga8_5 with Dissolve(0.25)
    voice audio.taiga_vst12_line10
    t "I’m over it…"

    show cg taiga8_6 with Dissolve(0.25)
    ki "..."
    t "..."

    show cg taiga8_7 with Dissolve(0.25)
    voice audio.kieran_vst12_line9
    ki "But I’m not… "

    voice audio.kieran_vst12_line10
    ki "Ever since we parted ways, I’ve been ridden with guilt over what I did to you…"

    voice audio.kieran_vst12_line11
    ki "Not a single day has passed that I didn’t regret my actions and hate myself for being so stupid…"

    voice audio.kieran_vst12_line12
    ki "There was no way I could’ve moved on, so I punished myself every day, telling myself that I didn’t deserve to be happy…"

    voice audio.kieran_vst12_line13
    ki "They were the darkest days of my life…"

    voice audio.taiga_vst12_line11
    t "Kieran…"

    show cg taiga8_8 with Dissolve(0.25)
    voice audio.kieran_vst12_line14
    ki "But then… I met you again…"

    voice audio.kieran_vst12_line15
    ki "Finding out that you enrolled in Camp Buddy even after what happened, I was so relieved that you didn’t destroy yourself like I did…"

    voice audio.kieran_vst12_line16
    ki "That’s why I had to come back here and see you again… I wanted to apologize and try my hardest to make it up to you…"

    voice audio.taiga_vst12_line12
    t "You didn’t have to do all that, Kieran… I already let go of the past…"

    voice audio.kieran_vst12_line17
    ki "I-I know… but…"

    show cg taiga8_9 with Dissolve(0.25)
    voice audio.kieran_vst12_line18
    ki "Being with you here the past week, it reminded me of when we were still together…"

    voice audio.kieran_vst12_line19
    ki "All the happy memories we used to share, I never thought I could relive them…"

    voice audio.kieran_vst12_line20
    ki "...For once in such a long time, you gave me a reason to be happy again."
    t "..."

    show cg taiga8_10 with Dissolve(0.25)
    voice audio.kieran_vst12_line21
    ki "But you’re right… It’s not about the past anymore…"

    voice audio.kieran_vst12_line22
    ki "The real reason I wanted to talk to you is because I need to tell you something very important…"

    voice audio.taiga_vst12_line13
    t "H-Huh…?"

    show cg taiga8_11 with Dissolve(0.25)
    voice audio.kieran_vst12_line23
    ki "You’ve grown so much in just a year without me…"

    voice audio.kieran_vst12_line24
    ki "I got to see a whole new side of you that's compassionate and kind."

    voice audio.kieran_vst12_line25
    ki "All the things I could ever wish for and more, you had them all…"

    voice audio.kieran_vst12_line26
    ki "I was so happy to be with you here that I couldn’t help but to…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    show cg taiga8_12 with Dissolve(0.25)
    voice audio.kieran_vst12_line27
    ki "...fall in love with you again."

    voice audio.taiga_vst12_line14
    t "K-Kieran…"

    $ renpy.pause (2.0, hard=True)
    show cg taiga8_13 with Dissolve(0.25)
    voice audio.kieran_vst12_line28
    ki "I-Is there any chance we can be together again…?"
    t "..."

    $ renpy.pause (1.0, hard=True)
    show cg taiga8_14 with Dissolve(0.25)
    play music sweet_sorrow loop
    voice audio.taiga_vst12_line15
    t "I can’t…"

    voice audio.taiga_vst12_line16
    t "I’m sorry, Kieran… "
    ki "..."

    voice audio.taiga_vst12_line17
    t "I-I thought about this as soon as you came back to camp…"

    voice audio.taiga_vst12_line18
    t "And I always knew what my answer would be, in case you asked…"

    show cg taiga8_15 with Dissolve(0.25)
    voice audio.kieran_vst12_line29
    ki "I see…"

    voice audio.kieran_vst12_line30
    ki "So, I never really stood a chance to begin with…"

    $ renpy.pause (2.0, hard=True)
    show cg taiga8_16 with Dissolve(0.25)
    voice audio.kieran_vst12_line31
    ki "I can’t believe I made you put up with me again, I’m a horrible person for expecting that after everything I’ve done to you."

    voice audio.kieran_vst12_line32
    ki "What I did was unforgivable after all… and you have the scar to prove it…"

    voice audio.taiga_vst12_line19
    t "Kieran, that’s not what I meant…!"

    voice audio.taiga_vst12_line20
    t "It’s just… What we had between us… I’ve moved on…"

    $ renpy.pause (1.0, hard=True)
    show cg taiga8_17 with Dissolve(0.25)
    voice audio.taiga_vst12_line21
    t "…And I hoped you had too."

    voice audio.kieran_vst12_line33
    ki "*sniff*"

    voice audio.taiga_vst12_line22
    t "K-Kieran…"

    show cg taiga8_18 with Dissolve(0.25)
    voice audio.kieran_vst12_line34
    ki "I’m so sorry, Taiga…"

    voice audio.kieran_vst12_line35
    ki "…For everything."

    scene bg_pier_gloom with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu

    show taiga3_camp at left2
    show taiga sad4 at left2
    show kieran_camp at right2
    show kieran cry10 at right2
    $ renpy.pause (1.0, hard=True)

    hide kieran_camp
    hide kieran cry10
    with dissolve

    show taiga surprised2 at left2
    voice audio.taiga_vst12_line23
    t "Kieran, wait…!"

    hide taiga3_camp
    hide taiga sad4
    show taiga2_camp at left2
    show taiga2 sad4 at left2
    t "..."

    show taiga2 sad5 at left2
    voice audio.taiga_vst12_line24
    t "Damn it… "

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_shed_gloom with fade
    $ location = location_shed
    show screen location
    show screen timeline
    show screen quick_menu
    play music sweet_sorrow loop

    show kieran_camp at center
    show kieran cry9 at center
    voice audio.kieran_vst13_line1
    ki "What the hell was I thinking, getting my hopes up like that?!"

    voice audio.kieran_vst13_line2
    ki "I should have known Taiga would never want to be with me again… after all I’ve done to him…"

    show kieran cry5 at center
    voice audio.kieran_vst13_line3
    ki "*sniff* I-I’m so stupid…"

    $ renpy.pause (2.0, hard=True)
    show kieran cry11 at center
    voice audio.kieran_vst13_line4
    ki "All this time... I kept wondering if I could get a second chance..."

    voice audio.kieran_vst13_line5
    ki "Taiga was already happy here without me... but I still tried to force my way back into his life…"

    show kieran cry2 at center
    voice audio.kieran_vst13_line6
    ki "Why am I so selfish?!"

    show kieran cry3 at center
    voice audio.kieran_vst13_line7
    ki "*cries*"

    $ renpy.pause (2.0, hard=True)
    show kieran cry7 at center
    ki "..."

    voice audio.kieran_vst13_line8
    ki "*sniff* T-Taiga doesn’t deserve to have me burdening him like this forever…"

    show kieran cry5 at center
    voice audio.kieran_vst13_line9
    ki "He’s already moved on, while I can’t…"

    voice audio.kieran_vst13_line10
    ki "I should have never come back here in the first place…"

    show kieran cry12 at center
    ki "..."

    show kieran cry13 at center
    voice audio.kieran_vst13_line11
    ki "It would be better if I just leave for good…"

    voice audio.kieran_vst13_line12
    ki "But I don’t have the strength to face him and say goodbye…"

    show kieran sad3 at center
    voice audio.kieran_vst13_line13
    ki "I hope he understands…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_messhall_day_gloom with fade
    $ location = location_messhall
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle_slow loop

    show keitaro_camp at center
    show keitaro sad2 at center
    voice audio.keitaro_v_sad1
    k "Aww, it looks like I already missed everyone at lunch… I can’t believe I slept in this late."

    hide keitaro_camp
    hide keitaro sad2
    show keitaro2_camp at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "I guess I was up with Kieran for a while… I can’t believe all the stuff he told me…"

    show keitaro2 sigh1 at center
    voice audio.keitaro_v_sigh4
    k "*sigh* No use worrying about it now, though. I’ll see if there’s any lunch left and then go try and find everyone."

    show keitaro2_camp at left
    show keitaro2 sigh1 at left
    with move

    show taiga2_camp at right
    show taiga2 thinking2 at right
    with dissolve

    hide keitaro2_camp
    hide keitaro2 sigh1
    show keitaro_camp at left
    show keitaro talking2 at left
    voice audio.keitaro_v_taiga2
    k "O-Oh! Taiga, I didn’t see you there!"

    show keitaro_camp at left2
    show keitaro normal1 at left2
    show taiga2_camp at right2
    show taiga2 sad1 at right2
    with move

    voice audio.taiga2_v_keitaro1c
    t "Oh. Hey, Keitaro…"

    show keitaro confused1 at left2
    voice audio.keitaro_v_thinking2
    k "W-What are you doing here all by yourself? …And where’s everybody else?"

    show taiga2 sad6 at right2
    voice audio.taiga2_v_unsure1a
    t "…I don’t know."

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush3b
    k "Have you had lunch already? I was planning to get some."

    show taiga2 worry1 at right2
    voice audio.taiga2_v_disagree2c
    t "Nah… I don’t have an appetite. "

    hide keitaro_camp
    hide keitaro talking1
    show keitaro2_camp at left2
    show keitaro2 worry3 at left2
    voice audio.keitaro_v_compassion6
    k "Y-You look down… Is everything alright…?"

    show taiga2 sigh2 at right2
    voice audio.taiga_v_sigh1
    t "*sigh* Not really…"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_worry2b
    k "Oh… Did something bad happen…?"

    show taiga2 sad6 at right2
    voice audio.taiga2_v_unsure1a
    t "I’m not sure, Keitaro…"

    show keitaro2 sad1 at left2
    voice audio.keitaro_v_thinking5a
    k "I-It’s about Kieran, isn’t it…?"

    hide taiga2_camp
    hide taiga2 sad6
    show taiga3_camp at right2
    show taiga worry1 at right2
    voice audio.taiga_v_confused3b
    t "W-What? How did you…"

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "Well… I woke up around midnight and we talked a little…"
    k "He made it seem like there was something he wanted to tell you, so I thought-"

    hide taiga3_camp
    hide taiga worry1
    show taiga2_camp at right2
    show taiga2 sad3 at right2
    voice audio.taiga2_v_keitaro1d
    t "Look, I don’t wanna talk about it…"

    $ shuffle_menu()
    $ working = False
    menu:
        t "Look, I don’t wanna talk about it…{fast}"
        "I can't help you if you don't tell me.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop -= 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_taiga6
            k "Taiga… I can’t help you if you don’t tell me what’s wrong."

            show taiga2 worry1 at right2
            voice audio.taiga2_v_request1c
            t "Keitaro, can you please just leave me alone?"

            show keitaro2 sad1 at left2
            k "..."

            hide keitaro2_camp
            hide keitaro2 sad1
            show keitaro_camp at left2
            show keitaro sad1 at left2
            voice audio.keitaro_v_agree5b
            k "A-Alright… I’ll just go back to the cabin…"
        "You won't feel better if you hold it in.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot -= 1
            show keitaro2 worry1 at left2
            voice audio.keitaro_v_taiga6
            k "Taiga… You won’t feel any better if you hold it in…"

            show taiga2 worry1 at right2
            voice audio.taiga2_v_request1c
            t "Keitaro, can you please just leave me alone?"

            show keitaro2 sad1 at left2
            k "..."

            hide keitaro2_camp
            hide keitaro2 sad1
            show keitaro_camp at left2
            show keitaro sad1 at left2
            voice audio.keitaro_v_agree5b
            k "A-Alright… I’ll just go back to the cabin…"
        "I'm here if you need me.":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_agree5c
            k "Alright, but I’m here if you need me."

            show taiga2 sad1 at right2
            t "..."

            hide keitaro_camp
            hide keitaro worry1
            show keitaro2_camp at left2
            show keitaro2 sad2 at left2
            voice audio.keitaro_v_taiga7
            k "I’ll be back at the cabin then…."
        "I'll give you some space.":
            $ working = True
            $ score_taiga += 2
            $ score_taigatop += 1
            hide keitaro2_camp
            hide keitaro2 worry1
            show keitaro_camp at left2
            show keitaro worry1 at left2
            voice audio.keitaro_v_agree5b
            k "Alright… I’ll give you some space."

            show taiga2 sad2 at right2
            voice audio.taiga_v_gratitude2b
            t "Thanks, Keitaro…"

            show keitaro compassion1 at left2
            voice audio.keitaro_v_taiga7
            k "I’ll be back at the cabin if you need me."


    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Why wouldn’t Taiga tell me how his talk with Kieran went…?{/i}"
    k "{i}For him to act like this, something really bad must have happened…{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)
    $ time_transition_day_to_sunset()

    scene bg_cabin_taiga_sunset with fade
    $ location = location_cabin
    show screen location
    show screen timeline
    show screen quick_menu
    play music winter_wolf_slow loop

    show kieran_camp at center
    show kieran sigh1 at center
    ki "..."

    show kieran sigh3 at center
    voice audio.kieran_v_sigh11
    ki "*sigh*"

    show kieran_camp at left2
    show kieran shy1 at left2
    with move

    show keitaro_camp at right2
    show keitaro worry1 at right2
    with dissolve

    voice audio.keitaro_v_oh4
    k "K-Kieran…?"

    show kieran talking1 at left2
    voice audio.kieran_v_keitaro3b
    ki "Oh… Hey, Keitaro…"

    show keitaro confused3 at right2
    voice audio.keitaro_v_question4
    k "W-What are you doing? Why are you packing your bags…?"

    show kieran worry3 at left2
    voice audio.kieran_v_conjunction6c
    ki "W-Well… after our talk last night, I told Taiga everything and…"

    show kieran sigh3 at left2
    voice audio.kieran_v_sigh11
    ki "It didn’t end well…"
    ki "A-At least not for me…"

    show kieran shy7 at left2
    voice audio.kieran_v_i1a
    ki "I think it’s time for me to leave… "

    show keitaro surprised1 at right2
    voice audio.keitaro_v_question4
    k "W-What…?"
    k "I-Isn't that too sudden...?"

    show kieran sad3 at left2
    voice audio.kieran_v_agree9c
    ki "Y-Yeah, but it's the right thing to do..."

    show keitaro sad4 at right2
    voice audio.keitaro_v_unsure1
    k "H-Hold on a second... Maybe I could talk to Taiga and- "

    show kieran sad8 at left2
    voice audio.kieran_v_compassion4e
    ki "It's okay, Keitaro. There's no need to bother Taiga anymore about it. "
    ki "I’ve already made my decision."

    $ shuffle_menu()
    $ working = False
    menu:
        ki "I’ve already made my decision.{fast}"
        "That's probably for the best.":
            $ working = True
            $ score_taiga -= 2
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_isee2
            k "T-That’s probably for the best…"

            show kieran sad1 at left2
            ki "..."
        "You should calm down and think about it first.":
            $ working = True
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at right2
            show keitaro2 worry3 at right2
            voice audio.keitaro_v_unsure4a
            k "A-Are you sure? Maybe you should calm down and think about this first…"

            show kieran worry3 at left2
            voice audio.kieran_v_disagree1u
            ki "N-No, I am calm, and I’ve thought a lot about it already."
            ki "I’ve made up my mind."
        "Are you sure you want to do this?":
            $ working = True
            $ score_taiga += 1
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at right2
            show keitaro2 worry1 at right2
            voice audio.keitaro_v_unsure4a
            k "A-Are you sure you want to do this? "

            show kieran worry4 at left2
            voice audio.kieran_v_compassion6b
            ki "D-Don’t worry, Keitaro… I’ve really thought about this a lot…"
            ki "I think this is for the best… "
        "Will you be alright?":
            $ working = True
            $ score_taiga += 2
            hide keitaro_camp
            hide keitaro sad4
            show keitaro2_camp at right2
            show keitaro2 worry3 at right2
            voice audio.keitaro_v_unsure4a
            k "W-Will you be alright though?"
            k "I don’t want you leaving feeling like things are unsettled…"

            show kieran worry4 at left2
            voice audio.kieran_v_compassion6b
            ki "D-Don’t worry, Keitaro… I’ve really thought about this a lot…"

    show kieran sad6 at left2
    voice audio.kieran_v_conjunction7b
    ki "And besides… I’ve already overstayed my welcome."
    ki "With the fundraising over, there’s no other reason for me to be here… "

    show keitaro2 sad4 at right2
    voice audio.keitaro_v_compassion7
    k "I-I understand… "

    show keitaro2 sad1 at right2
    voice audio.keitaro_v_thinking2
    k "Can I help you pack up your things at least…?"

    show kieran compassion11 at left2
    voice audio.kieran_v_agree4c
    ki "S-Sure, Keitaro…"

    voice audio.kieran_v_gratitude1a
    ki "Thank you for being such a good friend…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}It was heartbreaking to see Kieran so devastated… He seems to think the only way out is to isolate himself… {/i}"
    k "{i}As upset I was that he was leaving... for some reason, I’m a little relieved…{/i}"
    k "{i}Why am I feeling this way…?{/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (3.0, hard=True)

    scene bg_entrance_sunset with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show yoshinori_camp at left2
    show yoshinori sad2 at left2
    show kieran_casual at right2
    show kieran sad1 at right2
    voice audio.yoshinori_v_sympathy1
    yo "It’s unfortunate to see you go, Kieran, but I respect your decision. "
    yo "Everyone here at camp truly appreciates all the help you’ve given us for the fundraiser. It’s been a pleasure working with you."

    show yoshinori compassion2 at left2
    voice audio.yoshinori_v_whatmatters1
    yo "We hope you enjoyed your time here as well."
    yo "And if you happen to change your mind, remember Camp Buddy always welcomes you with open arms!"

    show kieran compassion11 at right2
    voice audio.kieran_v_gratitude1a
    ki "T-Thank you so much, sir…"

    show yoshinori confused4 at left2
    voice audio.yoshinori_v_worry1b
    yo "Are you sure you don’t want me to call everyone to see you off?"

    show kieran talking2 at right2
    voice audio.kieran_v_compassion4e
    ki "N-No, it’s fine, sir! I'm not very good at goodbyes…"

    show yoshinori talking6 at left2
    voice audio.yoshinori_v_agree6b
    yo "I understand. "
    yo "I’ll take your things and get the car ready. Let me at least give you a ride home, alright?"

    show kieran talking1 at right2
    voice audio.kieran_v_gratitude1a
    ki "Thank you, sir."

    hide yoshinori_camp
    hide yoshinori talking6
    with dissolve

    show kieran_casual at center
    show kieran sad2 at center
    with move

    ki "..."

    $ renpy.pause (2.0, hard=True)
    show kieran sigh3 at center
    voice audio.kieran_v_sigh11
    ki "This is really it, huh…?"
    ki "I wonder if I’ll ever get to see Taiga again…?"

    show kieran worry2 at center
    voice audio.kieran_v_unwell1a
    ki "But it’s probably best that I don’t…"

    show kieran surprised2 at center
    voice audio.taiga_vst14_line1
    t "Kieran!!"

    show kieran_casual at p4_1
    show kieran confused2 at p4_1
    with move

    play music old_friend_slow loop
    show taiga3_camp at p4_4
    show taiga worry2 at p4_4
    with dissolve

    voice audio.kieran_vst14_line1
    ki "T-Taiga…?!"

    show kieran_casual at left2
    show kieran confused2 at left2
    show taiga3_camp at right2
    show taiga talking2 at right2
    with move

    voice audio.taiga_vst14_line2
    t "I just heard from Keitaro… You’re leaving?! "

    show taiga talking1 at right2
    voice audio.taiga_vst14_line3
    t "Did you really think it’s a good idea to not tell me?!"

    show kieran sad2 at left2
    voice audio.kieran_vst14_line2
    ki "I… "

    show taiga angry2 at right2
    voice audio.taiga_vst14_line4
    t "I can’t believe you’re doing this again! "

    show taiga confused3 at right2
    voice audio.taiga_vst14_line5
    t "What’s next?! You’re gonna go back to the same cycle you’ve been in for the last year?!"

    voice audio.taiga_vst14_line6
    t "No fucking way! I’m not gonna let you hurt yourself like that again!!"

    show kieran worry3 at left2
    voice audio.kieran_vst14_line3
    ki "N-No, I swear I won’t do that anymore…!"

    show taiga annoyed2 at right2
    voice audio.taiga_vst14_line7
    t "But still…! You’re leaving right now, frustrated, confused and upset…!"

    voice audio.taiga_vst14_line8
    t "Aren’t you just trying to escape it all like you did before…?"

    show kieran worry4 at left2
    voice audio.kieran_vst14_line4
    ki "I’m sorry, Taiga… I couldn’t bear to face you… "

    hide taiga3_camp
    hide taiga annoyed2
    show taiga2_camp at right2
    show taiga2 worry4 at right2
    voice audio.taiga_vst14_line9
    t "T-That’s not fair, Kieran… "

    voice audio.taiga_vst14_line10
    t "How do you think I would feel knowing that you’ll leave broken and hurt like this…?"

    show taiga2 worry3 at right2
    voice audio.taiga_vst14_line11
    t "Even though we’re not together anymore, I still care about you enough to not let things end this way…"

    show kieran sad3 at left2
    voice audio.kieran_vst14_line5
    ki "Taiga…"

    hide taiga2_camp
    hide taiga2 worry4
    show taiga3_camp at right2
    show taiga annoyed4 at right2
    voice audio.taiga_vst14_line12
    t "But screw all that… I’m more worried about you."

    voice audio.taiga_vst14_line13
    t "You're running away without resolving things again..."

    show taiga sad2 at right2
    voice audio.taiga_vst14_line14
    t "By doing that, you’re taking away your chance at closure for the two of us…"

    show kieran sad3 at left2
    voice audio.kieran_vst14_line6
    ki "I really tried my best to move on… but unlike you, I couldn’t do it…"

    voice audio.kieran_vst14_line7
    ki "No matter what, things will never be the same again… not after what I did to you… "

    show kieran sad4 at left2
    voice audio.kieran_vst14_line8
    ki "I’m sorry for opening both our wounds again."

    show taiga worry3 at right2
    voice audio.taiga_vst14_line15
    t "But I already forgave you, Kieran… "

    voice audio.taiga_vst14_line16
    t "The moment you left camp, I understood why you did all those things…"

    hide taiga3_camp
    hide taiga worry3
    show taiga2_camp at right2
    show taiga2 worry1 at right2
    voice audio.taiga_vst14_line17
    t "…And I accepted that we had to end the way we did..."

    voice audio.taiga_vst14_line18
    t "Don't you think you should forgive yourself too?"

    show kieran surprised2 at left2
    ki "…!"

    $ renpy.pause (2.0, hard=True)
    show kieran sad2 at left2
    voice audio.kieran_vst14_line9
    ki "Y-You’re right, Taiga…"

    voice audio.kieran_vst14_line10
    ki "I kept telling myself that you’d never forgive me for what I did…"

    show kieran sad3 at left2
    voice audio.kieran_vst14_line11
    ki "All I could see was how I ruined things and could never get them back… I stopped looking at what’s still ahead of me…"

    voice audio.kieran_vst14_line12
    ki "I didn’t realize that the reason I couldn't move on was that I never forgave myself..."

    show kieran worry4 at left2
    voice audio.kieran_vst14_line13
    ki "Even still… I’m not going to change my mind."

    voice audio.kieran_vst14_line14
    ki "I know it sucks that I’m choosing to leave… It’s hard for me too… "

    show kieran sad2 at left2
    voice audio.kieran_vst14_line15
    ki "But it’s going to be different this time."

    voice audio.kieran_vst14_line16
    ki "You’ve given me your answer… And I have to accept it."

    show kieran worry2 at left2
    voice audio.kieran_vst14_line17
    ki "I can leave happy knowing you have people who are there for you and treat you the way you deserve…"

    voice audio.kieran_vst14_line18
    ki "…And maybe even someone special to you."

    show taiga2 worry2 at right2
    t "..."

    show kieran talking5 at left2
    voice audio.kieran_vst14_line19
    ki "It’s about time I find that for myself."

    voice audio.kieran_vst14_line20
    ki "I can’t stay knowing that every day would just remind me of what we used to have."

    show kieran talking1 at left2
    voice audio.kieran_vst14_line21
    ki "I want to move forward too, not focusing on the things I’ve lost, but the things I learned and could still gain."

    voice audio.kieran_vst14_line22
    ki "I just know that this is the best for both of us…"

    show taiga2 sad3 at right2
    voice audio.taiga_vst14_line19
    t "Kieran…"

    show kieran talking9 at left2
    voice audio.kieran_vst14_line23
    ki "I’m not saying that I’m going to forget you… That’s impossible…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show kieran compassion11 at left2
    voice audio.kieran_vst14_line24
    ki "You’ll always be special to me, Taiga…"

    play music greatest_memories_sad loop
    show cg_fade at truecenter
    show fx taiga17_1 at fx_pos
    with dissolve

    voice audio.taiga_vst14_line20
    t "You’re special to me too, you idiot!"

    voice audio.taiga_vst14_line21
    t "I could never forget everything we shared…"

    show fx taiga17_2 at fx_pos with Dissolve(0.25)
    voice audio.kieran_vst14_line25
    ki "H-Hey… I didn’t want there to be any tears…"

    voice audio.taiga_vst14_line22
    t "Just please, promise me you’ll take care of yourself this time…"

    voice audio.kieran_vst14_line26
    ki "I promise…"

    show fx taiga17_3 at fx_pos with Dissolve(0.25)
    voice audio.kieran_vst14_line27
    ki "…And I’m sure this isn’t the last time we’ll see each other."

    voice audio.taiga_vst14_line23
    t "It better not be, you dumbass! "

    hide fx taiga17_3
    hide cg_fade
    with dissolve

    show kieran smile1 at left2
    voice audio.kieran_vst14_line28
    ki "I’m glad we were able to finally fix things with each other…"

    voice audio.kieran_vst14_line29
    ki "…It’s something I should’ve done a long time ago."

    show kieran worry6 at left2
    voice audio.kieran_vst14_line30
    ki "Thank you for not letting me leave without saying goodbye."

    show taiga2 sad1 at right2
    t "..."

    show kieran worry3 at left2
    voice audio.kieran_vst14_line31
    ki "Come on, Taiga… please don’t let your sad face be the last thing I see…"

    show kieran compassion1 at left2
    voice audio.kieran_vst14_line32
    ki "Like I said before, you’re surrounded by people who care for you. "

    show kieran compassion10 at left2
    voice audio.kieran_vst14_line33
    ki "You’re lucky to have someone like Keitaro. "

    voice audio.kieran_vst14_line34
    ki "I’ve been talking to him a lot the past few days… I definitely see why you like him…"

    hide taiga2_camp
    hide taiga2 sad1
    show taiga3_camp at right2
    show taiga surprised5 at right2
    t "...!"

    show kieran compassion4 at left2
    voice audio.kieran_vst14_line35
    ki "Make sure you take care of him, alright?"

    play sound carbeep
    show kieran surprised6 at left2
    voice audio.kieran_vst14_line36
    ki "O-Oh…! My ride’s here…"

    show kieran compassion2 at left2
    voice audio.kieran_vst14_line37
    ki "I guess it’s time for me to leave, Taiga. "

    show kieran talking3 at left2
    voice audio.kieran_vst14_line38
    ki "We’ll see each other again someday…!"

    show taiga talking2 at right2
    voice audio.taiga_vst14_line24
    t "R-Right…"

    show kieran_casual at left
    show kieran talking2 at left
    with move

    voice audio.kieran_vst14_line39
    ki "Ah, I almost forgot…!"

    show kieran_casual at center
    show kieran compassion2 at center
    with move

    voice audio.kieran_vst14_line40
    ki "I wanted you to have this..."

    show cg_fade at truecenter
    show fx taiga16 at fx_pos
    with dissolve

    voice audio.taiga_vst14_line25
    t "T-This is…"

    voice audio.taiga_vst14_line26
    t "Why are you giving this to me…?"

    voice audio.kieran_vst14_line41
    ki "I want to show you that I’m ready to move on too…"
    t "..."

    voice audio.kieran_vst14_line42
    ki "Hehe, everyone knew nothing about me when I first came here."

    voice audio.kieran_vst14_line43
    ki "It was almost as if you’d forgotten me, so maybe this will help remind you a little~"

    hide cg_fade
    hide fx taiga16
    with dissolve

    voice audio.taiga_vst14_line27
    show taiga sad2 at right2
    t "Kieran…"

    show kieran laugh1 at center
    voice audio.kieran_vst14_line44
    ki "Come on, Taiga! I’m just messing with you! Haha!"

    show kieran_casual at left2
    show kieran talking1 at left2
    with move

    voice audio.kieran_vst14_line45
    ki "But seriously, I want you to keep this for me…! It’s the last favor I’m going to ask you!"

    show taiga shy2 at right2
    voice audio.taiga_vst14_line28
    t "Alright, I’ll take care of it…"

    show kieran confident3 at left2
    voice audio.kieran_vst14_line46
    ki "The next time we meet each other, I’m sure you’ll be proud of me!"

    show taiga talking3 at right2
    voice audio.taiga_vst14_line29
    t "Just don’t forget that you have friends here at Camp Buddy too, Kieran."

    show kieran talking6 at left2
    voice audio.kieran_vst14_line47
    ki "I won’t…! And I’ll try to keep in touch!"

    voice audio.kieran_vst14_line48
    ki "I should go now though… I don’t want to keep Scoutmaster Yoshi waiting."

    show taiga talking2 at right2
    voice audio.taiga_vst14_line30
    t "Alright…"

    show kieran talking3 at left2
    voice audio.kieran_vst14_line49
    ki "Goodbye, Taiga… Thanks for everything."

    show taiga sad1 at right2
    voice audio.taiga_vst14_line31
    t "Goodbye, Kieran…"

    hide kieran_casual
    hide kieran talking3
    with dissolve

    play sound cardriveaway
    $ renpy.pause (3.0, hard=True)
    hide taiga3_camp
    hide taiga worry4
    show taiga2_camp at right2
    show taiga2 sad1 at right2
    t "..."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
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
    play bgsound night loop

    show keitaro2_sleep at left
    show keitaro2 worry2 at left
    show eduard_sleep at center
    show eduard surprised1 at center
    show lee_sleep at right
    show lee worry1 at right
    voice audio.eduard_v_surprised2c
    e "W-What?! So, let me get this straight. Kieran left just like that?!"

    show keitaro2 worry1 at left
    voice audio.keitaro_v_well2
    k "W-Well… Yeah…"

    show eduard worry1 at center
    voice audio.eduard_v_omg2
    e "I’m shook! That’s like the gag of the summer! Just when he and I were gonna be besties soon too."

    show lee talking2 at right
    voice audio.lee_v_agree1a
    l "It is indeed disheartening to know he departed without a proper farewell. "

    show eduard talking4 at center
    voice audio.eduard_v_agree6a
    e "I know right?! We could’ve at least thrown him a despedida bonanza!"

    show lee talking3 at right
    voice audio.lee_v_thinking1
    l "I’m guessing the scoutmasters found no need for a celebratory sendoff. "
    l "It seems Kieran’s involvement with the camp was purely occupational, given he held no regard to his fellow companions with this manner of departure."

    show keitaro2 talking2 at left
    voice audio.keitaro_v_disagree3c
    k "I-I don’t think that’s the case, Lee…"
    k "He preferred to leave quietly because he didn’t want to upset anyone…"

    show eduard talking3 at center
    voice audio.eduard_v_conjunction1c
    e "But it’s such a shame though… There must be a reason why he did that, so I wanna know the real tea!"

    show lee talking2 at right
    voice audio.lee_v_conjunction2b
    l "As much as I don’t want to delve further into the motives of his premature exit, I think the more pressing matter will be the effect of this event given previous history."

    show keitaro2 confused2 at left
    voice audio.keitaro_v_confused2
    k "W-What do you mean, Lee?"

    show lee talking3 at right
    voice audio.lee_v_conjunction3a3
    l "When Kieran decided to abandon Camp Buddy during last year’s term, Taiga was quite perturbed."

    show eduard talking3 at center
    voice audio.eduard_v_agree1d
    e "Yeah, and no matter how hard we tried, he wouldn’t talk about it… It really affected him for the rest of the camp. "
    e "Speaking of Taiga, where is he?!"

    show keitaro2 worry1 at left
    voice audio.keitaro_v_conjunction2a
    k "H-He actually went to see Kieran off… He wasn’t going to let him leave without saying goodbye…"

    show lee thinking1 at right
    voice audio.lee_v_thinking2b
    l "That makes sense… Kieran has most certainly grown closer to all of us during his short stay here at camp…"

    show keitaro2 worry3 at left
    voice audio.keitaro_v_but1
    k "I can’t help but worry about him though… I’m not sure how he’s going to take this…"

    show keitaro2_sleep at p4_1
    show keitaro2 worry1 at p4_1
    show eduard_sleep at p4_2
    show eduard worry1 at p4_2
    show lee_sleep at p4_3
    show lee worry1 at p4_3
    with move

    show taiga2_camp at p4_4
    show taiga2 sad4 at p4_4
    with dissolve

    t "..."

    hide keitaro2_sleep
    hide keitaro2 worry1
    show keitaro_sleep at p4_1
    show keitaro talking2 at p4_1
    voice audio.keitaro_v_taiga1
    k "T-Taiga! Y-You’re back...!"

    show keitaro_sleep at p4_3
    show keitaro worry1 at p4_3
    show eduard_sleep at p4_1
    show eduard worry1 at p4_1
    show lee_sleep at p4_2
    show lee worry1 at p4_2
    with move

    voice audio.keitaro_v_compassion6
    k "H-How did it go…?"

    show taiga2 thinking2 at p4_4
    t "..."

    $ shuffle_menu()
    $ working = False
    menu:
        t "...{fast}"
        "Tell me what happened.":
            $ working = True
            $ score_taiga -= 2
            $ score_taigatop += 1
            hide keitaro_sleep
            hide keitaro worry1
            show keitaro2_sleep at p4_3
            show keitaro2 worry3 at p4_3
            voice audio.keitaro_v_taiga6
            k "Please tell me what happened with you and Kieran…"
            k "You both seem so devastated…"

            show taiga2 sigh1 at p4_4
            voice audio.taiga_v_sigh1
            t "Kieran’s gone now. Talking about it won’t make any difference."

            show keitaro2 sad2 at p4_3
            voice audio.keitaro_v_but1
            k "B-But, if you’re still upset-"

            show taiga2 sad2 at p4_4
            voice audio.taiga2_v_unsure1a
            t "I don’t know what I’m feeling, Keitaro… So please, let’s just leave it at that…"

            show keitaro2 sad1 at p4_3
            k "..."

            show taiga2 talking3 at p4_4
            voice audio.taiga_v_i1
            t "I’m gonna try and get some sleep. Night."
        "Did you and Kieran have a fight?":
            $ working = True
            $ score_taiga -= 2
            $ score_taigabot += 1
            hide keitaro_sleep
            hide keitaro worry1
            show keitaro2_sleep at p4_3
            show keitaro2 worry3 at p4_3
            voice audio.keitaro_v_taiga6
            k "D-Did you and Kieran have a fight…?"

            show taiga2 confused1 at p4_4
            voice audio.taiga2_v_confused1a
            t "Huh? Why would you think that?"

            show keitaro2 worry1 at p4_3
            voice audio.keitaro_v_well2
            k "W-Well, with him leaving suddenly like that, I thought maybe-"

            show taiga2 sad3 at p4_4
            voice audio.taiga2_v_disagree2a
            t "No, we didn’t. It was something else."

            show keitaro2 sad2 at p4_3
            voice audio.keitaro_v_but1
            k "B-But, if you’re still upset-"

            show taiga2 sad2 at p4_4
            voice audio.taiga2_v_unsure1a
            t "I don’t know what I’m feeling, Keitaro… So please, let’s just leave it at that…"

            show keitaro2 sad1 at p4_3
            k "..."

            show taiga2 talking3 at p4_4
            voice audio.taiga_v_i1
            t "I’m gonna try and get some sleep. Night."
        "I'm sure things will turn out okay.":
            $ working = True
            $ score_taiga += 1
            $ score_taigatop += 1
            show keitaro worry1 at p4_3
            voice audio.keitaro_v_taiga6
            k "Things must’ve been hard today, but I’m sure everything will turn out okay…"
            k "I’m still here for you, no matter what."

            show taiga2 sad3 at p4_4
            voice audio.taiga_v_gratitude2b
            t "T-Thanks, Keitaro… But I really don’t know what I’m feeling right now…"
            t "I’ll try and get some sleep, and maybe tomorrow will be better…"

            hide keitaro_sleep
            hide keitaro worry1
            show keitaro2_sleep at p4_3
            show keitaro2 sad2 at p4_3
            voice audio.keitaro_v_okay1
            k "O-Okay… "
        "Why don't you rest?":
            $ working = True
            $ score_taiga += 2
            $ score_taigabot += 1
            show keitaro worry1 at p4_3
            voice audio.keitaro_v_taiga6
            k "Things must’ve been hard today… Maybe you should get some rest…"

            show taiga2 worry1 at p4_4
            voice audio.taiga2_v_agree3e
            t "Y-Yeah, that’s a good idea…"
            t "My mind’s a mess right now… I really don’t know what I’m feeling…"

            hide keitaro_sleep
            hide keitaro sad2
            show keitaro2_sleep at p4_3
            show keitaro2 worry3 at p4_3
            voice audio.keitaro_v_worry3a
            k "Please try to get some sleep, and maybe tomorrow will be better…"

            show taiga2 thinking2 at p4_4
            voice audio.taiga2_v_keitaro2a
            t "Night, Keitaro…"

    hide taiga2_camp
    hide taiga2 thinking2
    hide taiga2 sad3
    hide taiga2 talking3
    with dissolve

    show eduard_sleep at left
    show eduard worry2 at left
    show lee_sleep at center
    show lee sad1 at center
    show keitaro2_sleep at right
    show keitaro2 sad1 at right
    with move

    voice audio.eduard_v_scared5
    e "Oh my… It looks like things didn’t end well…"

    show lee talking2 at center
    voice audio.lee_v_eduard10
    l "Sssh, Eduard! Don’t let Taiga hear you…! It’s best that we leave him alone for now like he asked."

    show eduard talking2 at left
    voice audio.eduard_v_agree2a
    e "You’re right… We should go to sleep too. Hopefully, he’ll be in a better mood when he wakes up…"

    show lee worry3 at center
    voice audio.lee_v_agree3a2
    l "Agreed. We will assist him as soon as he reaches out to us, or, in the worst case, if the situation becomes unstable."

    show eduard sigh1 at left
    voice audio.eduard_v_sigh2
    e "*sigh* I hope it doesn’t come to that…"

    show keitaro2 worry3 at right
    voice audio.keitaro_v_taiga7
    k "Taiga…"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}I had hoped Taiga would come back here feeling better… But I guess it wasn’t fair to expect that knowing Kieran just left…{/i}"
    k "{i}What did he mean when he said he didn’t know what he was feeling, though…? {/i}"
    k "{i}Was I… getting in the way between him and Kieran…? {/i}"
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day32_taiga
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
