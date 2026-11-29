screen gallery_menu():
    tag menu

    if (persistent.current_lang == "Spanish"):
        add "images/ui/gallery/spanish/main_gallery_background_sp.jpg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/gallery/portuguese/main_gallery_background_p.jpg"
    else:
        add "images/ui/gallery/main_gallery_background.jpg"


    button xpos 244 ypos 188 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "neutral")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/main_idle_sp.png" hover "images/ui/gallery/spanish/main_hover_sp.png":
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "neutral")]
            activate_sound "Audio/Buttons/button_accept.ogg"
            xpos 334
            ypos 398
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/main_idle_p.png" hover "images/ui/gallery/portuguese/main_hover_p.png":
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "neutral")]
            activate_sound "Audio/Buttons/button_accept.ogg"
            xpos 334
            ypos 398
    else:
        imagebutton idle "images/ui/gallery/main_idle.png" hover "images/ui/gallery/main_hover.png":
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "neutral")]
            activate_sound "Audio/Buttons/button_accept.ogg"
            xpos 334
            ypos 398


    button xpos 787 ypos 188 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hunter")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/hunter_idle_sp.png" hover "images/ui/gallery/spanish/hunter_hover_sp.png":
            xpos 828
            ypos 397
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hunter")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/hunter_idle_p.png" hover "images/ui/gallery/portuguese/hunter_hover_p.png":
            xpos 858
            ypos 397
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hunter")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton idle "images/ui/gallery/hunter_idle.png" hover "images/ui/gallery/hunter_hover.png":
            xpos 858
            ypos 397
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hunter")]
            activate_sound "Audio/Buttons/button_accept.ogg"


    button xpos 1369 ypos 188 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "natsumi")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/natsumi_idle_sp.png" hover "images/ui/gallery/spanish/natsumi_hover_sp.png":
            xpos 1412
            ypos 396
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "natsumi")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/natsumi_idle_p.png" hover "images/ui/gallery/portuguese/natsumi_hover_p.png":
            xpos 1442
            ypos 396
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "natsumi")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton idle "images/ui/gallery/natsumi_idle.png" hover "images/ui/gallery/natsumi_hover.png":
            xpos 1442
            ypos 396
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "natsumi")]
            activate_sound "Audio/Buttons/button_accept.ogg"


    button xpos 225 ypos 623 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hiro")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/hiro_idle_sp.png" hover "images/ui/gallery/spanish/hiro_hover_sp.png":
            xpos 258
            ypos 830
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hiro")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/hiro_idle_p.png" hover "images/ui/gallery/portuguese/hiro_hover_p.png":
            xpos 258
            ypos 830
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hiro")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton idle "images/ui/gallery/hiro_idle.png" hover "images/ui/gallery/hiro_hover.png":
            xpos 258
            ypos 830
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "hiro")]
            activate_sound "Audio/Buttons/button_accept.ogg"


    button xpos 794 ypos 623 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "yoichi")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/yoichi_idle_sp.png" hover "images/ui/gallery/spanish/yoichi_hover_sp.png":
            xpos 876
            ypos 832
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "yoichi")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/yoichi_idle_p.png" hover "images/ui/gallery/portuguese/yoichi_hover_p.png":
            xpos 876
            ypos 832
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "yoichi")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton idle "images/ui/gallery/yoichi_idle.png" hover "images/ui/gallery/yoichi_hover.png":
            xpos 876
            ypos 832
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "yoichi")]
            activate_sound "Audio/Buttons/button_accept.ogg"


    button xpos 1380 ypos 623 xsize 320 ysize 179:
        action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "taiga")]
        activate_sound "Audio/Buttons/button_accept.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton idle "images/ui/gallery/spanish/taiga_idle_sp.png" hover "images/ui/gallery/spanish/taiga_hover_sp.png":
            xpos 1465
            ypos 838
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "taiga")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton idle "images/ui/gallery/portuguese/taiga_idle_p.png" hover "images/ui/gallery/portuguese/taiga_hover_p.png":
            xpos 1465
            ypos 838
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "taiga")]
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton idle "images/ui/gallery/taiga_idle.png" hover "images/ui/gallery/taiga_hover.png":
            xpos 1465
            ypos 838
            action [Hide("gallery_menu"), Show("gallery"), SetVariable("gallery_character", "taiga")]
            activate_sound "Audio/Buttons/button_accept.ogg"


    imagebutton idle "images/ui/gallery/home_idle.png" hover "images/ui/gallery/home_hover.png":
        action [Return(), SetVariable("character_page", 0), Stop("music"), Play("music", audio.greatest_memories_title), Function(renpy.stop_predict_screen, "gallery")]
        xpos 1802
        ypos 960

        activate_sound "Audio/Buttons/button_back.ogg"

screen gallery():
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    if (persistent.current_lang == "Spanish"):

        add "images/ui/gallery/spanish/specific_bg_sp.jpg"

        add "images/ui/gallery/spanish/dec_" + gallery_character + "_sp.png"
    elif (persistent.current_lang == "Portuguese"):

        add "images/ui/gallery/portuguese/specific_bg_p.jpg"

        add "images/ui/gallery/portuguese/dec_" + gallery_character + "_p.png"
    else:

        add "images/ui/gallery/specific_bg.jpg"

        add "images/ui/gallery/dec_" + gallery_character + ".png"


    $ start = gallery_page * maxperpage
    $ end = min(start + maxperpage - 1, len(gallery_items[gallery_character]) - 1)
    text str(persistent.currency) color "#fff" font "Fonts/SANSCEB_.TTF" xpos 308 ypos 948 size 83


    grid maxnumx maxnumy:
        xalign .5
        yalign .5
        spacing 15
        for i in range(start, end + 1):

            add "images/ui/gallery/polaroid.png" xalign .5 yalign .5
        for i in range(end - start + 1, maxperpage):
            null


    grid maxnumx maxnumy:
        spacing 15
        xalign .5
        yalign .5
        for i in range(start, end + 1):
            $ testy = False
            $ gallery_items[gallery_character][i].refresh_lock()

            if gallery_items[gallery_character][i].is_locked and testy == False:
                add "gallery_locked":
                    xalign .5
                    yalign .5

            elif not is_purchased(gallery_items[gallery_character][i]) and testy == False:
                vbox:
                    xalign .5
                    yoffset 18
                    xminimum 326
                    yminimum 329
                    xmaximum 326
                    ymaximum 329
                    imagebutton idle gallery_items[gallery_character][i].name + "_purchase" hover gallery_items[gallery_character][i].name + "_purchase_hover":

                        if persistent.currency >= sx_price:
                            if (persistent.current_lang == "Spanish"):
                                action Show('confirm', message = sx_confirm_sp,
                                            yes_action = [Function(unlock_in_gallery,
                                                        gallery_items[gallery_character][i]),
                                                        Hide('confirm')],
                                            no_action = Hide('confirm'))
                                xalign .5
                                bottom_margin 147
                                activate_sound "Audio/Buttons/button_accept.ogg"
                            elif (persistent.current_lang == "Portuguese"):
                                action Show('confirm', message = sx_confirm_p,
                                            yes_action = [Function(unlock_in_gallery,
                                                        gallery_items[gallery_character][i]),
                                                        Hide('confirm')],
                                            no_action = Hide('confirm'))
                                xalign .5
                                bottom_margin 147
                                activate_sound "Audio/Buttons/button_accept.ogg"
                            else:
                                action Show('confirm', message = sx_confirm,
                                            yes_action = [Function(unlock_in_gallery,
                                                        gallery_items[gallery_character][i]),
                                                        Hide('confirm')],
                                            no_action = Hide('confirm'))
                                xalign .5
                                bottom_margin 147
                                activate_sound "Audio/Buttons/button_accept.ogg"

            else:
                vbox:
                    xalign .5
                    yoffset 18
                    xminimum 326
                    yminimum 329
                    xmaximum 326
                    ymaximum 329
                    imagebutton idle gallery_items[gallery_character][i].name + "_thumb" hover gallery_items[gallery_character][i].name + "_hover":
                        action [Hide("gallery"), Show("gallery_closeup", dissolve, gallery_items[gallery_character][i]), Function(init_gallery_ani, gallery_items[gallery_character][i])]
                        xalign .5
                        bottom_margin 147
                        activate_sound "Audio/Buttons/button_accept.ogg"

        for i in range(end - start + 1, maxperpage):
            null


    grid maxnumx maxnumy:
        spacing 15
        xalign .5
        yalign .5
        for i in range(start, end + 1):
            $ gallery_items[gallery_character][i].refresh_lock()

            if gallery_items[gallery_character][i].is_locked and testy == False:
                hbox:
                    xalign .5
                    xmaximum 327
                    ymaximum 329
                    xminimum 327
                    yminimum 329
                    text "???" color "#000" font "Fonts/riffic.otf" xalign .5 yalign .8 text_align .5
            else:
                hbox:
                    xalign .5
                    xmaximum 327
                    ymaximum 329
                    xminimum 327
                    yminimum 329
                    $ label_ypos = .8

                    $ display_info = gallery_items[gallery_character][i].display

                    for identifier in [" (Hiro)", " (Hunter)", " (Yoichi)", " (Natsumi)"]:
                        if identifier in display_info:
                            $ display_info = display_info.replace(identifier, '')

                    if len(display_info) >= 15:
                        $ label_ypos = .85
                        if display_info.count(' ') == 1:
                            $ display_info = display_info.replace(' ', '\n')
                    text display_info color "#000" font "Fonts/riffic.otf" xalign .5 yalign label_ypos text_align .5 xmaximum 300
        for i in range(end - start + 1, maxperpage):
            null


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        action [Hide("gallery"), Show("gallery_menu"), SetVariable("gallery_character", ""), SetVariable("gallery_page", 0)]
        xpos 1802
        ypos 960
        activate_sound "Audio/Buttons/button_back.ogg"


    if gallery_page > 0:
        imagebutton idle "images/ui/gallery/full_back_idle.png" hover "images/ui/gallery/full_back_hover.png":
            action SetVariable("gallery_page", gallery_page - 1)
            xpos 836
            ypos 945
            activate_sound "Audio/Buttons/button_back.ogg"
    else:
        add "images/ui/gallery/full_back_disable.png":
            xpos 836
            ypos 945
    if (gallery_page + 1) * maxperpage < len(gallery_items[gallery_character]):
        imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
            action SetVariable("gallery_page", gallery_page + 1)
            xpos 991
            ypos 945
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/ui/gallery/full_next_disable.png":
            xpos 991
            ypos 945

screen gallery_closeup(image_set):
    modal True
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    $ global closeup_hidden
    $ global gallery_show_animations
    $ global gal_prev_ani


    if (image_set.name not in animated_items) or not gallery_show_animations:
        add image_set.images[closeup_page] yalign 1.0
    if not closeup_hidden:
        if closeup_page > 0:
            imagebutton idle "images/ui/gallery/full_back_idle.png" hover "images/ui/gallery/full_back_hover.png":
                action [SetVariable("closeup_page", closeup_page - 1), Function(change_gallery_ani_back, image_set, closeup_page), With(dissolve)]
                xpos 836
                ypos 945
                activate_sound "Audio/Buttons/button_back.ogg"
        else:
            add "images/ui/gallery/full_back_disable.png":
                xpos 836
                ypos 945

        if (image_set.name in animated_items) and gallery_show_animations:
            if closeup_page < (len(animated_items[image_set.name]) - 1):
                imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
                    action [SetVariable("closeup_page", closeup_page + 1), Function(change_gallery_ani_next, image_set, closeup_page), With(dissolve)]
                    xpos 991
                    ypos 945

                    activate_sound "Audio/Buttons/button_accept.ogg"
            else:
                add "images/ui/gallery/full_next_disable.png":
                    xpos 991
                    ypos 945
        else:
            if closeup_page < (len(image_set.images) - 1):
                imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
                    action [SetVariable("closeup_page", closeup_page + 1), Function(change_gallery_ani_next, image_set, closeup_page), With(dissolve)]
                    xpos 991
                    ypos 945

                    activate_sound "Audio/Buttons/button_accept.ogg"
            else:
                add "images/ui/gallery/full_next_disable.png":
                    xpos 991
                    ypos 945


        imagebutton idle "images/ui/gallery/hide_idle.png" hover "images/ui/gallery/hide_hover.png":
            action SetVariable("closeup_hidden", True)
            xpos 696
            ypos 945

            activate_sound "Audio/Buttons/button_accept.ogg"


        imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
            action [SetVariable("closeup_page", 0), Hide("gallery_closeup", dissolve), Function(close_gallery_ani, image_set), Show("gallery")]
            xpos 1131
            ypos 945

            activate_sound "Audio/Buttons/button_back.ogg"


        if image_set.name in animated_items:

            if gallery_show_animations:
                imagebutton idle "images/ui/gallery/animation_off.png" hover "images/ui/gallery/animation_off_hover.png":
                    action [SetVariable("closeup_page", 0), Function(close_gallery_ani, image_set), SetVariable("gallery_show_animations", False), With(dissolve)]
                    xpos 37
                    ypos 952

            else:
                imagebutton idle "images/ui/gallery/animation_on.png" hover "images/ui/gallery/animation_on_hover.png":
                    action [SetVariable("closeup_page", 0), SetVariable("gallery_show_animations", True), Function(init_gallery_ani, image_set), With(dissolve)]
                    xpos 37
                    ypos 952
    else:
        button xsize 1920 ysize 1080 action SetVariable("closeup_hidden", False) activate_sound "Audio/Buttons/button_accept.ogg"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
