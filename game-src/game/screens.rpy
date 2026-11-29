init offset = -1










style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)





















screen say(who, what):

    zorder 99



    window:
        id "window"

        if who is not None:

            window:
                style "namebox"


        if persistent.voicereplay == True:
            textbutton what id "what" action VoiceReplay():
                text_hover_color "#5BFF33"
        else:
            text what id "what"




    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    yminimum 298

    background Image("images/UI/scene/text_empty.webp")

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos











screen input(prompt):
    style_prefix "input"

    window:

        has vbox
        xalign gui.dialogue_text_xalign
        xpos gui.dialogue_xpos
        xsize gui.dialogue_width
        ypos gui.dialogue_ypos

        text prompt style "input_prompt"
        input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width










init python:
    shuffle_items = range(20)


    knocks = 0

    def shuffle_menu():
        global shuffle_items
        shuffle_items = range(20)
        shuffle_items.sort(key=lambda x:renpy.random.random())
        return

    def unshuffle_menu():
        global shuffle_items
        shuffle_items = range(20)
        return

screen choice(items):


    style_prefix "choice"
    zorder 96






    add "images/UI/dark_overlay.webp" xalign 0.5 yalign 0.5
    add "images/UI/choice/choice_stickbg.webp" xalign 0.5 yalign 0.5 yoffset -40

    vbox:
        style "choice_vbox"
        spacing 40

        for index in shuffle_items:
            if index < len(items):
                $ caption, action, chosen = items[index]
                if action:

                    button:
                        action action
                        if index == 1:
                            style "choice_button2"
                            text caption style "choice_button_text"
                        elif index == 0:
                            style "choice_button"
                            text caption style "choice_button_text"
                        elif index == 2:
                            style "choice_button3"
                            text caption style "choice_button_text"
                        elif index == 3:
                            style "choice_button4"
                            text caption style "choice_button_text"


                else:
                    text caption style "choice_button"
















define config.narrator_menu = True








style choice_vbox:
    xalign 0.5


    yalign 0.4
    yanchor 0.5

    spacing 60

style choice_button:

    xalign 0.5
    background "gui/button/choice_idle_background.png"
    hover_background "gui/button/choice_hover_background.png"
    xsize 1108
    ysize 115
    hover_sound "Audio/Buttons/button_wood.ogg"
    activate_sound "Audio/Buttons/button_wood.ogg"

style choice_button2:

    xalign 0.5
    background "gui/button/choice_idle_background2.png"
    hover_background "gui/button/choice_hover_background2.png"
    xsize 1108
    ysize 115
    hover_sound "Audio/Buttons/button_wood.ogg"
    activate_sound "Audio/Buttons/button_wood.ogg"

style choice_button3:

    xalign 0.5
    background "gui/button/choice_idle_background3.png"
    hover_background "gui/button/choice_hover_background3.png"
    xsize 1108
    ysize 115
    hover_sound "Audio/Buttons/button_wood.ogg"
    activate_sound "Audio/Buttons/button_wood.ogg"

style choice_button4:

    xalign 0.5
    background "gui/button/choice_idle_background4.png"
    hover_background "gui/button/choice_hover_background4.png"
    xsize 1108
    ysize 115
    hover_sound "Audio/Buttons/button_wood.ogg"
    activate_sound "Audio/Buttons/button_wood.ogg"

style choice_button_text is default:

    xalign 0.5


    size 45
    text_align 0.5
    font "Fonts/halogen.ttf"
    yalign 0.5
    hover_color "#ffffff"
    idle_color "#cccccc"
    yoffset 20






screen quick_menu():


    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True) selected True
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('save')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Prefs") action ShowMenu('preferences')




























screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Start") action Start()

        else:

            textbutton _("History") action ShowMenu("history")

            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")

        textbutton _("Preferences") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc"):


            textbutton _("Help") action ShowMenu("help")


            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")








screen main_menu():
    tag menu



    style_prefix "main_menu"

    add gui.main_menu_background


    frame




    use navigation

    if gui.show_name:

        vbox:
            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    xalign 1.0

    layout "subtitle"
    text_align 1.0
    color gui.accent_color

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")











screen game_menu(title, scroll=None):
    tag game_menu


    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        has hbox


        frame:
            style "game_menu_navigation_frame"

        frame:
            style "game_menu_content_frame"

            if scroll == "viewport":

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    side_yfill True

                    has vbox
                    transclude

            elif scroll == "vpgrid":

                vpgrid:
                    cols 1
                    yinitial 1.0

                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    side_yfill True

                    transclude

            else:

                transclude

    use navigation

    textbutton _("Return"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45









screen about():
    tag menu





    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")


            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")



define gui.about = ""


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size













screen history():
    tag menu



    predict False

    if (persistent.current_lang == "Spanish"):
        add "images/UI/chat_log/spanish/chat_log_sp.webp" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/chat_log/portuguese/chat_log_p.webp" xalign 0.5 yalign 0.5
    else:
        add "images/UI/chat_log/chat_log.webp" xalign 0.5 yalign 0.5




    style_prefix "history"

    for h in _history_list:

        window:


            has fixed
            yfit True

            if h.who:

                label h.who:
                    style "history_name"



                    if "color" in h.who_args:
                        text_color h.who_args["color"]

            text h.what

    if not _history_list:
        label _("The dialogue history is empty.")


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill False
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    text_align gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    text_align gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5




















style text_confirm is text:
    size 54
    font "fonts/halogen.ttf"
    color "#ffffff"
    text_align 0.5

style text_btnconfirm is text:
    size 75
    font "fonts/huggable.ttf"
    color "0e4d17"
    hover_color "#ffffff"

screen confirm(message, yes_action, no_action):


    modal True

    zorder 200

    style_prefix "confirm"


    add "images/UI/dark_overlay.webp"
    add "images/UI/confirm/confirm_box.webp" xalign 0.5 yalign 0.5

    text _(message):
        style "text_confirm"
        xalign 0.5
        yalign 0.5
        xmaximum 800
        yoffset -65

    hbox:
        xalign 0.5
        yalign 0.5
        yoffset 180
        spacing 150

        if (persistent.current_lang == "Spanish"):
            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_accept.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "SI" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action yes_action

            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_back.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "NO" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action no_action
        elif (persistent.current_lang == "Portuguese"):
            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_accept.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "Sim" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action yes_action

            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_back.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "Não" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action no_action
        else:
            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_accept.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "YES" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action yes_action

            button:
                xmaximum 295
                ymaximum 121
                activate_sound "Audio/Buttons/button_back.ogg"
                add "images/UI/confirm/confirm_button.webp"
                text "NO" style "text_btnconfirm" xalign 0.5 yalign 0.5
                action no_action




    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    text_align 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")









screen skip_indicator():

    add "images/UI/scene/skip.webp" xpos 1450 ypos 740
    hbox:
        xpos 1500 ypos 755 spacing 4
        if (persistent.current_lang == "Spanish"):
            text "Omitiendo" size 25 italic True
        elif (persistent.current_lang == "Portuguese"):
            text "Pulando" size 25 italic True
        else:
            text "SKIPPING" size 25 italic True
        text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"

transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat

style skip_triangle:


    font "DejaVuSans.ttf"
    size 25

screen autoplay_indicator():

    if preferences.afm_enable == True:
        add "images/UI/scene/skip.webp" xpos 1450 ypos 740
        text "AUTOPLAYING..." xpos 1500 ypos 755 size 25 italic True

transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat

style skip_triangle:


    font "DejaVuSans.ttf"
    size 25









screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text message

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")









screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox
        spacing gui.nvl_spacing


        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)



        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            has fixed
            yfit gui.nvl_height is None

            if d.who is not None:

                text d.who:
                    id d.who_id

            text d.what:
                id d.what_id




define config.nvl_list_length = 6

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    text_align gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    text_align gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    text_align gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")


















transform splash_hide:
    xalign 0.5
    yanchor 0.5
    ypos 0.6
    alpha 0
    linear 0.5 alpha 1
    pause 3.0
    linear 0.5 alpha 0

screen splash:
    add "#000000"
    add "images/UI/r18.webp" xalign 0.5 yanchor 0.5 ypos 0.4
    text "{font=fonts/bpreplayextended.otf} ALL CHARACTERS PORTRAYED IN THIS GAME ARE ABOVE 18 YEARS OF AGE.\n\nTHIS IS A DEMO. WORK IN PROGRESS. {/font}" text_align 0.5 size 35 at splash_hide







screen location():

    add location xpos 0 ypos 0







screen timeline():

    add day xpos 1820 ypos 0
    add time xpos 1683 ypos 0







screen quick_menu():


    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    zorder 100
    if working == True:
        if preferences.afm_enable == False:
            imagebutton auto "images/UI/scene/afm_off/btn_auto_%s.webp" xpos 1355 ypos 800 action Preference("auto-forward", "enable"), Show("autoplay_indicator") activate_sound "Audio/Buttons/button_accept.ogg"
        else:
            imagebutton auto "images/UI/scene/afm_on/btn_auto_%s.webp" xpos 1355 ypos 800 action Preference("auto-forward", "disable"), Hide("autoplay_indicator") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/scene/btn_hide_%s.webp" xpos 1417 ypos 800 action HideInterface() activate_sound "Audio/Buttons/button_accept.ogg"
        if sex_scene == False:
            if renpy.is_skipping() == True:
                imagebutton auto "images/UI/scene/skip_on/btn_skip_%s.webp" xpos 1480 ypos 800 action Skip() activate_sound "Audio/Buttons/button_accept.ogg"
            else:
                imagebutton auto "images/UI/scene/skip_off/btn_skip_%s.webp" xpos 1480 ypos 800 action Skip() activate_sound "Audio/Buttons/button_accept.ogg"
        else:
            imagebutton auto "images/UI/scene/btn_skip_%s.webp" xpos 1480 ypos 800 action Jump(label_name) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/scene/btn_log_%s.webp" xpos 1544 ypos 800 action ShowMenu('text_history') activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/scene/btn_save_%s.webp" xpos 1607 ypos 800 action [ToggleVariable("quicksave"), Function(renpy.start_predict_screen, "save"), ShowMenu("save")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/scene/btn_config_%s.webp" xpos 1671 ypos 800 action Stop("sound"), ShowMenu('game_menu') activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/UI/scene/btn_auto_disabled.webp" xpos 1355 ypos 800
        add "images/UI/scene/btn_hide_disabled.webp" xpos 1417 ypos 800
        add "images/UI/scene/btn_skip_disabled.webp" xpos 1480 ypos 800
        add "images/UI/scene/btn_log_disabled.webp" xpos 1544 ypos 800
        add "images/UI/scene/btn_save_disabled.webp" xpos 1607 ypos 800
        add "images/UI/scene/btn_options_disabled.webp" xpos 1671 ypos 800













transform move_cloud_01:
    xpos 31 ypos 63
    linear 5.0 xpos -437
    xpos 1920
    linear 25.0 xpos 31
    repeat

transform move_cloud_02:
    xpos 81 ypos 528
    linear 6.0 xpos -508
    xpos 1920
    linear 25.0 xpos 81
    repeat

transform move_cloud_03:
    xpos 384 ypos 297
    linear 9.0 xpos -381
    xpos 1920
    linear 25.0 xpos 384
    repeat

transform move_cloud_04:
    xpos 882 ypos 78
    linear 15.0 xpos -542
    xpos 1920
    linear 25.0 xpos 882
    repeat

transform move_cloud_05:
    xpos 682 ypos 595
    linear 15.0 xpos -558
    xpos 1920
    linear 25.0 xpos 682
    repeat

transform move_cloud_06:
    xpos 1283 ypos 378
    linear 18.0 xpos -436
    xpos 1920
    linear 25.0 xpos 1283
    repeat

transform move_cloud_07:
    xpos 1678 ypos 580
    linear 20.0 xpos -515
    xpos 1920
    linear 25.0 xpos 1678
    repeat

transform move_cloud_08:
    xpos 1839 ypos 170
    linear 22.0 xpos -475
    xpos 1920
    linear 25.0 xpos 1839
    repeat

screen main_menu():
    tag menu



    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    add "images/UI/main menu/bg_sky.webp"
    add "images/UI/main menu/cloud_01.webp" at move_cloud_01
    add "images/UI/main menu/cloud_02.webp" at move_cloud_02
    add "images/UI/main menu/cloud_03.webp" at move_cloud_03
    add "images/UI/main menu/cloud_04.webp" at move_cloud_04
    add "images/UI/main menu/cloud_05.webp" at move_cloud_05
    add "images/UI/main menu/cloud_06.webp" at move_cloud_06
    add "images/UI/main menu/cloud_07.webp" at move_cloud_07
    add "images/UI/main menu/cloud_08.webp" at move_cloud_08






    if (persistent.current_lang == "Spanish"):
        add "images/UI/main menu/spanish/bg_camp_sp.webp"

        imagebutton auto "images/UI/main menu/spanish/btn_newgame_sp_%s.webp" xpos 675 ypos 401 action Start() hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/spanish/btn_loadgame_sp_%s.webp" xpos 675 ypos 526 action [ToggleVariable("mm"), Function(renpy.start_predict_screen, "load"), ShowMenu("load")] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/spanish/btn_gallery_sp_%s.webp" xpos 664 ypos 654 action [Function(renpy.start_predict_screen, "gallery"), ShowMenu("gallery_menu"), Stop("music"), Play("music", audio.greatest_memories_gallery)] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/spanish/btn_options_sp_%s.webp" xpos 676 ypos 779 action ShowMenu("options") hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/spanish/exit_sp_%s.webp" xpos 673 ypos 879 action Quit(confirm=not main_menu) hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/main menu/portuguese/bg_camp_p.webp"

        imagebutton auto "images/UI/main menu/portuguese/btn_newgame_p_%s.webp" xpos 675 ypos 401 action Start() hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/portuguese/btn_loadgame_p_%s.webp" xpos 675 ypos 526 action [ToggleVariable("mm"), Function(renpy.start_predict_screen, "load"), ShowMenu("load")] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/portuguese/btn_gallery_p_%s.webp" xpos 664 ypos 654 action [Function(renpy.start_predict_screen, "gallery"), ShowMenu("gallery_menu"), Stop("music"), Play("music", audio.greatest_memories_gallery)] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/portuguese/btn_options_p_%s.webp" xpos 676 ypos 779 action ShowMenu("options") hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/portuguese/exit_p_%s.webp" xpos 673 ypos 879 action Quit(confirm=not main_menu) hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
    else:
        add "images/UI/main menu/bg_camp.webp"

        imagebutton auto "images/UI/main menu/btn_newgame_%s.webp" xpos 675 ypos 401 action Start() hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/btn_loadgame_%s.webp" xpos 675 ypos 526 action [ToggleVariable("mm"), Function(renpy.start_predict_screen, "load"), ShowMenu("load")] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/btn_gallery_%s.webp" xpos 664 ypos 654 action [Function(renpy.start_predict_screen, "gallery"), ShowMenu("gallery_menu"), Stop("music"), Play("music", audio.greatest_memories_gallery)] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/btn_options_%s.webp" xpos 676 ypos 779 action ShowMenu("options") hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"
        imagebutton auto "images/UI/main menu/exit_%s.webp" xpos 673 ypos 879 action Quit(confirm=not main_menu) hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"

    imagebutton auto "images/UI/main menu/credits_%s.webp" xpos 167 ypos 802 action [Jump("credits"), SetVariable("after_credits", "")] hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_wood.ogg"








    add "images/UI/main menu/title.webp"
    add "fire animated" xpos 259 ypos 885
    add "images/UI/main menu/fire_stone.webp" xpos 252 ypos 953
    add "flag animated" xpos 1290 ypos 588


    text "v" + config.version color "#9f5f34" size 35 font "fonts/riffic.otf" xpos 1230 ypos 303


    if len(persistent.routes_completed) >= 1:
        button area (1460, 854, 35, 57):
            action If ((knocks >= 1),
                        true = [SetVariable("knocks", 0), Play("sound", "Audio/SFX/sfx_doorclose.ogg"), ShowMenu("secret_menu", dissolve), Stop("music"), Play("music", audio.greatest_memories_gallery)],
                        false = [SetVariable("knocks", knocks + 1), Play("sound", "Audio/SFX/sfx_doorknock.ogg")])
    else:
        button area (1460, 854, 35, 57) action Play("sound", "Audio/SFX/sfx_doorknock.ogg")













init -3 python:



    style.readback_window.xmaximum = 1920
    style.readback_window.ymaximum = 1080
    style.readback_window.align = (.5, .5)
    style.readback_window.background = "images/UI/chat_log/chat_log_bg.webp"

    style.readback_frame.background = None
    style.readback_frame.xpadding = 10
    style.readback_frame.xmargin = 320
    style.readback_frame.ymargin = 200

    style.readback_text.color = "#fff"
    style.readback_text.size = 40
    style.readback_text.first_indent = 160
    style.readback_text.rest_indent = 160
    style.readback_text.font="Fonts/Halogen.ttf"
    style.readback_text.line_spacing = 24

    style.create("readback_button", "readback_text")
    style.readback_button.background = None

    style.create("readback_button_text", "readback_text")
    style.readback_button_text.selected_color = "#5BFF33"
    style.readback_button_text.hover_color = "#5BFF33"
    style.readback_button_text.xmargin = 440
    style.readback_button_text.ymargin = 230

    style.readback_label_text.bold = True


    config.locked = False


    config.readback_buffer_length = 100 
    config.readback_full = True 
    config.readback_disallowed_tags = ["size"] 
    config.readback_choice_prefix = ">> "   


    config.locked = True

init -2 python:


    class ReadbackADVCharacter(ADVCharacter):
        def do_done(self, who, what):
            store_say(who, what)
            store.current_voice = ''
            return

    class ReadbackNVLCharacter(NVLCharacter):
        def do_done(self, who, what):
            store_say(who, what)
            store.current_voice = ''
            return


    def say_wrapper(who, what, **kwargs):
        store_current_line(who, what)
        return renpy.show_display_say(who, what, **kwargs)

    config.nvl_show_display_say = say_wrapper

    adv = ReadbackADVCharacter(show_function=say_wrapper)
    nvl = ReadbackNVLCharacter()
    NVLCharacter = ReadbackNVLCharacter


    def voice(file, **kwargs):
        if not config.has_voice:
            return
        
        _voice.play = file
        
        store.current_voice = file



    def menu(items, **add_input):
        
        newitems = []
        for label, val in items:
            if val == None:
                narrator(label, interact=False)
            else:
                newitems.append((label, val))
        
        rv = renpy.display_menu(newitems, **add_input)
        
        
        for label, val in items:
            if rv == val:
                store.current_voice = ''
                store_say(None, config.readback_choice_prefix + label)
        return rv

    def nvl_screen_dialogue():
        """
         Returns widget_properties and dialogue for the current NVL
         mode screen.
         """
        
        widget_properties = { }
        dialogue = [ ]
        
        for i, entry in enumerate(nvl_list):
            if not entry:
                continue
            
            who, what, kwargs = entry
            
            if i == len(nvl_list) - 1:
                who_id = "who"
                what_id = "what"
                window_id = "window"
            
            else:
                who_id = "who%d" % i
                what_id = "what%d" % i
                window_id = "window%d" % i
            
            widget_properties[who_id] = kwargs["who_args"]
            widget_properties[what_id] = kwargs["what_args"]
            widget_properties[window_id] = kwargs["window_args"]
            
            dialogue.append((who, what, who_id, what_id, window_id))
        
        return widget_properties, dialogue


    def nvl_menu(items):
        
        renpy.mode('nvl_menu')
        
        if nvl_list is None:
            store.nvl_list = [ ]
        
        screen = None
        
        if renpy.has_screen("nvl_choice"):
            screen = "nvl_choice"
        elif renpy.has_screen("nvl"):
            screen = "nvl"
        
        if screen is not None:
            
            widget_properties, dialogue = nvl_screen_dialogue()
            
            rv = renpy.display_menu(
                items,
                widget_properties=widget_properties,
                screen=screen,
                scope={ "dialogue" : dialogue },
                window_style=style.nvl_menu_window,
                choice_style=style.nvl_menu_choice,
                choice_chosen_style=style.nvl_menu_choice_chosen,
                choice_button_style=style.nvl_menu_choice_button,
                choice_chosen_button_style=style.nvl_menu_choice_chosen_button,
                type="nvl",
                )
            
            for label, val in items:
                if rv == val:
                    store.current_voice = ''
                    store_say(None, config.readback_choice_prefix + label)
            return rv
        
        
        ui.layer("transient")
        ui.clear()
        ui.close()
        
        ui.window(style=_m1_screens__s(style.nvl_window))
        ui.vbox(style=_m1_screens__s(style.nvl_vbox))
        
        for i in nvl_list:
            if not i:
                continue
            
            who, what, kw = i
            rv = renpy.show_display_say(who, what, **kw)
        
        renpy.display_menu(items, interact=False,
                           window_style=_m1_screens__s(style.nvl_menu_window),
                           choice_style=_m1_screens__s(style.nvl_menu_choice),
                           choice_chosen_style=_m1_screens__s(style.nvl_menu_choice_chosen),
                           choice_button_style=_m1_screens__s(style.nvl_menu_choice_button),
                           choice_chosen_button_style=_m1_screens__s(style.nvl_menu_choice_chosen_button),
                           )
        
        ui.close()
        
        roll_forward = renpy.roll_forward_info()
        
        rv = ui.interact(roll_forward=roll_forward)
        renpy.checkpoint(rv)
        
        for label, val in items:
            if rv == val:
                store.current_voice = ''
                store_say(None, config.readback_choice_prefix + label)
        return rv


    readback_buffer = []
    current_line = None
    current_voice = None

    def store_say(who, what):
        global readback_buffer, current_voice
        if preparse_say_for_store(what):
            new_line = (preparse_say_for_store(who), preparse_say_for_store(what), current_voice)
            readback_buffer = readback_buffer + [new_line]
            readback_prune()

    def store_current_line(who, what):
        global current_line, current_voice
        current_line = (preparse_say_for_store(who), preparse_say_for_store(what), current_voice)


    disallowed_tags_regexp = ""
    for tag in config.readback_disallowed_tags:
        if disallowed_tags_regexp != "":
            disallowed_tags_regexp += "|"
        disallowed_tags_regexp += "{"+tag+"=.*?}|{"+tag+"}|{/"+tag+"}"

    import re
    remove_tags_expr = re.compile(disallowed_tags_regexp) 
    def preparse_say_for_store(input):
        global remove_tags_expr
        if input:
            return re.sub(remove_tags_expr, "", input)

    def readback_prune():
        global readback_buffer
        while len(readback_buffer) > config.readback_buffer_length:
            del readback_buffer[0]










init python:
    yvalue = 1.0
    class NewAdj(renpy.display.behavior.Adjustment):
        def change(self,value):
            
            
            
            
            return renpy.display.behavior.Adjustment.change(self, value)

    def store_yvalue(y):
        global yvalue
        yvalue = int(y)

screen text_history:
    tag menu



    if (persistent.current_lang == "Spanish"):
        add "images/UI/chat_log/spanish/chat_log_sp.webp"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/chat_log/portuguese/chat_log_p.webp"
    else:
        add "images/UI/chat_log/chat_log.webp"

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if not current_line and len(readback_buffer) == 0:
        $ lines_to_show = []

    elif current_line and len(readback_buffer) == 0:
        $ lines_to_show = [current_line]

    elif current_line and not ( ( len(readback_buffer) == 3 and current_line == readback_buffer[-2]) or current_line == readback_buffer[-1]):
        $ lines_to_show = readback_buffer + [current_line]

    else:
        $ lines_to_show = readback_buffer


    $ adj = NewAdj(changed = store_yvalue, step = 300)

    window:
        style_group "readback"

        side "c r":

            frame:

                has viewport
                mousewheel True
                draggable True
                yinitial yvalue
                yadjustment adj

                vbox:
                    null height 10

                    for line in lines_to_show:

                        if line[0] and line[0] != " ":

                            if line[0] == "Hiro":
                                add "images/UI/chat_log/chibi_hiro.webp" yoffset 70
                            elif line[0] == "Natsumi":
                                add "images/UI/chat_log/chibi_natsumi.webp" yoffset 70
                            elif line[0] == "Hunter":
                                add "images/UI/chat_log/chibi_hunter.webp" yoffset 70
                            elif line[0] == "Keitaro":
                                add "images/UI/chat_log/chibi_keitaro.webp" yoffset 70
                            elif line[0] == "Yoichi":
                                add "images/UI/chat_log/chibi_yoichi.webp" yoffset 70
                            elif line[0] == "Felix":
                                add "images/UI/chat_log/chibi_felix.webp" yoffset 70
                            elif line[0] == "Aiden":
                                add "images/UI/chat_log/chibi_aiden.webp" yoffset 70
                            elif line[0] == "Eduard":
                                add "images/UI/chat_log/chibi_eduard.webp" yoffset 70
                            elif line[0] == "Goro":
                                add "images/UI/chat_log/chibi_goro.webp" yoffset 70
                            elif line[0] == "Lee":
                                add "images/UI/chat_log/chibi_lee.webp" yoffset 70
                            elif line[0] == "Seto":
                                add "images/UI/chat_log/chibi_seto.webp" yoffset 70
                            elif line[0] == "Taiga":
                                add "images/UI/chat_log/chibi_taiga.webp" yoffset 70
                            elif line[0] == "Yoshinori":
                                add "images/UI/chat_log/chibi_yoshinori.webp" yoffset 70
                            elif line[0] == "Yuki":
                                add "images/UI/chat_log/chibi_yuki.webp" yoffset 70
                            elif line[0] == "Yuri":
                                add "images/UI/chat_log/chibi_yuri.webp" yoffset 70
                            elif line[0] == "???":
                                add "images/UI/chat_log/chibi_mys.webp" yoffset 70
                            elif line[0] == "Conductor":
                                add "images/UI/chat_log/chibi_mys.webp" yoffset 70
                            elif line[0] == "Archer":
                                add "images/UI/chat_log/chibi_Archer.webp" yoffset 70
                            elif line[0] == "Connor":
                                add "images/UI/chat_log/chibi_Connor.webp" yoffset 70
                            elif line[0] == "Avan":
                                add "images/UI/chat_log/chibi_avan.webp" yoffset 70
                            elif line[0] == "Yuuto":
                                add "images/UI/chat_log/chibi_Yuuto.webp" yoffset 70
                            elif line[0] == "Heather":
                                add "images/UI/chat_log/chibi_Heather.webp" yoffset 70
                            elif line[0] == "Hina":
                                add "images/UI/chat_log/chibi_Hina.webp" yoffset 70
                            elif line[0] == "Ichiru":
                                add "images/UI/chat_log/chibi_Ichiru.webp" yoffset 70
                            elif line[0] == "Jirou":
                                add "images/UI/chat_log/chibi_Jirou.webp" yoffset 70
                            elif line[0] == "Knox":
                                add "images/UI/chat_log/chibi_knox.webp" yoffset 70
                            elif line[0] == "Naoto":
                                add "images/UI/chat_log/chibi_Naoto.webp" yoffset 70
                            elif line[0] == "Old Lady":
                                add "images/UI/chat_log/chibi_oldlady.webp" yoffset 70
                            elif line[0] == "Rayne":
                                add "images/UI/chat_log/chibi_rayne.webp" yoffset 70
                            elif line[0] == "Toshu":
                                add "images/UI/chat_log/chibi_toshu.webp" yoffset 70
                            elif line[0] == "William":
                                add "images/UI/chat_log/chibi_William.webp" yoffset 70
                            elif line[0] == "Haruki":
                                add "images/UI/chat_log/chibi_Haruki.webp" yoffset 70
                            elif line[0] == "Noah":
                                add "images/UI/chat_log/chibi_Noah.webp" yoffset 70
                            elif line[0] == "Chiaki":
                                add "images/UI/chat_log/chibi_Chiaki.webp" yoffset 70
                            elif line[0] == "Kieran":
                                add "images/UI/chat_log/chibi_kieran.webp" yoffset 70
                            elif line[0] == "Knox":
                                add "images/UI/chat_log/chibi_knox.webp" yoffset 70
                            else:
                                add "images/UI/chat_log/chibi_mys.webp" yoffset 70


                        if not line[2]:

                            text line[1]


                        else:
                            textbutton line[1] action Play("voice", line[2] )

                        null height 10

            bar adjustment adj style 'vscrollbar'

        imagebutton auto "images/UI/settings/btn_displayclose_%s.webp" action Return() xpos 1610 ypos 100 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"





screen game_menu():
    modal True tag game_menu



    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/interface_bg_sp.webp"

        imagebutton auto "images/UI/settings/button_display_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_text_sp_%s.webp" xpos 547 ypos 60 action ShowMenu("text_game") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_volume_sp_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_profile_sp_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        imagebutton auto "images/UI/settings/spanish/button_save_sp_%s.webp" xpos 775 ypos 377 action [Function(renpy.start_predict_screen, "save"), ShowMenu("save")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_load_sp_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_quit_sp_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_mainmenu_sp_%s.webp" xpos 1005 ypos 711 action MainMenu(confirm=True) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_return_sp_%s.webp" xpos 1402 ypos 714 action Return(value=None) activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/interface_bg_p.webp"

        imagebutton auto "images/UI/settings/portuguese/button_display_p_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_text_p_%s.webp" xpos 547 ypos 60 action ShowMenu("text_game") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_volume_p_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_profile_p_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        imagebutton auto "images/UI/settings/portuguese/button_save_p_%s.webp" xpos 775 ypos 377 action [Function(renpy.start_predict_screen, "save"), ShowMenu("save")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_load_p_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_quit_p_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_mainmenu_p_%s.webp" xpos 1005 ypos 711 action MainMenu(confirm=True) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_return_p_%s.webp" xpos 1402 ypos 714 action Return(value=None) activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/UI/settings/interface_bg.webp"

        imagebutton auto "images/UI/settings/button_display_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_text_%s.webp" xpos 547 ypos 60 action ShowMenu("text_game") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_volume_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_profile_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        imagebutton auto "images/UI/settings/button_save_%s.webp" xpos 775 ypos 377 action [Function(renpy.start_predict_screen, "save"), ShowMenu("save")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_load_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_quit_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_mainmenu_%s.webp" xpos 1005 ypos 711 action MainMenu(confirm=True) activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_return_%s.webp" xpos 1402 ypos 714 action Return(value=None) activate_sound "Audio/Buttons/button_accept.ogg"





screen options():
    modal True

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/interface_bg_sp.webp"

        imagebutton auto "images/UI/settings/button_display_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_text_sp_%s.webp" xpos 547 ypos 60 action ShowMenu("text_mm") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_volume_sp_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_profile_sp_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        add "images/UI/settings/spanish/button_save_sp_disabled.webp" xpos 775 ypos 377
        imagebutton auto "images/UI/settings/spanish/button_load_sp_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/spanish/button_quit_sp_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        add "images/UI/settings/spanish/button_mainmenu_sp_disabled.webp" xpos 1005 ypos 711

        imagebutton auto "images/UI/settings/spanish/button_return_sp_%s.webp" xpos 1402 ypos 714 action Hide("options") activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/interface_bg_p.webp"

        imagebutton auto "images/UI/settings/portuguese/button_display_p_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_text_p_%s.webp" xpos 547 ypos 60 action ShowMenu("text_mm") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_volume_p_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_profile_p_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        add "images/UI/settings/portuguese/button_save_p_disabled.webp" xpos 775 ypos 377
        imagebutton auto "images/UI/settings/portuguese/button_load_p_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/portuguese/button_quit_p_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        add "images/UI/settings/portuguese/button_mainmenu_p_disabled.webp" xpos 1005 ypos 711

        imagebutton auto "images/UI/settings/portuguese/button_return_p_%s.webp" xpos 1402 ypos 714 action Hide("options") activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/UI/settings/interface_bg.webp"

        imagebutton auto "images/UI/settings/button_display_%s.webp" xpos 148 ypos 60 action ShowMenu("display") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_text_%s.webp" xpos 547 ypos 60 action ShowMenu("text_mm") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_volume_%s.webp" xpos 943 ypos 60 action ShowMenu("volume") activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_profile_%s.webp" xpos 372 ypos 376 action ShowMenu("about") activate_sound "Audio/Buttons/button_accept.ogg"

        add "images/UI/settings/button_save_disabled.webp" xpos 775 ypos 377
        imagebutton auto "images/UI/settings/button_load_%s.webp" xpos 1170 ypos 377 action [Function(renpy.start_predict_screen, "load"), ShowMenu("load")] activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton auto "images/UI/settings/button_quit_%s.webp" xpos 595 ypos 712 action Quit(confirm=not main_menu) activate_sound "Audio/Buttons/button_accept.ogg"
        add "images/UI/settings/button_mainmenu_disabled.webp" xpos 1005 ypos 711

        imagebutton auto "images/UI/settings/button_return_%s.webp" xpos 1402 ypos 714 action Hide("options") activate_sound "Audio/Buttons/button_accept.ogg"





screen display:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/display_sp.webp" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/display_p.webp" xalign 0.5 yalign 0.5
    else:
        add "images/UI/settings/display.webp" xalign 0.5 yalign 0.5
    imagebutton auto "images/UI/settings/btn_displayclose_%s.webp" action Hide("display") xpos 1428 ypos 236 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")


    if preferences.fullscreen:
        imagebutton action Preference("display", "window") xpos 585 ypos 413 idle "images/UI/settings/radio_false.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        add "images/UI/settings/radio_true.webp" xpos 585 ypos 535
    else:
        imagebutton action Preference("display", "fullscreen") xpos 585 ypos 535 idle "images/UI/settings/radio_false.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        add "images/UI/settings/radio_true.webp" xpos 585 ypos 413

    if persistent.animations == True:
        if (persistent.current_lang == "Spanish"):
            imagebutton action Confirm("Advertencia - Esto desactivará las escenas sexuales animadas.\n {size=-10}Las escenas sexuales actuales continuarán animadas hasta que hayan terminado.{/size}", ToggleVariable("persistent.animations"), no=Hide("display"), confirm_selected=True) xpos 590 ypos 642 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        elif (persistent.current_lang == "Portuguese"):
            imagebutton action Confirm("Aviso - Isso irá desligar os Efeitos Animados das Cenas.\n {size=-10}Efeitos Animados de Cenas atuais continuaram sendo animados até terminarem.{/size}", ToggleVariable("persistent.animations"), no=Hide("display"), confirm_selected=True) xpos 590 ypos 642 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        else:
            imagebutton action Confirm("Warning - This will turn off Animated SX Scenes.\n {size=-10}Current SX Scenes will continue to be animated until they have ended.{/size}", ToggleVariable("persistent.animations"), no=Hide("display"), confirm_selected=True) xpos 590 ypos 642 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action ToggleVariable("persistent.animations") xpos 590 ypos 642 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_accept.ogg"

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/check_[prefix_]foreground.png"

















screen text_mm:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/text_mm_sp.webp" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/text_mm_p.webp" xalign 0.5 yalign 0.5
    else:
        add "images/UI/settings/text_mm.webp" xalign 0.5 yalign 0.5
    imagebutton auto "images/UI/settings/btn_displayclose_%s.webp" action Hide("dropdown_options"), Hide("text_mm") xpos 1428 ypos 159 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    bar style "bar_pref" xpos 592 ypos 332 value Preference("text speed")
    bar style "bar_pref2" xpos 592 ypos 515 value Preference("auto-forward time")

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")


    if preferences.skip_unseen:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 614 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 614 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_back.ogg"

    if persistent.voicereplay == True:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 717 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 717 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_back.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/spanish/btn_sp_language_dropdown.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/portuguese/btn_p_language_dropdown.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/btn_language_dropdown.webp" activate_sound "Audio/Buttons/button_accept.ogg"

screen text_game:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/text_game_sp.webp" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/text_game_p.webp" xalign 0.5 yalign 0.5
    else:
        add "images/UI/settings/text_game.webp" xalign 0.5 yalign 0.5
    imagebutton auto "images/UI/settings/btn_displayclose_%s.webp" action Hide("text_game") xpos 1428 ypos 159 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    bar style "bar_pref" xpos 592 ypos 372 value Preference("text speed")
    bar style "bar_pref2" xpos 592 ypos 555 value Preference("auto-forward time")

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")


    if preferences.skip_unseen:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 644 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 644 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_back.ogg"

    if persistent.voicereplay == True:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 747 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 747 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_back.ogg"


style bar_pref is bar:
    left_bar "images/UI/settings/bar_full.webp"
    right_bar "images/UI/settings/bar_empty.webp"
    thumb "images/UI/settings/bar_thumb.webp"
    thumb_offset 23
    xmaximum 574
    ymaximum 84

style bar_pref2 is bar:
    left_bar "images/UI/settings/bar_full.webp"
    right_bar "images/UI/settings/bar_empty.webp"
    thumb "images/UI/settings/bar_thumb.webp"
    bar_invert True
    thumb_offset 23
    xmaximum 574
    ymaximum 84
style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/check_[prefix_]foreground.png"

screen dropdown_options:
    if (persistent.current_lang == "Spanish"):
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/spanish/btn_sp_language_dropdown_eng.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 893 idle "images/UI/settings/spanish/btn_sp_language_dropdown_sp.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 971 idle "images/UI/settings/spanish/btn_sp_language_dropdown_port.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/portuguese/btn_p_language_dropdown_eng.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 893 idle "images/UI/settings/portuguese/btn_p_language_dropdown_sp.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 971 idle "images/UI/settings/portuguese/btn_p_language_dropdown_port.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 815 idle "images/UI/settings/btn_language_dropdown_eng.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 893 idle "images/UI/settings/btn_language_dropdown_sp.webp" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 971 idle "images/UI/settings/btn_language_dropdown_port.webp" activate_sound "Audio/Buttons/button_accept.ogg"





screen volume:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/UI/settings/spanish/volume_sp.webp" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/settings/portuguese/volume_p.webp" xalign 0.5 yalign 0.5
    else:
        add "images/UI/settings/volume.webp" xalign 0.5 yalign 0.5
    imagebutton auto "images/UI/settings/btn_displayclose_%s.webp" action Hide("volume") xpos 1428 ypos 236 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    bar style "bar_pref" xpos 836 ypos 393 value Preference("music volume")
    bar style "bar_pref" xpos 836 ypos 485 value Preference("sound volume")
    bar style "bar_pref" xpos 836 ypos 580 value Preference("voice volume")
    if persistent.mute:
        imagebutton action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute") xpos 631 ypos 674 idle "images/UI/settings/checkbox_true.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute") xpos 631 ypos 674 idle "images/UI/settings/checkbox_false.webp" activate_sound "Audio/Buttons/button_back.ogg"

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

style bar_pref is bar:
    left_bar "images/UI/settings/bar_full.webp"
    right_bar "images/UI/settings/bar_empty.webp"
    thumb "images/UI/settings/bar_thumb.webp"
    thumb_offset 23
    xmaximum 574
    ymaximum 69





screen disclaimer:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/UI/disclaimer/spanish/disclaimer_bg_sp.webp" xalign 0.5 yalign 0.5
        imagebutton auto "images/UI/disclaimer/spanish/btn_disclaimeragree_sp_%s.webp" action Hide("disclaimer") xpos 515 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
        imagebutton auto "images/UI/disclaimer/spanish/btn_disclaimerdisagree_sp_%s.webp" action Quit(confirm=False) xpos 1028 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/disclaimer/portuguese/disclaimer_bg_p.webp" xalign 0.5 yalign 0.5
        imagebutton auto "images/UI/disclaimer/portuguese/btn_disclaimeragree_p_%s.webp" action Hide("disclaimer") xpos 515 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
        imagebutton auto "images/UI/disclaimer/portuguese/btn_disclaimerdisagree_p_%s.webp" action Quit(confirm=False) xpos 1028 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    else:
        add "images/UI/disclaimer/disclaimer_bg.webp" xalign 0.5 yalign 0.5
        imagebutton auto "images/UI/disclaimer/btn_disclaimeragree_%s.webp" action Hide("disclaimer") xpos 515 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
        imagebutton auto "images/UI/disclaimer/btn_disclaimerdisagree_%s.webp" action Quit(confirm=False) xpos 1028 ypos 905 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"

screen language_choice:
    modal True
    add "images/UI/disclaimer/languagechoice_bg.webp" xalign 0.5 yalign 0.5
    if persistent.current_lang == "Spanish":
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/UI/disclaimer/btn_langdropdown_sp.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    elif persistent.current_lang == "Portuguese":
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/UI/disclaimer/btn_langdropdown_port.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/UI/disclaimer/btn_langdropdown_eng.webp" activate_sound "Audio/Buttons/button_accept.ogg"

    imagebutton auto "images/UI/disclaimer/btn_confirm_%s.webp" action ToggleVariable("persistent.first_time"), Hide("language_choice"), Show("disclaimer") xpos 784 ypos 692 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_accept.ogg"

screen language_dropdown:
    button area (527, 184, 838, 113) action Hide("language_dropdown") activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("language_dropdown") xpos 530 ypos 306 idle "images/UI/disclaimer/btn_drop_eng.webp" selected_idle "images/UI/disclaimer/btn_drop_eng_selected.webp" selected_hover "images/UI/disclaimer/btn_drop_eng_selected.webp" hover "images/UI/disclaimer/btn_drop_eng_hover.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("language_dropdown") xpos 530 ypos 427 idle "images/UI/disclaimer/btn_drop_sp.webp" selected_idle "images/UI/disclaimer/btn_drop_sp_selected.webp" selected_hover "images/UI/disclaimer/btn_drop_sp_selected.webp" hover "images/UI/disclaimer/btn_drop_sp_hover.webp" activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("language_dropdown") xpos 530 ypos 528 idle "images/UI/disclaimer/btn_drop_port.webp" selected_idle "images/UI/disclaimer/btn_drop_port_selected.webp" selected_hover "images/UI/disclaimer/btn_drop_port_selected.webp" hover "images/UI/disclaimer/btn_drop_port_hover.webp" activate_sound "Audio/Buttons/button_accept.ogg"




screen keymap_screen():
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")









screen ctc():
    pass


transform ctc_appear:
    alpha 0.0
    pause 5.0
    linear 0.5 alpha 1.0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
