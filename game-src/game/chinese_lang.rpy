init 999 python:
    if not hasattr(persistent, "current_lang"):
        persistent.current_lang = "English"

screen text_mm:
    modal True
    if (persistent.current_lang == "Spanish"):
        add "images/ui/settings/spanish/text_mm_sp.png" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/settings/portuguese/text_mm_p.png" xalign 0.5 yalign 0.5
    elif (persistent.current_lang == "Chinese"):
        add "images/ui/settings/text_mm.png" xalign 0.5 yalign 0.5
    else:
        add "images/ui/settings/text_mm.png" xalign 0.5 yalign 0.5
    imagebutton auto "images/ui/settings/btn_displayclose_%s.png" action Hide("dropdown_options"), Hide("text_mm") xpos 1428 ypos 159 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_back.ogg"
    bar style "bar_pref" xpos 592 ypos 332 value Preference("text speed")
    bar style "bar_pref2" xpos 592 ypos 515 value Preference("auto-forward time")

    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")

    if preferences.skip_unseen:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 614 idle "images/ui/settings/checkbox_true.png" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Preference("skip", "toggle") xpos 592 ypos 614 idle "images/ui/settings/checkbox_false.png" activate_sound "Audio/Buttons/button_back.ogg"

    if persistent.voicereplay == True:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 717 idle "images/ui/settings/checkbox_true.png" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action ToggleVariable("persistent.voicereplay") xpos 592 ypos 717 idle "images/ui/settings/checkbox_false.png" activate_sound "Audio/Buttons/button_back.ogg"

    if (persistent.current_lang == "Spanish"):
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/ui/settings/spanish/btn_sp_language_dropdown.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/ui/settings/portuguese/btn_p_language_dropdown.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Chinese"):
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/ui/settings/btn_language_dropdown_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Show("dropdown_options") xpos 980 ypos 815 idle "images/ui/settings/btn_language_dropdown.png" activate_sound "Audio/Buttons/button_accept.ogg"

screen dropdown_options:
    if (persistent.current_lang == "Spanish"):
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 730 idle "images/ui/settings/spanish/btn_sp_language_dropdown_eng.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 795 idle "images/ui/settings/spanish/btn_sp_language_dropdown_sp.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 860 idle "images/ui/settings/spanish/btn_sp_language_dropdown_port.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("chinese"), SetVariable("persistent.current_lang", "Chinese"), Hide("dropdown_options") xpos 980 ypos 925 idle "images/ui/settings/spanish/btn_sp_language_dropdown_chi.png" selected_idle "images/ui/settings/spanish/btn_sp_language_dropdown_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Portuguese"):
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 730 idle "images/ui/settings/portuguese/btn_p_language_dropdown_eng.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 795 idle "images/ui/settings/portuguese/btn_p_language_dropdown_sp.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 860 idle "images/ui/settings/portuguese/btn_p_language_dropdown_port.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("chinese"), SetVariable("persistent.current_lang", "Chinese"), Hide("dropdown_options") xpos 980 ypos 925 idle "images/ui/settings/portuguese/btn_p_language_dropdown_chi.png" selected_idle "images/ui/settings/portuguese/btn_p_language_dropdown_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif (persistent.current_lang == "Chinese"):
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 730 idle "images/ui/settings/btn_language_dropdown_eng.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 795 idle "images/ui/settings/btn_language_dropdown_sp.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 860 idle "images/ui/settings/btn_language_dropdown_port.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("chinese"), SetVariable("persistent.current_lang", "Chinese"), Hide("dropdown_options") xpos 980 ypos 925 idle "images/ui/settings/btn_language_dropdown_chi.png" selected_idle "images/ui/settings/btn_language_dropdown_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("dropdown_options") xpos 980 ypos 730 idle "images/ui/settings/btn_language_dropdown_eng.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("dropdown_options") xpos 980 ypos 795 idle "images/ui/settings/btn_language_dropdown_sp.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("dropdown_options") xpos 980 ypos 860 idle "images/ui/settings/btn_language_dropdown_port.png" activate_sound "Audio/Buttons/button_accept.ogg"
        imagebutton action Language("chinese"), SetVariable("persistent.current_lang", "Chinese"), Hide("dropdown_options") xpos 980 ypos 925 idle "images/ui/settings/btn_language_dropdown_chi.png" selected_idle "images/ui/settings/btn_language_dropdown_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"

screen language_choice:
    modal True
    add "images/ui/disclaimer/languagechoice_bg.jpg" xalign 0.5 yalign 0.5
    if persistent.current_lang == "Spanish":
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/ui/disclaimer/btn_langdropdown_sp.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif persistent.current_lang == "Portuguese":
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/ui/disclaimer/btn_langdropdown_port.png" activate_sound "Audio/Buttons/button_accept.ogg"
    elif persistent.current_lang == "Chinese":
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/ui/disclaimer/btn_drop_chi_selected.png" activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        imagebutton action Show("language_dropdown") xpos 530 ypos 184 idle "images/ui/disclaimer/btn_langdropdown_eng.png" activate_sound "Audio/Buttons/button_accept.ogg"

    imagebutton auto "images/ui/disclaimer/btn_confirm_%s.png" action ToggleVariable("persistent.first_time"), Hide("language_choice"), Show("disclaimer") xpos 784 ypos 692 hover_sound "Audio/Buttons/button_wood.ogg" activate_sound "Audio/Buttons/button_accept.ogg"

screen language_dropdown:
    button area (527, 184, 838, 420) action Hide("language_dropdown") activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language(None), SetVariable("persistent.current_lang", "English"), Hide("language_dropdown") xpos 530 ypos 286 idle "images/ui/disclaimer/btn_drop_eng.png" selected_idle "images/ui/disclaimer/btn_drop_eng_selected.png" selected_hover "images/ui/disclaimer/btn_drop_eng_selected.png" hover "images/ui/disclaimer/btn_drop_eng_hover.png" activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language("spanish"), SetVariable("persistent.current_lang", "Spanish"), Hide("language_dropdown") xpos 530 ypos 377 idle "images/ui/disclaimer/btn_drop_sp.png" selected_idle "images/ui/disclaimer/btn_drop_sp_selected.png" selected_hover "images/ui/disclaimer/btn_drop_sp_selected.png" hover "images/ui/disclaimer/btn_drop_sp_hover.png" activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language("portuguese"), SetVariable("persistent.current_lang", "Portuguese"), Hide("language_dropdown") xpos 530 ypos 468 idle "images/ui/disclaimer/btn_drop_port.png" selected_idle "images/ui/disclaimer/btn_drop_port_selected.png" selected_hover "images/ui/disclaimer/btn_drop_port_selected.png" hover "images/ui/disclaimer/btn_drop_port_hover.png" activate_sound "Audio/Buttons/button_accept.ogg"
    imagebutton action Language("chinese"), SetVariable("persistent.current_lang", "Chinese"), Hide("language_dropdown") xpos 530 ypos 559 idle "images/ui/disclaimer/btn_drop_chi.png" selected_idle "images/ui/disclaimer/btn_drop_chi_selected.png" selected_hover "images/ui/disclaimer/btn_drop_chi_selected.png" hover "images/ui/disclaimer/btn_drop_chi_hover.png" activate_sound "Audio/Buttons/button_accept.ogg"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
