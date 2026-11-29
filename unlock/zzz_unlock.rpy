# -*- coding: utf-8 -*-
# =============================================================================
# zzz_unlock.rpy  --  Camp Buddy 汉化版 V2.3 内容全解锁补丁
# 目标引擎: Ren'Py 8.6.2 (Python 3.12) / iOS 27 (UIScene + SDL3 + MetalANGLE)
#           同时兼容 Ren'Py 7.4.11 (Python 2.7) —— 本脚本只使用两版都存在的 API:
#           persistent.*, renpy.seen_image / renpy.mark_image_seen,
#           renpy.list_images, renpy.store, config.start_callbacks,
#           config.after_load_callbacks, label after_load
# 生成方式: 从重编译脚本 gallery_images.rpy / gallery_config.rpy / about.rpy /
#           dressup.rpy / crack_gallery.rpy / day*.rpy 抽取的静态数据表 + 运行时兜底
# 设计原则:
#   * 仅改 persistent（跨存档全局），不改玩家设置（语言/音量/文本速度/动画开关）
#   * 全部函数幂等：重复执行只做并集/取 max，无副作用
#   * 三个入口：启动 init、config.start_callbacks(新游戏)、label after_load(老存档)
# =============================================================================

# 总开关：改 False 可整体停用本补丁（persistent 里已写入的解锁不会被回滚）
default persistent.zzz_unlock_enabled = True
# Love-Love(score_*) 结局门槛是否抬到 90（拿最好结局）；False 则不动剧情数值
default persistent.zzz_unlock_scores = True

init -10 python:

    ZZZ_UNLOCK_VERSION = "1.1"

    # ---- 数据表：由 gallery_images.rpy 的 GalleryItem 定义抽取 ----
    # gallery_items: 每个角色 CG/侧写画廊条目的全部 image 名（images[*]）
    ZZZ_CG_IMAGES = {
    "neutral": [
        'cg arrival1', 'cg arrival2', 'cg grouphoto1', 'cg taiga1', 'cg taiga2', 'cg taiga3', 'cg taiga4',
        'cg taiga5', 'cg taiga6', 'cg taiga7', 'cg buddylaw1', 'cg buddylaw2', 'cg buddylaw3', 'cg buddylaw4',
        'cg buddylaw5', 'cg buddylaw6', 'cg buddylaw7', 'cg buddylaw8', 'cg buddylaw9', 'cg buddylaw10',
        'cg buddylaw11', 'cg buddylaw12', 'cg buddylaw13', 'cg aiden1_1', 'cg sunset1', 'cg sunset2',
        'cg sunset3', 'cg sunset4', 'cg sunset5', 'cg sunset6', 'cg sunset7', 'cg sunset8', 'cg sunset9',
        'cg sunset10', 'cg sunset11', 'cg sunset12', 'cg sunset13', 'cg sunset14', 'cg sunset15', 'cg sunset16',
        'cg sunset17', 'cg sunset18', 'cg sunset19', 'cg sunset20', 'cg sunset21', 'cg sunset22', 'cg sunset23',
        'cg sunset24', 'cg sunset25', 'cg sunset26', 'cg sunset27', 'cg sunset28', 'cg sunset29', 'cg sunset30',
        'cg sunset31', 'cg sunset32', 'cg sunset33', 'cg sunset34', 'cg sunset35', 'cg sunset36', 'cg sunset37',
        'cg sunset38', 'cg sunset39', 'cg sunset40', 'cg sunset41', 'cg sunset42', 'cg sunset43', 'cg sunset44',
        'cg sunset45', 'cg sleep1', 'cg sleep2', 'cg sleep3', 'cg sleep4', 'cg sleep5', 'cg sleep6', 'cg sleep7',
        'cg sleep8', 'cg sleep9', 'cg sleep10', 'cg sleep11', 'cg sleep12', 'cg sleep13', 'cg sleep14',
        'cg sleep15', 'cg sleep16', 'cg eavesdrop1', 'cg eavesdrop2', 'cg eavesdrop3', 'cg eavesdrop4',
        'cg eavesdrop5', 'cg eavesdrop6', 'cg eavesdrop7', 'cg eavesdrop8', 'cg eavesdrop9', 'cg eavesdrop10',
        'cg eavesdrop11', 'cg eavesdrop12', 'cg eavesdrop13', 'cg eavesdrop14', 'cg eavesdrop15', 'cg bullies1',
        'cg bullies2', 'cg bullies3', 'cg bullies4', 'cg bullies5', 'cg bullies6', 'cg bullies7', 'cg bullies8',
        'cg bullies9', 'cg bullies10', 'cg bullies11', 'cg bullies12', 'cg bullies13', 'cg bullies14',
        'cg bullies15', 'cg bullies16', 'cg bullies17', 'cg shower1', 'cg shower2', 'cg shower3', 'cg shower4',
        'cg shower5', 'cg shower6', 'cg shower7', 'cg shower8', 'cg shower9', 'cg shower10', 'cg shower11',
        'cg shower12', 'cg shower13', 'cg shower14', 'cg shower15', 'cg shower16', 'sx keitaro1_1',
        'sx keitaro1_2', 'sx keitaro1_3', 'sx keitaro1_4', 'sx keitaro1_5', 'sx keitaro1_6', 'sx keitaro1_7',
        'sx keitaro1_8', 'cg scarystory1', 'cg scarystory2', 'cg scarystory3', 'cg scarystory4', 'cg scarystory5',
        'cg scarystory6', 'cg scarystory7', 'cg scarystory8', 'cg yoshinori1_1', 'cg yoshinori1_2',
        'cg yoshinori1_3', 'cg yoshinori1_4', 'cg yoshinori1_5', 'cg yoshinori1_6', 'cg yoshinori1_7',
        'cg yoshinori1_8', 'cg yoshinori1_9', 'cg yoshinori1_10', 'cg yoshinori1_11', 'cg yoshinori1_12',
        'cg yoshinori1_13', 'cg yoshinori1_14', 'cg yoshinori1_15', 'cg yoshinori1_16', 'cg yoshinori1_17',
        'cg yoshinori1_18', 'cg yoshinori1_19', 'cg yoshinori1_20', 'cg yoshinori1_21', 'cg yoshinori1_22',
        'cg yoshinori1_23', 'cg yoshinori1_24', 'cg yoshinori1_25', 'cg yoshinori1_26', 'cg yoshinori1_27',
        'cg yoshinori1_28', 'cg yoshinori1_29', 'cg yoshinori1_30', 'cg yoshinori1_31', 'cg yoshinori1_32',
        'cg yoshinori1_33', 'cg yoshinori1_34', 'cg climb1', 'cg climb2', 'cg climb3', 'cg beach_1', 'cg beach_2',
        'cg beach_3', 'cg beach_4', 'cg beach_5', 'cg beach_6', 'cg journalburn_1', 'cg journalburn_2',
        'cg journalburn_3', 'cg journalburn_4', 'cg journalburn_5', 'cg resolution1', 'cg resolution2',
        'cg resolution3', 'cg resolution4', 'cg resolution5', 'cg resolution6', 'cg resolution7',
        'cg resolution8', 'cg resolution9', 'cg resolution10', 'cg resolution11', 'cg resolution12',
        'cg resolution13', 'cg resolution14', 'cg resolution15', 'cg grouphug1', 'cg grouphug2', 'cg campfire',
        'cg keitaro1_1', 'cg keitaro1_2', 'cg keitaro1_3', 'cg keitaro1_4', 'cg keitaro1_5', 'cg keitaro1_6',
        'cg keitaro1_7', 'cg keitaro1_8', 'cg keitaro1_9', 'cg keitaro1_10', 'cg keitaro1_11', 'cg keitaro1_12',
    ],
    "hiro": [
        'cg hiro1', 'cg hiro2', 'cg hiro2_1', 'cg hiro2_2', 'cg hiro2_3', 'cg hiro2_4', 'cg hiro2_5',
        'cg hiro2_6', 'cg hiro2_7', 'cg hiro2_8', 'cg hiro2_9', 'cg hiro2_10', 'cg hiro2_11', 'cg hiro2_12',
        'cg hiro2_13', 'cg hiro2_14', 'cg hiro2_15', 'cg hiro2_16', 'cg hiro2_17', 'cg hiro2_18', 'cg hiro3_1',
        'cg hiro3_2', 'cg hiro3_3', 'cg hiro3_4', 'cg hiro3_5', 'cg hiro3_6', 'cg hiro3_7', 'cg hiro3_8',
        'cg hiro3_9', 'cg hiro3_10', 'cg hiro3_11', 'cg hiro3_12', 'cg hiro4_1', 'cg hiro4_2', 'cg hiro4_3',
        'cg hiro4_4', 'cg climbh1', 'cg climbh2', 'cg climbh3', 'sx hiro1_1', 'sx hiro1_2', 'sx hiro1_3',
        'sx hiro1_4', 'sx hiro1_5', 'sx hiro1_6', 'sx hiro1_7', 'sx hiro1_8', 'sx hiro2_1', 'sx hiro2_2',
        'sx hiro2_3', 'sx hiro2_4', 'sx hiro2_5', 'sx hiro2_6', 'sx hiro2_7', 'sx hiro2_8', 'sx hiro2_9',
        'sx hiro2_10', 'sx hiro2_11', 'sx hiro2_12', 'sx hiro2_13', 'sx hiro3_1', 'sx hiro3_2', 'sx hiro3_3',
        'sx hiro3_4', 'sx hiro3_5', 'sx hiro3_6', 'sx hiro3_7', 'sx hiro3_8', 'sx hiro3_9', 'sx hiro3_10',
        'sx hiro3_11', 'sx hiro3_12', 'cg hiro5_1', 'cg hiro5_2', 'cg hiro5_3', 'cg hiro5_4', 'cg hiro5_5',
        'cg hiro5_6', 'cg hiro5_7', 'cg hiro5_8', 'cg hiro5_9', 'cg hiro5_10', 'cg hiro5_11', 'cg hiro5_12',
        'cg hiro5_13', 'cg hiro5_14', 'cg hiro5_15', 'cg hiro5_16', 'cg hiro5_17', 'cg hiro5_18', 'cg hiro5_19',
        'cg hiro6_1', 'cg hiro6_2', 'cg hiro6_3', 'sx hiro4_1', 'sx hiro4_2', 'sx hiro4_3', 'sx hiro4_4',
        'sx hiro4_5', 'sx hiro4_6', 'sx hiro4_7', 'sx hiro4_8', 'sx hiro4_9', 'sx hiro4_10', 'sx hiro4_11',
        'sx hiro4_12', 'sx hiro4_13', 'sx hiro5_1', 'sx hiro5_2', 'sx hiro5_3', 'sx hiro5_4', 'sx hiro5_5',
        'sx hiro5_6', 'sx hiro5_7', 'sx hiro5_8', 'sx hiro5_9', 'sx hiro5_10', 'sx hiro5_11', 'sx hiro5_12',
        'sx hiro5_13', 'cg hiro7_1', 'cg hiro7_2', 'cg hiro7_3', 'cg hiro7_4', 'cg hiro7_5', 'cg hiro7_6',
        'cg hiro7_7', 'cg hiro7_8', 'sx hiro6_1', 'sx hiro6_2', 'sx hiro6_3', 'sx hiro6_4', 'sx hiro6_5',
        'sx hiro6_6', 'sx hiro6_7', 'sx hiro6_8', 'sx hiro6_9', 'sx hiro6_10', 'sx hiro6_11', 'sx hiro6_12',
        'sx hiro7_1', 'sx hiro7_2', 'sx hiro7_3', 'sx hiro7_4', 'sx hiro7_5', 'sx hiro7_6', 'sx hiro7_7',
        'sx hiro7_8', 'sx hiro7_9', 'sx hiro7_10', 'sx hiro7_11', 'sx hiro7_12', 'cg hiro3v2_1', 'cg hiro3v2_2',
        'cg hiro3v2_3a', 'cg hiro3v2_3b', 'cg hiro3v2_3c', 'cg hiro3v2_4a', 'cg hiro3v2_4b', 'cg hiro3v2_5a',
        'cg hiro3v2_5b', 'cg hiro3v2_5c', 'cg hiro3v2_5d', 'cg hiro3v2_6a', 'cg hiro3v2_6b', 'cg hiro3v2_6c',
        'cg hiro3v2_6d', 'cg hiro3v2_6e', 'cg hiro3v2_6f', 'sx hiro8_1', 'sx hiro8_2', 'sx hiro8_3', 'sx hiro8_4',
        'sx hiro8_5', 'sx hiro8_6', 'sx hiro8_7', 'sx hiro8_8', 'sx hiro8_9', 'sx hiro8_10', 'sx hiro8_11',
        'sx hiro8_12', 'sx hiro8_13', 'sx hiro8_14', 'sx hiro8_15', 'sx hiro8_16', 'sx hiro8_17', 'sx hiro8_18',
        'sx hiro9_1', 'sx hiro9_a1', 'sx hiro9_a2', 'sx hiro9_a3', 'sx hiro9_a4', 'sx hiro9_a5', 'sx hiro9_a6',
        'sx hiro9_a7', 'sx hiro9_a8', 'sx hiro9_a9', 'sx hiro9_b1', 'sx hiro9_b2', 'sx hiro9_b3', 'sx hiro9_b4',
        'sx hiro9_b5', 'sx hiro9_b6', 'sx hiro9_b7', 'sx hiro9_b8', 'sx hiro9_b9', 'sx hiro9_c1', 'sx hiro9_c2',
        'sx hiro9_c3', 'sx hiro9_c4', 'sx hiro9_c5', 'sx hiro9_c6', 'sx hiro9_c7', 'sx hiro9_c8', 'sx hiro9_c9',
        'sx hiro9_d1', 'sx hiro9_d2', 'sx hiro9_d3', 'sx hiro9_d4', 'sx hiro9_d5', 'sx hiro9_d6', 'sx hiro9_d7',
        'sx hiro9_d8', 'sx hiro9_d9', 'sx hiro10_1', 'sx hiro10_2', 'sx hiro10_3', 'sx hiro10_4', 'sx hiro10_5',
        'sx hiro10_6', 'sx hiro10_7', 'sx hiro10_8', 'sx hiro10_9', 'sx hiro10_10', 'sx hiro10_11',
        'sx hiro10_12', 'sx hiro10_13', 'sx hiro10_14', 'sx hiro10_15', 'sx hiro10_16', 'sx hiro10_17',
        'cg hiro8_1', 'cg hiro8_2', 'cg hiro8_3', 'cg hiro8_4', 'cg hiro8_5', 'cg hiro8_6', 'cg hiro8_7',
        'cg hiro8_8', 'cg hiro8_9', 'cg hiro8_10', 'cg hiro8_11', 'cg hiro8_12', 'cg hiro8_13', 'cg hiro8_14',
        'cg hiro8_15', 'cg hiro8_16', 'cg hiro8_17', 'cg hiro8_18', 'cg hiro9_1', 'cg hiro9_2', 'cg hiro9_3',
        'cg hiro9_4', 'cg hiro9_5', 'cg hiro9_6', 'cg hiro9_7', 'cg hiro9_8', 'cg hiro9_9', 'cg hiro9_10',
        'cg hiro9_11', 'cg hiro9_12', 'cg hiro9_13', 'cg hiro9_14', 'cg hiro9_15', 'cg hiro9_16', 'cg hiro9_17',
        'cg hiro9_18', 'cg hiro9_19', 'cg hiro9_20', 'cg hiro9_21', 'sx hiro11_1', 'sx hiro11_2', 'sx hiro11_3',
        'sx hiro11_4', 'sx hiro11_5', 'sx hiro11_6', 'sx hiro11_7', 'sx hiro11_8', 'sx hiro11_9', 'sx hiro11_10',
        'sx hiro11_11', 'sx hiro11_12', 'sx hiro11_13', 'sx hiro11_14', 'sx hiro12_1', 'sx hiro12_2',
        'sx hiro12_3', 'sx hiro12_4', 'sx hiro12_5', 'sx hiro12_6', 'sx hiro12_7', 'sx hiro12_8', 'sx hiro12_9',
        'cg hiro10',
    ],
    "hunter": [
        'cg hunter1', 'cg hunter2', 'cg hunter3', 'cg hunter4', 'cg hunter2_1', 'cg hunter2_2', 'cg hunter2_3',
        'cg hunter2_4', 'cg hunter2_5', 'cg hunter2_6', 'cg hunter2_7', 'cg hunter2_8', 'cg hunter2_9',
        'cg hunter2_10', 'cg hunter2_11', 'cg hunter2_12', 'cg hunter2_13', 'cg hunter2_14', 'cg hunter2_15',
        'cg hunter2_16', 'cg hunter2_17', 'cg hunter2_18', 'cg hunter2_19', 'cg hunter2_20', 'cg hunter2_21',
        'cg hunter2_22', 'cg hunter2_23', 'cg hunter3_1', 'cg hunter3_2', 'cg hunter3_3', 'cg hunter3_4',
        'cg hunter3_5', 'cg hunter3_6', 'cg hunter3_7', 'cg hunter3_8', 'cg hunter3_9', 'cg hunter3_10',
        'cg hunter4_1', 'cg hunter4_2', 'cg hunter4_3', 'cg hunter4_4', 'cg hunter4_5', 'cg climbu1',
        'cg climbu2', 'cg climbu3', 'sx hunter1_1', 'sx hunter1_2', 'sx hunter1_3', 'sx hunter1_4',
        'sx hunter1_5', 'sx hunter1_6', 'sx hunter1_7', 'sx hunter1_8', 'cg hunter5_1', 'cg hunter5_2',
        'cg hunter5_3', 'cg hunter5_4', 'cg hunter5_5', 'cg hunter5_6', 'sx hunter2_1', 'sx hunter2_2',
        'sx hunter2_3', 'sx hunter2_4', 'sx hunter2_5', 'sx hunter2_6', 'sx hunter2_7', 'sx hunter2_8',
        'sx hunter2_9', 'sx hunter2_10', 'sx hunter2_11', 'sx hunter2_12', 'sx hunter2_13', 'sx hunter2_14',
        'sx hunter2_15', 'sx hunter2_16', 'sx hunter2_17', 'sx hunter3_1', 'sx hunter3_2', 'sx hunter3_3',
        'sx hunter3_4', 'sx hunter3_5', 'sx hunter3_6', 'sx hunter3_7', 'sx hunter3_8', 'sx hunter3_9',
        'sx hunter3_10', 'sx hunter3_11', 'sx hunter3_12', 'sx hunter4_1', 'sx hunter4_2', 'sx hunter4_3',
        'sx hunter4_4', 'sx hunter4_5', 'sx hunter4_6', 'sx hunter4_7', 'sx hunter4_8', 'sx hunter4_9',
        'sx hunter4_10', 'sx hunter4_11', 'sx hunter4_12', 'sx hunter4_13', 'sx hunter5_1', 'sx hunter5_2',
        'sx hunter5_3', 'sx hunter5_4', 'sx hunter5_5', 'sx hunter5_6', 'sx hunter5_7', 'sx hunter5_8',
        'sx hunter5_9', 'sx hunter5_10', 'sx hunter5_11', 'sx hunter5_12', 'sx hunter5_13', 'sx hunter5_14',
        'sx hunter5_15', 'sx hunter5_16', 'sx hunter5_17', 'cg hunter6_1', 'cg hunter6_2', 'cg hunter6_3',
        'cg hunter6_4', 'cg hunter6_5', 'cg hunter6_6', 'cg hunter6_7', 'cg hunter6_8', 'cg hunter6_9',
        'cg hunter6_10', 'cg hunter6_11', 'cg hunter6_12', 'cg hunter6_13', 'cg hunter6_14', 'cg hunter6_15',
        'cg hunter6_16', 'cg hunter6_17', 'cg hunter6_18', 'cg hunter6_19', 'cg hunter7_1', 'cg hunter7_2',
        'sx hunter6_1', 'sx hunter6_2', 'sx hunter6_3', 'sx hunter6_4', 'sx hunter6_5', 'sx hunter6_6',
        'sx hunter6_7', 'sx hunter6_8', 'sx hunter6_9', 'sx hunter6_10', 'sx hunter6_11', 'sx hunter6_12',
        'sx hunter6_13', 'sx hunter6_14', 'sx hunter6_15', 'sx hunter6_16', 'sx hunter6_17', 'sx hunter6_18',
        'sx hunter7_1', 'sx hunter7_2', 'sx hunter7_3', 'sx hunter7_4', 'sx hunter7_5', 'sx hunter7_6',
        'sx hunter7_7', 'sx hunter7_8', 'sx hunter7_9', 'sx hunter7_10', 'sx hunter7_11', 'sx hunter7_12',
        'cg hunter3v2_1', 'cg hunter3v2_2', 'cg hunter3v2_3', 'cg hunter3v2_4', 'cg hunter3v2_5',
        'cg hunter3v2_6', 'cg hunter3v2_7', 'cg hunter3v2_8', 'cg hunter3v2_9', 'cg hunter3v2_10', 'cg hunter8_1',
        'sx hunter8_1', 'sx_hunter_8a_1', 'sx_hunter_8a_2', 'sx_hunter_8a_3', 'sx_hunter_8a_4', 'sx_hunter_8a_5',
        'sx_hunter_8b_1', 'sx_hunter_8b_2', 'sx_hunter_8b_3', 'sx_hunter_8b_4', 'sx_hunter_8c_1',
        'sx_hunter_8c_2', 'sx_hunter_8c_3', 'sx_hunter_8c_4', 'sx_hunter_8d_1', 'sx_hunter_8d_2',
        'sx_hunter_8d_3', 'sx_hunter_8d_4', 'sx hunter8e_1', 'sx hunter8e_2', 'sx hunter8e_3', 'sx hunter8e_4',
        'sx hunter8e_5', 'sx hunter8e_6', 'sx hunter8e_7', 'sx hunter8e_8', 'sx hunter8e_9', 'sx hunter8e_10',
        'sx hunter8e_11', 'sx hunter9_1', 'sx hunter9_2', 'sx hunter9_3', 'sx hunter9_4', 'sx hunter9_5',
        'sx hunter9_6', 'sx hunter9_7', 'sx hunter9_8', 'sx hunter9_9', 'sx hunter9_10', 'sx hunter9_11',
        'sx hunter9_12', 'sx hunter9_13', 'sx hunter9_14', 'sx hunter10_1', 'sx hunter10_2', 'sx hunter10_3',
        'sx hunter10_4', 'sx hunter10_5', 'sx hunter10_6', 'sx hunter10_7', 'sx hunter10_8', 'sx hunter10_9',
        'sx hunter10_10', 'sx hunter10_11', 'sx hunter10_12', 'sx hunter10_13', 'sx hunter10_14',
        'sx hunter10_15', 'sx hunter10_16', 'sx hunter10_17', 'sx hunter10_18', 'sx hunter10_19',
        'sx hunter10_20', 'sx hunter10_21', 'sx hunter10_22', 'sx hunter10_23', 'sx hunter10_24',
        'sx hunter10_25', 'sx hunter10_26', 'cg hunter9_1', 'cg hunter9_2', 'cg hunter9_3', 'cg hunter9_4',
        'cg hunter9_5', 'cg hunter9_6', 'cg hunter9_7', 'cg hunter9_8', 'cg hunter9_9', 'cg hunter9_10',
        'cg hunter9_11', 'cg hunter9_12', 'cg hunter9_13', 'cg hunter9_14', 'cg hunter9_15', 'cg hunter9_16',
        'cg hunter9_17', 'sx_hunter_11_1', 'sx_hunter_11_2', 'sx_hunter_11_3', 'sx_hunter_11_4', 'sx_hunter_11_5',
        'sx_hunter_11_6', 'sx_hunter_11_7', 'sx_hunter_11_8', 'sx_hunter_11_9', 'sx_hunter_11_10',
        'sx_hunter_11_11', 'sx_hunter_11_12', 'sx_hunter_11_13', 'sx_hunter_11_14', 'sx_hunter_11_15',
        'sx hunter12_1', 'sx hunter12_2', 'sx hunter12_3', 'sx hunter12_4', 'sx hunter12_5', 'sx hunter12_6',
        'sx hunter12_7', 'sx hunter12_8', 'sx hunter12_9', 'sx hunter12_10', 'sx hunter12_11', 'sx hunter12_12',
        'sx hunter12_13', 'sx hunter12_14', 'sx hunter12_15', 'sx hunter12_16', 'cg hunter10',
    ],
    "yoichi": [
        'cg yoichi1', 'cg yoichi2', 'cg yoichi2_1', 'cg yoichi2_2', 'cg yoichi2_3', 'cg yoichi2_4',
        'cg yoichi2_5', 'cg yoichi2_6', 'cg yoichi2_7', 'cg yoichi2_8', 'cg yoichi2_9', 'cg yoichi2_10',
        'cg yoichi2_11', 'cg yoichi2_12', 'cg yoichi2_13', 'cg yoichi2_14', 'cg yoichi2_15', 'cg yoichi2_16',
        'cg yoichi2_17', 'cg yoichi2_18', 'cg yoichi2_19', 'cg yoichi2_20', 'cg yoichi3_1', 'cg yoichi3_2',
        'cg yoichi3_3', 'cg yoichi3_4', 'cg yoichi3_5', 'cg yoichi3_6', 'cg yoichi4_1', 'cg yoichi4_2',
        'cg yoichi4_3', 'cg climby1', 'cg climby2', 'cg climby3', 'sx yoichi1_1', 'sx yoichi1_2', 'sx yoichi1_3',
        'sx yoichi1_4', 'sx yoichi1_5', 'sx yoichi1_6', 'sx yoichi1_7', 'sx yoichi1_8', 'sx yoichi1_9',
        'sx yoichi1_10', 'sx yoichi1_11', 'sx yoichi1_12', 'sx yoichi1_13', 'sx yoichi1_14', 'sx yoichi1_15',
        'sx yoichi2_1', 'sx yoichi2_2', 'sx yoichi2_3', 'sx yoichi2_4', 'sx yoichi2_5', 'sx yoichi2_6',
        'sx yoichi2_7', 'sx yoichi2_8', 'sx yoichi2_9', 'sx yoichi2_10', 'sx yoichi2_11', 'sx yoichi2_12',
        'sx yoichi2_13', 'sx yoichi2_14', 'sx yoichi2_15', 'sx yoichi2_16', 'sx yoichi2_17', 'sx yoichi3_1',
        'sx yoichi3_2', 'sx yoichi3_3', 'sx yoichi3_4', 'sx yoichi3_5', 'sx yoichi3_6', 'sx yoichi3_7',
        'sx yoichi3_8', 'sx yoichi3_9', 'sx yoichi3_10', 'sx yoichi3_11', 'sx yoichi3_12', 'sx yoichi3_13',
        'cg yoichi5_1', 'cg yoichi5_2', 'cg yoichi5_3', 'cg yoichi5_4', 'cg yoichi5_5', 'cg yoichi5_6',
        'cg yoichi5_7', 'cg yoichi5_8', 'cg yoichi5_9', 'cg yoichi5_10', 'cg yoichi5_11', 'cg yoichi5_12',
        'cg yoichi5_13', 'cg yoichi5_14', 'cg yoichi5_15', 'cg yoichi5_16', 'cg yoichi5_17', 'cg yoichi5_19',
        'cg yoichi5_20', 'cg yoichi5_21', 'cg yoichi6_1', 'cg yoichi6_2', 'cg yoichi6_3', 'sx yoichi4_1',
        'sx yoichi4_2', 'sx yoichi4_3', 'sx yoichi4_4', 'sx yoichi4_5', 'sx yoichi4_6', 'sx yoichi4_7',
        'sx yoichi4_8', 'sx yoichi4_9', 'sx yoichi4_10', 'sx yoichi4_11', 'sx yoichi4_12', 'sx yoichi4_13',
        'sx yoichi4_14', 'sx yoichi4_15', 'sx yoichi4_16', 'sx yoichi5_1', 'sx yoichi5_2', 'sx yoichi5_3',
        'sx yoichi5_4', 'sx yoichi5_5', 'sx yoichi5_6', 'sx yoichi5_7', 'sx yoichi5_8', 'sx yoichi5_9',
        'sx yoichi5_10', 'sx yoichi5_11', 'sx yoichi5_12', 'cg yoichi7_1', 'cg yoichi7_2', 'cg yoichi7_3',
        'cg yoichi7_4', 'cg yoichi7_5', 'cg yoichi7_6', 'cg yoichi7_7', 'sx yoichi6_1', 'sx yoichi6_2',
        'sx yoichi6_3', 'sx yoichi6_4', 'sx yoichi6_5', 'sx yoichi6_6', 'sx yoichi6_7', 'sx yoichi6_8',
        'sx yoichi6_9', 'sx yoichi6_10', 'sx yoichi6_11', 'sx yoichi6_12', 'sx yoichi6_13', 'sx yoichi6_14',
        'sx yoichi6_15', 'sx yoichi7_1', 'sx yoichi7_2', 'sx yoichi7_3', 'sx yoichi7_4', 'sx yoichi7_5',
        'sx yoichi7_6', 'sx yoichi7_7', 'sx yoichi7_8', 'sx yoichi7_9', 'sx yoichi7_10', 'sx yoichi7_11',
        'sx yoichi7_12', 'sx yoichi7_13', 'sx yoichi7_14', 'sx yoichi7_15', 'sx yoichi7_16', 'sx yoichi7_17',
        'sx yoichi7_18', 'sx yoichi7_19', 'cg yoichi32_1', 'cg yoichi32_2', 'cg yoichi32_3', 'cg yoichi32_4',
        'cg yoichi32_5', 'cg yoichi32_6', 'cg yoichi32_7', 'cg yoichi32_8', 'cg yoichi32_9', 'sx yoichi_8_1',
        'sx yoichi_8_2', 'sx yoichi_8_3', 'sx yoichi_8_4', 'sx yoichi_8_5', 'sx yoichi_8_6', 'sx yoichi_8_7',
        'sx yoichi_8_8', 'sx yoichi_8_9', 'sx yoichi_8_10', 'sx yoichi_8_11', 'sx yoichi_8_1b', 'sx yoichi_8_2b',
        'sx yoichi_8_3b', 'sx yoichi_8_4b', 'sx yoichi_8_5b', 'sx yoichi_8_6b', 'sx yoichi_8_7b',
        'sx yoichi_8_8b', 'sx yoichi9_1', 'sx yoichi9_2', 'sx yoichi9_3a', 'sx yoichi9_4a', 'sx yoichi9_5a',
        'sx yoichi9_6a', 'sx yoichi9_7a', 'sx yoichi9_8a', 'sx yoichi9_9a', 'sx yoichi9_10a', 'sx yoichi9_11a',
        'sx yoichi9_12a', 'sx yoichi9_13a', 'sx yoichi9_14a', 'sx yoichi9_15a', 'sx yoichi9_16a',
        'sx yoichi9_17a', 'sx yoichi9_3b', 'sx yoichi9_4b', 'sx yoichi9_5b', 'sx yoichi9_6b', 'sx yoichi9_7b',
        'sx yoichi9_8b', 'sx yoichi9_9b', 'sx yoichi9_10b', 'sx yoichi9_11b', 'sx yoichi9_12b', 'sx yoichi9_13b',
        'sx yoichi9_14b', 'sx yoichi9_15b', 'sx yoichi9_16b', 'sx yoichi9_17b', 'sx yoichi9_3c', 'sx yoichi9_4c',
        'sx yoichi9_5c', 'sx yoichi9_6c', 'sx yoichi9_7c', 'sx yoichi9_8c', 'sx yoichi9_9c', 'sx yoichi9_10c',
        'sx yoichi9_11c', 'sx yoichi9_12c', 'sx yoichi9_13c', 'sx yoichi9_14c', 'sx yoichi9_15c',
        'sx yoichi9_16c', 'sx yoichi9_17c', 'sx yoichi9_3d', 'sx yoichi9_4d', 'sx yoichi9_5d', 'sx yoichi9_6d',
        'sx yoichi9_7d', 'sx yoichi9_8d', 'sx yoichi9_9d', 'sx yoichi9_10d', 'sx yoichi9_11d', 'sx yoichi9_12d',
        'sx yoichi9_13d', 'sx yoichi9_14d', 'sx yoichi9_15d', 'sx yoichi9_16d', 'sx yoichi9_17d',
        'sx yoichi9_18d', 'sx yoichi9_19d', 'sx yoichi10_1', 'sx yoichi10_2', 'sx yoichi10_3', 'sx yoichi10_4',
        'sx yoichi10_5', 'sx yoichi10_6', 'sx yoichi10_7', 'sx yoichi10_8', 'sx yoichi10_9', 'sx yoichi10_10',
        'sx yoichi10_11', 'sx yoichi10_12', 'sx yoichi10_13', 'sx yoichi10_14', 'sx yoichi10_15',
        'sx yoichi10_16', 'sx yoichi10_17', 'cg yoichi8_1', 'cg yoichi9_3', 'cg yoichi9_4', 'cg yoichi9_5',
        'cg yoichi9_6', 'cg yoichi9_7', 'cg yoichi9_8', 'cg yoichi9_9', 'cg yoichi9_10', 'cg yoichi9_11',
        'cg yoichi9_12', 'cg yoichi9_13', 'cg yoichi9_14', 'cg yoichi9_15', 'cg yoichi9_16', 'cg yoichi9_17',
        'cg yoichi9_18', 'cg yoichi9_19', 'cg yoichi9_20', 'cg yoichi9_21', 'cg yoichi9_22', 'cg yoichi9_23',
        'cg yoichi9_24', 'cg yoichi9_25', 'cg yoichi9_26', 'cg yoichi9_27', 'cg yoichi9_28', 'sx_yoichi_11_1',
        'sx_yoichi_11_2', 'sx_yoichi_11_3', 'sx_yoichi_11_4', 'sx_yoichi_11_5', 'sx_yoichi_11_6',
        'sx_yoichi_11_7', 'sx_yoichi_11_8', 'sx_yoichi_11_9', 'sx_yoichi_11_10', 'sx_yoichi_11_11',
        'sx_yoichi_11_12', 'sx_yoichi_11_13', 'sx_yoichi_11_14', 'cg yoichi9_be1', 'cg yoichi9_be2',
        'cg yoichi9_be3', 'cg yoichi9_be4', 'cg yoichi10', 'sx yoichi12_1', 'sx yoichi12_2', 'sx yoichi12_3',
        'sx yoichi12_4', 'sx yoichi12_5', 'sx yoichi12_6', 'sx yoichi12_7', 'sx yoichi12_8', 'sx yoichi12_9',
        'sx yoichi12_10', 'sx yoichi12_11', 'sx yoichi12_12', 'sx yoichi12_13', 'sx yoichi12_14',
    ],
    "natsumi": [
        'cg natsumi1', 'cg natsumi2', 'cg natsumi3', 'cg natsumi4', 'cg natsumi2_1', 'cg natsumi2_2',
        'cg natsumi2_3', 'cg natsumi2_4', 'cg natsumi2_5', 'cg natsumi2_6', 'cg natsumi2_7', 'cg natsumi2_8',
        'cg natsumi2_9', 'cg natsumi2_10', 'cg natsumi2_11', 'cg natsumi2_12', 'cg natsumi2_13', 'cg natsumi2_14',
        'cg natsumi2_15', 'cg natsumi2_16', 'cg natsumi2_17', 'cg natsumi2_18', 'cg natsumi2_19',
        'cg natsumi2_20', 'cg natsumi2_21', 'cg natsumi2_22', 'cg natsumi2_23', 'cg natsumi2_24', 'cg natsumi3_1',
        'cg natsumi3_2', 'cg natsumi3_3', 'cg natsumi3_4', 'cg natsumi3_5', 'cg natsumi3_6', 'cg natsumi3_7',
        'cg natsumi3_8', 'cg natsumi3_9', 'cg natsumi3_10', 'cg natsumi4_1', 'cg natsumi4_2', 'cg climbn1',
        'cg climbn2', 'cg climbn3', 'sx_natsumi_1_1', 'sx_natsumi_1_2', 'sx_natsumi_1_3', 'sx_natsumi_1_4',
        'sx_natsumi_1_5', 'sx_natsumi_1_6', 'sx_natsumi_1_7', 'sx_natsumi_1_8', 'sx_natsumi_1_9',
        'sx_natsumi_1_10', 'sx_natsumi_1_11', 'sx_natsumi_1_12', 'sx_natsumi_1_13', 'sx_natsumi_1_14',
        'sx_natsumi_1_15', 'sx_natsumi_1_16', 'sx_natsumi_1_17', 'sx_natsumi_1_18', 'sx_natsumi_1_19',
        'sx natsumi2_1', 'sx natsumi2_2', 'sx natsumi2_3', 'sx natsumi2_4', 'sx natsumi2_5', 'sx natsumi2_6',
        'sx natsumi2_7', 'sx natsumi2_8', 'sx natsumi2_9', 'sx natsumi2_10', 'sx natsumi2_11', 'sx natsumi2_12',
        'sx natsumi2_13', 'sx natsumi2_14', 'sx natsumi2_15', 'sx natsumi2_16', 'sx natsumi3_1', 'sx natsumi3_2',
        'sx natsumi3_3', 'sx natsumi3_4', 'sx natsumi3_5', 'sx natsumi3_6', 'sx natsumi3_7', 'sx natsumi3_8',
        'sx natsumi3_9', 'sx natsumi3_10', 'sx natsumi3_11', 'sx natsumi3_12', 'sx natsumi3_13', 'sx natsumi3_14',
        'sx natsumi3_15', 'cg natsumi5_1', 'cg natsumi5_2', 'cg natsumi5_3', 'cg natsumi5_4', 'cg natsumi5_5',
        'cg natsumi5_6', 'cg natsumi5_7', 'cg natsumi5_8', 'cg natsumi5_9', 'cg natsumi5_10', 'cg natsumi5_11',
        'cg natsumi5_12', 'cg natsumi5_13', 'cg natsumi5_14', 'cg natsumi5_15', 'cg natsumi5_16',
        'cg natsumi5_17', 'cg natsumi5_18', 'cg natsumi5_19', 'cg natsumi6_1', 'cg natsumi6_2', 'cg natsumi6_3',
        'sx natsumi4_1', 'sx natsumi4_2', 'sx natsumi4_3', 'sx natsumi4_4', 'sx natsumi4_5', 'sx natsumi4_6',
        'sx natsumi4_7', 'sx natsumi4_8', 'sx natsumi4_9', 'sx natsumi4_10', 'sx natsumi4_11', 'sx natsumi4_12',
        'sx natsumi4_13', 'sx natsumi4_14', 'sx_natsumi_5_1', 'sx_natsumi_5_2', 'sx_natsumi_5_3',
        'sx_natsumi_5_4', 'sx_natsumi_5_5', 'sx_natsumi_5_6', 'sx_natsumi_5_7', 'sx_natsumi_5_8',
        'sx_natsumi_5_9', 'sx_natsumi_5_10', 'sx_natsumi_5_11', 'sx_natsumi_5_12', 'sx_natsumi_5_13',
        'cg natsumi32_1', 'cg natsumi32_2', 'cg natsumi32_3', 'cg natsumi32_5', 'cg natsumi32_6',
        'cg natsumi32_8', 'cg natsumi32_9', 'cg natsumi32_10', 'cg natsumi32_7', 'cg natsumi32_4',
        'cg natsumi32_11', 'cg natsumi32_12', 'cg natsumi32_13', 'cg natsumi32_14', 'sx_natsumi_6a_1',
        'sx_natsumi_6a_2', 'sx_natsumi_6a_g1', 'sx_natsumi_6a_g2', 'sx_natsumi_6a_g3', 'sx_natsumi_6a_g4',
        'sx_natsumi_6a_g5', 'sx_natsumi_6b_1', 'sx_natsumi_6b_2', 'sx_natsumi_6b_3', 'sx_natsumi_6b_g1',
        'sx_natsumi_6b_g2', 'sx_natsumi_6b_g3', 'sx_natsumi_6b_g4', 'sx_natsumi_6b_g5', 'sx_natsumi_6b_g6',
        'sx_natsumi_6d_1', 'sx_natsumi_6d_g1', 'sx_natsumi_6d_g2', 'sx_natsumi_6d_g3', 'sx_natsumi_6d_g4',
        'sx_natsumi_6d_g5', 'sx_natsumi_6d_g6', 'sx_natsumi_6c_1', 'sx_natsumi_6c_g1', 'sx_natsumi_6c_g2',
        'sx_natsumi_6c_g3', 'sx_natsumi_6c_g4', 'sx_natsumi_6c_g5', 'sx_natsumi_6c_g6', 'sx natsumi7a_1',
        'sx natsumi7a_2', 'sx natsumi7a_3', 'sx natsumi7a_4', 'sx natsumi7a_5', 'sx natsumi7a_6',
        'sx natsumi7a_7', 'sx natsumi7a_8', 'sx natsumi7a_9', 'sx natsumi7a_10', 'sx natsumi7a_11',
        'sx natsumi7a_12', 'sx natsumi7a_13', 'sx natsumi7a_14', 'sx natsumi7a_15', 'sx natsumi7a_16',
        'sx natsumi7a_17', 'sx natsumi7b_1', 'sx natsumi7b_2', 'sx natsumi7b_3', 'sx natsumi7b_4',
        'sx natsumi7b_5', 'sx natsumi7b_6', 'sx natsumi7b_7', 'sx natsumi7b_8', 'sx natsumi7b_9',
        'sx natsumi7b_10', 'sx natsumi7b_11', 'sx natsumi7b_12', 'sx natsumi7b_13', 'sx natsumi7b_14',
        'sx natsumi7b_15', 'sx natsumi7b_16', 'sx natsumi7b_17', 'sx natsumi7c_1', 'sx natsumi7c_2',
        'sx natsumi7c_3', 'sx natsumi7c_4', 'sx natsumi7c_5', 'sx natsumi7c_6', 'sx natsumi7c_7',
        'sx natsumi7c_8', 'sx natsumi7c_9', 'sx natsumi7c_10', 'sx natsumi7c_11', 'sx natsumi7c_12',
        'sx natsumi7c_13', 'sx natsumi7c_14', 'sx natsumi7c_15', 'sx natsumi7c_16', 'sx natsumi7c_17',
        'sx natsumi7d_1', 'sx natsumi7d_2', 'sx natsumi7d_3', 'sx natsumi7d_4', 'sx natsumi7d_5',
        'sx natsumi7d_6', 'sx natsumi7d_7', 'sx natsumi7d_8', 'sx natsumi7d_9', 'sx natsumi7d_10',
        'sx natsumi7d_11', 'sx natsumi7d_12', 'sx natsumi7d_13', 'sx natsumi7d_14', 'sx natsumi7d_15',
        'sx natsumi7d_16', 'sx natsumi7d_17', 'cg natsumi8_1', 'cg natsumi8_2', 'cg natsumi8_3', 'cg natsumi8_4',
        'cg natsumi8_5', 'cg natsumi8_6', 'cg natsumi8_7', 'cg natsumi8_8', 'cg natsumi8_9', 'cg natsumi8_10',
        'cg natsumi8_11', 'cg natsumi8_12', 'cg natsumi8_13', 'cg natsumi8_14', 'cg natsumi8_15',
        'cg natsumi8_16', 'cg natsumi8_17', 'sx natsumi8_1', 'sx natsumi8_2', 'sx natsumi8_3', 'sx natsumi8_4',
        'sx natsumi8_5', 'sx natsumi8_6', 'sx natsumi8_7', 'sx natsumi8_8', 'sx natsumi8_9', 'sx natsumi8_10',
        'sx natsumi8_11', 'sx natsumi8_12', 'sx natsumi8_13', 'sx natsumi8_14', 'sx natsumi8_15',
        'sx_natsumi_9_1', 'sx_natsumi_9_2', 'sx_natsumi_9_3', 'sx_natsumi_9_4', 'sx_natsumi_9_5',
        'sx_natsumi_9_6', 'sx_natsumi_9_7', 'sx_natsumi_9_8', 'sx_natsumi_9_9', 'sx_natsumi_9_10',
        'sx_natsumi_9_11', 'sx_natsumi_9_12', 'sx_natsumi_9_13', 'sx_natsumi_9_14', 'sx_natsumi_9_15',
        'sx natsumi10_1', 'sx natsumi10_2', 'sx natsumi10_3', 'sx natsumi10_4', 'sx natsumi10_5',
        'sx natsumi10_6', 'sx natsumi10_7', 'sx natsumi10_8', 'sx natsumi10_9', 'sx natsumi10_10',
        'sx natsumi10_11', 'sx natsumi10_12', 'sx natsumi10_13', 'sx natsumi10_14', 'sx natsumi10_15',
        'sx natsumi10_16', 'sx natsumi10_17', 'cg natsumi9_1', 'cg natsumi9_2', 'cg natsumi9_3', 'cg natsumi9_4',
        'cg natsumi9_5', 'cg natsumi9_6', 'cg natsumi9_7', 'cg natsumi9_8', 'cg natsumi9_9', 'cg natsumi9_10',
        'cg natsumi9_11', 'cg natsumi9_12', 'cg natsumi9_13', 'cg natsumi9_14', 'cg natsumi9_15',
        'cg natsumi9_16', 'cg natsumi9_17', 'cg natsumi9_18', 'cg natsumi9_19', 'cg natsumi9_20',
        'cg natsumi9_21', 'cg natsumi9_22', 'cg natsumi9_23', 'cg natsumi9_24', 'cg natsumi9_25',
        'cg natsumi9_26', 'cg natsumi9_27', 'sx_natsumi_11_1', 'sx_natsumi_11_2', 'sx_natsumi_11_3',
        'sx_natsumi_11_4', 'sx_natsumi_11_5', 'sx_natsumi_11_6', 'sx_natsumi_11_7', 'sx_natsumi_11_8',
        'sx_natsumi_11_9', 'sx_natsumi_11_10', 'sx_natsumi_11_11', 'sx_natsumi_11_12', 'sx_natsumi_11_13',
        'sx_natsumi_11_14', 'sx_natsumi_11_15', 'sx_natsumi_11_16', 'sx_natsumi_11_17', 'cg natsumi10_1',
        'cg natsumi10_2', 'cg natsumi10_3', 'cg natsumi10_4', 'cg natsumi10_5', 'cg natsumi10_6',
        'cg natsumi10_7', 'cg natsumi10_8', 'cg natsumi10_9', 'cg natsumi10_10', 'cg natsumi10_11',
        'sx natsumi12_1', 'sx natsumi12_2', 'sx natsumi12_3', 'sx natsumi12_4', 'sx natsumi12_5',
        'sx natsumi12_6', 'sx natsumi12_7', 'sx natsumi12_8', 'sx natsumi12_9', 'sx natsumi12_10',
        'sx natsumi12_11', 'sx natsumi12_12', 'sx natsumi12_13', 'sx natsumi12_14', 'cg natsumi11',
    ],
    "taiga": [
        'cg taiga1', 'cg taiga2', 'cg taiga3', 'cg taiga4', 'cg taiga5', 'cg taiga6', 'cg taiga7', 'cg taiga2_1',
        'cg taiga2_2', 'cg taiga2_3', 'cg taiga2_4', 'cg taiga3_1', 'cg taiga3_2', 'cg taiga3_3', 'cg taiga3_4',
        'cg taiga3_5a', 'cg taiga3_6', 'cg taiga3_7', 'cg taiga3_8', 'cg taiga3_9', 'cg taiga3_10', 'cg taiga4_1',
        'cg taiga4_2', 'cg taiga4_3', 'cg taiga4_4', 'cg taiga4_5', 'cg taiga4_6', 'cg taiga4_7', 'cg taiga4_8',
        'cg taiga4_9', 'cg taiga4_10', 'cg taiga4_11', 'cg taiga4_12', 'cg taiga4_13', 'cg taiga4_14',
        'cg taiga4_15', 'cg taiga4_16', 'cg taiga4_17', 'cg taiga4_18', 'cg taiga4_19', 'sx taiga1_1',
        'sx taiga1_2', 'sx taiga1_3', 'sx taiga1_4', 'sx taiga1_5', 'sx taiga1_6', 'sx taiga1_7', 'sx taiga1_8',
        'sx taiga1_9', 'sx taiga1_10', 'sx taiga1_11', 'sx taiga1_12', 'sx taiga1_13', 'sx taiga2a_1',
        'sx taiga2a_2', 'sx taiga2a_3', 'sx taiga2a_4a1', 'sx taiga2a_4a2', 'sx taiga2a_4a3', 'sx taiga2a_4a4',
        'sx taiga2a_4a5', 'sx taiga2a_4a6', 'sx taiga2a_4a7', 'sx taiga2a_4a8', 'sx taiga2a_4a9',
        'sx taiga2a_4a10', 'sx taiga2a_4a11', 'sx taiga2a_4a12', 'sx taiga2a_4a13', 'sx taiga2a_4b1',
        'sx taiga2a_4b2', 'sx taiga2a_4b3', 'sx taiga2a_4b4', 'sx taiga2a_4b5', 'sx taiga2a_4b6',
        'sx taiga2a_4b7', 'sx taiga2a_4b8', 'sx taiga2a_4b9', 'sx taiga2a_4b10', 'sx taiga2a_4b11',
        'sx taiga2a_4c1', 'sx taiga2a_4c2', 'sx taiga2a_4c3', 'sx taiga2a_4c4', 'sx taiga2a_4c5',
        'sx taiga2a_4c6', 'sx taiga2a_4c7', 'sx taiga2a_4c8', 'sx taiga2a_4c9', 'sx taiga2a_4c10',
        'sx taiga2a_4c11', 'sx taiga2a_4c12', 'sx taiga2a_4c13', 'sx taiga2a_4c14', 'sx taiga2a_4c15',
        'sx taiga2a_4c16', 'sx taiga2a_4d1', 'sx taiga2a_4d2', 'sx taiga2a_4d3', 'sx taiga2a_4d4',
        'sx taiga2a_4d5', 'sx taiga2a_4d6', 'sx taiga2a_4d7', 'sx taiga2a_4d8', 'sx taiga2a_4d9',
        'sx taiga2a_4d10', 'sx taiga2a_4d11', 'sx taiga2a_4d12', 'sx taiga2a_4d13', 'sx taiga2a_4d14',
        'sx taiga2a_4d15', 'sx taiga2a_4d16', 'sx taiga2b_1', 'sx taiga2b_2', 'sx taiga2b_3', 'sx taiga2b_4c1',
        'sx taiga2b_4c2', 'sx taiga2b_4c3', 'sx taiga2b_4c4', 'sx taiga2b_4c5', 'sx taiga2b_4c6',
        'sx taiga2b_4c7', 'sx taiga2b_4c8', 'sx taiga2b_4c9', 'sx taiga2b_4c10', 'sx taiga2b_4c11',
        'sx taiga2b_4c12', 'sx taiga2b_4a13', 'sx taiga2b_4a14', 'sx taiga2b_4a15', 'sx taiga2b_4a16',
        'sx taiga2b_4a17', 'sx taiga2b_4a18', 'sx taiga2b_4a19', 'sx taiga2b_4c13', 'sx taiga2b_4c14',
        'sx taiga2b_4c15', 'sx taiga2b_4c16', 'sx taiga2b_4c17', 'sx taiga2b_4c18', 'sx taiga2b_4b1',
        'sx taiga2b_4b2', 'sx taiga2b_4b3', 'sx taiga2b_4b4', 'sx taiga2b_4b5', 'sx taiga2b_4b6',
        'sx taiga2b_4b7', 'sx taiga2b_4b8', 'sx taiga2b_4b9', 'sx taiga2b_4b10', 'sx taiga2b_4b11',
        'sx taiga2b_4b12', 'sx taiga2b_4b13', 'sx taiga2b_4b14', 'sx taiga2b_4d1', 'sx taiga2b_4d2',
        'sx taiga2b_4d3', 'sx taiga2b_4d4', 'sx taiga2b_4d5', 'sx taiga2b_4d6', 'sx taiga2b_4d7',
        'sx taiga2b_4d8', 'sx taiga2b_4d9', 'sx taiga2b_4d10', 'sx taiga2b_4d11', 'sx taiga2b_4d12',
        'sx taiga2b_4d13', 'sx taiga2b_4d14', 'sx taiga2b_4d15', 'sx taiga2b_4d16', 'sx taiga2b_4d17',
        'sx taiga2b_4d18', 'sx taiga2b_4d19', 'sx taiga2b_4d20', 'sx taiga2b_4d21', 'sx taiga2b_4d22',
        'sx taiga2b_4d23', 'sx taiga2b_4d24', 'sx taiga3a_1', 'sx taiga3a_2', 'sx taiga3a_3', 'sx taiga3a_4',
        'sx taiga3a_5', 'sx taiga3a_6', 'sx taiga3a_7', 'sx taiga3a_8', 'sx taiga3a_9', 'sx taiga3a_10',
        'sx taiga3a_11', 'sx taiga3a_12', 'sx taiga3a_13', 'sx taiga3a_14', 'sx taiga3a_15', 'sx taiga3a_16',
        'sx taiga3a_17', 'sx taiga3b_1', 'sx taiga3b_2', 'sx taiga3b_3', 'sx taiga3b_4', 'sx taiga3b_5',
        'sx taiga3b_6', 'sx taiga3b_7', 'sx taiga3b_8', 'sx taiga3b_9', 'sx taiga3b_10', 'sx taiga3b_11',
        'sx taiga3b_12', 'sx taiga3b_13', 'sx taiga3b_14', 'sx taiga3b_15', 'sx taiga3b_16', 'sx taiga3b_17',
        'cg taiga5_1', 'cg taiga5_2', 'cg taiga5_3', 'cg taiga5_4', 'cg taiga5_5', 'cg taiga5_6a', 'cg taiga5_6b',
        'cg taiga5_7', 'cg taiga5_8', 'cg taiga5_9', 'cg taiga5_10', 'cg taiga5_11', 'cg taiga5_12',
        'cg taiga5_13', 'cg taiga5_14', 'cg taiga5_15', 'cg taiga5_16', 'cg taiga5_17', 'cg taiga5_18',
        'cg taiga5_19', 'cg taiga5_20', 'cg taiga5_21', 'cg taiga5_22', 'cg taiga5_23', 'cg taiga5_24',
        'cg taiga5_25', 'cg taiga5_26', 'cg taiga5_27', 'cg taiga5_28', 'cg taiga5_29', 'cg taiga5_30',
        'cg taiga5_31', 'cg taiga5_32', 'cg taiga5_33', 'cg taiga5_34', 'cg taiga5_35', 'cg taiga5_36',
        'cg taiga5_37', 'cg taiga6a_1', 'cg taiga6a_2', 'cg taiga6b_1', 'cg taiga6b_2', 'sx taiga4a_1',
        'sx taiga4a_2', 'sx taiga4a_3', 'sx taiga4a_4', 'sx taiga4a_5', 'sx taiga4a_6', 'sx taiga4a_7',
        'sx taiga4a_8', 'sx taiga4a_9', 'sx taiga4b_1', 'sx taiga4b_2', 'sx taiga4b_3', 'sx taiga4b_4',
        'sx taiga4b_5', 'sx taiga4b_6', 'sx taiga4b_7', 'sx taiga4b_8', 'sx taiga4b_9', 'sx taiga5a_1',
        'sx taiga5a_2', 'sx taiga5a_3', 'sx taiga5a_4', 'sx taiga5a_5', 'sx taiga5a_6', 'sx taiga5a_7',
        'sx taiga5a_8', 'sx taiga5a_9', 'sx taiga5a_10', 'sx taiga5a_11', 'sx taiga5a_12', 'sx taiga5a_13',
        'sx taiga5b_1', 'sx taiga5b_2', 'sx taiga5b_3', 'sx taiga5b_4', 'sx taiga5b_5', 'sx taiga5b_6',
        'sx taiga5b_7', 'sx taiga5b_8', 'sx taiga5b_9', 'sx taiga5b_10', 'sx taiga5b_11', 'sx taiga5b_12',
        'sx taiga5b_13', 'sx taiga5b_14', 'sx taiga5b_15', 'cg taiga3v2_1', 'cg taiga3v2_2', 'cg taiga3v2_3',
        'cg taiga3v2_4', 'cg taiga3v2_5', 'cg taiga3v2_6', 'cg taiga3v2_7', 'cg taiga3v2_8', 'cg taiga3v2_9',
        'cg taiga3v2_10', 'cg taiga3v2_11', 'cg taiga3v2_12a_1', 'cg taiga3v2_12a_2', 'cg taiga3v2_12a_3',
        'cg taiga3v2_12a_4', 'cg taiga3v2_12a_5', 'cg taiga3v2_12a_6', 'cg taiga3v2_12a_7', 'cg taiga3v2_12b_1',
        'cg taiga3v2_12b_2', 'cg taiga3v2_12b_3', 'cg taiga3v2_12b_4', 'cg taiga3v2_12b_5', 'cg taiga3v2_12b_6',
        'cg taiga3v2_12b_7', 'cg taiga3v2_12c_1', 'cg taiga3v2_12c_2', 'cg taiga3v2_12c_3', 'cg taiga3v2_12c_4',
        'cg taiga3v2_12c_5', 'cg taiga3v2_12c_6', 'cg taiga3v2_12c_7', 'cg taiga3v2_12d_1', 'cg taiga3v2_12d_2',
        'cg taiga3v2_12d_3', 'cg taiga3v2_12d_4', 'cg taiga3v2_12d_5', 'cg taiga3v2_12d_6', 'cg taiga3v2_12d_7',
        'cg taiga3v2_12d_8', 'sx taiga6a_1', 'sx taiga6a_2', 'sx taiga6a_3a', 'sx taiga6a_4a', 'sx taiga6a_5a',
        'sx taiga6a_6a', 'sx taiga6a_7a', 'sx taiga6a_8a', 'sx taiga6a_9a', 'sx taiga6a_10a', 'sx taiga6a_11a',
        'sx taiga6a_12a', 'sx taiga6a_13a', 'sx taiga6a_14a', 'sx taiga6a_15a', 'sx taiga6a_16a',
        'sx taiga6a_17a', 'sx taiga6a_18a', 'sx taiga6a_19a', 'sx taiga6a_20a', 'sx taiga6a_21a',
        'sx taiga6a_22a', 'sx taiga6a_23a', 'sx taiga6a_24a', 'sx taiga6a_25a', 'sx taiga6a_3b', 'sx taiga6a_4b',
        'sx taiga6a_5b', 'sx taiga6a_6b', 'sx taiga6a_7b', 'sx taiga6a_8b', 'sx taiga6a_9b', 'sx taiga6a_10b',
        'sx taiga6a_11b', 'sx taiga6a_12b', 'sx taiga6a_13b', 'sx taiga6a_14b', 'sx taiga6a_15b',
        'sx taiga6a_16b', 'sx taiga6a_17b', 'sx taiga6a_18b', 'sx taiga6a_19b', 'sx taiga6a_20b',
        'sx taiga6a_21b', 'sx taiga6a_22b', 'sx taiga6a_23b', 'sx taiga6a_24b', 'sx taiga6a_25b', 'sx taiga6a_2c',
        'sx taiga6a_3cd', 'sx taiga6a_4c', 'sx taiga6a_5c', 'sx taiga6a_6c', 'sx taiga6a_7c', 'sx taiga6a_8c',
        'sx taiga6a_9c', 'sx taiga6a_10c', 'sx taiga6a_11c', 'sx taiga6a_12c', 'sx taiga6a_13c', 'sx taiga6a_14c',
        'sx taiga6a_15c', 'sx taiga6a_16c', 'sx taiga6a_17c', 'sx taiga6a_18c', 'sx taiga6a_19c',
        'sx taiga6a_20c', 'sx taiga6a_21c', 'sx taiga6a_22c', 'sx taiga6a_23c', 'sx taiga6a_24c',
        'sx taiga6a_25c', 'sx taiga6a_26c', 'sx taiga6a_27c', 'sx taiga6a_28c', 'sx taiga6a_29c', 'sx taiga6a_2d',
        'sx taiga6a_4d', 'sx taiga6a_5d', 'sx taiga6a_6d', 'sx taiga6a_7d', 'sx taiga6a_8d', 'sx taiga6a_9d',
        'sx taiga6a_10d', 'sx taiga6a_11d', 'sx taiga6a_12d', 'sx taiga6a_13d', 'sx taiga6a_14d',
        'sx taiga6a_15d', 'sx taiga6a_17d', 'sx taiga6a_18d', 'sx taiga6a_19d', 'sx taiga6a_20d',
        'sx taiga6a_21d', 'sx taiga6a_22d', 'sx taiga6a_23d', 'sx taiga6a_24d', 'sx taiga6a_25d',
        'sx taiga6a_26d', 'sx taiga6a_27d', 'sx taiga6a_28d', 'sx taiga6a_29d', 'sx taiga6b_1', 'sx taiga6b_2',
        'sx taiga6b_3a', 'sx taiga6b_4a', 'sx taiga6b_5a', 'sx taiga6b_6a', 'sx taiga6b_7a', 'sx taiga6b_8a',
        'sx taiga6b_9a', 'sx taiga6b_10a', 'sx taiga6b_11a', 'sx taiga6b_12a', 'sx taiga6b_13a', 'sx taiga6b_14a',
        'sx taiga6b_15a', 'sx taiga6b_16a', 'sx taiga6b_17a', 'sx taiga6b_18a', 'sx taiga6b_19a',
        'sx taiga6b_20a', 'sx taiga6b_21a', 'sx taiga6b_22a', 'sx taiga6b_23a', 'sx taiga6b_24a', 'sx taiga6b_3b',
        'sx taiga6b_4b', 'sx taiga6b_5b', 'sx taiga6b_6b', 'sx taiga6b_7b', 'sx taiga6b_8b', 'sx taiga6b_9b',
        'sx taiga6b_10b', 'sx taiga6b_11b', 'sx taiga6b_12b', 'sx taiga6b_13b', 'sx taiga6b_14b',
        'sx taiga6b_15b', 'sx taiga6b_16b', 'sx taiga6b_17b', 'sx taiga6b_18b', 'sx taiga6b_19b',
        'sx taiga6b_20b', 'sx taiga6b_21b', 'sx taiga6b_22b', 'sx taiga6b_23b', 'sx taiga6b_24b', 'sx taiga6b_3c',
        'sx taiga6b_4c', 'sx taiga6b_5c', 'sx taiga6b_6c', 'sx taiga6b_7c', 'sx taiga6b_8c', 'sx taiga6b_9c',
        'sx taiga6b_10c', 'sx taiga6b_11c', 'sx taiga6b_12c', 'sx taiga6b_13c', 'sx taiga6b_14c',
        'sx taiga6b_15c', 'sx taiga6b_16c', 'sx taiga6b_17c', 'sx taiga6b_18c', 'sx taiga6b_19c',
        'sx taiga6b_20c', 'sx taiga6b_21c', 'sx taiga6b_22c', 'sx taiga6b_23cd', 'sx taiga6b_24cd',
        'sx taiga6b_25cd', 'sx taiga6b_26cd', 'sx taiga6b_27cd', 'sx taiga6b_28cd', 'sx taiga6b_29cd',
        'sx taiga6b_30cd', 'sx taiga6b_31cd', 'sx taiga6b_32cd', 'sx taiga6b_33cd', 'sx taiga6b_3d',
        'sx taiga6b_4d', 'sx taiga6b_5d', 'sx taiga6b_6d', 'sx taiga6b_7d', 'sx taiga6b_8d', 'sx taiga6b_9d',
        'sx taiga6b_10d', 'sx taiga6b_11d', 'sx taiga6b_12d', 'sx taiga6b_13d', 'sx taiga6b_14d',
        'sx taiga6b_15d', 'sx taiga6b_16d', 'sx taiga6b_17d', 'sx taiga7a_1', 'sx taiga7a_2', 'sx taiga7a_3',
        'sx taiga7a_4', 'sx taiga7a_5', 'sx taiga7a_6', 'sx taiga7a_7', 'sx taiga7a_8', 'sx taiga7a_9',
        'sx taiga7a_10', 'sx taiga7a_11', 'sx taiga7a_12', 'sx taiga7a_13', 'sx taiga7a_14', 'sx taiga7a_15',
        'sx taiga7a_16', 'sx taiga7a_17', 'sx taiga7a_18', 'sx taiga7a_19', 'sx taiga7a_20', 'sx taiga7b_1',
        'sx taiga7b_2', 'sx taiga7b_3', 'sx taiga7b_4', 'sx taiga7b_5', 'sx taiga7b_6', 'sx taiga7b_7',
        'sx taiga7b_8', 'sx taiga7b_9', 'sx taiga7b_10', 'sx taiga7b_11', 'sx taiga7b_12', 'sx taiga7b_13',
        'sx taiga7b_14', 'sx taiga7b_15', 'sx taiga7b_16', 'sx taiga7b_17', 'sx taiga7b_18', 'sx taiga7b_19',
        'sx taiga7b_20', 'cg taiga7_1', 'cg taiga7_2', 'cg taiga7_3', 'cg taiga7_4', 'cg taiga7_5', 'cg taiga7_6',
        'cg taiga7_7', 'cg taiga7_8', 'cg taiga7_9', 'cg taiga7_10', 'cg taiga7_11', 'cg taiga7_12',
        'cg taiga7_13', 'cg taiga7_14', 'cg taiga7_15a', 'cg taiga7_15b', 'cg taiga7_15cd', 'cg taiga7_16a',
        'cg taiga7_16cd', 'cg taiga7_17ab', 'cg taiga7_18ab', 'cg taiga7_19ab', 'cg taiga7_20', 'cg taiga8_1',
        'cg taiga8_2', 'cg taiga8_3', 'cg taiga8_4', 'cg taiga8_5', 'cg taiga8_6', 'cg taiga8_7', 'cg taiga8_8',
        'cg taiga8_9', 'cg taiga8_10', 'cg taiga8_11', 'cg taiga8_12', 'cg taiga8_13', 'cg taiga8_14',
        'cg taiga8_15', 'cg taiga8_16', 'cg taiga8_17', 'cg taiga8_18', 'cg taiga9_1', 'cg taiga9_2',
        'cg taiga9_3', 'cg taiga9_4', 'cg taiga9_5', 'cg taiga9_6', 'cg taiga9_7a', 'cg taiga9_7b', 'cg taiga9_8',
        'cg taiga9_9a', 'cg taiga9_9b', 'cg taiga9_10a', 'cg taiga9_10b', 'cg resolution2_1', 'cg resolution2_2',
        'cg resolution2_3', 'cg resolution2_4', 'cg resolution2_5', 'cg resolution2_6', 'cg resolution2_7',
        'cg resolution2_8', 'cg resolution2_9', 'cg resolution2_10', 'cg resolution2_11', 'cg resolution2_12',
        'sx taiga8a_1', 'sx taiga8a_2', 'sx taiga8a_3', 'sx taiga8a_4', 'sx taiga8a_5', 'sx taiga8a_6',
        'sx taiga8a_7', 'sx taiga8a_8', 'sx taiga8a_9', 'sx taiga8a_10', 'sx taiga8a_11', 'sx taiga8a_12',
        'sx taiga8a_13', 'sx taiga8a_14', 'sx taiga8a_15', 'sx taiga8a_16', 'sx taiga8a_17', 'sx taiga8a_18',
        'sx taiga8a_19', 'sx taiga8a_20', 'sx taiga8b_1', 'sx taiga8b_2', 'sx taiga8b_3', 'sx taiga8b_4',
        'sx taiga8b_5', 'sx taiga8b_6', 'sx taiga8b_7', 'sx taiga8b_8', 'sx taiga8b_9', 'sx taiga8b_10',
        'sx taiga8b_11', 'sx taiga8b_12', 'sx taiga8b_13', 'sx taiga8b_14', 'sx taiga8b_15', 'sx taiga8b_16',
        'sx taiga8b_17', 'sx taiga8b_18', 'sx taiga8b_19', 'sx taiga8b_20', 'sx taiga9a_1', 'sx taiga9a_2',
        'sx taiga9a_3', 'sx taiga9a_4', 'sx taiga9a_5', 'sx taiga9a_6', 'sx taiga9a_7', 'sx taiga9a_8',
        'sx taiga9a_9', 'sx taiga9a_10', 'sx taiga9a_11', 'sx taiga9a_12', 'sx taiga9a_13', 'sx taiga9a_14',
        'sx taiga9a_15', 'sx taiga9a_16', 'sx taiga9b_1', 'sx taiga9b_2', 'sx taiga9b_3', 'sx taiga9b_4',
        'sx taiga9b_5', 'sx taiga9b_6', 'sx taiga9b_7', 'sx taiga9b_8', 'sx taiga9b_9', 'sx taiga9b_10',
        'sx taiga9b_11', 'sx taiga9b_12', 'sx taiga9b_13', 'sx taiga9b_14', 'sx taiga9b_15', 'sx taiga9b_16',
        'cg taiga10',
    ],
    }

    # 全部画册条目的 display 名（含 3 语种/西/葡/英），用于 sx_unlocked 比对
    ZZZ_DISPLAYS = [
        'Bienvenido al campamento', 'Foto grupal', 'Amargo rival', 'Ley Buddy', 'Accidente de Aiden',
        'Observando el atarceder', 'Durmiendo juntos', 'A escondidas', 'Acosado', 'Ducha grupal',
        'Paja en la ducha', 'Historia de miedo', 'Charla sincera', 'Escalando la cuerda', 'Fiesta en la playa',
        'Límite de Taiga', 'Resolución de Taiga', 'Abrazo grupal', 'Canción en la fogata',
        'Escribiendo el diario', 'Bem vindo ao Acampamento', 'Foto em Grupo', 'Rivalidade Cruel', 'Lei Buddy',
        'Acidente do Aiden', 'Pôr do Sol', 'Dormindo Juntos', 'Espionando', 'Bullying', 'Banho em Grupo',
        'Punheta no Chuveiro', 'História de Terror', 'Conversa Honesta', 'Escalada na Corda', 'Festa na Praia',
        'Limite do Taiga', 'Resolução do Taiga', 'Abraço em Grupo', 'Música na Fogueira', 'Escrevendo no Diário',
        'Welcome to Camp', 'Group Photo', 'Bitter Rival', 'Buddy Law', "Aiden's Accident", 'Sunset Watch',
        'Sleeping Together', 'Eavesdropping', 'Bullied', 'Group Shower', 'Shower Fap', 'Scary Story',
        'Sincere Talk', 'Rope Climb', 'Beach Party', "Taiga's Limit", "Taiga's Resolution", 'Group Hug',
        'Campfire Song', 'Journal Writing', 'Llegada', 'Jardinería', 'Caliente', 'Carrera de obstáculos',
        'Hiro dando ánimos', 'Mamada olímpica (Hiro)', 'Jugueteo en la playa (Hiro)', 'Sexo en la playa (Hiro)',
        'Atrapados juntos', 'Primer beso', 'Jugueteo junto al fuego', 'Sexo junto al fuego', 'A tu lado',
        'Jugueteo en la cabaña (Hiro)', 'Sexo en la cabaña (Hiro)', 'Diversión resbaladiza a',
        'Diversión resbaladiza b', 'Diversión resbaladiza c', 'Diversión resbaladiza d', 'Jugueteo en delantal',
        'Sexo en delantal a', 'Sexo en delantal b', 'Sexo en delantal c', 'Sexo en delantal d', 'Super Hiro',
        'Viaje al hospital', 'Confesión', 'Sexo de confesión (Hiro)', 'Sexo perfecto (Hiro)', 'Final bueno',
        'Chegada', 'Jardinagem', 'Aquecendo', 'Corrida de Obstáculos', 'Motivação do Hiro',
        'Boquete no Festival Esportivo (Hiro)', 'Preliminares na Praia (Hiro)', 'Sexo na Praia (Hiro)',
        'Presos Juntos', 'Primeiro Beijo', 'Preliminares na Fogueira', 'Sexo na Fogueira', 'Bem ao seu Lado',
        'Preliminares na Cabana (Hiro)', 'Sexo na Cabana (Hiro)', 'Diversão com Chuveirinho a',
        'Diversão com Chuveirinho b', 'Diversão com Chuveirinho c', 'Diversão com Chuveirinho d',
        'Preliminares com Avental', 'Sexo com Avental a', 'Sexo com Avental b', 'Sexo com Avental c',
        'Sexo com Avental d', 'Viagem ao Hospital', 'Confissão', 'Sexo de Confissão (Hiro)',
        'Sexo Perfeito (Hiro)', 'Final Bom', 'Arrival', 'Gardening', 'Heated Up', 'Hurdle Race', "Hiro's Cheer",
        'Sportsfest Blowjob (Hiro)', 'Beach Foreplay (Hiro)', 'Beach Sex (Hiro)', 'Stuck Together', 'First Kiss',
        'Fireside Foreplay', 'Fireside Sex', 'Right by Your Side', 'Cabin Foreplay (Hiro)', 'Cabin Sex (Hiro)',
        'Slippery Fun a', 'Slippery Fun b', 'Slippery Fun c', 'Slippery Fun d', 'Apron Foreplay', 'Apron Sex a',
        'Apron Sex b', 'Apron Sex c', 'Apron Sex d', 'Hospital Trip', 'Confession', 'Confession Sex (Hiro)',
        'Perfect Sex (Hiro)', 'Good Ending', 'Ratón de biblioteca', 'Pasatiempo favorito', 'Cambiándose',
        'Escalada de muro', 'Hunter dando ánimos', 'Paja olímpica (Hunter)', 'Jugueteo en la cabaña (Hunter)',
        'Sexo en la cabaña (Hunter)', 'Jugueteo en la playa (Hunter)', 'Sexo en la playa (Hunter)',
        'Mirando las estrellas', 'Jugueteo en el campo', 'Sexo en el campo', 'Trasero redondito a',
        'Trasero redondito b', 'Trasero redondito c', 'Trasero redondito d', 'Dibujando juntos',
        'Jugueteo pintando a', 'Jugueteo pintando b', 'Jugueteo pintando c', 'Jugueteo pintando d',
        'Jugueteo pintando e', 'Sexo pintando', 'Madriguera de conejo', 'Sexo de confesión (Hunter)',
        'Sexo perfecto (Hunter)', 'Leitor Ávido', 'Hobby Favorito', 'Mudando', 'Parede de Escalada',
        'Motivação do Hunter', 'Punheta no Festival Esportivo (Hunter)', 'Preliminares na Cabana (Hunter)',
        'Sexo na Cabana (Hunter)', 'Preliminares na Praia (Hunter)', 'Sexo na Praia (Hunter)',
        'Olhando as Estrelas', 'Preliminares no Campo', 'Sexo no Campo', 'Bunda Redonda a', 'Bunda Redonda b',
        'Bunda Redonda c', 'Bunda Redonda d', 'Desenhando Juntos', 'Preliminares Pintura a',
        'Preliminares Pintura b', 'Preliminares Pintura c', 'Preliminares Pintura d', 'Preliminares Pintura e',
        'Sexo Pintura', 'Toca do Coelho', 'Sexo de Confissão (Hunter)', 'Sexo Perfeito (Hunter)', 'Bookworm',
        'Favorite Hobby', 'Changing', 'Wall Climbing', "Hunter's Cheer", 'Sportsfest Handjob (Hunter)',
        'Cabin Foreplay (Hunter)', 'Cabin Sex (Hunter)', 'Beach Foreplay (Hunter)', 'Beach Sex (Hunter)',
        'Stargazing', 'Fields Foreplay', 'Fields Sex', 'Bubble Butt a', 'Bubble Butt b', 'Bubble Butt c',
        'Bubble Butt d', 'Drawing Together', 'Painting Foreplay a', 'Painting Foreplay b', 'Painting Foreplay c',
        'Painting Foreplay d', 'Painting Foreplay e', 'Painting Sex', 'Rabbit Hole', 'Confession Sex (Hunter)',
        'Perfect Sex (Hunter)', 'Cálida sonrisa', 'El perfeccionista', 'Empapado', 'Carrera de natación',
        'Natsumi dando ánimos', 'Mamada olímpica (Natsumi)', 'Jugueteo en la playa (Natsumi)',
        'Sexo en la playa (Natsumi)', 'Charla en el muelle', 'Jugueteo en el muelle', 'Sexo en el muelle',
        'Cambiándose a', 'Cambiándose b', 'Cambiándose c', 'Jugueteo espejo (Bañador)',
        'Jugueteo espejo (Suspensor)', 'Jugueteo espejo (Calzones)', 'Jugueteo espejo (Tanga)',
        'Sexo espejo (Traje de baño)', 'Sexo espejo (Suspensor)', 'Sexo espejo (Tanga)', 'Sexo espejo (Calzones)',
        'Jugueteo en la cabaña (Natsumi)', 'Sexo en la cabaña (Natsumi)', 'Bajo arresto',
        'Sexo de confesión (Natsumi)', 'Calor reconfortante', 'Sexo perfecto (Natsumi)', 'Sorriso Quente',
        'O Perfeccionista', 'Ensopado', 'Corrida de Natação', 'Motivação do Natsumi',
        'Boquete no Festival Esportivo (Natsumi)', 'Preliminares na Praia (Natsumi)', 'Sexo na Praia (Natsumi)',
        'Conversa no Píer', 'Preliminares no Píer', 'Sexo no Píer', 'Se Trocando a', 'Se Trocando b',
        'Se Trocando c', 'Preliminares com Cueca (Sunga)', 'Preliminares com Cueca (Jockstrap)',
        'Preliminares com Cueca (Briefs)', 'Preliminares com Cueca (Fio Dental)', 'Sexo com Cueca (Sunga)',
        'Sexo com Cueca (Jockstrap)', 'Sexo com Cueca (Briefs)', 'Sexo com Cueca (Fio Dental)',
        'Preliminares na Cabana (Natsumi)', 'Sexo na Cabana (Natsumi)', 'Sendo Preso',
        'Sexo de Confissão (Natsumi)', 'Carinho Confortante', 'Sexo Perfeito (Natsumi)', 'Warm Smile',
        'The Perfectionist', 'Soaking Wet', 'Swimming Race', "Natsumi's Cheer", 'Sportsfest Blowjob (Natsumi)',
        'Beach Foreplay (Natsumi)', 'Beach Sex (Natsumi)', 'Pier Talk', 'Pier Foreplay', 'Pier Sex',
        'Getting Changed a', 'Getting Changed b', 'Getting Changed c', 'Undies Foreplay (Swimwear)',
        'Undies Foreplay (Jockstrap)', 'Undies Foreplay (Brief)', 'Undies Foreplay (Thong)',
        'Undies Sex (Swimwear)', 'Undies Sex (Jockstrap)', 'Undies Sex (Thong)', 'Undies Sex (Brief)',
        'Cabin Foreplay (Natsumi)', 'Cabin Sex (Natsumi)', 'Under Arrest', 'Confession Sex (Natsumi)',
        'Comforting Warmth', 'Perfect Sex (Natsumi)', 'El acosador', 'Mejor amigo', 'Erección mañanera',
        'Pasamanos', 'Yoichi dando ánimos', 'Paja olímpica (Yoichi)', 'Jugueteo en la playa (Yoichi)',
        'Sexo en la playa (Yoichi)', 'Anhelo de calor', 'Jugueteo en la cueva', 'Sexo en la cueva (Yoichi)',
        'Jugueteo en la cabaña (Yoichi)', 'Sexo en la cabaña (Yoichi)', 'Durmiendo desnudo', 'Jugueteo bondage',
        'Sexo bondage A', 'Sexo bondage B', 'Sexo bondage C', 'Sexo bondage D', 'Lobo borracho', 'Muerte de Yuki',
        'Sexo de confesión (Yoichi)', 'Confesión b', 'Sexo perfecto (Yoichi)', 'O Valentão', 'Melhor Amigo',
        'Ereção Matinal', 'Monkey Bars', 'Motivação do Yoichi', 'Punheta no Festival Esportivo (Yoichi)',
        'Preliminares na Praia (Yoichi)', 'Sexo na Praia (Yoichi)', 'Pedindo por Carinho',
        'Preliminares na Caverna', 'Sexo na Caverna (Yoichi)', 'Preliminares na Cabana (Yoichi)',
        'Sexo na Cabana (Yoichi)', 'Dormindo Pelado', 'Preliminares com Bondage', 'Sexo com Bondage A',
        'Sexo com Bondage B', 'Sexo com Bondage C', 'Sexo com Bondage D', 'Lobo Bêbado', 'Morte da Yuki',
        'Sexo de Confissão (Yoichi)', 'Confissão b', 'Sexo Perfeito (Yoichi)', 'The Bully', 'Best Friend',
        'Morning Wood', "Yoichi's Cheer", 'Sportsfest Handjob (Yoichi)', 'Beach Foreplay (Yoichi)',
        'Beach Sex (Yoichi)', 'Yearning for Warmth', 'Cave Foreplay', 'Cave Sex (Yoichi)',
        'Cabin Foreplay (Yoichi)', 'Cabin Sex (Yoichi)', 'Sleeping Nude', 'Bondage Foreplay', 'Bondage Sex A',
        'Bondage Sex B', 'Bondage Sex C', 'Bondage Sex D', 'Drunk Wolf', "Yuki's Death",
        'Confession Sex (Yoichi)', 'Confession b', 'Perfect Sex (Yoichi)', 'Taiga amargado', 'Rivalidad',
        'Ducha juntos', 'Acurrucandose', 'Paja de Taiga', 'Jugueteo en la playa (Activo) A',
        'Jugueteo en la playa (Activo) B', 'Jugueteo en la playa (Activo) C', 'Jugueteo en la playa (Activo) D',
        'Jugueteo en la playa (Pasivo) A', 'Jugueteo en la playa (Pasivo) B', 'Jugueteo en la playa (Pasivo) C',
        'Jugueteo en la playa (Pasivo) D', 'Sexo en la playa (Activo)', 'Sexo en la playa (Pasivo)',
        'Charla en la cascada', 'Primer Beso (Activo)', 'Primer Beso (Activo/Pasivo)',
        'Beso en la cascada (Activo)', 'Beso en la cascada (Pasivo)', 'Sexo en la cascada (Activo)',
        'Sexo en la cascada (Pasivo)', 'Ducha juntos A', 'Ducha juntos B', 'Ducha juntos C', 'Ducha juntos D',
        'Masaje sexual (Activo) A', 'Masaje sexual (Activo) B', 'Masaje sexual (Activo) C',
        'Masaje sexual (Activo) D', 'Masaje sexual (Pasivo) A', 'Masaje sexual (Pasivo) B',
        'Masaje sexual (Pasivo) C', 'Masaje sexual (Pasivo) D', 'Sexo disfrazados (Activo)',
        'Sexo disfrazados (Pasivo)', 'Charla de medianoche', 'Cicatrices del tiempo',
        'Historia del último diario', 'Sexo mañanero (Activo)', 'Sexo mañanero (Pasivo)',
        'Sexo perfecto (Activo)', 'Sexo perfecto (Pasivo)', 'Taiga Irritado', 'Rivalidade',
        'Tomando Banho Juntos', 'Punheta do Taiga', 'Preliminares na Praia (Ativo) A',
        'Preliminares na Praia (Ativo) B', 'Preliminares na Praia (Ativo) C', 'Preliminares na Praia (Ativo) D',
        'Preliminares na Praia (Passivo) A', 'Preliminares na Praia (Passivo) B',
        'Preliminares na Praia (Passivo) C', 'Preliminares na Praia (Passivo) D', 'Sexo na Praia (Ativo)',
        'Sexo na Praia (Passivo)', 'Conversa na Cachoeira', 'Primeiro Beijo (Ativo)', 'Primeiro Beijo (Passivo)',
        'Beijo na Cachoeira (Ativo)', 'Beijo na Cachoeira (Passivo)', 'Sexo na Cachoeira (Ativo)',
        'Sexo na Cachoeira (Passivo)', 'Tomando Banho Juntos A', 'Tomando Banho Juntos B',
        'Tomando Banho Juntos C', 'Tomando Banho Juntos D', 'Sexo Massagem (Ativo) A', 'Sexo Massagem (Ativo) B',
        'Sexo Massagem (Ativo) C', 'Sexo Massagem (Ativo) D', 'Sexo Massagem (Passivo) A',
        'Sexo Massagem (Passivo) B', 'Sexo Massagem (Passivo) C', 'Sexo Massagem (Passivo) D',
        'Sexo Fantasiado (Ativo)', 'Sexo Fantasiado (Passivo)', 'Conversa na Meia-noite', 'Cicatrizes do tempo',
        'A Última História do Diário', 'Sexo Matinal (Ativo)', 'Sexo Matinal (Passivo)', 'Sexo Perfeito (Ativo)',
        'Sexo Perfeito (Passivo)', 'Bitter Taiga', 'Rivalry', 'Showering Together', 'Cuddling', "Taiga's Fap",
        'Beach Foreplay A (Taiga Top)', 'Beach Foreplay B (Taiga Top)', 'Beach Foreplay C (Taiga Top)',
        'Beach Foreplay D (Taiga Top)', 'Beach Foreplay A (Taiga Bottom)', 'Beach Foreplay B (Taiga Bottom)',
        'Beach Foreplay C (Taiga Bottom)', 'Beach Foreplay D (Taiga Bottom)', 'Beach Sex (Taiga Top)',
        'Beach Sex (Taiga Bottom)', 'Waterfall Talk', 'First Kiss (Top)', 'First Kiss (Bottom)',
        'Waterfall Kiss (Top)', 'Waterfall Kiss (Bottom)', 'Waterfall Sex (Top)', 'Waterfall Sex (Bottom)',
        'Showering Together A', 'Showering Together B', 'Showering Together C', 'Showering Together D',
        'Massage Sex A (Top)', 'Massage Sex B (Top)', 'Massage Sex C (Top)', 'Massage Sex D (Top)',
        'Massage Sex A (Bottom)', 'Massage Sex B (Bottom)', 'Massage Sex C (Bottom)', 'Massage Sex D (Bottom)',
        'Costume Sex (Taiga Top)', 'Costume Sex (Taiga Bottom)', 'Midnight Talk', 'Scars of Time',
        'Last Journal Story', 'Morning Sex (Top)', 'Morning Sex (Bottom)', 'Perfect Sex (Taiga Top)',
        'Perfect Sex (Taiga Bottom)', 'Yoichi/Hiro Cheat Scene', 'Natsumi/Hunter Cheat Scene',
        'Aiden/Yoichi Cheat Scene', 'Aiden/Keitaro Cheat Scene', 'Natsumi/Yoichi Cheat Scene', 'Cabin Repairs',
        'Fundraiser Montage', 'Sportsfest',
    ]

    # name 以 sx 开头的条目 display（需要在 sx_purchased 里，避免花徽章购买）
    ZZZ_SX_PURCHASE_DISPLAYS = [
        'Paja en la ducha', 'Punheta no Chuveiro', 'Shower Fap', 'Mamada olímpica (Hiro)',
        'Jugueteo en la playa (Hiro)', 'Sexo en la playa (Hiro)', 'Jugueteo junto al fuego',
        'Sexo junto al fuego', 'Jugueteo en la cabaña (Hiro)', 'Sexo en la cabaña (Hiro)', 'Jugueteo en delantal',
        'Sexo en delantal a', 'Sexo en delantal b', 'Sexo en delantal c', 'Sexo en delantal d', 'Super Hiro',
        'Sexo de confesión (Hiro)', 'Sexo perfecto (Hiro)', 'Boquete no Festival Esportivo (Hiro)',
        'Preliminares na Praia (Hiro)', 'Sexo na Praia (Hiro)', 'Preliminares na Fogueira', 'Sexo na Fogueira',
        'Preliminares na Cabana (Hiro)', 'Sexo na Cabana (Hiro)', 'Preliminares com Avental',
        'Sexo com Avental a', 'Sexo com Avental b', 'Sexo com Avental c', 'Sexo com Avental d',
        'Sexo de Confissão (Hiro)', 'Sexo Perfeito (Hiro)', 'Sportsfest Blowjob (Hiro)', 'Beach Foreplay (Hiro)',
        'Beach Sex (Hiro)', 'Fireside Foreplay', 'Fireside Sex', 'Cabin Foreplay (Hiro)', 'Cabin Sex (Hiro)',
        'Apron Foreplay', 'Apron Sex a', 'Apron Sex b', 'Apron Sex c', 'Apron Sex d', 'Confession Sex (Hiro)',
        'Perfect Sex (Hiro)', 'Paja olímpica (Hunter)', 'Jugueteo en la cabaña (Hunter)',
        'Sexo en la cabaña (Hunter)', 'Jugueteo en la playa (Hunter)', 'Sexo en la playa (Hunter)',
        'Jugueteo en el campo', 'Sexo en el campo', 'Jugueteo pintando a', 'Jugueteo pintando b',
        'Jugueteo pintando c', 'Jugueteo pintando d', 'Jugueteo pintando e', 'Sexo pintando',
        'Madriguera de conejo', 'Sexo de confesión (Hunter)', 'Sexo perfecto (Hunter)',
        'Punheta no Festival Esportivo (Hunter)', 'Preliminares na Cabana (Hunter)', 'Sexo na Cabana (Hunter)',
        'Preliminares na Praia (Hunter)', 'Sexo na Praia (Hunter)', 'Preliminares no Campo', 'Sexo no Campo',
        'Preliminares Pintura a', 'Preliminares Pintura b', 'Preliminares Pintura c', 'Preliminares Pintura d',
        'Preliminares Pintura e', 'Sexo Pintura', 'Toca do Coelho', 'Sexo de Confissão (Hunter)',
        'Sexo Perfeito (Hunter)', 'Sportsfest Handjob (Hunter)', 'Cabin Foreplay (Hunter)', 'Cabin Sex (Hunter)',
        'Beach Foreplay (Hunter)', 'Beach Sex (Hunter)', 'Fields Foreplay', 'Fields Sex', 'Painting Foreplay a',
        'Painting Foreplay b', 'Painting Foreplay c', 'Painting Foreplay d', 'Painting Foreplay e',
        'Painting Sex', 'Rabbit Hole', 'Confession Sex (Hunter)', 'Perfect Sex (Hunter)',
        'Mamada olímpica (Natsumi)', 'Jugueteo en la playa (Natsumi)', 'Sexo en la playa (Natsumi)',
        'Jugueteo en el muelle', 'Sexo en el muelle', 'Jugueteo espejo (Bañador)', 'Jugueteo espejo (Suspensor)',
        'Jugueteo espejo (Calzones)', 'Jugueteo espejo (Tanga)', 'Sexo espejo (Traje de baño)',
        'Sexo espejo (Suspensor)', 'Sexo espejo (Tanga)', 'Sexo espejo (Calzones)',
        'Jugueteo en la cabaña (Natsumi)', 'Sexo en la cabaña (Natsumi)', 'Bajo arresto',
        'Sexo de confesión (Natsumi)', 'Sexo perfecto (Natsumi)', 'Boquete no Festival Esportivo (Natsumi)',
        'Preliminares na Praia (Natsumi)', 'Sexo na Praia (Natsumi)', 'Preliminares no Píer', 'Sexo no Píer',
        'Preliminares com Cueca (Sunga)', 'Preliminares com Cueca (Jockstrap)', 'Preliminares com Cueca (Briefs)',
        'Preliminares com Cueca (Fio Dental)', 'Sexo com Cueca (Sunga)', 'Sexo com Cueca (Jockstrap)',
        'Sexo com Cueca (Briefs)', 'Sexo com Cueca (Fio Dental)', 'Preliminares na Cabana (Natsumi)',
        'Sexo na Cabana (Natsumi)', 'Sendo Preso', 'Sexo de Confissão (Natsumi)', 'Sexo Perfeito (Natsumi)',
        'Sportsfest Blowjob (Natsumi)', 'Beach Foreplay (Natsumi)', 'Beach Sex (Natsumi)', 'Pier Foreplay',
        'Pier Sex', 'Undies Foreplay (Swimwear)', 'Undies Foreplay (Jockstrap)', 'Undies Foreplay (Brief)',
        'Undies Foreplay (Thong)', 'Undies Sex (Swimwear)', 'Undies Sex (Jockstrap)', 'Undies Sex (Thong)',
        'Undies Sex (Brief)', 'Cabin Foreplay (Natsumi)', 'Cabin Sex (Natsumi)', 'Under Arrest',
        'Confession Sex (Natsumi)', 'Perfect Sex (Natsumi)', 'Paja olímpica (Yoichi)',
        'Jugueteo en la playa (Yoichi)', 'Sexo en la playa (Yoichi)', 'Jugueteo en la cueva',
        'Sexo en la cueva (Yoichi)', 'Jugueteo en la cabaña (Yoichi)', 'Sexo en la cabaña (Yoichi)',
        'Jugueteo bondage', 'Sexo bondage A', 'Sexo bondage B', 'Sexo bondage C', 'Sexo bondage D',
        'Lobo borracho', 'Sexo de confesión (Yoichi)', 'Sexo perfecto (Yoichi)',
        'Punheta no Festival Esportivo (Yoichi)', 'Preliminares na Praia (Yoichi)', 'Sexo na Praia (Yoichi)',
        'Preliminares na Caverna', 'Sexo na Caverna (Yoichi)', 'Preliminares na Cabana (Yoichi)',
        'Sexo na Cabana (Yoichi)', 'Preliminares com Bondage', 'Sexo com Bondage A', 'Sexo com Bondage B',
        'Sexo com Bondage C', 'Sexo com Bondage D', 'Lobo Bêbado', 'Sexo de Confissão (Yoichi)',
        'Sexo Perfeito (Yoichi)', 'Sportsfest Handjob (Yoichi)', 'Beach Foreplay (Yoichi)', 'Beach Sex (Yoichi)',
        'Cave Foreplay', 'Cave Sex (Yoichi)', 'Cabin Foreplay (Yoichi)', 'Cabin Sex (Yoichi)', 'Bondage Foreplay',
        'Bondage Sex A', 'Bondage Sex B', 'Bondage Sex C', 'Bondage Sex D', 'Drunk Wolf',
        'Confession Sex (Yoichi)', 'Perfect Sex (Yoichi)', 'Paja de Taiga', 'Jugueteo en la playa (Activo) A',
        'Jugueteo en la playa (Activo) B', 'Jugueteo en la playa (Activo) C', 'Jugueteo en la playa (Activo) D',
        'Jugueteo en la playa (Pasivo) A', 'Jugueteo en la playa (Pasivo) B', 'Jugueteo en la playa (Pasivo) C',
        'Jugueteo en la playa (Pasivo) D', 'Sexo en la playa (Activo)', 'Sexo en la playa (Pasivo)',
        'Beso en la cascada (Activo)', 'Beso en la cascada (Pasivo)', 'Sexo en la cascada (Activo)',
        'Sexo en la cascada (Pasivo)', 'Masaje sexual (Activo) A', 'Masaje sexual (Activo) B',
        'Masaje sexual (Activo) C', 'Masaje sexual (Activo) D', 'Masaje sexual (Pasivo) A',
        'Masaje sexual (Pasivo) B', 'Masaje sexual (Pasivo) C', 'Masaje sexual (Pasivo) D',
        'Sexo disfrazados (Activo)', 'Sexo disfrazados (Pasivo)', 'Sexo mañanero (Activo)',
        'Sexo mañanero (Pasivo)', 'Sexo perfecto (Activo)', 'Sexo perfecto (Pasivo)', 'Punheta do Taiga',
        'Preliminares na Praia (Ativo) A', 'Preliminares na Praia (Ativo) B', 'Preliminares na Praia (Ativo) C',
        'Preliminares na Praia (Ativo) D', 'Preliminares na Praia (Passivo) A',
        'Preliminares na Praia (Passivo) B', 'Preliminares na Praia (Passivo) C',
        'Preliminares na Praia (Passivo) D', 'Sexo na Praia (Ativo)', 'Sexo na Praia (Passivo)',
        'Beijo na Cachoeira (Ativo)', 'Beijo na Cachoeira (Passivo)', 'Sexo na Cachoeira (Ativo)',
        'Sexo na Cachoeira (Passivo)', 'Sexo Massagem (Ativo) A', 'Sexo Massagem (Ativo) B',
        'Sexo Massagem (Ativo) C', 'Sexo Massagem (Ativo) D', 'Sexo Massagem (Passivo) A',
        'Sexo Massagem (Passivo) B', 'Sexo Massagem (Passivo) C', 'Sexo Massagem (Passivo) D',
        'Sexo Fantasiado (Ativo)', 'Sexo Fantasiado (Passivo)', 'Sexo Matinal (Ativo)', 'Sexo Matinal (Passivo)',
        'Sexo Perfeito (Ativo)', 'Sexo Perfeito (Passivo)', "Taiga's Fap", 'Beach Foreplay A (Taiga Top)',
        'Beach Foreplay B (Taiga Top)', 'Beach Foreplay C (Taiga Top)', 'Beach Foreplay D (Taiga Top)',
        'Beach Foreplay A (Taiga Bottom)', 'Beach Foreplay B (Taiga Bottom)', 'Beach Foreplay C (Taiga Bottom)',
        'Beach Foreplay D (Taiga Bottom)', 'Beach Sex (Taiga Top)', 'Beach Sex (Taiga Bottom)',
        'Waterfall Kiss (Top)', 'Waterfall Kiss (Bottom)', 'Waterfall Sex (Top)', 'Waterfall Sex (Bottom)',
        'Massage Sex A (Top)', 'Massage Sex B (Top)', 'Massage Sex C (Top)', 'Massage Sex D (Top)',
        'Massage Sex A (Bottom)', 'Massage Sex B (Bottom)', 'Massage Sex C (Bottom)', 'Massage Sex D (Bottom)',
        'Costume Sex (Taiga Top)', 'Costume Sex (Taiga Bottom)', 'Morning Sex (Top)', 'Morning Sex (Bottom)',
        'Perfect Sex (Taiga Top)', 'Perfect Sex (Taiga Bottom)',
    ]

    # fx_gallery_items（特写/徽章画廊）
    ZZZ_FX_IMAGES = {
    "neutral": [
        'fx_stolenshot', 'fx_journal', 'fx_lamestory1', 'fx_lamestory2', 'fx_lamestory3', 'fx_scarystory',
        'fx_sportfest1', 'fx_sportfest2', 'fx_sportfest3', 'fx_sportfest4', 'fx_gorophoto', 'fx6_slap',
        'fx_burntjournal', 'fx_taigajournal', 'fx_newjournal', 'fx_montage_hiro_1', 'fx_montage_hiro_2',
        'fx_montage_yoichi_1', 'fx_montage_yoichi_2', 'fx_montage_hunter_1', 'fx_montage_hunter_2',
        'fx_montage_natsumi_1', 'fx_montage_natsumi_2', 'fx_montage_goro', 'fx_montage_celebration',
        'fx_badge_art', 'fx_badge_cooking', 'fx_badge_cpr', 'fx_badge_muscle', 'fx_badge_photo',
        'fx_badge_swimming', 'fx badge_teamwork',
    ],
    "hiro": [
        'fx_hiro', 'fx_hiro2', 'fx_hiro3', 'fx_hiro4', 'fx_hiro5', 'fx_hiro6a', 'fx_hiro6b', 'fx_hiro7',
        'fx_hiro8', 'fx_hiro9', 'fx_hiro10', 'fx_hiro_sidequest_yuri', 'fx_hiro_sidequest_aiden',
        'fx_hiro_sidequest_seto', 'fx_hiro_sidequest_yoichi',
    ],
    "hunter": [
        'fx_hunter', 'fx_hunter2', 'fx_hunter3', 'fx_hunter3b', 'fx_hunter4', 'fx_hunter5_1', 'fx_hunter5_2',
        'fx_hunter5_3', 'fx_hunter5_4', 'fx_hunter5_5', 'fx_hunter5_6', 'fx_hunter5_7', 'fx_hunter5_8',
        'fx_hunter5_9', 'fx_hunter5_10', 'fx_hunter6b', 'fx_hunter7', 'fx_hunter8', 'fx_hunter9',
        'fx_hunter_sidequest_yuri1', 'fx_hunter_sidequest_yuri2', 'fx_hunter_sidequest_yuri3',
        'fx_hunter_sidequest_yuri4', 'fx_hunter_sidequest_aiden1', 'fx_hunter_sidequest_aiden2',
        'fx_hunter_sidequest_aiden3', 'fx_hunter_sidequest_aiden4', 'fx_hunter_sidequest_aiden5',
        'fx_hunter_sidequest_felix', 'fx_hunter_sidequest_natsumi',
    ],
    "yoichi": [
        'fx_yoichi', 'fx_yoichi2', 'fx_yoichi3_1', 'fx_yoichi3_2', 'fx_yoichi3_3', 'fx_yoichi3_4', 'fx_yoichi3_5',
        'fx_yoichi4', 'fx_yoichi5', 'fx_yoichi6a', 'fx_yoichi6c', 'fx_yoichi7a', 'fx_yoichi7b', 'fx_yoichi8',
        'fx_yoichi9_1', 'fx_yoichi9_2', 'fx_yoichi9_3', 'fx_yoichi9_4', 'fx_yoichi10', 'fx_sidequest_yoshinori1',
        'fx_sidequest_yoshinori2', 'fx_sidequest_aiden1', 'fx_sidequest_felix1', 'fx_sidequest_hiro',
    ],
    "natsumi": [
        'fx_natsumi', 'fx_natsumi21', 'fx_natsumi22', 'fx_natsumi23', 'fx_natsumi3_1', 'fx_natsumi3_2',
        'fx_natsumi3_3', 'fx_natsumi4a', 'fx_natsumi4b', 'fx_natsumi5', 'fx_natsumi6_1', 'fx_natsumi6_2',
        'fx_natsumi6_3', 'fx_natsumi6_4', 'fx_natsumi6_5', 'fx_natsumi6_6', 'fx_natsumi7', 'fx_natsumi8',
        'fx_natsumi9a', 'fx_natsumi9b', 'fx_natsumi10', 'fx_natsumi_sidequest_yoshinori',
        'fx_natsumi_sidequest_aiden', 'fx_natsumi_sidequest_seto', 'fx_natsumi_sidequest_hunter1',
        'fx_natsumi_sidequest_hunter2', 'fx_natsumi_sidequest_hunter3', 'fx_natsumi_sidequest_hunter4',
    ],
    "taiga": [
        'fx taiga1', 'fx taiga6', 'fx taiga3', 'fx taiga4_1', 'fx taiga4_2', 'fx taiga4_3', 'fx taiga4_4',
        'fx taiga4_5a', 'fx taiga4_5b', 'fx taiga4_5c', 'fx taiga4_5d', 'fx taiga4_6c', 'fx taiga4_6d',
        'fx taiga4_7', 'fx taiga4_8', 'fx taiga4_9', 'fx taiga4_10', 'fx taiga5_1', 'fx taiga5_2a',
        'fx taiga5_2c', 'fx taiga5_2d', 'fx taiga5_3a', 'fx taiga5_3c', 'fx taiga5_3d', 'fx taiga5_4a',
        'fx taiga5_4c', 'fx taiga5_4d', 'fx taiga7_1', 'fx taiga7_2', 'fx taiga7_3', 'fx taiga9', 'fx taiga10',
        'fx taiga11', 'fx taiga13', 'fx taiga14', 'fx taiga15', 'fx_montagetaiga', 'fx taiga16', 'fx taiga17_1',
        'fx taiga17_2', 'fx taiga17_3', 'fx taiga18', 'fx taiga19', 'fx taiga_sq_goro1a', 'fx taiga_sq_goro1b',
        'fx taiga_sq_yoshinori1', 'fx taiga_sq_yoshinori2', 'fx taiga_sq_eduard1', 'fx taiga_sq_eduard2',
        'fx taiga_sq_eduard3', 'fx taiga_sq_eduard4', 'fx taiga_sq_eduard5', 'fx taiga_sq_eduard6',
        'fx taiga_sq_eduard7', 'fx taiga_sq_lee1', 'fx taiga_sq_lee2', 'fx taiga_sq_lee3', 'fx taiga_sq_lee4',
        'fx taiga_sq_lee5', 'fx taiga_sq_lee6', 'fx taiga_sq_lee7', 'fx taiga_sq_lee8', 'fx taiga_sq_lee9',
    ],
    }

    # long_gallery_items（海报画廊）
    ZZZ_LONG_IMAGES = {
    "neutral": [

    ],
    "hiro": [
        'fx_hirofr1', 'fx_hirofr2', 'fx_hirofr3', 'fx_hirofr4', 'fx_hirofr5', 'fx_hirofr6', 'fx_hirofr7',
        'fx_hirofr8', 'fx_hirofr9', 'fx_hirofr10',
    ],
    "hunter": [
        'fx_hunterfr1', 'fx_hunterfr2', 'fx_hunterfr3', 'fx_hunterfr4', 'fx_hunterfr5', 'fx_hunterfr6',
        'fx_hunterfr7', 'fx_hunterfr8', 'fx_hunterfr9', 'fx_hunterfr10', 'fx_hunterfr11', 'fx_hunterfr12',
        'fx_hunterfr13', 'fx_hunterfr14', 'fx_hunterfr15', 'fx_hunterfr16', 'fx_hunterfr17', 'fx_hunterfr18',
        'fx_hunterfr19', 'fx_hunterfr20', 'fx_hunterfr21', 'fx_hunterfr22', 'fx_hunterfr23',
    ],
    "yoichi": [
        'fx_yoichifr1', 'fx_yoichifr2', 'fx_yoichifr3', 'fx_yoichifr4', 'fx_yoichifr5', 'fx_yoichifr6',
        'fx_yoichifr7', 'fx_yoichifr8', 'fx_yoichifr9', 'fx_yoichifr10', 'fx_yoichifr11', 'fx_yoichifr12',
        'fx_yoichifr13', 'fx_yoichifr14', 'fx_yoichifr15', 'fx_yoichifr16', 'fx_yoichifr17', 'fx_yoichifr18',
        'fx_yoichifr19', 'fx_yoichifr20', 'fx_yoichifr21', 'fx_yoichifr22', 'fx_yoichifr23', 'fx_yoichifr24',
        'fx_yoichifr25',
    ],
    "natsumi": [
        'fx_natsumifr1', 'fx_natsumifr2', 'fx_natsumifr3', 'fx_natsumifr4', 'fx_natsumifr5', 'fx_natsumifr6',
        'fx_natsumifr7', 'fx_natsumifr8', 'fx_natsumifr9', 'fx_natsumifr10', 'fx_natsumifr11', 'fx_natsumifr12',
        'fx_natsumifr13', 'fx_natsumifr14', 'fx_natsumifr2_1', 'fx_natsumifr2_2', 'fx_natsumifr2_3',
        'fx_natsumifr2_4', 'fx_natsumifr2_5', 'fx_natsumifr2_6', 'fx_natsumifr2_7', 'fx_natsumifr2_8',
        'fx_natsumifr2_9', 'fx_natsumifr2_10', 'fx_natsumifr2_11', 'fx_natsumifr2_12', 'fx_natsumifr2_13',
        'fx_natsumifr2_14', 'fx_natsumifr2_15', 'fx_natsumifr2_16', 'fx_natsumifr2_17', 'fx_natsumifr2_18',
        'fx_natsumifr2_19', 'fx_natsumifr2_20', 'fx_natsumifr2_21', 'fx_natsumifr2_22', 'fx_natsumifr2_23',
        'fx_natsumifr2_24', 'fx_natsumifr2_25',
    ],
    "taiga": [
        'fx taiga2_1', 'fx taiga2_2', 'fx taiga2_3', 'fx taiga2_4', 'fx taiga2_5', 'fx taiga2_6', 'fx taiga2_7',
        'fx taiga2_8', 'fx taiga2_9', 'fx taiga2_10', 'fx taiga2_11', 'fx taiga2_12', 'fx taiga2_13',
        'fx taiga2_14', 'fx taiga2_15', 'fx taiga2_16', 'fx taiga2_17', 'fx taiga2_18', 'fx taiga2_19',
        'fx taiga2_20', 'fx taiga2_21', 'fx taiga2_22', 'fx taiga8_1', 'fx taiga8_2', 'fx taiga8_3',
        'fx taiga8_4', 'fx taiga12a_1', 'fx taiga12a_2', 'fx taiga12a_3', 'fx taiga12a_4', 'fx taiga12a_5',
        'fx taiga12a_6', 'fx taiga12a_7', 'fx taiga12a_8', 'fx taiga12a_9', 'fx taiga12a_10', 'fx taiga12a_11',
        'fx taiga12a_12', 'fx taiga12a_13', 'fx taiga12a_14', 'fx taiga12a_15', 'fx taiga12a_16',
        'fx taiga12a_17', 'fx taiga12a_18', 'fx taiga12a_19', 'fx taiga12b_1', 'fx taiga12b_2', 'fx taiga12b_3',
        'fx taiga12b_4', 'fx taiga12b_5', 'fx taiga12b_6', 'fx taiga12b_7', 'fx taiga12b_8', 'fx taiga12b_9',
        'fx taiga12b_10', 'fx taiga12b_11', 'fx taiga12b_12', 'fx taiga12b_13', 'fx taiga12b_14',
        'fx taiga12b_15', 'fx taiga12b_16', 'fx taiga12b_17', 'fx taiga12b_18', 'fx taiga12b_19',
        'fx taiga12b_20', 'fx taiga12b_21', 'fx taiga12b_22', 'fx taiga12b_23', 'fx taiga12b_24',
        'fx taiga12b_25', 'fx taiga12c_1', 'fx taiga12c_2', 'fx taiga12c_3', 'fx taiga12c_4', 'fx taiga12c_5',
        'fx taiga12c_6', 'fx taiga12c_7', 'fx taiga12c_8', 'fx taiga12c_9', 'fx taiga12c_10', 'fx taiga12c_11',
        'fx taiga12c_12', 'fx taiga12c_13', 'fx taiga12c_14', 'fx taiga12c_15', 'fx taiga12c_16',
        'fx taiga12c_17', 'fx taiga12c_18', 'fx taiga12c_19', 'fx taiga12c_20', 'fx taiga12c_21',
        'fx taiga12c_22', 'fx taiga12c_23', 'fx taiga12c_24', 'fx taiga12c_25', 'fx taigafr_1', 'fx taigafr_2',
        'fx taigafr_3', 'fx taigafr_4', 'fx taigafr_5', 'fx taigafr_6', 'fx taigafr_7', 'fx taigafr_8',
        'fx taigafr_9', 'fx taigafr_10', 'fx taigafr_11', 'fx taigafr_12', 'fx taigafr_13', 'fx taigafr_14',
    ],
    }

    # crack_gallery_items（汉化组附加页签）的全部图片
    ZZZ_CRACK_IMAGES = [
        'natsumixyoichi1_1', 'natsumixyoichi1_2', 'natsumixyoichi1_3', 'natsumixyoichi1_4', 'natsumixyoichi1_5',
        'natsumixyoichi1_6', 'natsumixyoichi1_7', 'natsumixyoichi1_8', 'natsumixyoichi1_9', 'natsumixyoichi1_10',
        'natsumixyoichi2_1', 'natsumixyoichi2_2', 'natsumixyoichi2_3', 'natsumixyoichi2_4', 'natsumixyoichi2_5',
        'natsumixyoichi2_6', 'natsumixyoichi2_7', 'natsumixyoichi2_8', 'natsumixyoichi2_9', 'natsumixyoichi3_1',
        'natsumixyoichi3_2', 'natsumixyoichi3_3', 'natsumixyoichi3_4', 'natsumixyoichi3_5', 'natsumixyoichi3_6',
        'natsumixyoichi3_7', 'natsumixyoichi3_8', 'natsumixyoichi3_9', 'natsumixyoichi3_10',
        'sx crack_yoichixhiro_y1', 'sx crack_yoichixhiro_y2', 'sx crack_yoichixhiro_y3',
        'sx crack_yoichixhiro_y4', 'sx crack_yoichixhiro_y5', 'sx crack_yoichixhiro_y6',
        'sx crack_yoichixhiro_y7', 'sx crack_yoichixhiro_y8', 'sx crack_yoichixhiro_y9',
        'sx crack_yoichixhiro_y10', 'sx crack_yoichixhiro_y11', 'sx crack_yoichixhiro_y12',
        'sx crack_natsumixhunter_u1', 'sx crack_natsumixhunter_u2', 'sx crack_natsumixhunter_u3',
        'sx crack_natsumixhunter_u4', 'sx crack_natsumixhunter_u5', 'sx crack_natsumixhunter_u6',
        'sx crack_natsumixhunter_u7', 'sx crack_natsumixhunter_u8', 'sx crack_natsumixhunter_u9',
        'sx crack_natsumixhunter_u10', 'sx crack_natsumixhunter_u11', 'sx crack_natsumixhunter_u12',
        'sx crack_natsumixhunter_u13', 'sx crack_natsumixhunter_u14', 'sx crack_natsumixhunter_u15',
        'aidenxyoichi1_1', 'aidenxyoichi1_2', 'aidenxyoichi1_3', 'aidenxyoichi1_4', 'aidenxyoichi1_5',
        'aidenxyoichi1_6', 'aidenxyoichi1_7', 'aidenxyoichi1_8', 'aidenxyoichi1_9', 'aidenxyoichi1_10',
        'aidenxyoichi1_11', 'aidenxyoichi1_12', 'aidenxyoichi2_1', 'aidenxyoichi2_2', 'aidenxyoichi2_3',
        'aidenxyoichi2_4', 'aidenxyoichi2_5', 'aidenxyoichi2_6', 'aidenxyoichi2_7', 'aidenxyoichi2_8',
        'aidenxyoichi2_9', 'aidenxyoichi2_10', 'aidenxyoichi2_11', 'aidenxyoichi3_1', 'aidenxyoichi3_2',
        'aidenxyoichi3_3', 'aidenxyoichi3_4', 'aidenxyoichi3_5', 'aidenxyoichi3_6', 'aidenxyoichi3_7',
        'aidenxyoichi3_8', 'aidenxyoichi3_9', 'aidenxyoichi3_10', 'aidenxyoichi3_11', 'aidenxyoichi3_12',
        'aidenxkeitaro1_1', 'aidenxkeitaro1_2', 'aidenxkeitaro1_3', 'aidenxkeitaro1_4', 'aidenxkeitaro1_5',
        'aidenxkeitaro1_6', 'aidenxkeitaro1_7', 'aidenxkeitaro1_8', 'aidenxkeitaro1_9', 'aidenxkeitaro1_10',
        'aidenxkeitaro1_11', 'aidenxkeitaro1_12', 'aidenxkeitaro1_13', 'aidenxkeitaro2_1', 'aidenxkeitaro2_2',
        'aidenxkeitaro2_3', 'aidenxkeitaro2_4', 'aidenxkeitaro2_5', 'aidenxkeitaro2_6', 'aidenxkeitaro2_7',
        'aidenxkeitaro2_8', 'aidenxkeitaro2_9', 'aidenxkeitaro2_10', 'aidenxkeitaro2_11', 'aidenxkeitaro2_12',
        'aidenxkeitaro2_13', 'aidenxkeitaro3_1', 'aidenxkeitaro3_2', 'aidenxkeitaro3_3', 'aidenxkeitaro3_4',
        'aidenxkeitaro3_5', 'aidenxkeitaro3_6', 'aidenxkeitaro3_7', 'aidenxkeitaro3_8', 'aidenxkeitaro3_9',
        'aidenxkeitaro3_10', 'aidenxkeitaro3_11', 'aidenxkeitaro3_12', 'aidenxkeitaro3_13',
    ]

    # crack_gallery screen 里显式 renpy.seen_image() 的判定名
    ZZZ_CRACK_SEEN = [
        'sx crack_yoichixhiro_y1', 'sx crack_yoichixhiro_h1', 'sx crack_natsumixhunter_u1',
        'sx crack_natsumixhunter_n1',
    ]

    ZZZ_ROUTES = ["hiro", "yoichi", "natsumi", "hunter", "taiga"]

    # 章节/路线推进标记（新游戏 label start 中定义）
    ZZZ_SCORE_VARS = [
        'score_hiro', 'score_hunter', 'score_natsumi', 'score_yoichi', 'score_taiga', 'score_taigatop',
        'score_taigabot', 'score_goro', 'score_aiden',
    ]
    ZZZ_SCORE_TARGET = 90


    # ---------------------------------------------------------------------
    # 小工具
    # ---------------------------------------------------------------------
    def _zzz_as_list(attr):
        """确保 persistent.<attr> 是 list，返回它。"""
        v = getattr(persistent, attr, None)
        if v is None or not isinstance(v, (list, tuple)):
            v = []
            setattr(persistent, attr, v)
        elif isinstance(v, tuple):
            v = list(v)
            setattr(persistent, attr, v)
        return v


    def _zzz_union(attr, values):
        lst = _zzz_as_list(attr)
        seen = set(lst)
        added = 0
        for v in values:
            if v not in seen:
                lst.append(v)
                seen.add(v)
                added += 1
        return added


    def _zzz_mark_seen(names):
        for n in names:
            try:
                renpy.mark_image_seen(n)
            except Exception:
                pass


    # ---------------------------------------------------------------------
    # 1) CG / 侧写画廊 (gallery_items)
    #    锁: GalleryItem.refresh_lock() -> renpy.seen_image(images[0]) or display in persistent.sx_unlocked
    #        购买: name.startswith("sx") -> display in persistent.sx_purchased (消耗 currency)
    #    解锁: 全部 images 标记 seen + 全部 display 写入 sx_unlocked + sx_purchased + currency 抬满
    # ---------------------------------------------------------------------
    def _unlock_gallery():
        imgs = []
        for ch in ZZZ_CG_IMAGES:
            imgs.extend(ZZZ_CG_IMAGES[ch])
        _zzz_mark_seen(imgs)
        _zzz_union("sx_unlocked", ZZZ_DISPLAYS)
        _zzz_union("sx_purchased", ZZZ_SX_PURCHASE_DISPLAYS)
        cur = getattr(persistent, "currency", 0) or 0
        if cur < 9999:
            persistent.currency = 9999
        return len(imgs)


    # 2) fx 画廊（特写/徽章）—— GalleryItem 同款锁，画面本已 testy=True 强制显示，这里补齐 seen
    def _unlock_fx_gallery():
        imgs = []
        for ch in ZZZ_FX_IMAGES:
            imgs.extend(ZZZ_FX_IMAGES[ch])
        _zzz_mark_seen(imgs)
        return len(imgs)


    # 3) 海报画廊 (long_gallery_items)
    def _unlock_poster_gallery():
        imgs = []
        for ch in ZZZ_LONG_IMAGES:
            imgs.extend(ZZZ_LONG_IMAGES[ch])
        _zzz_mark_seen(imgs)
        return len(imgs)


    # 4) crack_gallery 页签（汉化组 extra gallery，两页）
    #    锁: crack_gallery screen 里 renpy.seen_image("sx crack_...") 判断页签按钮
    def _unlock_crack_gallery():
        _zzz_mark_seen(ZZZ_CRACK_IMAGES)
        _zzz_mark_seen(ZZZ_CRACK_SEEN)
        return len(ZZZ_CRACK_IMAGES)


    # 5) 秘密菜单 secret_menu
    #    锁: screen main_menu 的敲门彩蛋 -> if len(persistent.routes_completed) >= 1 才 ShowMenu("secret_menu")
    #    解锁: routes_completed 补齐 5 条路线；gamebeat 标记通关
    def _unlock_secret_menu():
        _zzz_union("routes_completed", ZZZ_ROUTES)
        persistent.gamebeat = True
        return True


    # 6) Dress-up 服装：dressup_unlocked(char) 依赖 routes_completed（Hina/Yuki/Archer/Heather/Naoto/Kieran）
    def _unlock_dressup():
        _zzz_union("routes_completed", ZZZ_ROUTES)
        return True


    # 7) 角色图鉴 about：about_unlocked(char) 同样依赖 routes_completed
    def _unlock_about():
        _zzz_union("routes_completed", ZZZ_ROUTES)
        return True


    # 8) 剩余可购买条目/徽章经济：保证 currency 足够（journal 小游戏会再加）
    def _unlock_currency():
        if (getattr(persistent, "currency", 0) or 0) < 9999:
            persistent.currency = 9999
        return persistent.currency


    # 9) Love-Love 结局门槛（score_*）—— 仅当变量已存在于 store 时抬到 ZZZ_SCORE_TARGET
    #    day33_*.rpy: if score_hiro >= 90 -> 最好结局分支
    #    store 取法: renpy.store (7.4/8.6 均在 renpy/__init__.py 里挂好) -> 兜底 globals()
    #    不用 `import store`，也不判定 long（Py2-only），避免 8.6 的 Py3 里 NameError
    def _zzz_store():
        st = getattr(renpy, "store", None)
        if st is not None:
            return st
        return globals()

    def _unlock_scores():
        if not getattr(persistent, "zzz_unlock_scores", True):
            return 0
        st = _zzz_store()
        n = 0
        for name in ZZZ_SCORE_VARS:
            try:
                cur = getattr(st, name, None)
                # bool 是 int 子类，显式排除，别把标记位当数值改
                if isinstance(cur, bool) or not isinstance(cur, (int, float)):
                    continue
                if cur < ZZZ_SCORE_TARGET:
                    setattr(st, name, ZZZ_SCORE_TARGET)
                    n += 1
            except Exception:
                pass
        return n


    # 10) 兜底：把 Ren'Py 已知的全部 image 名标记为 seen
    #     （只被 gallery 的 seen_image 判定读取；游戏里没有别的 seen_image 逻辑分支）
    def _unlock_all_seen_images():
        try:
            names = list(renpy.list_images())
        except Exception:
            names = []
        _zzz_mark_seen(names)
        return len(names)


    # 汇总：幂等。注意 Ren'Py 8.x 的 after_load_callbacks 会把异常向上抛并中断读档，
    # 所以这里吞掉所有异常，只把错误记到 persistent.zzz_unlock_error 供排查。
    def _unlock_fast():
        """Cheap part: a few thousand persistent writes, runs during init."""
        if not getattr(persistent, "zzz_unlock_enabled", True):
            return
        try:
            _unlock_gallery()
            _unlock_fx_gallery()
            _unlock_poster_gallery()
            _unlock_crack_gallery()
            _unlock_secret_menu()
            _unlock_dressup()
            _unlock_about()
            _unlock_currency()
            _unlock_scores()
            persistent.zzz_unlock_stamp = ZZZ_UNLOCK_VERSION
            persistent.zzz_unlock_error = ""
        except Exception as e:
            try:
                persistent.zzz_unlock_error = "%s: %s" % (type(e).__name__, e)
            except Exception:
                pass

    def _unlock_heavy():
        """The 10k-image seen sweep. Kept out of init: iOS kills apps whose
        launch blocks the main thread for more than ~10 s (0x8BADF00D)."""
        if not getattr(persistent, "zzz_unlock_enabled", True):
            return 0
        if getattr(persistent, "zzz_unlock_seen_done", False):
            return 0
        n = 0
        try:
            n = _unlock_all_seen_images()
            persistent.zzz_unlock_seen_done = True
        except Exception as e:
            try:
                persistent.zzz_unlock_error = "seen: %s: %s" % (type(e).__name__, e)
            except Exception:
                pass
        try:
            renpy.save_persistent()
        except Exception:
            pass
        return n

    _zzz_heavy_scheduled = [ False ]

    def _unlock_all():
        _unlock_fast()
        try:
            renpy.save_persistent()
        except Exception:
            pass


init 999 python:

    # 启动即执行：此时 persistent 已从磁盘载入（main.py: persistent.update() 早于 initcode）。
    # 只做廉价部分；1 万张图的 seen 兜底推迟到首帧之后，避免 iOS 启动看门狗。
    _unlock_fast()

    def _zzz_unlock_heavy_cb():
        if _zzz_heavy_scheduled[0]:
            return
        _zzz_heavy_scheduled[0] = True
        try:
            config.periodic_callbacks.remove(_zzz_unlock_heavy_cb)
        except Exception:
            pass
        _unlock_heavy()

    if _zzz_unlock_heavy_cb not in config.periodic_callbacks:
        config.periodic_callbacks.append(_zzz_unlock_heavy_cb)

    def _zzz_unlock_start_cb():
        _unlock_all()

    # 新游戏开始时（_start_store 里调用）
    if _zzz_unlock_start_cb not in config.start_callbacks:
        config.start_callbacks.append(_zzz_unlock_start_cb)
    # 读档后（_after_load 里调用，早于 label after_load）
    if _zzz_unlock_start_cb not in config.after_load_callbacks:
        config.after_load_callbacks.append(_zzz_unlock_start_cb)


# 读档后备入口（Ren'Py 会在 _after_load 之后 jump 到这里）
label after_load:
    $ _unlock_all()
    return
