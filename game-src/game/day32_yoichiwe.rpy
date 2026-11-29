label day32_yoichiwe:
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
    k "{i}(Yoichi looks devastated… I don’t know if I can help him at all… But I have to try…){/i}"

    show keitaro_camp at left2
    show keitaro surprised2 at left2
    show yoichi2_camp_wet at right2
    show yoichi2 sad3 at right2
    with move

    hide keitaro_camp
    hide keitaro surprised4
    show keitaro2_camp at left2
    show keitaro2 sad2 at left2
    voice audio.keitaro_v_yoichi5
    k "Yoichi…"

    show yoichi2 sad1 at right2
    yi "..."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_thinking5a
    k "I-I hope you don’t mind if I sit here…"
    yi "..."

    show keitaro2 sad5 at left2
    voice audio.keitaro_v_thinking1
    k "U-Umm… Yoichi… I’m really sorry about what happened… "

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_yoichi5
    k "I know you’re feeling really upset right now, but… I really want you to know that…"
    k "I’m right here with you to get through all of this—"

    show yoichi2 sad5 at right2
    voice audio.yoichi_v_annoyed2
    yi "Don’t bother… It doesn’t matter now, anyway…"
    yi "You’ll be leaving tomorrow, and the only family I had left is gone… "

    show yoichi2 sad2 at right2
    voice audio.yoichi_v_sigh3
    yi "There’s nothing left to talk about."
    yi "I’m just back to where I started… Being alone. It’s what I’m used to anyway…"

    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised6
    k "Why do you keep saying that you’ve always been alone?"
    k "I know you told me about your past, but I’m sure there are things you left out."

    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "All throughout the camp term, I’ve been learning more and more about you, but I still felt like I was missing something… "
    k "I hope you don’t take this the wrong way. I really am grateful for everything you’ve said to me…"

    show keitaro2 worry3 at left2
    voice audio.keitaro_v_unsure1
    k "It’s wrong of me to try and force you to tell me… But this time… I really want to help you… "
    k "And the only way for me to help is if I know the truth about what happened… "

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_confused1
    yi "Do you seriously think that talking about my past will make me feel any better right now?"
    yi "I never deserved what happened to me…! Or to have Yuki taken away from me!"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_apology1
    k "I-I’m sorry, Yoichi… That was the wrong thing to ask…"

    show yoichi2 worry2 at right2
    voice audio.yoichi_v_keitaro10
    yi "I know what you’re trying to do, Keitaro, and I appreciate it… But you’ve already helped me enough."
    yi "There’s no way for me to just pretend that everything is fine. Not without Yuki."

    show yoichi2 annoyed4 at right2
    voice audio.yoichi_v_whatever1
    yi "Just please… Leave me alone."

    show keitaro2 sad2 at left2
    voice audio.keitaro_v_yoichi5
    k "You know I can’t do that… I promised I’d always be there for you, didn’t I?"

    show yoichi2 sad5 at right2
    voice audio.yoichi_v_annoyed2
    yi "You’re saying that now, but you’re going to leave me once this summer camp is over…"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_well2
    k "I…"

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh1
    yi "You don’t have to explain yourself. I appreciate all the times we spent together, but I’ve always known that they weren’t meant to last anyway…"

    hide yoichi2_camp_wet
    hide yoichi2 sigh1
    with dissolve

    show keitaro2 sad1 at left2
    k "..."

    scene cg black with fade
    k "{i}As I sat there quietly, I couldn’t help but blame myself for failing to bring Yoichi back from his sadness…{/i}"
    k "{i}I may have said the wrong things… Maybe asking him to move on from Yuki so soon was too cruel…{/i}"
    k "{i}I’m sorry, Yoichi… I wasn’t there for you when you needed me the most…{/i}"
    $ renpy.pause (2.0, hard=True)
    k "{i}Before too long, Scoutmaster Yoshi came to check on us… He looked at me, and I just shook my head…{/i}"
    k "{i}Scoutmaster Yoshi gave a deep sigh and asked for me to go back to my cabin and rest…{/i}"
    k "{i}On our way back to the cabin, he patted me on the shoulder and told me that Yoichi would get through this…{/i}"
    k "{i}But after seeing Yoichi like that… I wasn’t sure if he could ever recover…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day35_yoichiwe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
