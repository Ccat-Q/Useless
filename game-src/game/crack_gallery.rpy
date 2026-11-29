init python:


    crack_closeup_page = 0
    crack_gallery_page = 0


    crack_maxnumx = 2
    crack_maxnumy = 1


    maxcrackthumbx = config.screen_width / 3
    maxcrackthumby = config.screen_height


    crack_crack_closeup_page = 0

    crack_closeup_hidden = False

screen crack_gallery:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if crack_gallery_page == 0:

        add "images/ui/crack_gallery/background.png"


        if renpy.seen_image("sx crack_yoichixhiro_y1") or renpy.seen_image("sx crack_yoichixhiro_h1"):
            imagebutton xpos 0 ypos 0 idle "images/ui/crack_gallery/idle.png" hover "images/ui/crack_gallery/yoichi_hiro.png":
                activate_sound "Audio/Buttons/button_accept.ogg"
                action [Hide("crack_gallery"), Show("crack_gallery_closeup", dissolve, crack_gallery_items[0].images)]


        if renpy.seen_image("sx crack_natsumixhunter_u1") or renpy.seen_image("sx crack_natsumixhunter_n1"):
            imagebutton xpos 960 ypos 0 idle "images/ui/crack_gallery/idle.png" hover "images/ui/crack_gallery/natsumi_hunter.png":
                activate_sound "Audio/Buttons/button_accept.ogg"
                action [Hide("crack_gallery"), Show("crack_gallery_closeup", dissolve, crack_gallery_items[1].images)]


        if (persistent.current_lang == "Spanish"):
            add "images/ui/crack_gallery/spanish/overlay_sp.png"
        elif (persistent.current_lang == "Portuguese"):
            add "images/ui/crack_gallery/portuguese/overlay_p.png"
        else:
            add "images/ui/crack_gallery/overlay.png"


    else:

        add "images/ui/crack_gallery/background_1.png"


        imagebutton xpos 0 ypos 0 idle "images/ui/crack_gallery/idle.png" hover "images/ui/crack_gallery/aiden_yoichi.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("crack_gallery"), Show("crack_gallery_closeup", dissolve, crack_gallery_items[2].images)]


        imagebutton xpos 615 ypos 0 idle "images/ui/crack_gallery/idle.png" hover "images/ui/crack_gallery/natsumi_yoichi.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("crack_gallery"), Show("crack_gallery_closeup", dissolve, crack_gallery_items[4].images)]


        imagebutton xpos 1299 ypos 0 idle "images/ui/crack_gallery/idle.png" hover "images/ui/crack_gallery/aiden_keitaro.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action [Hide("crack_gallery"), Show("crack_gallery_closeup", dissolve, crack_gallery_items[3].images)]


        if (persistent.current_lang == "Spanish"):
            add "images/ui/crack_gallery/spanish/overlay_1_sp.png"
        elif (persistent.current_lang == "Portuguese"):
            add "images/ui/crack_gallery/portuguese/overlay_1_p.png"
        else:
            add "images/ui/crack_gallery/overlay_1.png"


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        activate_sound "Audio/Buttons/button_back.ogg"
        action [Hide("crack_gallery"), Show("secret_menu")]
        xpos 1802
        ypos 960


    if crack_gallery_page == 1:
        imagebutton idle "images/ui/gallery/full_back_idle.png" hover "images/ui/gallery/full_back_hover.png":
            action SetVariable("crack_gallery_page", crack_gallery_page - 1)
            xpos 836
            ypos 945
            activate_sound "Audio/Buttons/button_back.ogg"
    else:
        add "images/ui/gallery/full_back_disable.png":
            xpos 836
            ypos 945
    if crack_gallery_page == 0:
        imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
            action SetVariable("crack_gallery_page", crack_gallery_page + 1)
            xpos 991
            ypos 945
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/ui/gallery/full_next_disable.png":
            xpos 991
            ypos 945

screen crack_gallery_closeup(images):
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    $ global crack_closeup_hidden

    add images[crack_closeup_page] at truecenter
    if not crack_closeup_hidden:
        if crack_closeup_page > 0:
            imagebutton idle "images/ui/gallery/full_back_idle.png" hover "images/ui/gallery/full_back_hover.png":
                activate_sound "Audio/Buttons/button_back.ogg"
                action SetVariable("crack_closeup_page", crack_closeup_page - 1)
                xpos 836
                ypos 945
        else:
            add "images/ui/gallery/full_back_disable.png":
                xpos 836
                ypos 945

        if crack_closeup_page < (len(images) - 1):
            imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
                activate_sound "Audio/Buttons/button_accept.ogg"
                action SetVariable("crack_closeup_page", crack_closeup_page + 1)
                xpos 991
                ypos 945
        else:
            add "images/ui/gallery/full_next_disable.png":
                xpos 991
                ypos 945

        imagebutton idle "images/ui/gallery/hide_idle.png" hover "images/ui/gallery/hide_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action SetVariable("crack_closeup_hidden", True)
            xpos 696
            ypos 945


        imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
            activate_sound "Audio/Buttons/button_back.ogg"
            action [SetVariable("crack_closeup_page", 0), Hide("crack_gallery_closeup", dissolve), Show("crack_gallery")]
            xpos 1131
            ypos 945
    else:
        button xsize 1920 ysize 1080 action SetVariable("crack_closeup_hidden", False) activate_sound "Audio/Buttons/button_accept.ogg"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
