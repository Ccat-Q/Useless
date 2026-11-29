init python:


    load_page = 0


    load_max = 16


    def get_all_slots():
        curr = len(persistent.save_routes)
        return curr


    load_select = False
    load_select_slot = 0


    name_temp = ""


    def can_load(i) :
        load_string = "1-Save Slot " + str(i + 1)
        if renpy.can_load(load_string) :
            return True
        return False


    def set_btn_color(i, new_color) :
        persistent.button_colors[i] = new_color
        renpy.save_persistent()


    def select_button(i) :
        globals()['load_select'] = True
        globals()['load_select_slot'] = i
        set_btn_color(i, "#000000")


    def delete_selected(i) :
        load_string = "1-Save Slot " + str(i + 1)
        renpy.unlink_save(load_string)
        persistent.save_routes[i] = ""
        persistent.save_name[i] = ""
        renpy.save_persistent()
        reset_load_save()


    def reset_load_save():
        persistent.button_colors = ["#ac7240"] * get_all_slots()
        renpy.save_persistent()
        globals()['load_select'] = False
        globals()['load_select_slot'] = 0


    def update_temp_name(temp_name) :
        globals()['name_temp'] = temp_name


    def rename_load() :
        persistent.save_name[load_select_slot] = name_temp
        renpy.save_persistent()


    def get_load_num():
        max = len(persistent.save_routes)
        output = 0
        for i in range(0, max):
            if can_load(i):
                output+=1
        return output


    def normalize_slots():
        
        curr = len(persistent.save_routes)
        
        curr_save_num = get_save_num()
        if curr == 20:
            
            if curr_save_num <= 16:
                persistent.save_routes = persistent.save_routes[:len(persistent.save_routes)-4]
                persistent.save_name = persistent.save_name[:len(persistent.save_name)-4]
                renpy.save_persistent()
            
            else:
                persistent.save_routes.extend([""]*12)
                persistent.save_name.extend([""]*12)
                persistent.button_colors.extend(["#ac7240"]*16)
                renpy.save_persistent()



    def check_slots():
        normalize_slots()
        
        curr = len(persistent.save_routes)
        
        curr_save_num = get_save_num()
        
        if (curr_save_num >= curr) and (curr_save_num < 96):
            
            num_slots_add = save_max
            persistent.save_routes.extend([""]*num_slots_add)
            persistent.save_name.extend([""]*num_slots_add)
            renpy.save_persistent()
            persistent.button_colors.extend(["#ac7240"]*num_slots_add)
            renpy.save_persistent()

screen load():
    modal True
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")


    $ check_slots()

    $ load_start = load_page * load_max
    $ load_end = load_start + load_max - 1


    if (persistent.current_lang == "Spanish"):
        add "images/ui/save_load/spanish/background_load_sp.jpg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/save_load/portuguese/background_load_p.png"
    else:
        add "images/ui/save_load/background_load.png"


    if load_select:
        add FileScreenshot("Save Slot " + str(load_select_slot + 1)) xpos 1135 ypos 228 size (607, 342)


    if load_select:
        $ file_name = "Save Slot " + str(load_select_slot + 1)
        $ display_name = file_name
        if persistent.save_name[load_select_slot] != "":
            $ display_name = persistent.save_name[load_select_slot]
        vbox xpos 1114 ypos 596 xsize 651 ysize 125 spacing 20:
            text FileTime(file_name, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("")) xalign .5 color "000" font "Fonts/EnterCommand.ttf" size 50
            text display_name xalign .5 color "000" font "Fonts/EnterCommand.ttf" size 90


    grid 4 4 spacing 14 xpos 60 ypos 86:
        for i in range(load_start, load_end + 1):

            if can_load(i) and (load_select == False or (load_select == True and i != load_select_slot)):
                button xsize 195 ysize 195:
                    background "images/ui/save_load/btn_idle.png"
                    hover_background "images/ui/save_load/btn_hover.png"
                    activate_sound "Audio/Buttons/button_accept.ogg"


                    action [SetVariable("load_select_slot", i), SetVariable("load_select", True), Function(set_btn_color, load_select_slot, "#ac7240"), Function(select_button, i)]
                    xalign .5
                    yalign .5
                    text str(i + 1) color persistent.button_colors[i] font "Fonts/riffic_bold.ttf" size 45 xalign .98 yalign .99

            elif can_load(i):
                button xsize 195 ysize 195:
                    background "images/ui/save_load/btn_selected.png"
                    text str(i + 1) color persistent.button_colors[i] font "Fonts/riffic_bold.ttf" size 45 xalign .98 yalign .99

            else:
                button xsize 195 ysize 195:
                    background "images/ui/save_load/btn_idle.png"
                    text str(i + 1) color persistent.button_colors[i] font "Fonts/riffic_bold.ttf" size 45 xalign .98 yalign .99


    grid 4 4 spacing 14 xpos 60 ypos 95:
        for i in range(load_start, load_end + 1):
            if can_load(i):

                $ route_icon = persistent.save_routes[i]

                if route_icon == "":
                    $ route_icon = "neutral"
                hbox xsize 195 ysize 195:
                    add "images/ui/save_load/" + route_icon + ".png" xalign .5 yalign .5

            else:
                hbox xsize 195 ysize 195:
                    add "images/ui/save_load/disabled.png" xalign .5 yalign .5


    if load_select and can_load(load_select_slot):
        $ route_icon = persistent.save_routes[load_select_slot]
        if route_icon == "":
            $ route_icon = "neutral"
        add "images/ui/save_load/" + route_icon + "_icon.png" xpos 1657 ypos 717


    if (persistent.current_lang == "Spanish"):
        if can_load(load_select_slot) and load_select:
            if mm == True:
                imagebutton idle "images/ui/save_load/spanish/load_sp_idle.png" hover "images/ui/save_load/spanish/load_sp_hover.png":
                    xpos 1259
                    ypos 858
                    action [ToggleVariable("mm"), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)]

            else:
                imagebutton idle "images/ui/save_load/spanish/load_sp_idle.png" hover "images/ui/save_load/spanish/load_sp_hover.png":
                    xpos 1259
                    ypos 858
                    action Show ('confirm', message = "Al cargar se perderá el progreso no guardado. ¿Estás seguro de que quieres hacer esto?",
                                yes_action = [Hide('confirm'), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)],
                                no_action = [Hide('confirm')])





        else:

            add "images/ui/save_load/spanish/load_sp_idle.png" xpos 1259 ypos 858
    elif (persistent.current_lang == "Portuguese"):
        if can_load(load_select_slot) and load_select:
            if mm == True:
                imagebutton idle "images/ui/save_load/portuguese/load_p_idle.png" hover "images/ui/save_load/portuguese/load_p_hover.png":
                    xpos 1259
                    ypos 858
                    action [ToggleVariable("mm"), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)]

            else:
                imagebutton idle "images/ui/save_load/portuguese/load_p_idle.png" hover "images/ui/save_load/portuguese/load_p_hover.png":
                    xpos 1259
                    ypos 858
                    action Show ('confirm', message = "Ao carregar o progresso não salvo será perdido. Tem certeza de que deseja continuar?",
                                yes_action = [Hide('confirm'), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)],
                                no_action = [Hide('confirm')])





        else:

            add "images/ui/save_load/portuguese/load_p_idle.png" xpos 1259 ypos 858
    else:
        if can_load(load_select_slot) and load_select:
            if mm == True:
                imagebutton idle "images/ui/save_load/load_idle.png" hover "images/ui/save_load/load_hover.png":
                    xpos 1259
                    ypos 858
                    action [ToggleVariable("mm"), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)]

            else:
                imagebutton idle "images/ui/save_load/load_idle.png" hover "images/ui/save_load/load_hover.png":
                    xpos 1259
                    ypos 858
                    action Show ('confirm', message = "Loading will lose unsaved progress. Are you sure you want to do this?",
                                yes_action = [Hide('confirm'), SetVariable("persistent.current_route", persistent.save_routes[load_select_slot]), FileLoad("Save Slot " + str(load_select_slot + 1), confirm=False), Function(reset_load_save)],
                                no_action = [Hide('confirm')])





        else:

            add "images/ui/save_load/load_idle.png" xpos 1259 ypos 858


    if can_load(load_select_slot) and load_select:
        imagebutton idle "images/ui/save_load/pencil_idle.png" hover "images/ui/save_load/pencil_hover.png":
            xpos 1205
            ypos 752
            action Show("load_name")


    if can_load(load_select_slot) and load_select:
        imagebutton idle "images/ui/save_load/delete_idle.png" hover "images/ui/save_load/delete_hover.png":
            xpos 1146
            ypos 756
            action Show('confirm', message = "Are you sure you want to delete your save?",
                        yes_action = [Function(delete_selected, load_select_slot), Hide('confirm'), Function(set_btn_color, load_select_slot, "#ac7240")],
                        no_action = Hide('confirm'))
    else:
        add "images/ui/save_load/delete_idle.png" xpos 1146 ypos 756


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        action [Function(reset_load_save), Hide("load"), Function(renpy.stop_predict_screen, "load")]
        xpos 1802
        ypos 960
        activate_sound "Audio/Buttons/button_back.ogg"


    if load_page > 0:
        imagebutton idle "images/ui/gallery/full_back_idle.png" hover "images/ui/gallery/full_back_hover.png":
            action SetVariable("load_page", load_page - 1)
            xpos 321
            ypos 944
            activate_sound "Audio/Buttons/button_back.ogg"
    else:
        add "images/ui/gallery/full_back_disable.png":
            xpos 321
            ypos 944
    if (load_page + 1) * load_max < get_all_slots():
        imagebutton idle "images/ui/gallery/full_next_idle.png" hover "images/ui/gallery/full_next_hover.png":
            action SetVariable("load_page", load_page + 1)
            xpos 514
            ypos 945
            activate_sound "Audio/Buttons/button_accept.ogg"
    else:
        add "images/ui/gallery/full_next_disable.png":
            xpos 514
            ypos 945


screen load_name():
    modal True
    zorder 200


    add "images/ui/dark_overlay.png"
    add "images/ui/confirm/confirm_box.png" xalign 0.5 yalign 0.5


    text "Are you sure you would like to rename this save?":
        style "text_confirm"
        xalign 0.5
        yalign .415
        xmaximum 800
        yoffset -65


    frame:
        xalign .5
        yalign .52
        background "cg white"
        $ input_display_name = "Save Slot " + str(save_select_slot + 1)
        if persistent.save_name[save_select_slot] != "":
            $ input_display_name = persistent.save_name[save_select_slot]
        vbox xsize 651 xalign .5:
            input default input_display_name color "000" font "Fonts/EnterCommand.ttf" size 90 pixel_width 651 text_align .5 changed update_temp_name


    hbox:
        xalign 0.5
        yalign 0.5
        yoffset 180
        spacing 150
        button:
            xmaximum 295
            ymaximum 121
            activate_sound "Audio/Buttons/button_accept.ogg"
            add "images/ui/confirm/confirm_button.png"
            text "YES" style "text_btnconfirm" xalign 0.5 yalign 0.5
            action [Function(rename_load), Hide("load_name")]
        button:
            xmaximum 295
            ymaximum 121
            activate_sound "Audio/Buttons/button_back.ogg"
            add "images/ui/confirm/confirm_button.png"
            text "NO" style "text_btnconfirm" xalign 0.5 yalign 0.5
            action Hide("load_name")
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
