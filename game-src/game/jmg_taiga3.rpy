image jrm_entry3_0 = "UI/jmg/jrm_entry3_0.jpg"
image jrm_entry3_1 = "UI/jmg/jrm_entry3_1.jpg"
image jrm_entry3_2 = "UI/jmg/jrm_entry3_2.jpg"
image jrm_entry3_3 = "UI/jmg/jrm_entry3_3.jpg"
image jrm_entry3_4 = "UI/jmg/jrm_entry3_4.jpg"
image jrm_entry3_5 = "UI/jmg/jrm_entry3_5.jpg"
image jrm_entry3_6 = "UI/jmg/jrm_entry3_6.jpg"
image jrm_entry3_7 = "UI/jmg/jrm_entry3_7.jpg"
image jrm_entry3_8 = "UI/jmg/jrm_entry3_8.jpg"
image jrm_entry3_9 = "UI/jmg/jrm_entry3_9.jpg"
image jrm_entry3_10 = "UI/jmg/jrm_entry3_10.jpg"

label day19_taiga_jmg3:
    scene jrm_entry3_0 with fade
    $ renpy.pause(hard=False)
    show jrm_entry3_1 with Dissolve(0.25)
    ki "Man, I’ve barely seen you since the camping trip."

    t "Haha, yeah, I’ve just been so busy – there’s been a ton to do around here!"

    ki "I-I know, but I wanna spend some time with you too, you know. "

    ki "We came here to hang out together, right?"

    t "How about I make it up to you—let's meet up for dinner tonight?"

    t "We can play some board games after too!"

    show jrm_entry3_2 with Dissolve(0.25)
    ki "That sounds great, Taiga! I’d really love that-"

    show jrm_entry3_3 with Dissolve(0.25)
    mys "Hey, Taiga! Are you coming?"

    t "Oops, I gotta go, Kieran! I’ll see you tonight though!"

    ki "R-Right, see you then!"

    show jrm_entry3_4 with Dissolve(0.25)
    t "Umm…?"

    yi "Get outta my way or else you’ll get a taste of this!"

    l "M-My paperwork…!"

    e "Slaaaaayyy~!"

    t "Hahaha! Slow down, you two!"

    n "That spot over there needs some sweeping too!"

    t "You got it!"

    show jrm_entry3_5 with Dissolve(0.25)
    ki "Looks like he’s not coming… "

    show jrm_entry3_6 with Dissolve(0.25)
    t "Haha, today was fun, guys! See ya again tomorrow!"

    show jrm_entry3_7 with Dissolve(0.25)
    t "O-Oh… Kieran…!"

    ki "You totally forgot, didn’t you…?"

    t "C-Crap! I’m sorry, Kieran! I didn’t mean to-"

    show jrm_entry3_8 with Dissolve(0.25)
    ki "That’s bullshit and you know it! What was the point of even coming here if you were just gonna ignore me the whole time?!"

    t "H-Hey! You could have joined me and my friends if you wanted, but you decided to sulk around here instead!"

    ki "I didn’t join this stupid camp for them, I did it to spend time with you! "

    ki "But if you don’t care about that, then you should just go back to your ‘friends!’"

    show jrm_entry3_9 with Dissolve(0.25)
    t "FINE! You’re being a dick anyway, so why would I want to hang out with you?!"

    t "I’m outta here!"

    ki "T-Taiga…!"

    show jrm_entry3_10 with Dissolve(0.25)
    ki "..."

    jump day19_taiga_afterjrnl
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
