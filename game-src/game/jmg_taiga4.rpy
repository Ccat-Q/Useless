image jrm_entry4_0 = "UI/jmg/jrm_entry4_0.jpg"
image jrm_entry4_1 = "UI/jmg/jrm_entry4_1.jpg"
image jrm_entry4_2 = "UI/jmg/jrm_entry4_2.jpg"
image jrm_entry4_3 = "UI/jmg/jrm_entry4_3.jpg"
image jrm_entry4_4 = "UI/jmg/jrm_entry4_4.jpg"
image jrm_entry4_5 = "UI/jmg/jrm_entry4_5.jpg"
image jrm_entry4_6 = "UI/jmg/jrm_entry4_6.jpg"
image jrm_entry4_7 = "UI/jmg/jrm_entry4_7.jpg"
image jrm_entry4_8 = "UI/jmg/jrm_entry4_8.jpg"
image jrm_entry4_9 = "UI/jmg/jrm_entry4_9.jpg"
image jrm_entry4_10 = "UI/jmg/jrm_entry4_10.jpg"

label day22_taiga_jmg4:
    scene jrm_entry4_1 with fade
    yo "Attention, scouts! Today we’re excited to announce the first-ever Camp Buddy sportsfest!"

    yo "Campers will join teams of five and compete in various athletic events, and the winning team will receive a special prize – a trip to the amusement park!"

    yo "Our camp president as well as plenty of visitors will be here to watch, so let’s all do our best and have a great time!"

    yo "Now please pick your teams and get changed into your P.E. gear right away!"

    show jrm_entry4_2 with Dissolve(0.25)
    t "Hey, you two! Want to be on our team? We still need a couple more members!"

    n "Oh! I’d love to, Taiga! What about you, Yoichi?"

    yi "Whatever, not like I can get out of this activity anyway."

    t "Alright! With Ed and Lee, that makes a full-"

    show jrm_entry4_3 with Dissolve(0.25)
    ki "Hey, Taiga, sorry I’m late! I just heard about the activity!"

    show jrm_entry4_4 with Dissolve(0.25)
    ki "Whew… So who else do we want to add to our team?"

    show jrm_entry4_5 with Dissolve(0.25)
    t "A-Actually, Kieran… I’m already on a team, and we’re full."

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show jrm_entry4_6 with Dissolve(0.25)
    ki "Y-You’re kidding right…?"

    t "N-No, sorry, but maybe you can join one of the other-"

    show jrm_entry4_7 with Dissolve(0.25)
    ki "You’ve gotta be fucking kidding me! You’re seriously gonna do this again?!"

    show jrm_entry4_8 with Dissolve(0.25)
    t "K-Kieran! Not here, come with me…!"

    play music old_friend_slow loop
    show jrm_entry4_9 with Dissolve(0.25)
    t "What the hell, Kieran?! Are you seriously trying to make a scene in front of everyone?"

    ki "How is this my fault?! You’re the one who abandoned me AGAIN!"

    t "Seriously?! It’s just a freaking activity! Why is it such a big deal to you?"

    ki "Ever since we came to this camp, we’ve completely stopped spending time together!"

    ki "I invited you here to spend a great summer with you, not for you to cast me aside!"

    t "You’re acting like it’s the end of the fucking world, Kieran! What’s wrong with me trying to make new friends?"

    t "You’re the one who’s being selfish, trying to keep me to yourself!"

    ki "What?! You know that’s not fair, Taiga! "

    ki "All I’m asking for is a little bit of time together…"

    $ renpy.music.stop(channel='music', fadeout = 2.0)
    show jrm_entry4_10 with Dissolve(0.25)
    ki "It’s like you’re not even my boyfriend at all…"

    jump day22_taiga_afterjrnl
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
