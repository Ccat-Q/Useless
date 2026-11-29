init python:

    long_curr = ""

    long_closeup_page = 0


    long_gallery_chars = ["neutral", "hiro", "hunter", "yoichi", "natsumi", "taiga"]


    def change_poster(set) :
        global long_curr, long_closeup_page
        long_closeup_page = 0
        long_curr = set

screen poster_gallery:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    imagemap:

        if (persistent.current_lang == "Spanish"):
            ground "images/ui/long_gallery/spanish/background_sp.jpg"
            hover "images/ui/long_gallery/spanish/background_sp.jpg"
        elif (persistent.current_lang == "Portuguese"):
            ground "images/ui/long_gallery/portuguese/background_p.jpg"
            hover "images/ui/long_gallery/portuguese/background_p.jpg"
        else:
            ground "images/ui/long_gallery/background.jpg"
            hover "images/ui/long_gallery/background.jpg"


        hotspot (95, 64, 140, 142) action Function(change_poster, long_gallery_items["hunter"][0]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/1.png", x=0, y=0) unhovered Hide("hover_image")
        hotspot (237, 56, 143, 148) action Function(change_poster, long_gallery_items["natsumi"][0]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/2.png", x=78, y=0) unhovered Hide("hover_image")
        hotspot (379, 54, 139, 150) action Function(change_poster, long_gallery_items["natsumi"][1]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/2.png", x=218, y=0) unhovered Hide("hover_image")
        hotspot (517, 56, 141, 145) action Function(change_poster, long_gallery_items["hiro"][0]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/3.png", x=358, y=0) unhovered Hide("hover_image")
        hotspot (661, 57, 143, 147) action Function(change_poster, long_gallery_items["yoichi"][0]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/4.png", x=498, y=0) unhovered Hide("hover_image")
        hotspot (799, 54, 142, 147) action Function(change_poster, long_gallery_items["taiga"][0]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/5.png", x=640, y=0) unhovered Hide("hover_image")
        hotspot (941, 56, 141, 147) action Function(change_poster, long_gallery_items["taiga"][1]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/5.png", x=782, y=0) unhovered Hide("hover_image")
        hotspot (1083, 56, 144, 147) action Function(change_poster, long_gallery_items["taiga"][2]) hovered ShowTransient("hover_image", img="images/ui/long_gallery/5.png", x=924, y=0) unhovered Hide("hover_image")


    if long_curr != "":
        add long_curr.images[long_closeup_page] size (1626,611) xpos 195 ypos 297


        text long_curr.display font "Fonts/riffic.otf" color "#fff" size 45 xpos 42 ypos 976


        if long_curr == long_gallery_items["hunter"][0]:
            add "images/ui/long_gallery/1.png" xpos 0 ypos 0
        elif long_curr == long_gallery_items["natsumi"][0]:
            add "images/ui/long_gallery/2.png" xpos 78 ypos 0
        elif long_curr == long_gallery_items["natsumi"][1]:
            add "images/ui/long_gallery/2.png" xpos 218 ypos 0
        elif long_curr == long_gallery_items["hiro"][0]:
            add "images/ui/long_gallery/3.png" xpos 358 ypos 0
        elif long_curr == long_gallery_items["yoichi"][0]:
            add "images/ui/long_gallery/4.png" xpos 498 ypos 0
        elif long_curr == long_gallery_items["taiga"][0]:
            add "images/ui/long_gallery/5.png" xpos 640 ypos 0
        elif long_curr == long_gallery_items["taiga"][1]:
            add "images/ui/long_gallery/5.png" xpos 782 ypos 0




        if long_closeup_page > 0:
            imagebutton idle "images/ui/fx_gallery/back_idle.png" hover "images/ui/fx_gallery/back_hover.png" xpos 804 ypos 960:
                activate_sound "Audio/Buttons/button_back.ogg"
                action SetVariable("long_closeup_page", long_closeup_page - 1)
        else:
            add "images/ui/fx_gallery/back_disable.png" xpos 804 ypos 960

        if long_closeup_page <  (len(long_curr.images) - 1):
            imagebutton idle "images/ui/fx_gallery/next_idle.png" hover "images/ui/fx_gallery/next_hover.png" xpos 1018 ypos 960:
                activate_sound "Audio/Buttons/button_accept.ogg"
                action SetVariable("long_closeup_page", long_closeup_page + 1)
        else:
            add "images/ui/fx_gallery/next_disable.png" xpos 1018 ypos 960
    else:
        add "images/ui/fx_gallery/back_disable.png" xpos 804 ypos 960
        add "images/ui/fx_gallery/next_disable.png" xpos 1018 ypos 960


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        action [Hide("poster_gallery"), Show("secret_menu"), SetVariable("long_closeup_page", 0), SetVariable("long_curr", "")]
        activate_sound "Audio/Buttons/button_back.ogg"
        xpos 1802
        ypos 960

screen hover_image(img, x, y):
    add img pos (x,y)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
