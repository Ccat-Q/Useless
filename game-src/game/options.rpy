













define config.name = _("Camp Buddy")





define gui.show_name = True




define config.version = "2.3"





define gui.about = _("")






define build.name = "Camp_Buddy"







define config.has_sound = True
define config.has_music = True
define config.has_voice = True

define config.default_music_volume = 0.6
define config.default_sfx_volume = 0.7
define config.default_voice_volume = 1.0


define config.developer = False
define config.debug_image_cache = False












define config.main_menu_music = "Audio/BGM/Greatest Memories (Title Screen).ogg"










define config.enter_transition = dissolve
define config.exit_transition = dissolve




define config.after_load_transition = None




define config.end_game_transition = None
















define config.window = "auto"




define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)







default preferences.text_cps = 40





default preferences.afm_time = 15

define config.allow_skipping = True

define config.rollback_enabled = False
define config.help = None
















define config.save_directory = "CampBuddy-1501675856"
define config.thumbnail_width = 510
define config.thumbnail_height = 305






define config.window_icon = "images/UI/icon.ico"






init python:



















    build.include_update = True



    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)


    build.archive("neutral", "all")
    build.archive("hiro", "all")
    build.archive("hunter", "all")
    build.archive("natsumi", "all")
    build.archive("taiga", "all")
    build.archive("yoichi", "all")

    build.archive("images", "all")
    build.archive("images2", "all")
    build.archive("audio1", "all")
    build.archive("audio2", "all")
    build.archive("other", "all")
    build.archive("scripts", "all")

    build.classify("game/**.rpy", "scripts")
    build.classify("game/**.rpyc", "scripts")

    build.classify("game/Audio/Voice/Voiced Scenes/**", "audio2")

    build.classify("game/Audio/BGM/**", "audio1")
    build.classify("game/Audio/Buttons/**", "audio1")
    build.classify("game/Audio/SFX/**", "audio1")
    build.classify("game/Audio/Voice/foreplay/**", "audio1")
    build.classify("game/Audio/Voice/voices/**", "audio1")

    build.classify("game/cache/**", "other")
    build.classify("game/Fonts/**", "other")
    build.classify("game/gui/**", "other")
    build.classify("game/saves/**", "other")
    build.classify("game/tl/**", "other")

    build.classify("game/images/CGs/hiro/**", "hiro")
    build.classify("game/images/CGs/hunter/**", "hunter")
    build.classify("game/images/CGs/natsumi/**", "natsumi")
    build.classify("game/images/CGs/taiga/**", "taiga")
    build.classify("game/images/CGs/yoichi/**", "yoichi")

    build.classify("game/images/CGs/**.jpg", "neutral")
    build.classify("game/images/CGs/**.png", "neutral")
    build.classify("game/images/CGs/patrons-choice/**", "neutral")

    build.classify("game/images/Animated CGs/**", "images2")
    build.classify("game/images/BGs/**", "images2")
    build.classify("game/images/FX/**", "images2")
    build.classify("game/images/Sprites/**", "images2")
    build.classify("game/images/UI/**", "images")
    build.classify("game/images/**.png", "images")
    build.classify("game/images/**.webm", "images")







    build.documentation('*.html')
    build.documentation('*.txt')
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
