label day32_yoichipe:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_pier_gloom with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show keitaro_camp at p5_1
    show keitaro surprised2 at p5_1
    show yoichi2_camp_wet at p5_5
    show yoichi2 sad3 at p5_5
    k "{i}(There he is…!){/i}"

    yi "..."

    show keitaro angry1 at p5_1
    k "{i}(I'm sure Yoichi is hurting right now... but I know he needs me more than ever! I have to do my best to help him move past this!){/i}"

    play music winter_wolf_slow loop
    scene cg yoichi9_be1 with fade
    voice audio.keitaro_vsy13_line1
    k "Yoichi..."
    yi "..."

    show cg yoichi9_be2 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line2
    k "I-I hope you don’t mind if I sit here…"
    yi "..."

    voice audio.keitaro_vsy13_line3
    k "Y-You’re all wet… Can we get your clothes changed at least…?"
    yi "..."

    show cg yoichi9_3 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line4
    k "U-Umm… Yoichi… I’m really sorry about what happened… "
    voice audio.keitaro_vsy13_line5
    k "I know you’re feeling devastated right now, but… I really want you to know that…"
    voice audio.keitaro_vsy13_line6
    k "I’m right here to help you get through all this—"

    show cg yoichi9_4 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line1
    yi "Don’t bother… It doesn’t matter now anyway…"
    voice audio.yoichi_vsy13_line2
    yi "The only family I have left is gone… "
    voice audio.yoichi_vsy13_line3
    yi "I’m just back to where I started… Being alone. It’s what I’m used to anyway…"

    show cg yoichi9_5 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line7
    k "Y-Yoichi… "
    voice audio.keitaro_vsy13_line8
    k "I-I know this may not be the best time to ask, but… what exactly happened in your past?"
    voice audio.keitaro_vsy13_line9
    k "All throughout the camp term, I’ve been learning more and more about you, but I still felt like something was missing… "
    voice audio.keitaro_vsy13_line10
    k "I hope you don’t take this the wrong way. I really am grateful for everything you’ve said to me…"
    voice audio.keitaro_vsy13_line11
    k "It’s wrong of me to try and force you to tell me… But this time… I really want to help you… "
    voice audio.keitaro_vsy13_line12
    k "And the only way for me to help is if I know the truth about what happened… "
    voice audio.keitaro_vsy13_line13
    k "Why did you have to live alone in the streets in the first place…? Where is your family…? "

    show cg yoichi9_6 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line4
    yi "Tch! I don’t know and I don’t care! What I had doesn’t have the right to be called a family after all the bullshit they put me through!"
    voice audio.keitaro_vsy13_line14
    k "W-Why do you hate your family so much…?"
    voice audio.yoichi_vsy13_line5
    yi "How could I not? I’m an only child but my so-called mother kept calling me a curse!"
    voice audio.keitaro_vsy13_line15
    k "W-What do you mean, Yoichi…?"

    show cg yoichi9_7 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line6
    yi "Every time she looked at me, she was always disgusted by how much I looked like my father. "
    voice audio.yoichi_vsy13_line7
    yi "That was reason enough for her to hate me… She would hit me all the time for no reason…"
    voice audio.yoichi_vsy13_line8
    yi "I never met my father, so all I know is how much my mother hated him… "
    voice audio.keitaro_vsy13_line16
    k "I… I’m sorry… I didn’t know… I-Is that why you ran away from home, Yoichi…?"

    show cg yoichi9_8 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line9
    yi "No… Even after all that, I still saw her as my mother."
    voice audio.yoichi_vsy13_line10
    yi "But no matter what I did, she never saw me as her son. She always looked at me like I was some kind of monster… "

    show cg yoichi9_9 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line17
    k "T-That’s terrible… "
    voice audio.keitaro_vsy13_line18
    k "B-But how did you end up in the streets if you didn’t run away from home…?"
    yi "..."
    voice audio.keitaro_vsy13_line19
    k "I-I’m sorry… I shouldn’t be forcing you to tell me all of this…"

    show cg yoichi9_10 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line11
    yi "No… It’s alright… I was planning on telling you eventually, anyway…"
    voice audio.yoichi_vsy13_line12
    yi "You deserve to know everything… "

    show cg yoichi9_11 with Dissolve(0.25)
    $ renpy.pause (2.0, hard=True)
    yi "..."

    show cg yoichi9_12 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line13
    yi "For the longest time, my mom was cruel and mean to me."
    voice audio.yoichi_vsy13_line14
    yi "Then one day, she was suddenly nice to me and told me to pack up all our things, so we could go on a trip and I could have a treat along the way. "
    voice audio.yoichi_vsy13_line15
    yi "I was gullible and stupid… Once we got to the pier, she gave me some money to buy some ice cream. By the time I got back, she was just…"

    show cg yoichi9_13 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line16
    yi "Gone…"

    show cg yoichi9_14 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line17
    yi "I was crying and panicking when I tried to look for her until finally, I saw her on a ferry. Sailing away…"
    voice audio.yoichi_vsy13_line18
    yi "She looked down right at me while I was screaming for her, and then she just turned away."
    voice audio.yoichi_vsy13_line19
    yi "That’s when I realized that she had left me to rot… alone…"
    voice audio.keitaro_vsy13_line20
    k "Y-Yoichi… I’m so sorry… I had no idea you had to go through all of that…"

    show cg yoichi9_15 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line20
    yi "I learned to fend for myself and tried to get by alone every single day. Then I met Yuki…"
    voice audio.yoichi_vsy13_line21
    yi "I saw so much of myself in her… She was the best thing to ever happen to me… "

    show cg yoichi9_16 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line22
    yi "But now Yuki is gone… And I’m alone again… "

    show cg yoichi9_17 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line23
    yi "I lost the only family I had… "

    show cg yoichi9_18 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line21
    k "W-What about us? Don’t you see us as your family too? "
    voice audio.keitaro_vsy13_line22
    k "I know that no one can ever replace what Yuki was to you… But you’re not alone, Yoichi… "
    voice audio.keitaro_vsy13_line23
    k "Scoutmaster Yoshi cares about you… Your friends care about you… and of course… I care about you…"

    show cg yoichi9_19 with Dissolve(0.25)
    $ renpy.pause (1.0, hard=True)
    yi "..."

    show cg yoichi9_20 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line24
    k "I’ve never felt the pain and suffering you have throughout your life, so I'll never fully understand what you're feeling right now…"
    voice audio.keitaro_vsy13_line25
    k "But one thing’s for sure, it’s never easy to lose a loved one…"
    voice audio.keitaro_vsy13_line26
    k "You've stayed so strong your whole life, even after everything that you've been through..."
    voice audio.keitaro_vsy13_line27
    k "That's what I've always admired about you..."

    show cg yoichi9_21 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line28
    k "Yuki wouldn’t want to see you sad like this… I’m sure that’s why she tried to get away with her last breath… She didn’t want you to see her like that…"
    voice audio.keitaro_vsy13_line29
    k "Goodbyes are always painful… but… it’s not all over, Yoichi…"
    voice audio.keitaro_vsy13_line30
    k "Try not to dwell on sadness and look at what Yuki left for you instead… "
    voice audio.keitaro_vsy13_line31
    k "She died to give birth to her puppies, and I’m sure she’s counting on you to take care of them just like you took care of her…"
    voice audio.keitaro_vsy13_line32
    k "I know it’s unfair to ask you to move on, but I just wanted to remind you that Yuki’s passing doesn’t mean that you’re alone. "

    show cg yoichi9_22 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line33
    k "You have a family here who’ll never leave you, no matter what."
    voice audio.keitaro_vsy13_line34
    k "And of course… I’m here…"
    voice audio.keitaro_vsy13_line35
    k "I really want to have a family with you."

    show cg yoichi9_23 with Dissolve(0.25)
    voice audio.keitaro_vsy13_line36
    k "That’s how much I love you."
    k "{i}(I didn’t know what came over me, but I finally let those words out…){/i}"
    k "{i}(I’d always known that there was no other reason for me to care this much for Yoichi…){/i}"
    k "{i}(It may have been the harshest of times for him, but I couldn’t help but be glad that I shared that moment with him.){/i}"

    show cg yoichi9_24 with Dissolve(0.25)
    k "{i}(Yoichi kissed me back, and I was sure that he felt the same way that I did…){/i}"
    k "{i}(I felt that he was ready to give up all the sadness and pain and let me in as our lips touched…){/i}"

    show cg yoichi9_25 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line24
    yi "All this time… I guess I’ve been the stupid one, huh?"
    voice audio.yoichi_vsy13_line25
    yi "I almost missed everything you’ve done for me in our time here at camp…"
    voice audio.yoichi_vsy13_line26
    yi "Even at my lowest point… Even when I was pushing you away… You’re still here for me…"

    show cg yoichi9_26 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line27
    yi "I never thought the day would come that… I would be able to feel this warmth from someone… "
    voice audio.yoichi_vsy13_line28
    yi "Losing Yuki… I thought I had lost my reason to live…"

    show cg yoichi9_27 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line29
    yi "But seeing that you’re always here for me… I know I can face tomorrow with a smile."

    show cg yoichi9_28 with Dissolve(0.25)
    voice audio.yoichi_vsy13_line30
    yi "That’s how much I love you too…"

    scene cg black with fade

    k "{i}As we sat on the pier, I could feel Yoichi’s frustration and sadness while we kissed…{/i}"
    k "{i}Yoichi put his hands on me, laying me down on the ground as I watched him mount himself on top of me…{/i}"
    k "{i}It wasn’t until then that I knew how much we wanted each other here and now…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    show screen location
    show screen timeline
    show screen quick_menu

    jump day32_yoichi_11p

label day32_aftersxyoichipe:

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_pier_sunset with fade
    $ location = location_pier
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop

    show keitaro_camp at left3
    show keitaro confused3 at left3
    show yoichi2_camp_wet at right3
    show yoichi2 normal1 at right3
    voice audio.keitaro_v_yoichi5
    k "Are you feeling any better, Yoichi…?"

    show yoichi2 talking4 at right3
    voice audio.yoichi_v_agree9d
    yi "Y-Yeah… You’ve always known how to handle me, Keitaro…"

    show keitaro compassion3 at left3
    voice audio.keitaro_v_laugh4
    k "I’m glad to hear that… "

    show yoichi2 worry2 at right3
    voice audio.yoichi_v_keitaro10
    yi "Keitaro, I…"
    yi "I want to thank you… for staying with me until the end…"

    voice audio.keitaro_v_cheerup
    k "I would do anything to make you happy again. I want you to know that I’ll be with you through all of this…"

    show keitaro talking2 at left3
    voice audio.keitaro_v_well1
    k "After all, loving someone means you’ll never get tired of taking care of them!"
    k "I know for sure that you would do the same for me!"

    show yoichi2 smile1 at right3
    voice audio.yoichi_v_agree8b2
    yi "You’re right… "
    yi "Even though I’m sad that Yuki is gone, you made me realize that there’s still a lot ahead of me… "

    show yoichi2 talking1 at right3
    voice audio.yoichi_v_thinking2
    yi "Yuki has left me with her puppies… I’m sure she’s counting on me to take care of them the same way I did for her!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_laugh4
    k "That’s the Yoichi I know~! "

    show yoichi2 confused3 at right3
    voice audio.yoichi_v_thinking4a
    yi "W-What happened to them by the way…? I couldn’t even think straight earlier…"

    show keitaro talking2 at left3
    voice audio.keitaro_v_dontworry1
    k "They’re safe and being well taken care of! Sir Aiden is looking after them right now. And I’m sure Scoutmaster Yoshi is helping too."

    show yoichi2 relief4 at right3
    voice audio.yoichi_v_agree8c1
    yi "Thank goodness… I’ll have to thank them both later…"

    show keitaro grin1 at left3
    voice audio.keitaro_v_yoichi5
    k "I’m so proud of you, Yoichi…"

    show yoichi2 confused3 at right3
    voice audio.yoichi_v_confused1
    yi "H-Huh…?"

    show keitaro talking3 at left3
    voice audio.keitaro_v_well1
    k "Well, earlier you said you only trust me, but you trust Scoutmaster Yoshi and Sir Aiden enough to leave the puppies with them."
    k "And the fact that you still care about the puppies despite what happened shows how responsible you are now."

    show yoichi2 annoyed1 at right3
    voice audio.yoichi_v_sarcastic2
    yi "Of course! Like you said, they’re the only thing Yuki left behind. I’ll treasure them with all my heart!"

    show keitaro talking1 at left3
    voice audio.keitaro_v_surprised6
    k "Do you want to see them now…? "

    show yoichi2 sigh1 at right3
    voice audio.yoichi_v_disagree2
    yi "Nah, if Yoshi is taking care of them… then they’re in good hands… Right now, I should just focus on picking myself up."

    show keitaro thinking2 at left3
    voice audio.keitaro_v_thinking5a
    k "Wait a minute. Did you just call Scoutmaster Yoshi by his name? This is the first time I’ve heard you not calling him by a nickname..!"

    show yoichi2 talking4 at right3
    voice audio.yoichi_v_doubt4a
    yi "D-Did I…? I guess it just came out by itself."

    show keitaro compassion3 at left3
    voice audio.keitaro_v_laugh4
    k "Does that mean that you like Scoutmaster Yoshi too…?"

    show yoichi2 smile1 at right3
    voice audio.yoichi_v_conjunction1a1
    yi "W-Well, it’s not that I like him… I see him more as a really responsible father… "
    yi "I should be more like him if I want to be a good dad to my puppies… "

    show yoichi2 smile1 at right3
    voice audio.yoichi_v_thinking2
    yi "And besides… I need to take care of you too…"

    show keitaro surprised1 at left3
    voice audio.keitaro_v_question3
    k "Look who’s talking~ You’re the one I need to take care of right now!"

    show yoichi2 annoyed2 at right3
    voice audio.yoichi_v_apology5
    yi "Hmph… I promise I will repay what you did for me someday…"

    show keitaro compassion2 at left3
    voice audio.keitaro_v_yoichi5
    k "Yoichi…"

    show yoichi2 worry1 at right3
    voice audio.yoichi_v_soo1a
    yi "What do you say? Do you wanna have a family with me…?"

    show keitaro laugh2 at left3
    voice audio.keitaro_v_laugh1
    k "Haha! Wasn’t I the one who said that in the first place?"

    show yoichi2 confident3 at right3
    voice audio.yoichi_v_hah1
    yi "I’m just making sure you’re really serious about this! Being a parent is no joke, you know!"

    show keitaro smile2 at left3
    voice audio.keitaro_v_laugh4
    k "You’re making it sound like the puppies are our children."

    show yoichi2 talking1 at right3
    voice audio.yoichi_v_confused1
    yi "Of course they are! So do you want to be their mom or not?!"

    show keitaro surprised1 at left3
    voice audio.keitaro_v_surprised9
    k "E-Eh? Can’t we be both dads?"

    show yoichi2 angry1 at right3
    voice audio.yoichi_v_argh2
    yi "GAH! You know I hate talking about corny shit like this! So, just answer me!"

    show keitaro talking2 at left3
    voice audio.keitaro_v_agree2
    k "I do, Yoichi. "

    show yoichi2 worry1 at right3
    yi "...!"

    show yoichi2 talking2 at right3
    voice audio.yoichi_v_hah1
    yi "Good…"

    show keitaro compassion2 at left3
    k "{i}(Seeing Yoichi finally smiling again… It made me feel sure that he’d find true happiness…){/i}"

    show keitaro thinking2 at left3
    voice audio.keitaro_v_rush2
    k "So, should we go back to the cabin now? Your clothes are still soaked from the rain, and I don’t want you getting sick…"

    show yoichi2 thinking1 at right3
    voice audio.yoichi_v_thinking2
    yi "Can we stay here a little longer…?"

    show keitaro compassion3 at left3
    voice audio.keitaro_v_agree5a
    k "Sure, Yoichi…"

    scene cg black with fade

    k "{i}Yoichi and I sat down at the pier, watching the sun until it completely set…{/i}"
    k "{i}I could tell that Yoichi was at peace with himself and his past…{/i}"
    k "{i}And now he’d become honest with himself and his feelings too… He's changed so much…{/i}"
    k "{i}Yoichi thanked me one last time, and we held hands… {/i}"
    $ renpy.pause (1.0, hard=True)
    k "{i}Before too long, Scoutmaster Yoshi came to check on us… He looked so relieved to see Yoichi acting normally again…{/i}"
    k "{i}He then asked us to go back and get some rest, reassuring us that Yuki’s puppies were well sheltered and taken care of…{/i}"
    k "{i}On our way back to the cabin, Scoutmaster Yoshi patted me on my shoulder and thanked me for being there when Yoichi needed me the most…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_yoichipe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
