init python:


    fanart_images = ["Patry", "sk1tch", "Blunkssauro", "Yorancy", "Hope_H", "Furfit", "Sense2001", "liel_alive", "Konoi", "gLUy"]


    fanart_index = 0


    def change_fanart(i):
        global fanart_index
        fanart_index = i


    def add_png(string):
        if (persistent.current_lang == "Spanish"):
            return "images/ui/fanart_gallery/spanish/" + string + "_sp.png"
        if (persistent.current_lang == "Portuguese"):
            return "images/ui/fanart_gallery/portuguese/" + string + "_p.png"
        else:
            return "images/ui/fanart_gallery/" + string + ".png"

screen fanart_gallery:

    if (persistent.current_lang == "Spanish"):
        add "images/ui/fanart_gallery/spanish/background_sp.jpg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/fanart_gallery/portuguese/background_p.jpg"
    else:
        add "images/ui/fanart_gallery/background.jpg"


    $ fanart_display = add_png(fanart_images[fanart_index])
    add fanart_display xpos 89 ypos 13


    frame:
        background "images/ui/transparent.png"
        area (1142,190,734,738)

        has viewport id "fanart_scroll"
        draggable False mousewheel True
        vbox:
            for i in range(0, len(fanart_images)):
                if i == fanart_index:
                    frame:
                        background "#a6ff71"
                        has hbox
                        spacing 10
                        add "images/ui/fx_gallery/neutral.png"
                        textbutton fanart_images[i] text_style "fx_selected":
                            xminimum 734

                else:
                    hbox:
                        spacing 10
                        add "images/ui/fx_gallery/neutral.png"
                        textbutton fanart_images[i] text_style "fx_idle":
                            activate_sound "Audio/Buttons/button_accept.ogg"
                            action Function(change_fanart, i)




    null height 20



    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        action [Hide("fanart_gallery"), Show("secret_menu"), SetVariable("fanart_index", 0)]
        activate_sound "Audio/Buttons/button_back.ogg"
        xpos 1802
        ypos 960
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
