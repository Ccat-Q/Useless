init python:
    char_list2 = ["Keitaro", "Hiro", "Hunter", "Natsumi", "Yoichi", "Taiga", "Eduard", "Lee", "Yoshinori", "Aiden", "Goro",
    "Yuri", "Seto", "Felix", "William", "Hina", "Archer", "Heather", "Naoto", "Yuki", "Kieran"]
    char_index2 = "Keitaro"

    about_grid_x = 4
    about_grid_y = 6

    def change_char2(char2) :
        global char_index2
        char_index2 = char2

    def about_unlocked(char2):
        if char2 == "Hina" and "hiro" not in persistent.routes_completed :
            return False
        elif char2 == "Yuki" and "yoichi" not in persistent.routes_completed :
            return False
        elif char2 == "Archer" and "hunter" not in persistent.routes_completed :
            return False
        elif char2 == "Heather" and "hunter" not in persistent.routes_completed :
            return False
        elif char2 == "Naoto" and "natsumi" not in persistent.routes_completed :
            return False
        elif char2 == "Kieran" and "taiga" not in persistent.routes_completed :
            return False
        elif char2 == "William" and len(persistent.routes_completed) < 1 :
            return False
        else:
            return True






screen about:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/ui/about/spanish/about_bg_sp.png"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/about/portuguese/about_bg_p.png"
    else:
        add "images/ui/about/about_bg.png"

    imagebutton auto "images/ui/about/back_%s.png" action Hide("about") xpos 1799 ypos 955 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"


    grid about_grid_x about_grid_y:
        xpos 1335
        ypos 256
        xmaximum 1735
        ymaximum 783
        spacing 17
        for char2 in char_list2:

            if about_unlocked(char2):
                if char2 is char_index2:
                    add "images/ui/dressup/char_select.png"

                else:
                    imagebutton idle "images/ui/dressup/char_idle.png" hover "images/ui/dressup/char_hover.png":
                        activate_sound "Audio/Buttons/button_accept.ogg"
                        action Function(change_char2, char2)
            else:
                add "images/ui/dressup/char_idle.png"
        if (len(char_list2) < (about_grid_x*about_grid_y)):
            for i in range(0, ((about_grid_x*about_grid_y) - len(char_list2))):
                text ""


    for char2 in char_list2:
        if about_unlocked(char2):
            add "images/ui/about/" + char2 + ".png"
        else:
            add "images/ui/about/" + char2 + "_hide.png"
    if (persistent.current_lang == "Spanish"):
        add "images/ui/about/spanish/" + char_index2 + "_profile_sp.png"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/about/portuguese/" + char_index2 + "_profile_p.png"
    else:
        add "images/ui/about/" + char_index2 + "_profile.png"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
