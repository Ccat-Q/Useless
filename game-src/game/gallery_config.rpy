init python:


    sx_price = 2


    sx_confirm = "Are you sure you want to use 2 badges to unlock this image set?"
    sx_confirm_sp = "¿Estás seguro de que quieres usar 2 insignias para desbloquear este conjunto de imágenes?"
    sx_confirm_p = "Você tem certeza que quer usar 2 insígnias para desbloquear essa galeria de fotos?"


    gallery_character = ""


    maxnumx = 5
    maxnumy = 2


    maxperpage = maxnumx * maxnumy


    maxmenunumx = 3
    maxmenunumy = 2
    maxmenuperpage = maxmenunumx * maxmenunumy


    gallery_page = 0
    character_page = 0
    closeup_page = 0


    closeup_hidden = False


    gallery_show_animations = persistent.animations


    last_ani_set = 0


    character_menu = [["Neutral", "gallery_character_neutral"],
                      ["Hiro", "gallery_character_hiro"],
                      ["Yoichi", "gallery_character_yoichi"],
                      ["Hunter", "gallery_character_hunter"],
                      ["Natsumi", "gallery_character_natsumi"],
                      ["Taiga", "gallery_character_taiga"]]


    gallery_items = {}


    animated_items = {}

    gallery_items["neutral"] = []
    gallery_items["hiro"] = []
    gallery_items["hunter"] = []
    gallery_items["yoichi"] = []
    gallery_items["natsumi"] = []
    gallery_items["taiga"] = []


    def is_purchased(img) :
        if img.name.startswith("sx") :
            if img.display in persistent.sx_purchased:
                return True
            else:
                return False
        else:
            return True


    def unlock_img(img) :
        if img.name.startswith("sx") and persistent.currency >= sx_price and not is_purchased(img) :
            persistent.currency -= sx_price
            persistent.sx_purchased.append(img.display)
            renpy.save_persistent()

    def MinScale(img) :
        return im.Scale(img, 289, 163)

    class GalleryItem:
        def __init__(self, name, display, images) :
            self.name = name
            self.display = display
            self.images = images
        
        
        def num_images(self):
            return len(self.images)
        
        def refresh_lock(self):
            if renpy.seen_image(self.images[0]) or self.display in persistent.sx_unlocked:
                self.is_locked = False
            else :
                self.is_locked = True


    def unlock_in_gallery(item) :
        unlock_img(item)
        item.refresh_lock()

    def change_gallery_ani_next(image_set, new_setnum):
        global last_ani_set
        
        if (image_set.name in animated_items) and gallery_show_animations:
            renpy.hide(animated_items[image_set.name][last_ani_set])
            new_setnum = new_setnum + 1
            renpy.show(animated_items[image_set.name][new_setnum])
            last_ani_set = new_setnum

    def change_gallery_ani_back(image_set, new_setnum):
        global last_ani_set
        
        if (image_set.name in animated_items) and gallery_show_animations:
            renpy.hide(animated_items[image_set.name][last_ani_set])
            new_setnum = new_setnum - 1
            renpy.show(animated_items[image_set.name][new_setnum])
            last_ani_set = new_setnum

    def init_gallery_ani(image_set):
        global last_ani_set
        
        if (image_set.name in animated_items) and gallery_show_animations:
            renpy.show(animated_items[image_set.name][0])

    def close_gallery_ani(image_set):
        global last_ani_set
        
        if (image_set.name in animated_items) and gallery_show_animations:
            renpy.hide(animated_items[image_set.name][last_ani_set])
            last_ani_set = 0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
