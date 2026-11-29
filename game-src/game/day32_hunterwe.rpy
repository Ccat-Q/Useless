label day32_hunterwe:
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (3.0, hard=True)

    scene bg_fieldsunset with fade
    $ location = location_fields
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound windy loop

    show keitaro_camp at left2
    show keitaro talking2 at left2
    show hunter_camp at right2
    show hunter sad5 at right2
    voice audio.keitaro_v_hunter1
    k "H-Hunter! There you are…!!"

    voice audio.hunter_v_keitaro6d
    hu "*sniff* Keitaro…"

    show hunter sad6 at right2
    voice audio.hunter_v_apology6d
    hu "I’m sorry… I didn’t want anyone to see me like this… Especially you…"

    show keitaro sad2 at left2
    voice audio.keitaro_v_hunter5
    k "I heard about what happened…"

    show hunter sad5 at right2
    hu "..."

    hide keitaro_camp
    hide keitaro sad2
    show keitaro2_camp at left2
    show keitaro2 worry3 at left2
    voice audio.keitaro_v_apology1
    k "I'm so sorry, Hunter... I didn’t think your parents would go as far as pulling you out of camp…"

    play music sweet_sorrow loop
    show hunter sigh3 at right2
    voice audio.hunter_v_cry1e
    hu "This is so unfair, Keitaro…"
    hu "I… should have known better than to try and convince them about art school... "

    show hunter sad6 at right2
    voice audio.hunter_v_i1
    hu "Deep down, I always knew this would happen… It’s why I was so scared to tell them…"
    hu "There was never any chance of me being an artist… Why did I even think I could do it in the first place?"

    hide keitaro2_camp
    hide keitaro2 worry3
    show keitaro_camp at left2
    show keitaro worry1 at left2
    voice audio.keitaro_v_wait2
    k "That’s not true, Hunter! You’re so talented… I really know you can do it…"

    show hunter shy4 at right2
    voice audio.hunter_v_disagree3
    hu "Then why can’t my parents see that at all?!"
    hu "Were you lying to me all this time?!"

    show hunter shy5 at right2
    voice audio.hunter_v_mnn1c
    hu "W-Was… everyone lying to me all this time…?"

    hide keitaro_camp
    hide keitaro worry1
    show keitaro2_camp at left2
    show keitaro2 worry1 at left2
    voice audio.keitaro_v_well2
    k "When we told you that you were an amazing artist, it was what we really saw in you."
    k "And it’s what we thought you were happy with."

    show hunter sigh3 at right2
    hu "..."

    show hunter sad2 at right2
    show keitaro2 sad3 at left2
    voice audio.hunter_v_i1
    hu "I… I really can’t understand… "

    show hunter sad6 at right2
    voice audio.hunter_v_cry1e
    hu "Why can’t my parents see what you see in me too?"

    show hunter sad6 at right2
    voice audio.hunter_v_keitaro6e
    hu "I've done everything I can, Keitaro. And you were there for all of it."

    show hunter sad6 at right2
    hu "I did my best on every piece I worked on here at camp, hoping I could somehow impress them."

    show hunter sigh1 at right2
    voice audio.hunter_v_sigh1
    hu "I just wanted to make them realize that I'd grown enough to make my own decisions…"
    hu "With everyone here at camp, I’ve learned so much about myself and all the things I never knew I was capable of…"

    show hunter shy4 at right2
    voice audio.hunter_v_cry1d
    hu "And now my parents are going to take it all away just like that…?"
    hu "Why did they even send me here? What am I supposed to do now..? How am I supposed to feel…?"

    show hunter sigh2 at right2
    voice audio.hunter_v_cry1g
    hu "*cries*"

    show keitaro2 sad4 at left2
    voice audio.keitaro_v_hunter8
    k "Hunter…"

    show hunter shy4 at right2
    voice audio.hunter_v_i1
    hu "And now… I won’t be able to chase after my dreams with the one talent that gives me confidence…"
    hu "But what really scares me right now is that l have to leave everyone who believes in me too…"

    show hunter shy5 at right2
    voice audio.hunter_v_mnn1a3
    hu "Knowing my parents… they'll probably try to take me as far away as they can from you guys. They think you're all trying to make me go against their plans…"

    show hunter sigh1 at right2
    voice audio.hunter_v_sigh1
    hu "There would be nothing left to what I became here at camp…"

    show hunter sigh3 at right2
    voice audio.hunter_v_sniffcry1a1
    hu "*cries*"

    scene cg black with fade
    $ renpy.pause (2.0, hard=True)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    k "{i}I just stood there, at a loss for words as I watched Hunter break down like this in front of me. {/i}"
    k "{i}A part of me knows that there must have been something I could’ve said to make Hunter feel any better.{/i}"
    k "{i}But at that moment, I knew there was nothing else I could do.{/i}"
    k "{i}I thought that all this time, I would be able to make Hunter feel happy and get him through all this just like he did for me.{/i}"
    scene cg black with fade
    k "{i}In the end, maybe it was best for him to follow his parents’ decisions rather than try to go against them and fall apart like this.{/i}"
    k "{i}Maybe this wasn’t the right time for him to do what he thinks makes him happy…{/i}"
    k "{i}Maybe… some things just aren’t meant to be…{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    play sound sleeping_time
    $ time_transition_night_to_day()

    jump day33_hunterwe
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
