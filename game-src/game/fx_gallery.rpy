init python:


    fx_curr = ""

    fx_closeup_page = 0


    fx_gallery_chars = ["neutral", "hiro", "hunter", "yoichi", "natsumi", "taiga"]

    def get_fx(img) :
        return im.Scale(img, 760, 760)

    def change_fx(set) :
        global fx_curr, fx_closeup_page
        fx_closeup_page = 0
        fx_curr = set

style fx_selected:
    font "Fonts/riffic.otf"
    color "#105318"
    size 45

style fx_idle:
    font "Fonts/riffic.otf"
    color "#fff"
    size 45

screen fx_gallery:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if (persistent.current_lang == "Spanish"):
        add "images/ui/fx_gallery/spanish/background_sp.jpg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/fx_gallery/portuguese/background_p.jpg"
    else:
        add "images/ui/fx_gallery/background.jpg"


    if fx_curr != "":
        add fx_curr.images[fx_closeup_page] size (760,760) xpos 166 ypos 168


        if fx_closeup_page > 0:
            imagebutton idle "images/ui/fx_gallery/back_idle.png" hover "images/ui/fx_gallery/back_hover.png" xpos 387 ypos 951:
                activate_sound "Audio/Buttons/button_back.ogg"
                action SetVariable("fx_closeup_page", fx_closeup_page - 1)
        else:
            add "images/ui/fx_gallery/back_disable.png" xpos 387 ypos 951

        if fx_closeup_page <  (len(fx_curr.images) - 1):
            imagebutton idle "images/ui/fx_gallery/next_idle.png" hover "images/ui/fx_gallery/next_hover.png" xpos 602 ypos 951:
                activate_sound "Audio/Buttons/button_accept.ogg"
                action SetVariable("fx_closeup_page", fx_closeup_page + 1)
        else:
            add "images/ui/fx_gallery/next_disable.png" xpos 602 ypos 951
    else:
        add "images/ui/fx_gallery/back_disable.png" xpos 387 ypos 951
        add "images/ui/fx_gallery/next_disable.png" xpos 602 ypos 951


    frame:
        background "images/ui/transparent.png"
        area (1142,190,734,738)
        $ testy = True
        side ("c r"):
            viewport id "fx_scroll":
                draggable False mousewheel True
                has vbox
                for i in fx_gallery_chars:
                    for item in fx_gallery_items[i]:
                        $ item.refresh_lock()
                        if not item.is_locked or testy == True:

                            if item == fx_curr:
                                frame:
                                    background "#a6ff71"
                                    has hbox
                                    spacing 10
                                    add "images/ui/fx_gallery/" + str(i) + ".png"
                                    textbutton item.display text_style "fx_selected":
                                        xminimum 734

                            else:
                                hbox:
                                    spacing 10
                                    add "images/ui/fx_gallery/" + str(i) + ".png"
                                    textbutton item.display text_style "fx_idle":
                                        activate_sound "Audio/Buttons/button_accept.ogg"
                                        action Function(change_fx, item)

                        else:
                            hbox:
                                spacing 10
                                add "images/ui/fx_gallery/" + str(i) + ".png"
                                text "????" font "Fonts/riffic.otf" color "#fff" size 45
            vbar value YScrollValue("fx_scroll"):
                base_bar "images/ui/fx_gallery/bar_back.png"
                thumb "images/ui/music_player/bar_thumb.png"

    null height 20


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        action [Hide("fx_gallery"), Show("secret_menu"), SetVariable("fx_closeup_page", 0), SetVariable("fx_curr", "")]
        activate_sound "Audio/Buttons/button_back.ogg"
        xpos 1802
        ypos 960
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
