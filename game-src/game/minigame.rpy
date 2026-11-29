init python:


    whereStart = 0


    attempts = 5


    correct_pic1 = "polaroid_35"
    correct_pic2 = "polaroid_24"
    correct_pic3 = "polaroid_6"
    correct_pic = correct_pic1
    cur_pic = 1
    selected_pic = 0
    pic_start = True


    text_start = False
    lengthW = 4
    cur_letter = 0
    word1 = "tour"
    word2 = "party"
    word3 = "buddy"
    word4 = "lunch"
    word5 = "bags"
    word = word1
    cur_word = 1
    typed = ""


    reveal1 = False
    reveal1_pg = "Hiro and I arrived to Camp Buddy. The place looked so amazing! The air was so fresh and scenery was beautiful. When we entered the campsite, we were welcomed by Scoutmaster Yoshinori. He then called Natsumi to give us a welcome tour! Natsumi gladly agreed to tour us around. It was so nice of him! He started touring us at the camp’s canteen. It was so full of people! The food there looked so delicious and it smelled so good too! And then, there was a sudden commotion! It was when I first met Yoichi. He was really scary! He was bullying someone at that time. Luckily, we got out of there before things got messier."
    reveal2_pg = "Natsumi brought us to our cabins and showed us our beds. He was supposed to bring us to the other parts of the camp but he said it was not open yet. We received our uniforms and changed into it! The Camp Buddy uniforms were so cool and stylish! Hiro was quite hungry so he went to the cafeteria and I was left alone in the cabin. While I was looking around, I noticed someone was in the room with us all this time. when I met Hunter. Hunter was reading a book that time. I wasn’t sure how to keep up the conversation with him."

    def checkPic_OnButtonPressed():
        if cur_pic == 1:
            if selected_pic != correct_pic and selected_pic != 0:
                globals()['attempts'] -= 1
                renpy.transition(vpunch)
            if selected_pic == correct_pic:
                globals()['pic_start'] = False
                globals()['text_start'] = True
                renpy.music.play("Audio/SFX/sfx_camerashot.ogg",channel='sound')
                renpy.transition(flash)
        if cur_pic == 2:
            if selected_pic != correct_pic and selected_pic != 0:
                globals()['attempts'] -= 1
                renpy.transition(vpunch)
            if selected_pic == correct_pic:
                globals()['pic_start'] = False
                globals()['text_start'] = True
                renpy.music.play("Audio/SFX/sfx_camerashot.ogg",channel='sound')
                renpy.transition(flash)
        if cur_pic == 3:
            if selected_pic != correct_pic and selected_pic != 0:
                globals()['attempts'] -= 1
                renpy.transition(vpunch)
            if selected_pic == correct_pic:
                globals()['pic_start'] = False
                globals()['text_start'] = True
                renpy.music.play("Audio/SFX/sfx_camerashot.ogg",channel='sound')
                renpy.transition(flash)

    def checkLetters_OnButtonPressed():
        if cur_word == 1:
            if cur_letter >= lengthW:
                text_start = False
                if typed != word:
                    globals()['attempts'] -= 1
                    renpy.transition(vpunch)
                    globals()['text_start'] = True
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                if typed == word:
                    
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                    globals()['reveal1'] = True
                    globals()['word'] = word2
                    globals()['lengthW'] = 5
                    globals()['cur_word'] = 2
        elif cur_word == 2:
            if cur_letter >= lengthW:
                text_start = False
                if typed != word:
                    globals()['attempts'] -= 1
                    renpy.transition(vpunch)
                    globals()['text_start'] = True
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                if typed == word:
                    globals()['correct_pic'] = correct_pic2
                    globals()['cur_pic'] = 2
                    globals()['pic_start'] = True
                    globals()['text_start'] = False
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                    globals()['reveal1'] = True
                    globals()['word'] = word3
                    globals()['lengthW'] = 5
                    globals()['cur_word'] = 3
        if cur_word == 3:
            if cur_letter >= lengthW:
                text_start = False
                if typed != word:
                    globals()['attempts'] -= 1
                    renpy.transition(vpunch)
                    globals()['text_start'] = True
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                if typed == word:
                    
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                    globals()['reveal1'] = True
                    globals()['word'] = word4
                    globals()['lengthW'] = 5
                    globals()['cur_word'] = 4
        if cur_word == 4:
            if cur_letter >= lengthW:
                text_start = False
                if typed != word:
                    globals()['attempts'] -= 1
                    renpy.transition(vpunch)
                    globals()['text_start'] = True
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                if typed == word:
                    globals()['correct_pic'] = correct_pic1
                    globals()['cur_pic'] = 3
                    globals()['pic_start'] = True
                    globals()['text_start'] = False
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                    globals()['reveal1'] = True
                    globals()['word'] = word5
                    globals()['lengthW'] = 4
                    globals()['cur_word'] = 5
        if cur_word == 5:
            if cur_letter >= lengthW:
                text_start = False
                if typed != word:
                    globals()['attempts'] -= 1
                    renpy.transition(vpunch)
                    globals()['text_start'] = True
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                if typed == word:
                    
                    globals()['typed'] = ""
                    globals()['cur_letter'] = 0
                    globals()['reveal1'] = True
                    globals()['word'] = word5
                    globals()['lengthW'] = 4
                    globals()['cur_word'] = 5



screen minigame:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    modal True
    add "images/ui/minigame/minigame.png"

    add "images/ui/minigame/keitaro.png" xpos 1640 ypos 810
    add "images/ui/minigame/thought_bubble.png" xpos 900 ypos 850



    if reveal1 == True:
        text reveal1_pg + "{vspace=10}" + reveal2_pg xpos 350 ypos 75 color "000" size 25 xmaximum 600 slow_cps True


    if attempts == 5:
        add "images/ui/minigame/star.png" xpos 1715 ypos 35
    if attempts >= 4:
        add "images/ui/minigame/star.png" xpos 1715 ypos 180
    if attempts >= 3:
        add "images/ui/minigame/star.png" xpos 1715 ypos 325
    if attempts >= 2:
        add "images/ui/minigame/star.png" xpos 1715 ypos 465
    if attempts >= 1:
        add "images/ui/minigame/star.png" xpos 1715 ypos 610


    if pic_start == True:
        imagebutton idle "ui/minigame/"+correct_pic+".png" hover "ui/minigame/"+correct_pic+".png" xpos 55 ypos 200 action SetVariable("selected_pic", correct_pic), checkPic_OnButtonPressed
        imagebutton idle "ui/minigame/polaroid_8.png" hover "ui/minigame/polaroid_36.png" xpos 55 ypos 370 action SetVariable("selected_pic", 2), checkPic_OnButtonPressed
        imagebutton idle "ui/minigame/polaroid_7.png" hover "ui/minigame/polaroid_.png" xpos 55 ypos 540 action SetVariable("selected_pic", 3), checkPic_OnButtonPressed

    if text_start == True:
        add "ui/minigame/"+correct_pic+".png" xpos 1100 ypos 550
    else:
        add "images/ui/minigame/drop.png" xpos 1100 ypos 550



    text typed xpos 1100 ypos 450 bold True size 55 color "000"

    if text_start == False:
        vbox:
            hbox:
                add "images/ui/minigame/t_key_disabled.png" xpos 81 ypos 900
                add "images/ui/minigame/k_key_disabled.png" xpos 82 ypos 900
                add "images/ui/minigame/h_key_disabled.png" xpos 83 ypos 900
                add "images/ui/minigame/i_key_disabled.png" xpos 84 ypos 900
                add "images/ui/minigame/g_key_disabled.png" xpos 85 ypos 900
                add "images/ui/minigame/e_key_disabled.png" xpos 86 ypos 900
                add "images/ui/minigame/u_key_disabled.png" xpos 87 ypos 900
                add "images/ui/minigame/l_key_disabled.png" xpos 88 ypos 900
                add "images/ui/minigame/b_key_disabled.png" xpos 89 ypos 900
                add "images/ui/minigame/d_key_disabled.png" xpos 90 ypos 900
            hbox:
                add "images/ui/minigame/m_key_disabled.png" xpos 81 ypos 905
                add "images/ui/minigame/p_key_disabled.png" xpos 82 ypos 905
                add "images/ui/minigame/s_key_disabled.png" xpos 83 ypos 905
                add "images/ui/minigame/o_key_disabled.png" xpos 84 ypos 905
                add "images/ui/minigame/c_key_disabled.png" xpos 85 ypos 905
                add "images/ui/minigame/a_key_disabled.png" xpos 86 ypos 905
                add "images/ui/minigame/w_key_disabled.png" xpos 87 ypos 905
                add "images/ui/minigame/y_key_disabled.png" xpos 88 ypos 905
                add "images/ui/minigame/n_key_disabled.png" xpos 89 ypos 905
                add "images/ui/minigame/r_key_disabled.png" xpos 90 ypos 905
    elif text_start == True and cur_letter < lengthW:
        vbox:
            hbox:
                imagebutton auto "images/ui/minigame/t_key_%s.png" xpos 81 ypos 900 action SetVariable("typed", typed+"t"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/k_key_%s.png" xpos 82 ypos 900 action SetVariable("typed", typed+"k"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/h_key_%s.png" xpos 83 ypos 900 action SetVariable("typed", typed+"h"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/i_key_%s.png" xpos 84 ypos 900 action SetVariable("typed", typed+"i"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/g_key_%s.png" xpos 85 ypos 900 action SetVariable("typed", typed+"g"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/e_key_%s.png" xpos 86 ypos 900 action SetVariable("typed", typed+"e"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/u_key_%s.png" xpos 87 ypos 900 action SetVariable("typed", typed+"u"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/l_key_%s.png" xpos 88 ypos 900 action SetVariable("typed", typed+"l"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/b_key_%s.png" xpos 89 ypos 900 action SetVariable("typed", typed+"b"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/d_key_%s.png" xpos 90 ypos 900 action SetVariable("typed", typed+"d"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
            hbox:
                imagebutton auto "images/ui/minigame/m_key_%s.png" xpos 81 ypos 905 action SetVariable("typed", typed+"m"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/p_key_%s.png" xpos 82 ypos 905 action SetVariable("typed", typed+"p"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/s_key_%s.png" xpos 83 ypos 905 action SetVariable("typed", typed+"s"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/o_key_%s.png" xpos 84 ypos 905 action SetVariable("typed", typed+"o"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/c_key_%s.png" xpos 85 ypos 905 action SetVariable("typed", typed+"c"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/a_key_%s.png" xpos 86 ypos 905 action SetVariable("typed", typed+"a"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/w_key_%s.png" xpos 87 ypos 905 action SetVariable("typed", typed+"w"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/y_key_%s.png" xpos 88 ypos 905 action SetVariable("typed", typed+"y"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/n_key_%s.png" xpos 89 ypos 905 action SetVariable("typed", typed+"n"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
                imagebutton auto "images/ui/minigame/r_key_%s.png" xpos 90 ypos 905 action SetVariable("typed", typed+"r"), SetVariable("cur_letter", cur_letter+1), checkLetters_OnButtonPressed
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
