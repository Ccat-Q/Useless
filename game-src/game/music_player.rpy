init python:


    song_exclude = ["Greatest Memories (Music Box)", "016 - Sleeping time", "Slime Battle"]


    song_rename_old = ["Beachside (day)", "Coastal_Groove", "Foolish trio", "Greatest Memories (Acoustic Guitar)",
    "Greatest Memories (Electric Guitar) No Melody", "Greatest Memories (Electric Guitar)",
    "Time to get some rest", "Warm touch", "Where am I", "Greatest Memories (MYM Remix)", "Greatest Memories (Instrumental)",
    "Greatest Memories (Sportsfest)", "Greatest Memories (Title Screen)", "016 - Sleeping time"]

    song_rename_new = ["Beachside (Day)", "Coastal Groove", "Foolish Trio", "Greatest Memories (Guitar)",
    "Greatest Memories (E Guit 2)", "Greatest Memories (E Guit)", "Time to Get Some Rest",
    "Warm Touch", "Where Am I", "Greatest Memories (MYM)", "Greatest Memories (Instr.)",
    "Greatest Memories (SF)", "Greatest Memories (Title)"]


    song_list = []

    song_list_sp = ["Mejores Recuerdos", "Aventura", "Mapache de otoño", "Mapache de otoño (Lenta)", "Playa (Día)", "Playa (Noche)", "¡Hora de campamento!",
    "Zanja costera", "Jefe del calabozo", "Exploración", "el firesido", "el firesido (slowo)", "foolisho hombres", "Mejores Recuerdos (Acústica)", "Mejores Recuerdos (Casual)", "Mejores Recuerdos (Guitarra electrica (1))",
    "Mejores Recuerdos (Guitarra electrica (2))", "Mejores Recuerdos (Versión complete)", "Mejores Recuerdos (Galería)", "Mejores Recuerdos (Instrumental)", "Mejores Recuerdos (Minijuego)",
    "Mejores Recuerdos (Piano)", "Mejores Recuerdos (Triste)", "Mejores Recuerdos (Lenta)", "Mejores Recuerdos (Festival Deportivo)", "Mejores Recuerdos (Título)",
    "Mejores Recuerdos (Violín)", "Viejo amigo", "Viejo amigo (lenta)", "Los opuestos se atrane", "Al aire libre", "Tigre rojo (Casual)",
    "Tigre rojo (Rápida)", "Tigre rojo (Lenta)", "Panomara del mar", "Hora de dormir", "Conejo de primavera", "Conejo de primavera (Lenta)", "Escarabajo de Verano",
    "Escarabajo de verano (Lenta)", "Dulce dolor", "Dulce dolor (Piano)", "Hora de descansar", "Cálida caricia", "Dónde estoy", "Lobo de invierno", "Lobo de invierno (Lenta)"]


    current_song = ""


    song_no_select = True
    player_paused = False

    def new_song(song):
        global player_paused, current_song, song_no_select
        song_no_select = False
        player_paused = False
        current_song = song
        renpy.music.play("Audio/BGM/" + current_song + ".ogg")

    def toggle_pause():
        global player_paused
        if player_paused == True:
            player_paused = False
            renpy.music.set_pause(False)
        else:
            player_paused = True
            renpy.music.set_pause(True)

    def stop_song() :
        renpy.music.stop()

    def next_song():
        new_song(song_list[(song_list.index(current_song) + 1)])

    def prev_song():
        new_song(song_list[(song_list.index(current_song) - 1)])


    def not_excluded(song) :
        for excluded in song_exclude :
            if excluded in song:
                return False
        return True

    def get_song_display(song) :
        song_output = song
        
        
        
        
        
        
        
        
        if song in song_rename_old:
            song_output = song_rename_new[song_rename_old.index(song)]
        return song_output


    for file in renpy.list_files():
        if file.startswith('Audio/BGM/') and not_excluded(file):
            name = file.replace('Audio/BGM/','').replace('/', ' ').replace('.ogg','')
            song_list.append(name)
            continue

    song_list.sort()

    song_list.insert(0, song_list.pop(song_list.index("Greatest Memories")))

style music_style_dark:
    font "Fonts/SFPixelate.ttf"
    color "#223f10"

style music_style:
    font "Fonts/SFPixelate.ttf"
    color "#a6ff71"


screen music_player:

    if (persistent.current_lang == "Spanish"):
        add "images/ui/music_player/spanish/background_sp.jpg"
    elif (persistent.current_lang == "Portuguese"):
        add "images/ui/music_player/portuguese/background_p.jpg"
    else:
        add "images/ui/music_player/background.jpg"


    if song_no_select == True:
        add "images/ui/music_player/play_disable.png" xpos 803 ypos 260
        add "images/ui/music_player/pause_disable.png" xpos 989 ypos 256

    elif player_paused == True:
        imagebutton idle "images/ui/music_player/play_idle.png" hover "images/ui/music_player/play_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action Function(toggle_pause)
            xpos 803
            ypos 260
        add "images/ui/music_player/pause_selected.png" xpos 989 ypos 256

    else:
        add "images/ui/music_player/play_selected.png" xpos 803 ypos 260
        imagebutton idle "images/ui/music_player/pause_idle.png" hover "images/ui/music_player/pause_hover.png":
            activate_sound "Audio/Buttons/button_accept.ogg"
            action Function(toggle_pause)
            xpos 989
            ypos 256




    if song_no_select == True:
        add "images/ui/music_player/back_disable.png" xpos 637 ypos 254
        add "images/ui/music_player/next_disable.png" xpos 1162 ypos 262
    else:

        if song_list.index(current_song) > 0:
            imagebutton idle "images/ui/music_player/back_idle.png" hover "images/ui/music_player/back_hover.png":
                activate_sound "Audio/Buttons/button_back.ogg"
                action Function(prev_song)
                xpos 637
                ypos 254
        else:
            add "images/ui/music_player/back_disable.png" xpos 637 ypos 254

        if (song_list.index(current_song) < (len(song_list) - 1)):
            imagebutton idle "images/ui/music_player/next_idle.png" hover "images/ui/music_player/next_hover.png":
                activate_sound "Audio/Buttons/button_accept.ogg"
                action Function(next_song)
                xpos 1162
                ypos 262
        else:
            add "images/ui/music_player/next_disable.png" xpos 1162 ypos 262

    frame:
        background "#373737"
        area (615,411,690,516)
        has side ("c r")
        viewport id "music_scroll":
            draggable False mousewheel True
            has vbox
            for song in song_list:
                if current_song == song:
                    textbutton get_song_display(song) text_style "music_style_dark" action Function(new_song, song) background "#a6ff71" xminimum 668 yminimum 50 activate_sound "Audio/Buttons/button_accept.ogg"
                else:
                    button:
                        textbutton get_song_display(song) text_style "music_style" action Function(new_song, song) hover_background "#223f10" xminimum 668 yminimum 50 activate_sound "Audio/Buttons/button_accept.ogg"
        vbar value YScrollValue("music_scroll"):
            base_bar "images/ui/music_player/bar_back.png"
            thumb "images/ui/music_player/bar_thumb.png"

    null height 20


    imagebutton idle "images/ui/gallery/return_idle.png" hover "images/ui/gallery/return_hover.png":
        activate_sound "Audio/Buttons/button_back.ogg"
        action [Hide("music_player"), Show("secret_menu"), Function(stop_song),
        SetVariable("player_paused", False), SetVariable("song_no_select", True), Stop("music"), Play("music", audio.greatest_memories_gallery)]
        xpos 1802
        ypos 960
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
