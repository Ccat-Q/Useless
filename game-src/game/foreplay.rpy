image fp_Hiro_heart = "images/UI/foreplay_minigame/foreplay_hiro_heart.png"
image fp_Hunter_heart = "images/UI/foreplay_minigame/foreplay_hunter_heart.png"
image fp_Keitaro_heart = "images/UI/foreplay_minigame/foreplay_keitaro_heart.png"
image fp_Natsumi_heart = "images/UI/foreplay_minigame/foreplay_natsumi_heart.png"
image fp_Taiga_heart = "images/UI/foreplay_minigame/foreplay_taiga_heart.png"
image fp_Yoichi_heart = "images/UI/foreplay_minigame/foreplay_yoichi_heart.png"

init python:

    import random


    char1 = ""
    char2 = ""
    foreplay_costume_char1 = ""
    foreplay_costume_char2 = ""
    foreplay_bg = ""


    foreplay_action = ""
    body_part_sp = ""
    body_part_p = ""
    action_taken = ""
    reaction_text = ""
    reaction_text_disp = ""
    char1_react = 'fp_' + char1 + " normal1"
    char2_react = 'fp_' + char1 + " normal1"
    char1_curr_emote = ""
    char2_curr_emote = ""


    stamina = 20
    score = 0
    character = ""
    char1_strip = False
    char2_strip = False
    foreplay_stage_char1 = 0 
    foreplay_stage_char2 = 0 


    foreplay_page_index = 0


    fpp = {}



    fpp["nipple_pinch"] = 3
    fpp["nipple_kiss"] = 3
    fpp["nipple_lick"] = 3
    fpp["nipple_rub"] = 3
    fpp["nipple_bite"] = 3

    fpp["neck_pinch"] = 3
    fpp["neck_kiss"] = 3
    fpp["neck_lick"] = 3
    fpp["neck_rub"] = 3
    fpp["neck_bite"] = 3

    fpp["abs_pinch"] = 3
    fpp["abs_kiss"] = 3
    fpp["abs_lick"] = 3
    fpp["abs_rub"] = 3
    fpp["abs_bite"] = 3

    fpp["crotch_pinch"] = 3
    fpp["crotch_kiss"] = 3
    fpp["crotch_lick"] = 3
    fpp["crotch_rub"] = 3
    fpp["crotch_bite"] = 3

    fpp["butt_pinch"] = 3
    fpp["butt_kiss"] = 3
    fpp["butt_lick"] = 3
    fpp["butt_rub"] = 3
    fpp["butt_bite"] = 3



    fpp["nipple_pinch2"] = 3
    fpp["nipple_kiss2"] = 3
    fpp["nipple_lick2"] = 3
    fpp["nipple_rub2"] = 3
    fpp["nipple_bite2"] = 3

    fpp["neck_pinch2"] = 3
    fpp["neck_kiss2"] = 3
    fpp["neck_lick2"] = 3
    fpp["neck_rub2"] = 3
    fpp["neck_bite2"] = 3

    fpp["abs_pinch2"] = 3
    fpp["abs_kiss2"] = 3
    fpp["abs_lick2"] = 3
    fpp["abs_rub2"] = 3
    fpp["abs_bite2"] = 3

    fpp["crotch_pinch2"] = 3
    fpp["crotch_kiss2"] = 3
    fpp["crotch_lick2"] = 3
    fpp["crotch_rub2"] = 3
    fpp["crotch_bite2"] = 3

    fpp["butt_pinch2"] = 3
    fpp["butt_kiss2"] = 3
    fpp["butt_lick2"] = 3
    fpp["butt_rub2"] = 3
    fpp["butt_bite2"] = 3


    fpp["action_order"] = ["pinch", "kiss", "lick", "rub", "bite"]


    def update_foreplay_react():
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["keitaro_pain"] = [["fp_keitaro pain1", "keitaro_v_pain1", "¡¡O-Ouch!!"],
                                   ["fp_keitaro pain3", "keitaro_v_pain3", "¡¡O-Ouch!!"],
                                   ["fp_keitaro shy3", "keitaro_v_surprised1b", "¡¡Nghnh!!"]]
            
            fpp["keitaro_hate"] = [["fp_keitaro angry1", "keitaro_v_annoyed1", "¡¡Oye!!"],
                                   ["fp_keitaro angry4", "keitaro_v_annoyed3c", "¡¡Ughh!!"],
                                   ["fp_keitaro pout1", "keitaro_v_hey2a", "¡¡Oye!!"]]
            
            fpp["keitaro_discomfort"] = [["fp_keitaro pout1", "keitaro_v_stopit5", "Uh, no..."],
                                   ["fp_keitaro sad2", "keitaro_v_worry2b", "¡Detente!"],
                                   ["fp_keitaro sad1", "keitaro_v_denial7b2", "Oh no..."]]
            
            fpp["keitaro_awkward"] = [["fp_keitaro awkward2", "keitaro_v_aah3", "Aah…"],
                                   ["fp_keitaro confused3", "keitaro_v_doubt2", "¿De verdad?"],
                                   ["fp_keitaro confused1", "keitaro_v_thinking3", "Ummm..."]]
            
            fpp["keitaro_tickle"] = [["fp_keitaro compassion2", "keitaro_v_laugh1", "¡Jajaja!"],
                                   ["fp_keitaro laugh2", "keitaro_v_laugh3", "¡Jajaja!"],
                                   ["fp_keitaro grin1", "keitaro_v_laugh4", "¡¡Jejeje!!"]]
            
            fpp["keitaro_romantic"] = [["fp_keitaro normal2", "keitaro_vsxh9_line2a2a", "Te deseo.", "blush"],
                                   ["fp_keitaro compassion1", "keitaro_vsxn6_line1b2a", "O-oh!", "blush"],
                                   ["fp_keitaro relief3", "keitaro_vsxu3_line11", "E-Eso se sintió muy bien.", "blush"]]
            
            fpp["keitaro_pleasure"] = [["fp_keitaro relief4", "keitaro_v_satisfied4", "¡A-ahh!", "blush"],
                                   ["fp_keitaro sad5", "keitaro_vsxh2_line9b", "¡J-Jaah!", "blush"],
                                   ["fp_keitaro sigh1", "keitaro_vsxh2_line15b", "Uwaahh… ¡A-ahh!", "blush"]]
            
            fpp["keitaro_sexual"] = [["fp_keitaro sad5", "keitaro_vsxh2_line5a", "¡A-ahh!", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_v_sigh4", "¡J-Jaah!", "blush"],
                                   ["fp_keitaro sad4", "keitaro_vsxn1_line15a", "A-Ahh...", "blush"]]
            
            fpp["keitaro_favorite"] = [["fp_keitaro sigh3", "keitaro_vsxh1_line3a", "Uh-Uhh...", "blush"],
                                   ["fp_keitaro relief1", "keitaro_v_amazed3a", "Woww...", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_vsxh7_line7a", "Oh-Ohh...", "blush"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["keitaro_pain"] = [["fp_keitaro pain1", "keitaro_v_pain1", "A-Ai!!"],
                                   ["fp_keitaro pain3", "keitaro_v_pain3", "A-Ai!!"],
                                   ["fp_keitaro shy3", "keitaro_v_surprised1b", "Hghnh!!"]]
            
            fpp["keitaro_hate"] = [["fp_keitaro angry1", "keitaro_v_annoyed1", "Eiiii!!"],
                                   ["fp_keitaro angry4", "keitaro_v_annoyed3c", "Ughh!!"],
                                   ["fp_keitaro pout1", "keitaro_v_hey2a", "Ei!!"]]
            
            fpp["keitaro_discomfort"] = [["fp_keitaro pout1", "keitaro_v_stopit5", "Uh, não..."],
                                   ["fp_keitaro sad2", "keitaro_v_worry2b", "Para!"],
                                   ["fp_keitaro sad1", "keitaro_v_denial7b2", "Ah não..."]]
            
            fpp["keitaro_awkward"] = [["fp_keitaro awkward2", "keitaro_v_aah3", "Aah..."],
                                   ["fp_keitaro confused3", "keitaro_v_doubt2", "Sério?"],
                                   ["fp_keitaro confused1", "keitaro_v_thinking3", "Uhhh..."]]
            
            fpp["keitaro_tickle"] = [["fp_keitaro compassion2", "keitaro_v_laugh1", "Hahaha!"],
                                   ["fp_keitaro laugh2", "keitaro_v_laugh3", "Hahaha!"],
                                   ["fp_keitaro grin1", "keitaro_v_laugh4", "Hehehe!!"]]
            
            fpp["keitaro_romantic"] = [["fp_keitaro normal2", "keitaro_vsxh9_line2a2a", "Eu quero você.", "blush"],
                                   ["fp_keitaro compassion1", "keitaro_vsxn6_line1b2a", "O-Oh!", "blush"],
                                   ["fp_keitaro relief3", "keitaro_vsxu3_line11", "I-Isso é tão bom.", "blush"]]
            
            fpp["keitaro_pleasure"] = [["fp_keitaro relief4", "keitaro_v_satisfied4", "A-ahh!", "blush"],
                                   ["fp_keitaro sad5", "keitaro_vsxh2_line9b", "H-Haah!", "blush"],
                                   ["fp_keitaro sigh1", "keitaro_vsxh2_line15b", "Uwaahh...A-ahh!", "blush"]]
            
            fpp["keitaro_sexual"] = [["fp_keitaro sad5", "keitaro_vsxh2_line5a", "A-ahh!", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_v_sigh4", "H-Haah!", "blush"],
                                   ["fp_keitaro sad4", "keitaro_vsxn1_line15a", "A-Ahh...", "blush"]]
            
            fpp["keitaro_favorite"] = [["fp_keitaro sigh3", "keitaro_vsxh1_line3a", "Uh-Uhh...", "blush"],
                                   ["fp_keitaro relief1", "keitaro_v_amazed3a", "Uauu...", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_vsxh7_line7a", "Oh-Ohh...", "blush"]]
        else:
            fpp["keitaro_pain"] = [["fp_keitaro pain1", "keitaro_v_pain1", "O-Oww!!"],
                                   ["fp_keitaro pain3", "keitaro_v_pain3", "O-Oww!!"],
                                   ["fp_keitaro shy3", "keitaro_v_surprised1b", "Hghnh!!"]]
            
            fpp["keitaro_hate"] = [["fp_keitaro angry1", "keitaro_v_annoyed1", "Heyyy!!"],
                                   ["fp_keitaro angry4", "keitaro_v_annoyed3c", "Ughh!!"],
                                   ["fp_keitaro pout1", "keitaro_v_hey2a", "Hey!!"]]
            
            fpp["keitaro_discomfort"] = [["fp_keitaro pout1", "keitaro_v_stopit5", "Uh, no..."],
                                   ["fp_keitaro sad2", "keitaro_v_worry2b", "Stop it!"],
                                   ["fp_keitaro sad1", "keitaro_v_denial7b2", "Oh no..."]]
            
            fpp["keitaro_awkward"] = [["fp_keitaro awkward2", "keitaro_v_aah3", "Aah..."],
                                   ["fp_keitaro confused3", "keitaro_v_doubt2", "Really?"],
                                   ["fp_keitaro confused1", "keitaro_v_thinking3", "Ummm..."]]
            
            fpp["keitaro_tickle"] = [["fp_keitaro compassion2", "keitaro_v_laugh1", "Hahaha!"],
                                   ["fp_keitaro laugh2", "keitaro_v_laugh3", "Hahaha!"],
                                   ["fp_keitaro grin1", "keitaro_v_laugh4", "Hehehe!!"]]
            
            fpp["keitaro_romantic"] = [["fp_keitaro normal2", "keitaro_vsxh9_line2a2a", "I want you.", "blush"],
                                   ["fp_keitaro compassion1", "keitaro_vsxn6_line1b2a", "O-oh!", "blush"],
                                   ["fp_keitaro relief3", "keitaro_vsxu3_line11", "T-that felt so good.", "blush"]]
            
            fpp["keitaro_pleasure"] = [["fp_keitaro relief4", "keitaro_v_satisfied4", "A-ahh!", "blush"],
                                   ["fp_keitaro sad5", "keitaro_vsxh2_line9b", "H-Haah!", "blush"],
                                   ["fp_keitaro sigh1", "keitaro_vsxh2_line15b", "Uwaahh...A-ahh!", "blush"]]
            
            fpp["keitaro_sexual"] = [["fp_keitaro sad5", "keitaro_vsxh2_line5a", "A-ahh!", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_v_sigh4", "H-Haah!", "blush"],
                                   ["fp_keitaro sad4", "keitaro_vsxn1_line15a", "A-Ahh...", "blush"]]
            
            fpp["keitaro_favorite"] = [["fp_keitaro sigh3", "keitaro_vsxh1_line3a", "Uh-Uhh...", "blush"],
                                   ["fp_keitaro relief1", "keitaro_v_amazed3a", "Woww...", "blush"],
                                   ["fp_keitaro sigh2", "keitaro_vsxh7_line7a", "Oh-Ohh...", "blush"]]
        
        
        fpp["Keitaro_nipple_pinch_react"] = "keitaro_sexual"
        fpp["Keitaro_nipple_kiss_react"] = "keitaro_romantic"
        fpp["Keitaro_nipple_lick_react"] = "keitaro_pleasure"
        fpp["Keitaro_nipple_rub_react"] = "keitaro_pleasure"
        fpp["Keitaro_nipple_bite_react"] = "keitaro_pain"
        
        fpp["Keitaro_neck_pinch_react"] = "keitaro_pain"
        fpp["Keitaro_neck_kiss_react"] = "keitaro_romantic"
        fpp["Keitaro_neck_lick_react"] = "keitaro_sexual"
        fpp["Keitaro_neck_rub_react"] = "keitaro_awkward"
        fpp["Keitaro_neck_bite_react"] = "keitaro_pain"
        
        fpp["Keitaro_abs_pinch_react"] = "keitaro_pain"
        fpp["Keitaro_abs_kiss_react"] = "keitaro_awkward"
        fpp["Keitaro_abs_lick_react"] = "keitaro_tickle"
        fpp["Keitaro_abs_rub_react"] = "keitaro_tickle"
        fpp["Keitaro_abs_bite_react"] = "keitaro_pain"
        
        fpp["Keitaro_crotch_pinch_react"] = "keitaro_pain"
        fpp["Keitaro_crotch_kiss_react"] = "keitaro_romantic"
        fpp["Keitaro_crotch_lick_react"] = "keitaro_favorite"
        fpp["Keitaro_crotch_rub_react"] = "keitaro_sexual"
        fpp["Keitaro_crotch_bite_react"] = "keitaro_pain"
        
        fpp["Keitaro_butt_pinch_react"] = "keitaro_pleasure"
        fpp["Keitaro_butt_kiss_react"] = "keitaro_awkward"
        fpp["Keitaro_butt_lick_react"] = "keitaro_sexual"
        fpp["Keitaro_butt_rub_react"] = "keitaro_pleasure"
        fpp["Keitaro_butt_bite_react"] = "keitaro_pain"
        
        
        fpp["Keitaro_nipple_scores"] = [6, 3, 3, 3, -9]
        fpp["Keitaro_neck_scores"] = [-9, 3, 6, -3, -9]
        fpp["Keitaro_abs_scores"] = [-9, -6, 3, -3, -9]
        fpp["Keitaro_crotch_scores"] = [-9, 3, 9, 6, -9]
        fpp["Keitaro_butt_scores"] = [3, -3, 6, 3, -9]
        
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["hiro_pain"] = [["fp_hiro pain3", "hiro_v_pain2", "O-Ouch..."],
                                   ["fp_hiro cheer1", "hiro_v_pain1", "Ouch..."],
                                   ["fp_hiro pain2", "hiro_v_pain5a2", "¡Oye! Eso duele…"]]
            
            fpp["hiro_hate"] = [["fp_hiro pout1", "hiro_v_hey1", "Oye…"],
                                   ["fp_hiro angry4", "hiro_v_ugh2", "Ugh..."],
                                   ["fp_hiro tired2", "hiro_v_angry4d2", "H-Ahh..."]]
            
            fpp["hiro_discomfort"] = [["fp_hiro serious3", "hiro_v_denial5a", "Hmm… no lo sé…"],
                                   ["fp_hiro sad3", "hiro_v_disagree4a", "Umm… no, gracias…"],
                                   ["fp_hiro sigh2", "hiro_v_hngh1c", "Ngh…"]]
            
            fpp["hiro_awkward"] = [["fp_hiro confused2", "hiro_v_unimpressed2", "Uhh..."],
                                   ["fp_hiro confused3", "hiro_v_unsure4a", "¿En serio?"],
                                   ["fp_hiro shy3", "hiro_v_thinking1b2", "¿I-Intenta otra cosa…?"]]
            
            fpp["hiro_tickle"] = [["fp_hiro laugh2", "hiro_v_laugh1", "¡Jaja!"],
                                   ["fp_hiro laugh1", "hiro_v_laugh2", "¡Jajaja!"],
                                   ["fp_hiro relief2", "hiro_v_laugh4a", "Jaja… hace cosquillas…"]]
            
            fpp["hiro_romantic"] = [["fp_hiro compassion1", "hiro_vsxh5_line1d", "Keitaro..."],
                                   ["fp_hiro relief1", "hiro_v_happy4a", "Se siente muy bien…"],
                                   ["fp_hiro tired3", "hiro_v_keitaro14", "Keitaro...", "blush"]]
            
            fpp["hiro_pleasure"] = [["fp_hiro sigh1", "hiro_v_sigh1", "Ahh...", "blush"],
                                   ["fp_hiro craving1", "hiro_v_mmm2", "Mmm...", "blush"],
                                   ["fp_hiro shy1", "hiro_v_agree4d", "Sí…", "blush"]]
            
            fpp["hiro_sexual"] = [["fp_hiro sigh3", "hiro_vsxh4_line6b", "A-Ahh… Keitaro…", "blush"],
                                   ["fp_hiro tired1", "hiro_vsxh4_line9a", "A-Ahh…", "blush"],
                                   ["fp_hiro sad2", "hiro_vsxh11_line1b", "K-Keitaro...", "blush"]]
            
            fpp["hiro_favorite"] = [["fp_hiro hungry1", "hiro_vsxh9_line2b15c", "Jahh…", "blush"],
                                   ["fp_hiro relief1", "hiro_v_awesome3", "¡Increíble!", "blush"],
                                   ["fp_hiro playful2", "hiro_vsxh7_line9e", "Así es, Keitaro. No te contengas.", "blush"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["hiro_pain"] = [["fp_hiro pain3", "hiro_v_pain2", "O-Ouch..."],
                                   ["fp_hiro cheer1", "hiro_v_pain1", "Ouch..."],
                                   ["fp_hiro pain2", "hiro_v_pain5a2", "Ei! Isso dói..."]]
            
            fpp["hiro_hate"] = [["fp_hiro pout1", "hiro_v_hey1", "Ei..."],
                                   ["fp_hiro angry4", "hiro_v_ugh2", "Ugh..."],
                                   ["fp_hiro tired2", "hiro_v_angry4d2", "H-Ahh..."]]
            
            fpp["hiro_discomfort"] = [["fp_hiro serious3", "hiro_v_denial5a", "Hmm... eu não sei..."],
                                   ["fp_hiro sad3", "hiro_v_disagree4a", "Uhh.. não obrigado.."],
                                   ["fp_hiro sigh2", "hiro_v_hngh1c", "Hngh..."]]
            
            fpp["hiro_awkward"] = [["fp_hiro confused2", "hiro_v_unimpressed2", "Uhh..."],
                                   ["fp_hiro confused3", "hiro_v_unsure4a", "Sério?"],
                                   ["fp_hiro shy3", "hiro_v_thinking1b2", "T-Tente outra coisa..?"]]
            
            fpp["hiro_tickle"] = [["fp_hiro laugh2", "hiro_v_laugh1", "Haha!"],
                                   ["fp_hiro laugh1", "hiro_v_laugh2", "Hahaha!"],
                                   ["fp_hiro relief2", "hiro_v_laugh4a", "Haha... Faz cócegas..."]]
            
            fpp["hiro_romantic"] = [["fp_hiro compassion1", "hiro_vsxh5_line1d", "Keitaro..."],
                                   ["fp_hiro relief1", "hiro_v_happy4a", "Isso é tão bom.."],
                                   ["fp_hiro tired3", "hiro_v_keitaro14", "Keitaro...", "blush"]]
            
            fpp["hiro_pleasure"] = [["fp_hiro sigh1", "hiro_v_sigh1", "Ahh...", "blush"],
                                   ["fp_hiro craving1", "hiro_v_mmm2", "Mmm...", "blush"],
                                   ["fp_hiro shy1", "hiro_v_agree4d", "Isso...", "blush"]]
            
            fpp["hiro_sexual"] = [["fp_hiro sigh3", "hiro_vsxh4_line6b", "H-Ahh...Keitaro...", "blush"],
                                   ["fp_hiro tired1", "hiro_vsxh4_line9a", "H-Ahh...", "blush"],
                                   ["fp_hiro sad2", "hiro_vsxh11_line1b", "K-Keitaro...", "blush"]]
            
            fpp["hiro_favorite"] = [["fp_hiro hungry1", "hiro_vsxh9_line2b15c", "Hahh...", "blush"],
                                   ["fp_hiro relief1", "hiro_v_awesome3", "Incrível!", "blush"],
                                   ["fp_hiro playful2", "hiro_vsxh7_line9e", "É isso mesmo, Keitaro. Não se segure.", "blush"]]
        else:
            fpp["hiro_pain"] = [["fp_hiro pain3", "hiro_v_pain2", "O-Ouch..."],
                                   ["fp_hiro cheer1", "hiro_v_pain1", "Ouch..."],
                                   ["fp_hiro pain2", "hiro_v_pain5a2", "Hey! That hurts..."]]
            
            fpp["hiro_hate"] = [["fp_hiro pout1", "hiro_v_hey1", "Hey..."],
                                   ["fp_hiro angry4", "hiro_v_ugh2", "Ugh..."],
                                   ["fp_hiro tired2", "hiro_v_angry4d2", "H-Ahh..."]]
            
            fpp["hiro_discomfort"] = [["fp_hiro serious3", "hiro_v_denial5a", "Hmm...I don't know..."],
                                   ["fp_hiro sad3", "hiro_v_disagree4a", "Umm...no thanks..."],
                                   ["fp_hiro sigh2", "hiro_v_hngh1c", "Hngh..."]]
            
            fpp["hiro_awkward"] = [["fp_hiro confused2", "hiro_v_unimpressed2", "Uhh..."],
                                   ["fp_hiro confused3", "hiro_v_unsure4a", "Seriously?"],
                                   ["fp_hiro shy3", "hiro_v_thinking1b2", "T-Try something else..?"]]
            
            fpp["hiro_tickle"] = [["fp_hiro laugh2", "hiro_v_laugh1", "Haha!"],
                                   ["fp_hiro laugh1", "hiro_v_laugh2", "Hahaha!"],
                                   ["fp_hiro relief2", "hiro_v_laugh4a", "Haha...that tickles..."]]
            
            fpp["hiro_romantic"] = [["fp_hiro compassion1", "hiro_vsxh5_line1d", "Keitaro..."],
                                   ["fp_hiro relief1", "hiro_v_happy4a", "That feels so nice..."],
                                   ["fp_hiro tired3", "hiro_v_keitaro14", "Keitaro...", "blush"]]
            
            fpp["hiro_pleasure"] = [["fp_hiro sigh1", "hiro_v_sigh1", "Ahh...", "blush"],
                                   ["fp_hiro craving1", "hiro_v_mmm2", "Mmm...", "blush"],
                                   ["fp_hiro shy1", "hiro_v_agree4d", "Yea...", "blush"]]
            
            fpp["hiro_sexual"] = [["fp_hiro sigh3", "hiro_vsxh4_line6b", "H-Ahh...Keitaro...", "blush"],
                                   ["fp_hiro tired1", "hiro_vsxh4_line9a", "H-Ahh...", "blush"],
                                   ["fp_hiro sad2", "hiro_vsxh11_line1b", "K-Keitaro...", "blush"]]
            
            fpp["hiro_favorite"] = [["fp_hiro hungry1", "hiro_vsxh9_line2b15c", "Hahh...", "blush"],
                                   ["fp_hiro relief1", "hiro_v_awesome3", "Awesome!", "blush"],
                                   ["fp_hiro playful2", "hiro_vsxh7_line9e", "That's right, Keitaro. Don't hold back.", "blush"]]
        
        fpp["Hiro_nipple_pinch_react"] = "hiro_pleasure"
        fpp["Hiro_nipple_kiss_react"] = "hiro_romantic"
        fpp["Hiro_nipple_lick_react"] = "hiro_pleasure"
        fpp["Hiro_nipple_rub_react"] = "hiro_pleasure"
        fpp["Hiro_nipple_bite_react"] = "hiro_pleasure"
        
        fpp["Hiro_neck_pinch_react"] = "hiro_discomfort"
        fpp["Hiro_neck_kiss_react"] = "hiro_favorite"
        fpp["Hiro_neck_lick_react"] = "hiro_sexual"
        fpp["Hiro_neck_rub_react"] = "hiro_awkward"
        fpp["Hiro_neck_bite_react"] = "hiro_pleasure"
        
        fpp["Hiro_abs_pinch_react"] = "hiro_discomfort"
        fpp["Hiro_abs_kiss_react"] = "hiro_tickle"
        fpp["Hiro_abs_lick_react"] = "hiro_pleasure"
        fpp["Hiro_abs_rub_react"] = "hiro_tickle"
        fpp["Hiro_abs_bite_react"] = "hiro_pain"
        
        fpp["Hiro_crotch_pinch_react"] = "hiro_pain"
        fpp["Hiro_crotch_kiss_react"] = "hiro_tickle"
        fpp["Hiro_crotch_lick_react"] = "hiro_sexual"
        fpp["Hiro_crotch_rub_react"] = "hiro_pleasure"
        fpp["Hiro_crotch_bite_react"] = "hiro_pain"
        
        fpp["Hiro_butt_pinch_react"] = "hiro_discomfort"
        fpp["Hiro_butt_kiss_react"] = "hiro_pleasure"
        fpp["Hiro_butt_lick_react"] = "hiro_sexual"
        fpp["Hiro_butt_rub_react"] = "hiro_pleasure"
        fpp["Hiro_butt_bite_react"] = "hiro_pain"
        
        
        fpp["Hiro_nipple_scores"] = [3, 6, 3, 3, 3]
        fpp["Hiro_neck_scores"] = [-6, 9, 6, -3, 3]
        fpp["Hiro_abs_scores"] = [-6, 3, 3, -3, -9]
        fpp["Hiro_crotch_scores"] = [-9, 3, 6, 3, -9]
        fpp["Hiro_butt_scores"] = [-6, 3, 6, 3, -9]
        
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["hunter_pain"] = [["fp_hunter pain2", "hunter_v_pain1", "Ouch…"],
                                   ["fp_hunter pain2", "hunter_v_pain4", "¡Ouch!"],
                                   ["fp_hunter pain1", "hunter_v_pain6", "¡Ouch!"]]
            
            fpp["hunter_hate"] = [["fp_hunter angry4", "hunter_v_annoyed3", "No hagas eso."],
                                   ["fp_hunter compassion1", "hunter_v_disagree2", "No..."],
                                   ["fp_hunter angry1", "hunter_v_question3c1", "¿Q-Qué?"]]
            
            fpp["hunter_discomfort"] = [["fp_hunter confused2", "hunter_v_err1a1", "U-Uhh..."],
                                        ["fp_hunter confused3", "hunter_v_err1b2", "Uhh..."],
                                        ["fp_hunter confused1", "hunter_v_err1b4", "Ehh..."]]
            
            fpp["hunter_awkward"] = [["fp_hunter sad3", "hunter_v_doubt2", "Umm..."],
                                        ["fp_hunter sad2", "hunter_v_unsure2", "No lo sé…"],
                                        ["fp_hunter normal2", "hunter_v_confused3", "¿Eh?"]]
            
            fpp["hunter_tickle"] = [["fp_hunter smile1", "hunter_v_laugh2", "Jajaja…"],
                                        ["fp_hunter laugh1", "hunter_v_laugh3", "Jaja…", "blush"],
                                        ["fp_hunter laugh2", "hunter_v_laugh4", "Jaja…", "blush"]]
            
            fpp["hunter_romantic"] = [["fp_hunter compassion2", "hunter_vsxu4_line9b", "Ahh...", "blush"],
                                        ["fp_hunter compassion1", "hunter_vsxu4_line1c", "Keitaro...", "blush"],
                                        ["fp_hunter relief4", "hunter_v_relief4b3", "Ahh… ngh…"]]
            
            fpp["hunter_pleasure"] = [["fp_hunter sigh1", "hunter_v_sigh3", "A-ahh...", "blush"],
                                        ["fp_hunter relief2", "hunter_v_agree4d2", "Sí…", "blush"],
                                        ["fp_hunter sigh2", "hunter_v_sigh5a2", "Ahh...", "blush"]]
            
            fpp["hunter_sexual"] = [["fp_hunter shy5", "hunter_v_mnn1a3", "Mnn...mnnn...", "blush"],
                                        ["fp_hunter sad6", "hunter_vsxu1_line2a", "Ah...Keitaro...", "blush"],
                                        ["fp_hunter shy4", "hunter_v_sigh5a3", "Ahh...", "blush"]]
            
            fpp["hunter_favorite"] = [["fp_hunter sigh2", "hunter_vsxu3_line10a", "Ahh...ahh..", "blush"],
                                        ["fp_hunter shy4", "hunter_vsxu3_line6d", "Ah, ah...Keitaro", "blush"],
                                        ["fp_hunter sigh3", "hunter_vsxu0_line11b", "Mmm...mnn", "blush"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["hunter_pain"] = [["fp_hunter pain2", "hunter_v_pain1", "Aii..."],
                                   ["fp_hunter pain2", "hunter_v_pain4", "Ai!"],
                                   ["fp_hunter pain1", "hunter_v_pain6", "Ai!"]]
            
            fpp["hunter_hate"] = [["fp_hunter angry4", "hunter_v_annoyed3", "Poderia parar?"],
                                   ["fp_hunter compassion1", "hunter_v_disagree2", "Não..."],
                                   ["fp_hunter angry1", "hunter_v_question3c1", "O-O quê?"]]
            
            fpp["hunter_discomfort"] = [["fp_hunter confused2", "hunter_v_err1a1", "U-Uhh..."],
                                        ["fp_hunter confused3", "hunter_v_err1b2", "Uhh..."],
                                        ["fp_hunter confused1", "hunter_v_err1b4", "Ehh..."]]
            
            fpp["hunter_awkward"] = [["fp_hunter sad3", "hunter_v_doubt2", "Uhh..."],
                                        ["fp_hunter sad2", "hunter_v_unsure2", "Eu não sei..."],
                                        ["fp_hunter normal2", "hunter_v_confused3", "Hã?"]]
            
            fpp["hunter_tickle"] = [["fp_hunter smile1", "hunter_v_laugh2", "Hahaha..."],
                                        ["fp_hunter laugh1", "hunter_v_laugh3", "Haha...", "blush"],
                                        ["fp_hunter laugh2", "hunter_v_laugh4", "Haha...", "blush"]]
            
            fpp["hunter_romantic"] = [["fp_hunter compassion2", "hunter_vsxu4_line9b", "Ahh...", "blush"],
                                        ["fp_hunter compassion1", "hunter_vsxu4_line1c", "Keitaro...", "blush"],
                                        ["fp_hunter relief4", "hunter_v_relief4b3", "Ahh...hngh..."]]
            
            fpp["hunter_pleasure"] = [["fp_hunter sigh1", "hunter_v_sigh3", "A-ahh...", "blush"],
                                        ["fp_hunter relief2", "hunter_v_agree4d2", "Isso...", "blush"],
                                        ["fp_hunter sigh2", "hunter_v_sigh5a2", "Ahh...", "blush"]]
            
            fpp["hunter_sexual"] = [["fp_hunter shy5", "hunter_v_mnn1a3", "Mnn...mnnn...", "blush"],
                                        ["fp_hunter sad6", "hunter_vsxu1_line2a", "Ah...Keitaro...", "blush"],
                                        ["fp_hunter shy4", "hunter_v_sigh5a3", "Ahh...", "blush"]]
            
            fpp["hunter_favorite"] = [["fp_hunter sigh2", "hunter_vsxu3_line10a", "Ahh...ahh..", "blush"],
                                        ["fp_hunter shy4", "hunter_vsxu3_line6d", "Ah, ah...Keitaro", "blush"],
                                        ["fp_hunter sigh3", "hunter_vsxu0_line11b", "Mmm...mnn", "blush"]]
        else:
            fpp["hunter_pain"] = [["fp_hunter pain2", "hunter_v_pain1", "Oww..."],
                                   ["fp_hunter pain2", "hunter_v_pain4", "Ow!"],
                                   ["fp_hunter pain1", "hunter_v_pain6", "Ow!"]]
            
            fpp["hunter_hate"] = [["fp_hunter angry4", "hunter_v_annoyed3", "Can you stop that?"],
                                   ["fp_hunter compassion1", "hunter_v_disagree2", "No..."],
                                   ["fp_hunter angry1", "hunter_v_question3c1", "W-What?"]]
            
            fpp["hunter_discomfort"] = [["fp_hunter confused2", "hunter_v_err1a1", "U-Uhh..."],
                                        ["fp_hunter confused3", "hunter_v_err1b2", "Uhh..."],
                                        ["fp_hunter confused1", "hunter_v_err1b4", "Ehh..."]]
            
            fpp["hunter_awkward"] = [["fp_hunter sad3", "hunter_v_doubt2", "Umm..."],
                                        ["fp_hunter sad2", "hunter_v_unsure2", "I don't know..."],
                                        ["fp_hunter normal2", "hunter_v_confused3", "Huh?"]]
            
            fpp["hunter_tickle"] = [["fp_hunter smile1", "hunter_v_laugh2", "Hahaha..."],
                                        ["fp_hunter laugh1", "hunter_v_laugh3", "Haha...", "blush"],
                                        ["fp_hunter laugh2", "hunter_v_laugh4", "Haha...", "blush"]]
            
            fpp["hunter_romantic"] = [["fp_hunter compassion2", "hunter_vsxu4_line9b", "Ahh...", "blush"],
                                        ["fp_hunter compassion1", "hunter_vsxu4_line1c", "Keitaro...", "blush"],
                                        ["fp_hunter relief4", "hunter_v_relief4b3", "Ahh...hngh..."]]
            
            fpp["hunter_pleasure"] = [["fp_hunter sigh1", "hunter_v_sigh3", "A-ahh...", "blush"],
                                        ["fp_hunter relief2", "hunter_v_agree4d2", "Yeah...", "blush"],
                                        ["fp_hunter sigh2", "hunter_v_sigh5a2", "Ahh...", "blush"]]
            
            fpp["hunter_sexual"] = [["fp_hunter shy5", "hunter_v_mnn1a3", "Mnn...mnnn...", "blush"],
                                        ["fp_hunter sad6", "hunter_vsxu1_line2a", "Ah...Keitaro...", "blush"],
                                        ["fp_hunter shy4", "hunter_v_sigh5a3", "Ahh...", "blush"]]
            
            fpp["hunter_favorite"] = [["fp_hunter sigh2", "hunter_vsxu3_line10a", "Ahh...ahh..", "blush"],
                                        ["fp_hunter shy4", "hunter_vsxu3_line6d", "Ah, ah...Keitaro", "blush"],
                                        ["fp_hunter sigh3", "hunter_vsxu0_line11b", "Mmm...mnn", "blush"]]
        
        fpp["Hunter_nipple_pinch_react"] = "hunter_discomfort"
        fpp["Hunter_nipple_kiss_react"] = "hunter_pleasure"
        fpp["Hunter_nipple_lick_react"] = "hunter_sexual"
        fpp["Hunter_nipple_rub_react"] = "hunter_pleasure"
        fpp["Hunter_nipple_bite_react"] = "hunter_pain"
        
        fpp["Hunter_neck_pinch_react"] = "hunter_pain"
        fpp["Hunter_neck_kiss_react"] = "hunter_tickle"
        fpp["Hunter_neck_lick_react"] = "hunter_tickle"
        fpp["Hunter_neck_rub_react"] = "hunter_tickle"
        fpp["Hunter_neck_bite_react"] = "hunter_pain"
        
        fpp["Hunter_abs_pinch_react"] = "hunter_pain"
        fpp["Hunter_abs_kiss_react"] = "hunter_awkward"
        fpp["Hunter_abs_lick_react"] = "hunter_discomfort"
        fpp["Hunter_abs_rub_react"] = "hunter_tickle"
        fpp["Hunter_abs_bite_react"] = "hunter_pain"
        
        fpp["Hunter_crotch_pinch_react"] = "hunter_pain"
        fpp["Hunter_crotch_kiss_react"] = "hunter_pleasure"
        fpp["Hunter_crotch_lick_react"] = "hunter_sexual"
        fpp["Hunter_crotch_rub_react"] = "hunter_pleasure"
        fpp["Hunter_crotch_bite_react"] = "hunter_pain"
        
        fpp["Hunter_butt_pinch_react"] = "hunter_sexual"
        fpp["Hunter_butt_kiss_react"] = "hunter_romantic"
        fpp["Hunter_butt_lick_react"] = "hunter_favorite"
        fpp["Hunter_butt_rub_react"] = "hunter_sexual"
        fpp["Hunter_butt_bite_react"] = "hunter_pleasure"
        
        
        fpp["Hunter_nipple_scores"] = [-6, 3, 6, 3, -9]
        fpp["Hunter_neck_scores"] = [-9, 3, 3, 3, -9]
        fpp["Hunter_abs_scores"] = [-9, -3, -6, 3, -9]
        fpp["Hunter_crotch_scores"] = [-9, 3, 6, 3, -9]
        fpp["Hunter_butt_scores"] = [6, 3, 9, 6, 3]
        
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["yoichi_pain"] = [["fp_yoichi angry4", "yoichi_v_pain2", "Argh..."],
                                        ["fp_yoichi angry5", "yoichi_v_pain4", "Gah..."],
                                        ["fp_yoichi annoyed2", "yoichi_v_surprised2", "Ugh..."]]
            
            fpp["yoichi_hate"] = [["fp_yoichi annoyed3", "yoichi_v_disagree3", "Nop."],
                                        ["fp_yoichi annoyed1", "yoichi_v_hey1", "¡Oye!"],
                                        ["fp_yoichi panic3", "yoichi_v_surprised2d", "Uhh..."]]
            
            fpp["yoichi_discomfort"] = [["fp_yoichi awkward2", "yoichi_v_pain8", "Tch..."],
                                        ["fp_yoichi shy4", "yoichi_v_confused2a", "Eso fue raro…"],
                                        ["fp_yoichi tired3", "yoichi_v_annoyed5a2", "Ugh..."]]
            
            fpp["yoichi_awkward"] = [["fp_yoichi annoyed4", "yoichi_v_doubt1", "¿Qué demo…?"],
                                        ["fp_yoichi annoyed3", "yoichi_v_lame1", "¡Patético!"],
                                        ["fp_yoichi annoyed6", "yoichi_v_confused3a1", "¿Qué estás haciendo…?"]]
            
            fpp["yoichi_tickle"] = [["fp_yoichi laugh1", "yoichi_v_hah2", "¡Ja!"],
                                        ["fp_yoichi laugh2", "yoichi_v_happy1", "¡Jajaja!"],
                                        ["fp_yoichi relief2", "yoichi_v_happy2", "Jajaja…"]]
            
            fpp["yoichi_romantic"] = [["fp_yoichi playful3", "yoichi_vsxy2_line11a", "Jaja, buen chico…"],
                                        ["fp_yoichi playful1", "yoichi_v_romantic1a1", "Sí, sigue así…"],
                                        ["fp_yoichi grin1", "yoichi_v_romantic2a1", "Je, eso fue sexy"]]
            
            fpp["yoichi_pleasure"] = [["fp_yoichi sigh1", "yoichi_vsxy4_line1d", "Ahh...", "blush"],
                                        ["fp_yoichi grin2", "yoichi_vsxy2_line19a", "Jaja… ehh…", "blush"],
                                        ["fp_yoichi confident3", "yoichi_v_agree6a3", "Nada mal…", "blush"]]
            
            fpp["yoichi_sexual"] = [["fp_yoichi laugh1", "yoichi_vsxy2_line17a", "Sí… jaja…", "blush"],
                                        ["fp_yoichi playful1", "yoichi_vsxy1_line17d", "Sí… mierda, sí… se siente bien.", "blush"],
                                        ["fp_yoichi relief4", "yoichi_v_sexual1a1", "Sí… justo así…", "blush"]]
            
            fpp["yoichi_favorite"] = [["fp_yoichi sigh2", "yoichi_v_sexual2a1", "Sí… así me gusta…", "blush"],
                                        ["fp_yoichi laugh3", "yoichi_vsxy3_line4b", "¡Joder, sí!", "blush"],
                                        ["fp_yoichi relief4", "yoichi_vsxy1_line10d", "Oh sí… así…", "blush"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["yoichi_pain"] = [["fp_yoichi angry4", "yoichi_v_pain2", "Argh..."],
                                        ["fp_yoichi angry5", "yoichi_v_pain4", "Gah..."],
                                        ["fp_yoichi annoyed2", "yoichi_v_surprised2", "Ugh..."]]
            
            fpp["yoichi_hate"] = [["fp_yoichi annoyed3", "yoichi_v_disagree3", "Não."],
                                        ["fp_yoichi annoyed1", "yoichi_v_hey1", "Ei!"],
                                        ["fp_yoichi panic3", "yoichi_v_surprised2d", "Uhh..."]]
            
            fpp["yoichi_discomfort"] = [["fp_yoichi awkward2", "yoichi_v_pain8", "Tsk..."],
                                        ["fp_yoichi shy4", "yoichi_v_confused2a", "Isso é estranho..."],
                                        ["fp_yoichi tired3", "yoichi_v_annoyed5a2", "Ugh..."]]
            
            fpp["yoichi_awkward"] = [["fp_yoichi annoyed4", "yoichi_v_doubt1", "Mas o que-"],
                                        ["fp_yoichi annoyed3", "yoichi_v_lame1", "Chato!"],
                                        ["fp_yoichi annoyed6", "yoichi_v_confused3a1", "O que você tá fazendo...?"]]
            
            fpp["yoichi_tickle"] = [["fp_yoichi laugh1", "yoichi_v_hah2", "Hah!"],
                                        ["fp_yoichi laugh2", "yoichi_v_happy1", "Hahaha!"],
                                        ["fp_yoichi relief2", "yoichi_v_happy2", "Hahaha..."]]
            
            fpp["yoichi_romantic"] = [["fp_yoichi playful3", "yoichi_vsxy2_line11a", "Haha, bom garoto..."],
                                        ["fp_yoichi playful1", "yoichi_v_romantic1a1", "Isso, continua assim..."],
                                        ["fp_yoichi grin1", "yoichi_v_romantic2a1", "Heh, isso é bem gostoso..."]]
            
            fpp["yoichi_pleasure"] = [["fp_yoichi sigh1", "yoichi_vsxy4_line1d", "Ahh...", "blush"],
                                        ["fp_yoichi grin2", "yoichi_vsxy2_line19a", "Haha...ehh...", "blush"],
                                        ["fp_yoichi confident3", "yoichi_v_agree6a3", "Nada mal...", "blush"]]
            
            fpp["yoichi_sexual"] = [["fp_yoichi laugh1", "yoichi_vsxy2_line17a", "Isso...haha...", "blush"],
                                        ["fp_yoichi playful1", "yoichi_vsxy1_line17d", "Isso... caralho... tá muito bom.", "blush"],
                                        ["fp_yoichi relief4", "yoichi_v_sexual1a1", "Isso... bem desse jeito...", "blush"]]
            
            fpp["yoichi_favorite"] = [["fp_yoichi sigh2", "yoichi_v_sexual2a1", "Ahh... É bem aí....", "blush"],
                                        ["fp_yoichi laugh3", "yoichi_vsxy3_line4b", "Aí sim caralho!", "blush"],
                                        ["fp_yoichi relief4", "yoichi_vsxy1_line10d", "Ah isso... bem assim...", "blush"]]
        else:
            fpp["yoichi_pain"] = [["fp_yoichi angry4", "yoichi_v_pain2", "Argh..."],
                                        ["fp_yoichi angry5", "yoichi_v_pain4", "Gah..."],
                                        ["fp_yoichi annoyed2", "yoichi_v_surprised2", "Ugh..."]]
            
            fpp["yoichi_hate"] = [["fp_yoichi annoyed3", "yoichi_v_disagree3", "Nope."],
                                        ["fp_yoichi annoyed1", "yoichi_v_hey1", "Hey!"],
                                        ["fp_yoichi panic3", "yoichi_v_surprised2d", "Uhh..."]]
            
            fpp["yoichi_discomfort"] = [["fp_yoichi awkward2", "yoichi_v_pain8", "Tch..."],
                                        ["fp_yoichi shy4", "yoichi_v_confused2a", "That's weird..."],
                                        ["fp_yoichi tired3", "yoichi_v_annoyed5a2", "Ugh..."]]
            
            fpp["yoichi_awkward"] = [["fp_yoichi annoyed4", "yoichi_v_doubt1", "What the-"],
                                        ["fp_yoichi annoyed3", "yoichi_v_lame1", "Lame!"],
                                        ["fp_yoichi annoyed6", "yoichi_v_confused3a1", "What are you doing...?"]]
            
            fpp["yoichi_tickle"] = [["fp_yoichi laugh1", "yoichi_v_hah2", "Hah!"],
                                        ["fp_yoichi laugh2", "yoichi_v_happy1", "Hahaha!"],
                                        ["fp_yoichi relief2", "yoichi_v_happy2", "Hahaha..."]]
            
            fpp["yoichi_romantic"] = [["fp_yoichi playful3", "yoichi_vsxy2_line11a", "Haha, that's a good boy..."],
                                        ["fp_yoichi playful1", "yoichi_v_romantic1a1", "Yeah, keep doing that..."],
                                        ["fp_yoichi grin1", "yoichi_v_romantic2a1", "Heh, that's pretty hot..."]]
            
            fpp["yoichi_pleasure"] = [["fp_yoichi sigh1", "yoichi_vsxy4_line1d", "Ahh...", "blush"],
                                        ["fp_yoichi grin2", "yoichi_vsxy2_line19a", "Haha...ehh...", "blush"],
                                        ["fp_yoichi confident3", "yoichi_v_agree6a3", "Not bad...", "blush"]]
            
            fpp["yoichi_sexual"] = [["fp_yoichi laugh1", "yoichi_vsxy2_line17a", "Yeah...haha...", "blush"],
                                        ["fp_yoichi playful1", "yoichi_vsxy1_line17d", "Yeah...fuck yeah...that feels good.", "blush"],
                                        ["fp_yoichi relief4", "yoichi_v_sexual1a1", "Yeah...just like that...", "blush"]]
            
            fpp["yoichi_favorite"] = [["fp_yoichi sigh2", "yoichi_v_sexual2a1", "Ahh...that hits the spot...", "blush"],
                                        ["fp_yoichi laugh3", "yoichi_vsxy3_line4b", "Fuck yeah!", "blush"],
                                        ["fp_yoichi relief4", "yoichi_vsxy1_line10d", "Oh yeah...like that...", "blush"]]
        
        fpp["Yoichi_nipple_pinch_react"] = "yoichi_hate"
        fpp["Yoichi_nipple_kiss_react"] = "yoichi_awkward"
        fpp["Yoichi_nipple_lick_react"] = "yoichi_pleasure"
        fpp["Yoichi_nipple_rub_react"] = "yoichi_tickle"
        fpp["Yoichi_nipple_bite_react"] = "yoichi_pleasure"
        
        fpp["Yoichi_neck_pinch_react"] = "yoichi_discomfort"
        fpp["Yoichi_neck_kiss_react"] = "yoichi_discomfort"
        fpp["Yoichi_neck_lick_react"] = "yoichi_pleasure"
        fpp["Yoichi_neck_rub_react"] = "yoichi_tickle"
        fpp["Yoichi_neck_bite_react"] = "yoichi_sexual"
        
        fpp["Yoichi_abs_pinch_react"] = "yoichi_tickle"
        fpp["Yoichi_abs_kiss_react"] = "yoichi_pleasure"
        fpp["Yoichi_abs_lick_react"] = "yoichi_sexual"
        fpp["Yoichi_abs_rub_react"] = "yoichi_pleasure"
        fpp["Yoichi_abs_bite_react"] = "yoichi_sexual"
        
        fpp["Yoichi_crotch_pinch_react"] = "yoichi_hate"
        fpp["Yoichi_crotch_kiss_react"] = "yoichi_awkward"
        fpp["Yoichi_crotch_lick_react"] = "yoichi_sexual"
        fpp["Yoichi_crotch_rub_react"] = "yoichi_pleasure"
        fpp["Yoichi_crotch_bite_react"] = "yoichi_favorite"
        
        fpp["Yoichi_butt_pinch_react"] = "yoichi_hate"
        fpp["Yoichi_butt_kiss_react"] = "yoichi_discomfort"
        fpp["Yoichi_butt_lick_react"] = "yoichi_pleasure"
        fpp["Yoichi_butt_rub_react"] = "yoichi_awkward"
        fpp["Yoichi_butt_bite_react"] = "yoichi_pleasure"
        
        
        fpp["Yoichi_nipple_scores"] = [-9, -3, 3, -3, 3]
        fpp["Yoichi_neck_scores"] = [-6, -6, 3, -3, 6]
        fpp["Yoichi_abs_scores"] = [-3, 3, 6, 3, 6]
        fpp["Yoichi_crotch_scores"] = [-9, -3, 6, 3, 9]
        fpp["Yoichi_butt_scores"] = [-9, -6, 3, -3, 3]
        
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["natsumi_pain"] = [["fp_natsumi panic1", "natsumi_v_pain1", "Ouch…"],
                                        ["fp_natsumi angry2", "natsumi_v_pain2", "Ouch…"],
                                        ["fp_natsumi angry3", "natsumi_v_pain4", "Gah..."]]
            
            fpp["natsumi_hate"] = [["fp_natsumi angry4", "natsumi_v_annoyed2", "¡Oye!"],
                                        ["fp_natsumi angry2", "natsumi_v_disagree1", "¡No!"],
                                        ["fp_natsumi angry3", "natsumi_vsxn1_line13", "Ugh..."]]
            
            fpp["natsumi_discomfort"] = [["fp_natsumi surprised2", "natsumi_v_surprised2", "Oh..."],
                                        ["fp_natsumi surprised1", "natsumi_vsn6_line33a", "Hmm..."],
                                        ["fp_natsumi worry2", "natsumi_vsn2_line4d", "Oh no..."]]
            
            fpp["natsumi_awkward"] = [["fp_natsumi confused1", "natsumi_v_unsure3", "¿Estás seguro?"],
                                        ["fp_natsumi worry3", "natsumi_v_scared1", "No lo sé…"],
                                        ["fp_natsumi thinking2", "natsumi_v_thinking2a", "Umm..."]]
            
            fpp["natsumi_tickle"] = [["fp_natsumi compassion5", "natsumi_v_laugh1", "Jajaja…"],
                                        ["fp_natsumi grin2", "natsumi_v_laugh2", "Jajaja…"],
                                        ["fp_natsumi compassion5", "natsumi_v_laugh3", "¡Jajaja!"]]
            
            fpp["natsumi_romantic"] = [["fp_natsumi compassion2", "natsumi_vsxn1_line5", "Oh..."],
                                        ["fp_natsumi grin3", "natsumi_vsxn1_line21", "Esto se siente muy bien…"],
                                        ["fp_natsumi shy1", "natsumi_vsxn6_line4a4", "Keitaro...ahh...", "blush"]]
            
            fpp["natsumi_pleasure"] = [["fp_natsumi shy2", "natsumi_vsxn1_line1", "Ah, Keitaro...", "blush"],
                                        ["fp_natsumi sigh1", "natsumi_vsxn1_line32", "Ahh...", "blush"],
                                        ["fp_natsumi sigh3", "natsumi_vsxn4_line4", "Ah, se siente bien, Keitaro… ahh…", "blush"]]
            
            fpp["natsumi_sexual"] = [["fp_natsumi sad6", "natsumi_vsxn1_line14", "Ah...Keitaro...", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line15", "Ah-Ahh...", "blush"],
                                        ["fp_natsumi shy1", "natsumi_vsxn1_line19", "Ahh...", "blush"]]
            
            fpp["natsumi_favorite"] = [["fp_natsumi relief4", "natsumi_vsxn0_line6", "Sí… justo así…", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line26", "Ah… ¡Keitaro!", "blush"],
                                        ["fp_natsumi angry5", "natsumi_vsxn1_line29", "Ahh...ahhh...", "blush"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["natsumi_pain"] = [["fp_natsumi panic1", "natsumi_v_pain1", "Ai..."],
                                        ["fp_natsumi angry2", "natsumi_v_pain2", "Ai..."],
                                        ["fp_natsumi angry3", "natsumi_v_pain4", "Gah..."]]
            
            fpp["natsumi_hate"] = [["fp_natsumi angry4", "natsumi_v_annoyed2", "Ei!"],
                                        ["fp_natsumi angry2", "natsumi_v_disagree1", "Não!"],
                                        ["fp_natsumi angry3", "natsumi_vsxn1_line13", "Ugh..."]]
            
            fpp["natsumi_discomfort"] = [["fp_natsumi surprised2", "natsumi_v_surprised2", "Oh..."],
                                        ["fp_natsumi surprised1", "natsumi_vsn6_line33a", "Hmm..."],
                                        ["fp_natsumi worry2", "natsumi_vsn2_line4d", "Ah não..."]]
            
            fpp["natsumi_awkward"] = [["fp_natsumi confused1", "natsumi_v_unsure3", "Você tem certeza?"],
                                        ["fp_natsumi worry3", "natsumi_v_scared1", "Eu não sei..."],
                                        ["fp_natsumi thinking2", "natsumi_v_thinking2a", "Uhh..."]]
            
            fpp["natsumi_tickle"] = [["fp_natsumi compassion5", "natsumi_v_laugh1", "Hahaha..."],
                                        ["fp_natsumi grin2", "natsumi_v_laugh2", "Hahaha..."],
                                        ["fp_natsumi compassion5", "natsumi_v_laugh3", "Hahaha!"]]
            
            fpp["natsumi_romantic"] = [["fp_natsumi compassion2", "natsumi_vsxn1_line5", "Oh..."],
                                        ["fp_natsumi grin3", "natsumi_vsxn1_line21", "Isso é tão bom..."],
                                        ["fp_natsumi shy1", "natsumi_vsxn6_line4a4", "Keitaro...ahh...", "blush"]]
            
            fpp["natsumi_pleasure"] = [["fp_natsumi shy2", "natsumi_vsxn1_line1", "Ah, Keitaro...", "blush"],
                                        ["fp_natsumi sigh1", "natsumi_vsxn1_line32", "Ahh...", "blush"],
                                        ["fp_natsumi sigh3", "natsumi_vsxn4_line4", "Ah, isso é bom, Keitaro... ahh...", "blush"]]
            
            fpp["natsumi_sexual"] = [["fp_natsumi sad6", "natsumi_vsxn1_line14", "Ah...Keitaro...", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line15", "Ah-Ahh...", "blush"],
                                        ["fp_natsumi shy1", "natsumi_vsxn1_line19", "Ahh...", "blush"]]
            
            fpp["natsumi_favorite"] = [["fp_natsumi relief4", "natsumi_vsxn0_line6", "Isso... É bem aí...", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line26", "Ah...Keitaro!", "blush"],
                                        ["fp_natsumi angry5", "natsumi_vsxn1_line29", "Ahh...ahhh...", "blush"]]
        else:
            fpp["natsumi_pain"] = [["fp_natsumi panic1", "natsumi_v_pain1", "Ow..."],
                                        ["fp_natsumi angry2", "natsumi_v_pain2", "Ow..."],
                                        ["fp_natsumi angry3", "natsumi_v_pain4", "Gah..."]]
            
            fpp["natsumi_hate"] = [["fp_natsumi angry4", "natsumi_v_annoyed2", "Hey!"],
                                        ["fp_natsumi angry2", "natsumi_v_disagree1", "No!"],
                                        ["fp_natsumi angry3", "natsumi_vsxn1_line13", "Ugh..."]]
            
            fpp["natsumi_discomfort"] = [["fp_natsumi surprised2", "natsumi_v_surprised2", "Oh..."],
                                        ["fp_natsumi surprised1", "natsumi_vsn6_line33a", "Hmm..."],
                                        ["fp_natsumi worry2", "natsumi_vsn2_line4d", "Oh no..."]]
            
            fpp["natsumi_awkward"] = [["fp_natsumi confused1", "natsumi_v_unsure3", "Are you sure?"],
                                        ["fp_natsumi worry3", "natsumi_v_scared1", "I don't know..."],
                                        ["fp_natsumi thinking2", "natsumi_v_thinking2a", "Umm..."]]
            
            fpp["natsumi_tickle"] = [["fp_natsumi compassion5", "natsumi_v_laugh1", "Hahaha..."],
                                        ["fp_natsumi grin2", "natsumi_v_laugh2", "Hahaha..."],
                                        ["fp_natsumi compassion5", "natsumi_v_laugh3", "Hahaha!"]]
            
            fpp["natsumi_romantic"] = [["fp_natsumi compassion2", "natsumi_vsxn1_line5", "Oh..."],
                                        ["fp_natsumi grin3", "natsumi_vsxn1_line21", "This feels so good..."],
                                        ["fp_natsumi shy1", "natsumi_vsxn6_line4a4", "Keitaro...ahh...", "blush"]]
            
            fpp["natsumi_pleasure"] = [["fp_natsumi shy2", "natsumi_vsxn1_line1", "Ah, Keitaro...", "blush"],
                                        ["fp_natsumi sigh1", "natsumi_vsxn1_line32", "Ahh...", "blush"],
                                        ["fp_natsumi sigh3", "natsumi_vsxn4_line4", "Ah, that feels good Keitaro...ahh...", "blush"]]
            
            fpp["natsumi_sexual"] = [["fp_natsumi sad6", "natsumi_vsxn1_line14", "Ah...Keitaro...", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line15", "Ah-Ahh...", "blush"],
                                        ["fp_natsumi shy1", "natsumi_vsxn1_line19", "Ahh...", "blush"]]
            
            fpp["natsumi_favorite"] = [["fp_natsumi relief4", "natsumi_vsxn0_line6", "Yeah...that hits the spot...", "blush"],
                                        ["fp_natsumi shy3", "natsumi_vsxn1_line26", "Ah...Keitaro!", "blush"],
                                        ["fp_natsumi angry5", "natsumi_vsxn1_line29", "Ahh...ahhh...", "blush"]]
        
        
        fpp["Natsumi_nipple_pinch_react"] = "natsumi_favorite"
        fpp["Natsumi_nipple_kiss_react"] = "natsumi_sexual"
        fpp["Natsumi_nipple_lick_react"] = "natsumi_sexual"
        fpp["Natsumi_nipple_rub_react"] = "natsumi_pleasure"
        fpp["Natsumi_nipple_bite_react"] = "natsumi_pleasure"
        
        fpp["Natsumi_neck_pinch_react"] = "natsumi_discomfort"
        fpp["Natsumi_neck_kiss_react"] = "natsumi_romantic"
        fpp["Natsumi_neck_lick_react"] = "natsumi_tickle"
        fpp["Natsumi_neck_rub_react"] = "natsumi_discomfort"
        fpp["Natsumi_neck_bite_react"] = "natsumi_pain"
        
        fpp["Natsumi_abs_pinch_react"] = "natsumi_tickle"
        fpp["Natsumi_abs_kiss_react"] = "natsumi_pleasure"
        fpp["Natsumi_abs_lick_react"] = "natsumi_tickle"
        fpp["Natsumi_abs_rub_react"] = "natsumi_pleasure"
        fpp["Natsumi_abs_bite_react"] = "natsumi_pain"
        
        fpp["Natsumi_crotch_pinch_react"] = "natsumi_pleasure"
        fpp["Natsumi_crotch_kiss_react"] = "natsumi_pleasure"
        fpp["Natsumi_crotch_lick_react"] = "natsumi_sexual"
        fpp["Natsumi_crotch_rub_react"] = "natsumi_sexual"
        fpp["Natsumi_crotch_bite_react"] = "natsumi_hate"
        
        fpp["Natsumi_butt_pinch_react"] = "natsumi_pain"
        fpp["Natsumi_butt_kiss_react"] = "natsumi_hate"
        fpp["Natsumi_butt_lick_react"] = "natsumi_hate"
        fpp["Natsumi_butt_rub_react"] = "natsumi_discomfort"
        fpp["Natsumi_butt_bite_react"] = "natsumi_pain"
        
        
        fpp["Natsumi_nipple_scores"] = [9, 6, 6, 3, 3]
        fpp["Natsumi_neck_scores"] = [-6, 3, 3, -6, -9]
        fpp["Natsumi_abs_scores"] = [-3, 3, -3, 3, -9]
        fpp["Natsumi_crotch_scores"] = [3, 3, 6, 6, -9]
        fpp["Natsumi_butt_scores"] = [-9, -9, -9, -6, -9]
        
        
        
        
        
        
        if (persistent.current_lang == "Spanish"):
            fpp["taiga_pain"] = [["fp_taiga pain1", "taiga2_v_pain2a", "¡Ouch!"],
                                        ["fp_taiga angry6", "taiga_v_surprised4a", "¡Ghh!"],
                                        ["fp_taiga angry5", "taiga_v_pain1", "¡Gah!!"]]
            
            fpp["taiga_hate"] = [["fp_taiga angry1", "taiga_v_annoyed4b", "Tch."],
                                        ["fp_taiga annoyed4", "taiga_v_wtf4", "¿Qué mierda…?"],
                                        ["fp_taiga annoyed2", "taiga_v_insult4d", "Bicho raro…"]]
            
            fpp["taiga_discomfort"] = [["fp_taiga confused1", "taiga_v_whatthe2a", "¡¿Qué demonios?!"],
                                        ["fp_taiga awkward4", "taiga2_v_thinking1c", "Uhh…"],
                                        ["fp_taiga confused1", "taiga_v_meh5", "Meh…"]]
            
            fpp["taiga_awkward"] = [["fp_taiga awkward1", "taiga_v_what2", "Qué…"],
                                        ["fp_taiga awkward4", "taiga2_v_confused1a", "¿Eh…?"],
                                        ["fp_taiga confused1", "taiga2_v_doubt1a", "¿De verdad…?"]]
            
            fpp["taiga_tickle"] = [["fp_taiga compassion6", "taiga2_v_laugh2c", "*risita*"],
                                        ["fp_taiga grin2", "taiga2_v_laugh1c", "¡Jejeje…!"],
                                        ["fp_taiga grin1", "taiga_vst8_line18a", "J-Jejeje…"]]
            
            fpp["taiga_romantic"] = [["fp_taiga compassion1", "taiga_v_romantic1b", "Keitaro…"],
                                        ["fp_taiga relief2", "taiga_v_tickle1a", "Sí…"],
                                        ["fp_taiga sigh2", "taiga_v_sexual2a", "Jah… Ahh…"]]
            
            fpp["taiga_pleasure"] = [["fp_taiga sigh2", "taiga_v_exhale1", "Jaahhhh…"],
                                        ["fp_taiga relief4", "taiga_v_tickle1b", "Sííí…"],
                                        ["fp_taiga relief2", "taiga_v_pleasure2b", "A-Ahhh…"]]
            
            fpp["taiga_sexual"] = [["fp_taiga sigh3", "taiga_v_sexual2d", "Ahh… Ngh…"],
                                        ["fp_taiga tired1", "taiga_v_sexual2c", "Ahhh… ¡Aaahh!"],
                                        ["fp_taiga relief4", "taiga_v_sexual1c", "Joder..."]]
            
            fpp["taiga_favorite"] = [["fp_taiga relief3", "taiga_v_favorite1c", "¡Joder, sí…!"],
                                        ["fp_taiga tired2", "taiga_v_pleasure1d", "¡U-Ugh…!"],
                                        ["fp_taiga tired1", "taiga_v_favorite2b", "¡Keitaro…!"]]
        elif (persistent.current_lang == "Portuguese"):
            fpp["taiga_pain"] = [["fp_taiga pain1", "taiga2_v_pain2a", "Ai!"],
                                        ["fp_taiga angry6", "taiga_v_surprised4a", "Ghh!"],
                                        ["fp_taiga angry5", "taiga_v_pain1", "Gah!!"]]
            
            fpp["taiga_hate"] = [["fp_taiga angry1", "taiga_v_annoyed4b", "Tsk."],
                                        ["fp_taiga annoyed4", "taiga_v_wtf4", "Que porra é essa..?"],
                                        ["fp_taiga annoyed2", "taiga_v_insult4d", "Esquisitão..."]]
            
            fpp["taiga_discomfort"] = [["fp_taiga confused1", "taiga_v_whatthe2a", "Mas o que?!"],
                                        ["fp_taiga awkward4", "taiga2_v_thinking1c", "Uhh…"],
                                        ["fp_taiga confused1", "taiga_v_meh5", "Meh…"]]
            
            fpp["taiga_awkward"] = [["fp_taiga awkward1", "taiga_v_what2", "Que.."],
                                        ["fp_taiga awkward4", "taiga2_v_confused1a", "Hã...?"],
                                        ["fp_taiga confused1", "taiga2_v_doubt1a", "Sério...?"]]
            
            fpp["taiga_tickle"] = [["fp_taiga compassion6", "taiga2_v_laugh2c", "*gargalhando*"],
                                        ["fp_taiga grin2", "taiga2_v_laugh1c", "Hehehe…!"],
                                        ["fp_taiga grin1", "taiga_vst8_line18a", "H-Hehehe…"]]
            
            fpp["taiga_romantic"] = [["fp_taiga compassion1", "taiga_v_romantic1b", "Keitaro…"],
                                        ["fp_taiga relief2", "taiga_v_tickle1a", "Isso…"],
                                        ["fp_taiga sigh2", "taiga_v_sexual2a", "Hah… Ahh…"]]
            
            fpp["taiga_pleasure"] = [["fp_taiga sigh2", "taiga_v_exhale1", "Haahhh…"],
                                        ["fp_taiga relief4", "taiga_v_tickle1b", "Issoooo..."],
                                        ["fp_taiga relief2", "taiga_v_pleasure2b", "A-Ahhh…"]]
            
            fpp["taiga_sexual"] = [["fp_taiga sigh3", "taiga_v_sexual2d", "Haa… Hngh…"],
                                        ["fp_taiga tired1", "taiga_v_sexual2c", "Hahhh… Haaahh!"],
                                        ["fp_taiga relief4", "taiga_v_sexual1c", "Porra…"]]
            
            fpp["taiga_favorite"] = [["fp_taiga relief3", "taiga_v_favorite1c", "Isso caralho...!"],
                                        ["fp_taiga tired2", "taiga_v_pleasure1d", "U-Ugh…!"],
                                        ["fp_taiga tired1", "taiga_v_favorite2b", "Keitaro…!"]]
        else:
            fpp["taiga_pain"] = [["fp_taiga pain1", "taiga2_v_pain2a", "Oww!"],
                                        ["fp_taiga angry6", "taiga_v_surprised4a", "Ghh!"],
                                        ["fp_taiga angry5", "taiga_v_pain1", "Gah!!"]]
            
            fpp["taiga_hate"] = [["fp_taiga angry1", "taiga_v_annoyed4b", "Tch."],
                                        ["fp_taiga annoyed4", "taiga_v_wtf4", "What the fuck…?"],
                                        ["fp_taiga annoyed2", "taiga_v_insult4d", "Weirdo…"]]
            
            fpp["taiga_discomfort"] = [["fp_taiga confused1", "taiga_v_whatthe2a", "What the?!"],
                                        ["fp_taiga awkward4", "taiga2_v_thinking1c", "Uhh…"],
                                        ["fp_taiga confused1", "taiga_v_meh5", "Meh…"]]
            
            fpp["taiga_awkward"] = [["fp_taiga awkward1", "taiga_v_what2", "What…"],
                                        ["fp_taiga awkward4", "taiga2_v_confused1a", "Huh…?"],
                                        ["fp_taiga confused1", "taiga2_v_doubt1a", "Really…?"]]
            
            fpp["taiga_tickle"] = [["fp_taiga compassion6", "taiga2_v_laugh2c", "*giggles*"],
                                        ["fp_taiga grin2", "taiga2_v_laugh1c", "Hehehe…!"],
                                        ["fp_taiga grin1", "taiga_vst8_line18a", "H-Hehehe…"]]
            
            fpp["taiga_romantic"] = [["fp_taiga compassion1", "taiga_v_romantic1b", "Keitaro…"],
                                        ["fp_taiga relief2", "taiga_v_tickle1a", "Yeah…"],
                                        ["fp_taiga sigh2", "taiga_v_sexual2a", "Hah… Ahh…"]]
            
            fpp["taiga_pleasure"] = [["fp_taiga sigh2", "taiga_v_exhale1", "Haahhh…"],
                                        ["fp_taiga relief4", "taiga_v_tickle1b", "Yeahhh…"],
                                        ["fp_taiga relief2", "taiga_v_pleasure2b", "A-Ahhh…"]]
            
            fpp["taiga_sexual"] = [["fp_taiga sigh3", "taiga_v_sexual2d", "Haa… Hngh…"],
                                        ["fp_taiga tired1", "taiga_v_sexual2c", "Hahhh… Haaahh!"],
                                        ["fp_taiga relief4", "taiga_v_sexual1c", "Fuck…"]]
            
            fpp["taiga_favorite"] = [["fp_taiga relief3", "taiga_v_favorite1c", "Fuck yeah…!"],
                                        ["fp_taiga tired2", "taiga_v_pleasure1d", "U-Ugh…!"],
                                        ["fp_taiga tired1", "taiga_v_favorite2b", "Keitaro…!"]]
        
        fpp["Taiga_nipple_pinch_react"] = "taiga_pleasure"
        fpp["Taiga_nipple_kiss_react"] = "taiga_awkward"
        fpp["Taiga_nipple_lick_react"] = "taiga_pleasure"
        fpp["Taiga_nipple_rub_react"] = "taiga_pleasure"
        fpp["Taiga_nipple_bite_react"] = "taiga_sexual"
        
        fpp["Taiga_neck_pinch_react"] = "taiga_pain"
        fpp["Taiga_neck_kiss_react"] = "taiga_romantic"
        fpp["Taiga_neck_lick_react"] = "taiga_pleasure"
        fpp["Taiga_neck_rub_react"] = "taiga_discomfort"
        fpp["Taiga_neck_bite_react"] = "taiga_pleasure"
        
        fpp["Taiga_abs_pinch_react"] = "taiga_pain"
        fpp["Taiga_abs_kiss_react"] = "taiga_romantic"
        fpp["Taiga_abs_lick_react"] = "taiga_sexual"
        fpp["Taiga_abs_rub_react"] = "taiga_tickle"
        fpp["Taiga_abs_bite_react"] = "taiga_pain"
        
        fpp["Taiga_crotch_pinch_react"] = "taiga_pleasure"
        fpp["Taiga_crotch_kiss_react"] = "taiga_awkward"
        fpp["Taiga_crotch_lick_react"] = "taiga_sexual"
        fpp["Taiga_crotch_rub_react"] = "taiga_favorite"
        fpp["Taiga_crotch_bite_react"] = "taiga_pain"
        
        fpp["Taiga_butt_pinch_react"] = "taiga_pleasure"
        fpp["Taiga_butt_kiss_react"] = "taiga_tickle"
        fpp["Taiga_butt_lick_react"] = "taiga_sexual"
        fpp["Taiga_butt_rub_react"] = "taiga_pleasure"
        fpp["Taiga_butt_bite_react"] = "taiga_discomfort"
        
        
        fpp["Taiga_nipple_scores"] = [3, -3, 3, 3, 6]
        fpp["Taiga_neck_scores"] = [-9, 3, 3, -6, 3]
        fpp["Taiga_abs_scores"] = [-9, 3, 6, 3, -9]
        fpp["Taiga_crotch_scores"] = [3, -3, 6, 9, -9]
        fpp["Taiga_butt_scores"] = [3, -3, 6, 3, -6]




    fpp["Keitaro_beach"] = ["fp_keitaro_swim", "fp_keitaro_beach_open_soft", "fp_keitaro_beach_open_hard"]
    fpp["Keitaro_camp"] = ["fp_keitaro_camp", "fp_keitaro_camp_open_soft", "fp_keitaro_camp_open_hard"]
    fpp["Keitaro_sleep"] = ["fp_keitaro_sleep", "fp_keitaro_sleep_open_soft", "fp_keitaro_sleep_open_hard"]
    fpp["Keitaro_costume"] = ["fp_keitaro_costume", "fp_keitaro_costume_jock", "fp_keitaro_costume_jock_open"]
    fpp["Keitaro_naked"] = ["fp_keitaro_naked", "fp_keitaro_naked_hard", "fp_keitaro_naked_hard"]
    fpp["Keitaro_apron"] = ["fp_keitaro_camp_frosting", "fp_keitaro_camp_frosting_hard", "fp_keitaro_camp_open_frosting_hard"]
    fpp["Keitaro_paint"] = ["fp_keitaro_camp_paint", "fp_keitaro_camp_paint_open_soft", "fp_keitaro_camp_paint_open_hard"]
    fpp["Keitaro_undie"] = ["fp_keitaro_undies_sock", "fp_keitaro_naked_sock_soft", "fp_keitaro_naked_sock_hard"]
    fpp["Keitaro_sleep2"] = ["fp_keitaro_sleep", "fp_keitaro_sleep_undie", "fp_keitaro_sleep_undie_hard"]
    fpp["Keitaro_naked2"] = ["fp_keitaro_naked2_hard", "fp_keitaro_naked2_hard", "fp_keitaro_naked2_hard"]


    fpp["Hiro_beach"] = ["fp_hiro_swim", "fp_hiro_beach_open_soft", "fp_hiro_beach_open_hard"]
    fpp["Hiro_sleep"] = ["fp_hiro_sleep", "fp_hiro_sleep_open_soft", "fp_hiro_sleep_open_hard"]
    fpp["Hiro_apron"] = ["fp_hiro_apron_frosting", "fp_hiro_apron_semihard", "fp_hiro_apron_hard"]
    fpp["Hiro_costume"] = ["fp_hiro_costume", "fp_hiro_costume_hard", "fp_hiro_costume_hard"]
    fpp["Hiro_naked"] = ["fp_hiro_naked", "fp_hiro_naked_hard", "fp_hiro_naked_hard"]


    fpp["Yoichi_beach"] = ["fp_yoichi_swim", "fp_yoichi_beach_open_soft", "fp_yoichi_beach_open_hard"]
    fpp["Yoichi_camp"] = ["fp_yoichi_camp", "fp_yoichi_camp_open_soft", "fp_yoichi_camp_open_hard"]
    fpp["Yoichi_sleep"] = ["fp_yoichi_sleep", "fp_yoichi_sleep_open_soft", "fp_yoichi_sleep_open_hard"]
    fpp["Yoichi_costume"] = ["fp_yoichi_costume", "fp_yoichi_costume_open_soft", "fp_yoichi_costume_open_hard"]
    fpp["Yoichi_naked"] = ["fp_yoichi_naked", "fp_yoichi_naked_hard", "fp_yoichi_naked_hard"]


    fpp["Hunter_beach"] = ["fp_hunter_swim", "fp_hunter_beach_open_soft", "fp_hunter_beach_open_hard"]
    fpp["Hunter_sleep"] = ["fp_hunter_sleep", "fp_hunter_sleep_hard", "fp_hunter_sleep_hard"]
    fpp["Hunter_paint"] = ["fp_hunter_camp_open_undie", "fp_hunter_camp_open_soft", "fp_hunter_camp_open_hard"]
    fpp["Hunter_costume"] = ["fp_hunter_costume", "fp_hunter_costume_open_soft", "fp_hunter_costume_open_hard"]
    fpp["Hunter_naked"] = ["fp_hunter_naked", "fp_hunter_naked_hard", "fp_hunter_naked_hard"]


    fpp["Natsumi_beach"] = ["fp_natsumi_swim", "fp_natsumi_beach_open_soft", "fp_natsumi_beach_open_hard"]
    fpp["Natsumi_speedo"] = ["fp_natsumi_speedo_hard", "fp_natsumi_speedo_open_hard", "fp_natsumi_speedo_open_hard"]
    fpp["Natsumi_jock"] = ["fp_natsumi_jock_hard", "fp_natsumi_jock_open_hard", "fp_natsumi_jock_open_hard"]
    fpp["Natsumi_thong"] = ["fp_natsumi_thong_hard", "fp_natsumi_thong_open_hard", "fp_natsumi_thong_open_hard"]
    fpp["Natsumi_brief"] = ["fp_natsumi_briefs_hard", "fp_natsumi_briefs_open_hard", "fp_natsumi_briefs_open_hard"]
    fpp["Natsumi_sleep"] = ["fp_natsumi_sleep", "fp_natsumi_sleep_hard", "fp_natsumi_sleep_hard"]
    fpp["Natsumi_costume"] = ["fp_natsumi_costume", "fp_natsumi_costume_open_soft", "fp_natsumi_costume_open_hard"]
    fpp["Natsumi_naked"] = ["fp_natsumi_naked", "fp_natsumi_naked_hard", "fp_natsumi_naked_hard"]


    fpp["Taiga_beach"] = ["fp_taiga3_swim", "fp_taiga3_swim_soft", "fp_taiga3_swim_hard"]
    fpp["Taiga_costume"] = ["fp_taiga3_costume", "fp_taiga3_costume_soft", "fp_taiga3_costume_hard"]
    fpp["Taiga_naked"] = ["fp_taiga3_naked", "fp_taiga3_naked_hard", "fp_taiga3_naked_hard"]
    fpp["Taiga_sleep"] = ["fp_taiga3_sleep", "fp_taiga3_sleep_undie_hard", "fp_taiga3_sleep_hard"]
    fpp["Taiga_naked2"] = ["fp_taiga3_naked2_hard", "fp_taiga3_naked2_hard", "fp_taiga3_naked2_hard"]


    def action_to_verb(action):
        if (persistent.current_lang == "Spanish"):
            if action == "kiss":
                return "besa"
            elif action == "bite":
                return "muerde"
            elif action == "lick":
                return "lame"
            elif action == "rub":
                return "frota"
            else: return "pellizca"
        elif (persistent.current_lang == "Portuguese"):
            if action == "kiss":
                return " beija"
            elif action == "bite":
                return "morde"
            elif action == "lick":
                return " lambe"
            elif action == "rub":
                return "esfrega"
            else: return "belisca"
        else:
            if action == "kiss":
                return "kisses"
            elif action == "bite":
                return "bites"
            elif action == "lick":
                return "licks"
            elif action == "rub":
                return "rubs"
            else: return "pinches"





    def undress_keitaro() :
        undress("keitaro")
    def undress_hiro() :
        undress("hiro")
    def undress_natsumi() :
        undress("natsumi")
    def undress_hunter() :
        undress("hunter")
    def undress_yoichi() :
        undress("yoichi")
    def undress_taiga() :
        undress("taiga")

    def nipple_foreplay_text() :
        foreplay_text("nipple")

    def neck_foreplay_text() :
        foreplay_text("neck")

    def abs_foreplay_text() :
        foreplay_text("abs")

    def crotch_foreplay_text() :
        foreplay_text("crotch")

    def butt_foreplay_text() :
        foreplay_text("butt")

    def foreplay_text(body_part_input):
        update_foreplay_react()
        
        rand_response = random.randint(0,2)
        if foreplay_action != "" :
            body_part = body_part_input
            if (persistent.current_lang == "Spanish"):
                if (body_part == "nipple"):
                    body_part_sp = "el pezón"
                if (body_part == "neck"):
                    body_part_sp = "el cuello"
                if (body_part == "abs"):
                    body_part_sp = "los abdominales"
                if (body_part == "crotch"):
                    body_part_sp = "la entrepierna"
                if (body_part == "butt"):
                    body_part_sp = "el trasero"
            elif (persistent.current_lang == "Portuguese"):
                if (body_part == "nipple"):
                    body_part_p = "o mamilo"
                if (body_part == "neck"):
                    body_part_p = "o pescoço"
                if (body_part == "abs"):
                    body_part_p = "o abdômen"
                if (body_part == "crotch"):
                    body_part_p = "a virilha"
                if (body_part == "butt"):
                    body_part_p = "a bunda"
            
            
            if character == char1 :
                
                
                
                
                
                
                
                other = char2
                char_position = left2_foreplay
                current = "char1"
                foreplay_action_var = foreplay_action
            
            if character == char2 :
                
                
                
                
                
                
                
                other = char1
                char_position = right2_foreplay
                current = "char2"
                foreplay_action_var = foreplay_action + "2"
            
            renpy.hide(other + "_chat")
            
            if fpp[body_part + "_" + foreplay_action_var] > 0:
                
                
                verb = action_to_verb(foreplay_action)
                if (persistent.current_lang == "Spanish"):
                    globals()['action_taken'] = other + " " + verb + " " + body_part_sp + " de " + character + "."
                elif (persistent.current_lang == "Portuguese"):
                    globals()['action_taken'] = other + " " + verb + " " + body_part_p + " do " + character + "."
                else:
                    globals()['action_taken'] = other + " " + verb + " " + character + "'s" + " " + body_part + "."
                
                
                react_type = fpp[character + "_" + body_part + "_" + foreplay_action + "_react"]
                react_voice = "Audio/Voice/foreplay/" + fpp[react_type][rand_response][1] + ".ogg"
                
                
                if char1_react.lower().startswith('fp_') and persistent.animations:
                    renpy.hide(char1_react.lower())
                    renpy.hide(fpp[char1 + "_" + foreplay_costume_char1][foreplay_stage_char1])
                if char2_react.lower().startswith('fp_') and persistent.animations:
                    renpy.hide(char2_react.lower())
                    renpy.hide(fpp[char2 + "_" + foreplay_costume_char2][foreplay_stage_char2])
                
                
                globals()[current + "_react"] = fpp[react_type][rand_response][0]
                
                
                if char1_react.lower().startswith('fp_') and persistent.animations:
                    renpy.show(char1_react.lower(), zorder = 1, at_list=[left2_foreplay])
                    renpy.show(fpp[char1 + "_" + foreplay_costume_char1][foreplay_stage_char1], zorder = 0, at_list=[left2_foreplay])
                    renpy.transition(dissolve)
                    renpy.restart_interaction()
                if char2_react.lower().startswith('fp_') and persistent.animations:
                    renpy.show(char2_react.lower(), zorder = 1, at_list=[right2_foreplay])
                    renpy.show(fpp[char2 + "_" + foreplay_costume_char2][foreplay_stage_char2], zorder = 0, at_list=[right2_foreplay])
                    renpy.transition(dissolve)
                    renpy.restart_interaction()
                
                
                globals()['reaction_text'] = fpp[react_type][rand_response][2]
                
                renpy.play(react_voice, channel="voice")
                
                globals()[current + "_curr_emote"] = fpp[react_type][rand_response]
                
                
                action_index = fpp["action_order"].index(foreplay_action)
                score_num = fpp[character + "_" + body_part + "_scores"][action_index]
                
                if (globals()['score'] + score_num) <= 0 :
                    globals()['score'] = 0
                else :
                    globals()['score'] += score_num
                
                
                fpp[body_part + "_" + foreplay_action_var] -= 1
                if stamina > 0:
                    globals()['stamina'] -= 1
                if fpp[current + "_num"] > 0:
                    fpp[current + "_num"] -=1
                if fpp[current + "_num"] <= 0:
                    fpp[current + "_num"] = fpp[current + "_value"]
                    if (persistent.current_lang == "Spanish"):
                        globals()['action_taken'] = "¡Turno de " + other + "!"
                    elif (persistent.current_lang == "Portuguese"):
                        globals()['action_taken'] = "Vez do " + other + "!"
                    else:
                        globals()['action_taken'] = other + "'s turn!"
                    renpy.hide("fp_" + character + "_heart")
                    renpy.show("fp_" + other + "_heart")
                    globals()['character'] = other
            
            
            
            renpy.restart_interaction()
            
            
            if score >= 20 and char1_strip == False and char2_strip == False:
                
                if (persistent.current_lang == "Spanish"):
                    globals()['action_taken'] = "¿Listo para excitarse el uno al otro?"
                elif (persistent.current_lang == "Portuguese"):
                    globals()['action_taken'] = "Pronto para excitar um ao outro?"
                else:
                    globals()['action_taken'] = "Ready to turn each other on?"
                renpy.show_screen("strip")
            
            if score >= 40 and char1_strip == True and char2_strip == True:
                globals()['foreplay_stage_char1'] = 2 
                globals()['foreplay_stage_char2'] = 2 
                
                
                if fpp[char1 + "_" + foreplay_costume_char1][2].startswith('fp_') and persistent.animations:
                    renpy.hide(fpp[char1 + "_" + foreplay_costume_char1][1])
                    renpy.show(fpp[char1 + "_" + foreplay_costume_char1][2], zorder = 0, at_list=[left2_foreplay])
                    renpy.show(char1_react.lower(), zorder = 1, at_list=[left2_foreplay])
                    
                    renpy.hide(fpp[char2 + "_" + foreplay_costume_char2][1])
                    renpy.show(fpp[char2 + "_" + foreplay_costume_char2][2], zorder = 0, at_list=[right2_foreplay])
                    renpy.show(char2_react.lower(), zorder = 1, at_list=[right2_foreplay])
                renpy.transition(dissolve)
                renpy.restart_interaction()
            
            if stamina <= 0:
                globals()['minigame_success'] = False
                renpy.hide_screen("foreplay_characters")
                renpy.hide_screen("foreplay_options")
                renpy.hide_screen("foreplay_strip")
                renpy.hide_screen("text_screen")
                renpy.hide_screen("first_time")
                renpy.jump(label_afterforeplay)
            if score >= 60:
                globals()['minigame_success'] = True
                
                if (char1.lower() == "taiga") or (char2.lower() == "taiga"):
                    persistent.currency += 5
                    renpy.save_persistent()
                
                renpy.hide_screen("foreplay_characters")
                renpy.hide_screen("foreplay_options")
                renpy.hide_screen("foreplay_strip")
                renpy.hide_screen("text_screen")
                renpy.hide_screen("first_time")
                renpy.jump(label_afterforeplay)

    def undress(char_name):
        
        if char_name != "keitaro" :
            globals()['char2_strip'] = True
            globals()['foreplay_stage_char2'] = 1 
            
            if fpp[char2 + "_" + foreplay_costume_char2][1].startswith('fp_') and persistent.animations:
                renpy.hide(fpp[char2 + "_" + foreplay_costume_char2][0])
                renpy.show(fpp[char2 + "_" + foreplay_costume_char2][1], zorder = 0, at_list=[right2_foreplay])
                renpy.show(char2_react.lower(), zorder = 1, at_list=[right2_foreplay])
        
        else:
            globals()['foreplay_stage_char1'] = 1 
            globals()['char1_strip'] = True
            
            if fpp[char1 + "_" + foreplay_costume_char1][1].startswith('fp_') and persistent.animations:
                renpy.hide(fpp[char1 + "_" + foreplay_costume_char1][0])
                renpy.show(fpp[char1 + "_" + foreplay_costume_char1][1], zorder = 0, at_list=[left2_foreplay])
                renpy.show(char1_react.lower(), zorder = 1, at_list=[left2_foreplay])
        
        if char2_strip == True and char1_strip == True:
            renpy.hide_screen("strip")
            if (persistent.current_lang == "Spanish"):
                globals()['action_taken'] = "¡Turno de " + character + "!"
            elif (persistent.current_lang == "Portuguese"):
                globals()['action_taken'] = "Vez do " + character + "!"
            else:
                globals()['action_taken'] = character + "'s turn!"
        renpy.transition(dissolve)
        renpy.restart_interaction()

screen foreplay_characters:
    $ global gallery_show_animations
    $ costume1 = fpp[char1 + "_" + foreplay_costume_char1][foreplay_stage_char1]
    $ costume2 = fpp[char2 + "_" + foreplay_costume_char2][foreplay_stage_char2]


    if costume1.startswith('fp_') and persistent.animations:
        $ renpy.show(costume1, zorder = 0, at_list=[left2_foreplay])
        $ renpy.show(char1_react.lower(), zorder = 0, at_list=[left2_foreplay])

    else:
        add costume1.replace('fp_', '') at left2_foreplay
        add char1_react.replace('fp_', '').lower() at left2_foreplay


    if costume2.startswith('fp_') and persistent.animations:
        $ renpy.show(costume2, zorder = 0, at_list=[right2_foreplay])
        $ renpy.show(char2_react.lower(), zorder = 0, at_list=[right2_foreplay])

    else:
        add costume2.replace('fp_', '') at right2_foreplay
        add char2_react.replace('fp_', '').lower() at right2_foreplay

screen foreplay_options:
    if persistent.mute:
        key "m" action Preference("music mute", "disable"), Preference("sound mute", "disable"), Preference("voice mute", "disable"), ToggleVariable("persistent.mute")
    else:
        key "m" action Preference("music mute", "enable"), Preference("sound mute", "enable"), Preference("voice mute", "enable"), ToggleVariable("persistent.mute")
    zorder 90
    add "images/UI/foreplay_minigame/foreplay_bg.png"
    if (persistent.current_lang == "Spanish"):
        add "images/UI/foreplay_minigame/spanish/foreplay_labels_sp.png"
    elif (persistent.current_lang == "Portuguese"):
        add "images/UI/foreplay_minigame/portuguese/foreplay_labels_p.png"
    else:
        add "images/UI/foreplay_minigame/foreplay_labels.png"

    button area (0, 0, 1920, 1080) action None

    add "images/ui/foreplay_minigame/foreplay_horny_empty.png" xpos 1700 ypos 85
    bar value score range 60 bar_vertical True bottom_bar "images/ui/foreplay_minigame/foreplay_horny_full.png" top_bar None xpos 1700 ypos 85 xmaximum 199 ymaximum 771

    add "images/ui/foreplay_minigame/foreplay_stamina_empty.png" xpos 30 ypos 45
    bar value stamina range 20 bar_vertical True bottom_bar "images/ui/foreplay_minigame/foreplay_stamina_full.png" top_bar None xpos 30 ypos 150 xmaximum 113 ymaximum 754

    if (persistent.current_lang == "Spanish"):
        imagebutton auto "images/ui/foreplay_minigame/spanish/foreplay_btn_pinch_sp_%s.png" selected_idle "images/ui/foreplay_minigame/spanish/foreplay_btn_pinch_sp_selected.png" action SetVariable("foreplay_action", "pinch") xpos 180 ypos 130
        imagebutton auto "images/ui/foreplay_minigame/spanish/foreplay_btn_kiss_sp_%s.png" selected_idle "images/ui/foreplay_minigame/spanish/foreplay_btn_kiss_sp_selected.png" action SetVariable("foreplay_action", "kiss") xpos 180 ypos 290
        imagebutton auto "images/ui/foreplay_minigame/spanish/foreplay_btn_lick_sp_%s.png" selected_idle "images/ui/foreplay_minigame/spanish/foreplay_btn_lick_sp_selected.png" action SetVariable("foreplay_action", "lick") xpos 180 ypos 450
        imagebutton auto "images/ui/foreplay_minigame/spanish/foreplay_btn_rub_sp_%s.png" selected_idle "images/ui/foreplay_minigame/spanish/foreplay_btn_rub_sp_selected.png" action SetVariable("foreplay_action", "rub") xpos 180 ypos 610
        imagebutton auto "images/ui/foreplay_minigame/spanish/foreplay_btn_bite_sp_%s.png" selected_idle "images/ui/foreplay_minigame/spanish/foreplay_btn_bite_sp_selected.png" action SetVariable("foreplay_action", "bite") xpos 180 ypos 770
    elif (persistent.current_lang == "Portuguese"):
        imagebutton auto "images/ui/foreplay_minigame/portuguese/foreplay_btn_pinch_p_%s.png" selected_idle "images/ui/foreplay_minigame/portuguese/foreplay_btn_pinch_p_selected.png" action SetVariable("foreplay_action", "pinch") xpos 180 ypos 130
        imagebutton auto "images/ui/foreplay_minigame/portuguese/foreplay_btn_kiss_p_%s.png" selected_idle "images/ui/foreplay_minigame/portuguese/foreplay_btn_kiss_p_selected.png" action SetVariable("foreplay_action", "kiss") xpos 180 ypos 290
        imagebutton auto "images/ui/foreplay_minigame/portuguese/foreplay_btn_lick_p_%s.png" selected_idle "images/ui/foreplay_minigame/portuguese/foreplay_btn_lick_p_selected.png" action SetVariable("foreplay_action", "lick") xpos 180 ypos 450
        imagebutton auto "images/ui/foreplay_minigame/portuguese/foreplay_btn_rub_p_%s.png" selected_idle "images/ui/foreplay_minigame/portuguese/foreplay_btn_rub_p_selected.png" action SetVariable("foreplay_action", "rub") xpos 180 ypos 610
        imagebutton auto "images/ui/foreplay_minigame/portuguese/foreplay_btn_bite_p_%s.png" selected_idle "images/ui/foreplay_minigame/portuguese/foreplay_btn_bite_p_selected.png" action SetVariable("foreplay_action", "bite") xpos 180 ypos 770
    else:
        imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_pinch_%s.png" selected_idle "images/ui/foreplay_minigame/foreplay_btn_pinch_selected.png" action SetVariable("foreplay_action", "pinch") xpos 180 ypos 130
        imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_kiss_%s.png" selected_idle "images/ui/foreplay_minigame/foreplay_btn_kiss_selected.png" action SetVariable("foreplay_action", "kiss") xpos 180 ypos 290
        imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_lick_%s.png" selected_idle "images/ui/foreplay_minigame/foreplay_btn_lick_selected.png" action SetVariable("foreplay_action", "lick") xpos 180 ypos 450
        imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_rub_%s.png" selected_idle "images/ui/foreplay_minigame/foreplay_btn_rub_selected.png" action SetVariable("foreplay_action", "rub") xpos 180 ypos 610
        imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_bite_%s.png" selected_idle "images/ui/foreplay_minigame/foreplay_btn_bite_selected.png" action SetVariable("foreplay_action", "bite") xpos 180 ypos 770

    imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_skip_%s.png" action SetVariable("minigame_success", False), Hide("foreplay_characters"), Hide("foreplay_strip"), Hide("text_screen"), Hide("first_time"), Hide("foreplay_options"), Jump(label_afterforeplay) xpos 40 ypos 960
    imagebutton auto "images/ui/foreplay_minigame/foreplay_btn_help_%s.png" action Show('foreplay_tutorial') xpos 150 ypos 960

    text action_taken xalign 0.5 ypos 40 xmaximum 802 ymaximum 40 text_align 0.5


    if character == "Keitaro":
        button area (674, 515, 66, 42) action nipple_foreplay_text mouse foreplay_action
        button area (772, 515, 66, 42) action nipple_foreplay_text mouse foreplay_action
        button area (728, 375, 68, 39) action neck_foreplay_text mouse foreplay_action
        button area (707, 585, 102, 134) action abs_foreplay_text mouse foreplay_action
        button area (724, 768, 64, 73) action crotch_foreplay_text mouse foreplay_action
        button area (804, 716, 45, 77) action butt_foreplay_text mouse foreplay_action
        button area (671, 716, 45, 77) action butt_foreplay_text mouse foreplay_action
        if fpp["char1_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char2 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char1_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_keitaro_chatbox.png" xpos 1285 ypos 850

    if character == "Yoichi":
        button area (1045, 505, 78, 54) action nipple_foreplay_text mouse foreplay_action
        button area (1154, 505, 78, 54) action nipple_foreplay_text mouse foreplay_action
        button area (1095, 352, 91, 54) action neck_foreplay_text mouse foreplay_action
        button area (1054, 611, 167, 135) action abs_foreplay_text mouse foreplay_action
        button area (1084, 766, 93, 112) action crotch_foreplay_text mouse foreplay_action
        button area (1186, 732, 54, 93) action butt_foreplay_text mouse foreplay_action
        button area (1041, 732, 54, 93) action butt_foreplay_text mouse foreplay_action
        if fpp["char2_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char1 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char2_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_yoichi_chatbox.png" xpos 1285 ypos 850

    if character == "Natsumi":
        button area (1040, 446, 87, 58) action nipple_foreplay_text mouse foreplay_action
        button area (1157, 446, 87, 58) action nipple_foreplay_text mouse foreplay_action
        button area (1101, 302, 71, 48) action neck_foreplay_text mouse foreplay_action
        button area (1079, 540, 126, 154) action abs_foreplay_text mouse foreplay_action
        button area (1103, 716, 63, 110) action crotch_foreplay_text mouse foreplay_action
        button area (1189, 683, 39, 95) action butt_foreplay_text mouse foreplay_action
        button area (1047, 683, 39, 95) action butt_foreplay_text mouse foreplay_action
        if fpp["char2_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char1 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char2_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_natsumi_chatbox.png" xpos 1285 ypos 850

    if character == "Hunter":
        button area (1063, 516, 66, 59) action nipple_foreplay_text mouse foreplay_action
        button area (1152, 516, 68, 62) action nipple_foreplay_text mouse foreplay_action
        button area (1120, 415, 65, 49) action neck_foreplay_text mouse foreplay_action
        button area (1095, 618, 90, 120) action abs_foreplay_text mouse foreplay_action
        button area (1103, 776, 67, 66) action crotch_foreplay_text mouse foreplay_action
        button area (1184, 736, 37, 96) action butt_foreplay_text mouse foreplay_action
        button area (1055, 736, 37, 96) action butt_foreplay_text mouse foreplay_action
        if fpp["char2_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char1 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char2_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_hunter_chatbox.png" xpos 1285 ypos 850

    if character == "Hiro":
        button area (1044, 504, 77, 55) action nipple_foreplay_text mouse foreplay_action
        button area (1143, 504, 77, 55) action nipple_foreplay_text mouse foreplay_action
        button area (1103, 377, 71, 51) action neck_foreplay_text mouse foreplay_action
        button area (1077, 587, 110, 131) action abs_foreplay_text mouse foreplay_action
        button area (1103, 756, 61, 92) action crotch_foreplay_text mouse foreplay_action
        button area (1194, 712, 44, 101) action butt_foreplay_text mouse foreplay_action
        button area (1052, 712, 44, 101) action butt_foreplay_text mouse foreplay_action
        if fpp["char2_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char1 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char2_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_hiro_chatbox.png" xpos 1285 ypos 850

    if character == "Taiga":
        button area (1062, 498, 77, 52) action nipple_foreplay_text mouse foreplay_action
        button area (1144, 499, 77, 52) action nipple_foreplay_text mouse foreplay_action
        button area (1120, 392, 48, 35) action neck_foreplay_text mouse foreplay_action
        button area (1077, 564, 122, 161) action abs_foreplay_text mouse foreplay_action
        button area (1106, 728, 65, 78) action crotch_foreplay_text mouse foreplay_action
        button area (1192, 716, 43, 91) action butt_foreplay_text mouse foreplay_action
        button area (1042, 716, 43, 91) action butt_foreplay_text mouse foreplay_action
        if fpp["char2_num"] == 3 and stamina < 20:
            add "images/ui/foreplay_minigame/foreplay_" + char1 + "_chatbox.png" xpos 1285 ypos 850
        if fpp["char2_num"] < 3:
            add "images/ui/foreplay_minigame/foreplay_taiga_chatbox.png" xpos 1285 ypos 850

screen strip:
    zorder 102 tag strip
    modal True


    add "images/ui/foreplay_minigame/foreplay_keitaro_heart.png"
    button area (654, 758, 204, 173) action undress_keitaro mouse 'pinch'

    if char2 == "Yoichi":
        add "images/ui/foreplay_minigame/foreplay_yoichi_heart.png"
        button area (1084, 766, 93, 112) action undress_yoichi mouse 'pinch'
    elif char2 == "Hiro":
        add "images/ui/foreplay_minigame/foreplay_hiro_heart.png"
        button area (1033, 756, 202, 192) action undress_hiro mouse 'pinch'
    elif char2 == "Hunter":
        add "images/ui/foreplay_minigame/foreplay_hunter_heart.png"
        button area (1053, 776, 167, 116) action undress_hunter mouse 'pinch'
    elif char2 == "Natsumi":
        add "images/ui/foreplay_minigame/foreplay_natsumi_heart.png"
        button area (1043, 716, 183, 260) action undress_natsumi mouse 'pinch'
    elif char2 == "Taiga":
        add "images/ui/foreplay_minigame/foreplay_taiga_heart.png"
        button area (1106, 728, 65, 78) action undress_taiga mouse 'pinch'



style text_button_style:
    font "Fonts/joystix monospace.ttf"
    hover_color "#fff"
    color "#f00"

screen text_screen:
    zorder 103
    text reaction_text xpos 1307 ypos 895 xmaximum 366 ymaximum 126 color "#000" font "Fonts/joystix monospace.ttf" size 30

screen foreplay_tutorial:

    zorder 100
    modal True
    $ global foreplay_page_index
    if (persistent.current_lang == "Spanish"):
        $ tutorial_screen = "images/ui/foreplay_minigame/spanish/tutorial_p" + str(foreplay_page_index + 1) + "_sp.png"
    elif (persistent.current_lang == "Portuguese"):
        $ tutorial_screen = "images/ui/foreplay_minigame/portuguese/tutorial_p" + str(foreplay_page_index + 1) + "_p.png"
    else:
        $ tutorial_screen = "images/ui/foreplay_minigame/tutorial_p" + str(foreplay_page_index + 1) + ".png"
    add tutorial_screen


    if (persistent.current_lang == "Spanish"):
        if foreplay_page_index == 3:
            if first_time:
                textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
            else:
                textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
        if foreplay_page_index < 3:
            textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index + 1)
        if foreplay_page_index > 0:
            textbutton "< VOLVER" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index - 1)
        if foreplay_page_index == 0:
            textbutton ">> Saltarse el tutorial" xalign .12 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")
    elif (persistent.current_lang == "Portuguese"):
        if foreplay_page_index == 3:
            if first_time:
                textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
            else:
                textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
        if foreplay_page_index < 3:
            textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index + 1)
        if foreplay_page_index > 0:
            textbutton "< VOLTAR" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index - 1)
        if foreplay_page_index == 0:
            textbutton ">> VAMOS JOGAR" xalign .12 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")
    else:
        if foreplay_page_index == 3:
            if first_time:
                textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
            else:
                textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")]
        if foreplay_page_index < 3:
            textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index + 1)
        if foreplay_page_index > 0:
            textbutton "< Prev" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", foreplay_page_index - 1)
        if foreplay_page_index == 0:
            textbutton "Skip Tutorial" xalign .12 ypos 875 text_style "tutorial_button_style" action SetVariable("foreplay_page_index", 0), Hide("foreplay_tutorial")

label foreplay:


    $ renpy.choice_for_skipping()

    $ preferences.afm_enable = False


    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade

    play music opposites_attract loop


    python:
        stamina = 20
        score = 0
        char1_strip = False
        char2_strip = False

        fpp["char1_value"] = 3
        fpp["char2_value"] = 3

        fpp["char1_num"] = fpp["char1_value"]
        fpp["char2_num"] = fpp["char2_value"]


        fpp["nipple_pinch"] = 3
        fpp["nipple_kiss"] = 3
        fpp["nipple_lick"] = 3
        fpp["nipple_rub"] = 3
        fpp["nipple_bite"] = 3

        fpp["neck_pinch"] = 3
        fpp["neck_kiss"] = 3
        fpp["neck_lick"] = 3
        fpp["neck_rub"] = 3
        fpp["neck_bite"] = 3

        fpp["abs_pinch"] = 3
        fpp["abs_kiss"] = 3
        fpp["abs_lick"] = 3
        fpp["abs_rub"] = 3
        fpp["abs_bite"] = 3

        fpp["crotch_pinch"] = 3
        fpp["crotch_kiss"] = 3
        fpp["crotch_lick"] = 3
        fpp["crotch_rub"] = 3
        fpp["crotch_bite"] = 3

        fpp["butt_pinch"] = 3
        fpp["butt_kiss"] = 3
        fpp["butt_lick"] = 3
        fpp["butt_rub"] = 3
        fpp["butt_bite"] = 3



        fpp["nipple_pinch2"] = 3
        fpp["nipple_kiss2"] = 3
        fpp["nipple_lick2"] = 3
        fpp["nipple_rub2"] = 3
        fpp["nipple_bite2"] = 3

        fpp["neck_pinch2"] = 3
        fpp["neck_kiss2"] = 3
        fpp["neck_lick2"] = 3
        fpp["neck_rub2"] = 3
        fpp["neck_bite2"] = 3

        fpp["abs_pinch2"] = 3
        fpp["abs_kiss2"] = 3
        fpp["abs_lick2"] = 3
        fpp["abs_rub2"] = 3
        fpp["abs_bite2"] = 3

        fpp["crotch_pinch2"] = 3
        fpp["crotch_kiss2"] = 3
        fpp["crotch_lick2"] = 3
        fpp["crotch_rub2"] = 3
        fpp["crotch_bite2"] = 3

        fpp["butt_pinch2"] = 3
        fpp["butt_kiss2"] = 3
        fpp["butt_lick2"] = 3
        fpp["butt_rub2"] = 3
        fpp["butt_bite2"] = 3

        foreplay_action = ""
        action_taken = ""
        reaction_text = ""
        reaction_text_disp = ""

        minigame_success = False

        char1_react = 'fp_' + char1 + " normal1"
        char2_react = 'fp_' + char2 + " normal1"

        foreplay_stage_char1 = 0
        foreplay_stage_char2 = 0

        foreplay_page_index = 0

        char1_curr_emote = ""
        char1_curr_emote = ""



    if foreplay_bg == "beach":
        scene beach_day
    elif foreplay_bg == "beachr":
        scene beach4_day
    elif foreplay_bg == "cabin":
        scene bg_cabin_day
    elif foreplay_bg == "kitchen":
        scene bg_kitchen_day
    elif foreplay_bg == "cabin_night":
        scene bg_cabin_night_lightson
    elif foreplay_bg == "bathroom":
        scene bg_bathroom_day
    elif foreplay_bg == "bathroomhiro":
        scene bg_bathroomhiro_day
    elif foreplay_bg == "cave":
        scene cave_dark
    elif foreplay_bg == "pier_night":
        scene bg_pier_night
    elif foreplay_bg == "messhall_night":
        scene bg_messhall_night_lightsoff
    elif foreplay_bg == "hunterdorm":
        scene bg_hunterdorm_day
    elif foreplay_bg == "office":
        scene bg_office_night_lightson
    elif foreplay_bg == "beach4":
        scene bg_beach4_sunset
    elif foreplay_bg == "waterfall":
        scene bg_waterfall_base_day_close
    elif foreplay_bg == "cabin_taiga":
        scene bg_cabin_taiga_day

    if (persistent.current_lang == "Spanish"):
        $ globals()['action_taken'] = "¡Turno de " + character + "!"
    elif (persistent.current_lang == "Portuguese"):
        $ globals()['action_taken'] = "Vez do " + character + "!"
    else:
        $ globals()['action_taken'] = character + "'s turn!"
    $ renpy.show("fp_" + character + "_heart")

    show screen foreplay_characters
    show screen foreplay_options
    show screen text_screen

    show screen foreplay_tutorial

    $ renpy.pause(hard=True)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
