init python:
    config.per_frame_screens.append("updater")

style text_updatetext is text:
    size 55
    font "fonts/huggable.ttf"
    color "0e4d17"
    hover_color "#ffffff"

screen updater:
    modal True

    $ updater_state = ""


    add "images/ui/main menu/bg_sky.png"
    add "images/ui/main menu/cloud_01.png" at move_cloud_01
    add "images/ui/main menu/cloud_02.png" at move_cloud_02
    add "images/ui/main menu/cloud_03.png" at move_cloud_03
    add "images/ui/main menu/cloud_04.png" at move_cloud_04
    add "images/ui/main menu/cloud_05.png" at move_cloud_05
    add "images/ui/main menu/cloud_06.png" at move_cloud_06
    add "images/ui/main menu/cloud_07.png" at move_cloud_07
    add "images/ui/main menu/cloud_08.png" at move_cloud_08
    add "images/ui/main menu/bg_camp.png"
    add "fire animated" xpos 259 ypos 885
    add "images/ui/main menu/fire_stone.png" xpos 252 ypos 953
    add "flag animated" xpos 1290 ypos 588


    add "images/ui/confirm/confirm_box.png" xalign .5 yalign .5

    fixed:
        vbox:

            xpos 456
            ypos 333
            xmaximum 989
            ymaximum 156
            spacing 20
            if u.state == u.ERROR:
                $ updater_state = "An error has occured:"
            elif u.state == u.CHECKING:
                $ updater_state = "Checking for updates."
            elif u.state == u.UPDATE_NOT_AVAILABLE:
                $ updater_state = "This program is up to date."
            elif u.state == u.UPDATE_AVAILABLE:
                $ updater_state = "[u.version] is available. Do you want to install it?"
            elif u.state == u.PREPARING:
                $ updater_state = "Preparing to download the updates."
            elif u.state == u.DOWNLOADING:
                $ updater_state = "Downloading the updates."
            elif u.state == u.UNPACKING:
                $ updater_state = "Unpacking the updates."
            elif u.state == u.FINISHING:
                $ updater_state ="Finishing up."
            elif u.state == u.DONE:
                $ updater_state = "The updates have been installed. The program will restart."
            elif u.state == u.DONE_NO_RESTART:
                $ updater_state = "The updates have been installed."
            elif u.state == u.CANCELLED:
                $ updater_state = "The updates were cancelled."

            text updater_state color "#fff" size 45 font "fonts/Halogen.ttf" xalign .5 text_align .5

            if u.message is not None:
                text "[u.message!q]" color "#fff" size 45 font "fonts/Halogen.ttf" xalign .5 text_align .5

        if u.progress is not None:
            bar value u.progress range 1.0 right_bar "images/ui/settings/bar_empty.png" left_bar "images/ui/settings/bar_full.png" xalign .5 xmaximum 574 ymaximum 69 ypos 577

        hbox:
            spacing 150
            xalign .5
            ypos 679
            xmaximum 1002

            if u.can_cancel:
                button:
                    xalign 0
                    xmaximum 295
                    ymaximum 121

                    add "images/ui/confirm/confirm_button.png"
                    text "CANCEL" style "text_updatetext" xalign 0.5 yalign 0.5
                    action u.cancel

            if u.can_proceed:
                button:
                    xalign 1
                    xmaximum 295
                    ymaximum 121

                    add "images/ui/confirm/confirm_button.png"
                    text "CONTINUE" style "text_updatetext" xalign 0.5 yalign 0.5
                    action u.proceed
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
