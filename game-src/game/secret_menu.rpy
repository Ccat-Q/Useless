screen secret_menu:
    tag menu

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if (persistent.current_lang == "Spanish"):

        add "images/UI/secret/spanish/background_sp.jpg"


        imagebutton idle "images/UI/secret/dressup_idle.png" hover "images/UI/secret/spanish/dressup_sp_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show("dressup")]
            xpos 135
            ypos 101


        imagebutton idle "images/UI/secret/music_idle.png" hover "images/UI/secret/spanish/music_sp_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("music_player"), Stop("music")]
            xpos 1093
            ypos 335


        imagebutton idle "images/UI/secret/fx_idle.png" hover "images/UI/secret/spanish/fx_sp_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fx_gallery")]
            xpos 620
            ypos 109


        imagebutton idle "images/UI/secret/crack_idle.png" hover "images/UI/secret/crack_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("crack_gallery")]
            xpos 806
            ypos 559


        imagebutton idle "images/UI/secret/tv_idle.png" hover "images/UI/secret/tv_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("video_player"), Stop("music")]
            xpos 1431
            ypos 255


        imagebutton idle "images/UI/secret/cabinet_idle.png" hover "images/UI/secret/spanish/cabinet_sp_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("poster_gallery")]
            xpos 1014
            ypos 559


        imagebutton idle "images/UI/secret/fan_idle.png" hover "images/UI/secret/spanish/fan_sp_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fanart_gallery")]
            xpos 914
            ypos 80
    elif (persistent.current_lang == "Portuguese"):

        add "images/UI/secret/portuguese/background_p.jpg"


        imagebutton idle "images/UI/secret/dressup_idle.png" hover "images/UI/secret/portuguese/dressup_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show("dressup")]
            xpos 135
            ypos 101


        imagebutton idle "images/UI/secret/music_idle.png" hover "images/UI/secret/portuguese/music_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("music_player"), Stop("music")]
            xpos 1093
            ypos 335


        imagebutton idle "images/UI/secret/fx_idle.png" hover "images/UI/secret/portuguese/fx_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fx_gallery")]
            xpos 620
            ypos 109


        imagebutton idle "images/UI/secret/crack_idle.png" hover "images/UI/secret/crack_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("crack_gallery")]
            xpos 806
            ypos 559


        imagebutton idle "images/UI/secret/tv_idle.png" hover "images/UI/secret/portuguese/tv_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("video_player"), Stop("music")]
            xpos 1431
            ypos 255


        imagebutton idle "images/UI/secret/cabinet_idle.png" hover "images/UI/secret/portuguese/cabinet_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("poster_gallery")]
            xpos 1014
            ypos 559


        imagebutton idle "images/UI/secret/fan_idle.png" hover "images/UI/secret/portuguese/fan_p_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fanart_gallery")]
            xpos 914
            ypos 80
    else:

        add "images/UI/secret/background.jpg"


        imagebutton idle "images/UI/secret/dressup_idle.png" hover "images/UI/secret/dressup_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show("dressup")]
            xpos 135
            ypos 101


        imagebutton idle "images/UI/secret/music_idle.png" hover "images/UI/secret/music_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("music_player"), Stop("music")]
            xpos 1093
            ypos 335


        imagebutton idle "images/UI/secret/fx_idle.png" hover "images/UI/secret/fx_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fx_gallery")]
            xpos 620
            ypos 109


        imagebutton idle "images/UI/secret/crack_idle.png" hover "images/UI/secret/crack_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("crack_gallery")]
            xpos 806
            ypos 559


        imagebutton idle "images/UI/secret/tv_idle.png" hover "images/UI/secret/tv_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("video_player"), Stop("music")]
            xpos 1431
            ypos 255


        imagebutton idle "images/UI/secret/cabinet_idle.png" hover "images/UI/secret/cabinet_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("poster_gallery")]
            xpos 1014
            ypos 559


        imagebutton idle "images/UI/secret/fan_idle.png" hover "images/UI/secret/fan_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("secret_menu"), Show ("fanart_gallery")]
            xpos 914
            ypos 80


    imagebutton idle "images/ui/gallery/home_idle.png" hover "images/ui/gallery/home_hover.png":
        activate_sound "Audio/Buttons/button_back.ogg"
        action [Return(), SetVariable("character_page", 0), Stop("music"), Play("music", audio.greatest_memories_title)]
        xpos 1802
        ypos 960
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
