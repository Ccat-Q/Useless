# Camp Buddy 汉化版 V2.3 — 内容锁全清单（UNLOCK_MAP）

- **目标：Ren'Py 8.6.2 / Python 3.12 / iOS 27（UIScene + SDL3 + MetalANGLE，官方 renios）**
- 兼容基线：Ren'Py 7.4.11 / Python 2.7（同版本 rpyc 时代）；补丁只用了两版都有的 API，可从 7.4 包直接过渡到 8.6 包
- 分析输入：`work/decompiled/game/**`（1027 个 `.rpyc` 全量反编译，成功 1027 / 失败 0；已由 `repo/scripts/fix_scripts.py` 归一化为 Ren'Py 8 语法，0/1027 二次改动 = 幂等）
- 行号说明：**行号均指 `work/decompiled/game/*.rpy`（反编译产物）**，不是原始 rpyc 偏移；原始工程没有 `.rpy` 源，因此反编译产物就是唯一可引用的源码视图。
- 判定依据：`persistent.*` 是全局持久化（跨存档、跨新游戏），存档文件本身**不存** persistent，所以 `init` 阶段改 persistent 对老存档同样生效；`config.start_callbacks` / `label after_load` 只是兜底双保险。

---

## 0. 结论速览

| # | 锁类别 | 锁载体 | 判定位置 | 本补丁函数 |
|---|--------|--------|----------|-----------|
| 1 | CG/侧写画廊（`gallery_items`，186 条目 × 3 语种） | `renpy.seen_image(images[0])` + `persistent.sx_unlocked` | `gallery_config.rpy:91-96`、`gallery.rpy:207,276` | `_unlock_gallery()` |
| 2 | 画廊 sx 条目**购买**（花徽章） | `persistent.sx_purchased` + `persistent.currency` | `gallery_config.rpy:62-70,72-78`、`gallery.rpy:214,224` | `_unlock_gallery()` + `_unlock_currency()` |
| 3 | crack_gallery 页签（汉化组附加 5 条目 / 2 页） | `renpy.seen_image("sx crack_*")` | `crack_gallery.rpy:31,37` | `_unlock_crack_gallery()` |
| 4 | fx 画廊（徽章/特写，97 条目） | `GalleryItem.refresh_lock` 同款 | `fx_gallery.rpy:74-78` | `_unlock_fx_gallery()` |
| 5 | 海报画廊（`long_gallery_items`，8 条目） | **实测无锁**（hotspot 直出） | `poster_gallery.rpy:35-42` 无条件 `Function(change_poster, …)` | `_unlock_poster_gallery()`（只补 seen，保持版本一致性） |
| 6 | 秘密菜单 `secret_menu` | `len(persistent.routes_completed) >= 1` | `screens.rpy:1371-1376` | `_unlock_secret_menu()` |
| 7 | Dress-up 服装（6 个角色解锁） | `persistent.routes_completed` | `dressup.rpy:268-281` | `_unlock_dressup()` |
| 8 | 角色图鉴 `about`（6 个角色 + William） | `persistent.routes_completed` | `about.rpy:13-29` | `_unlock_about()` |
| 9 | 通关标记 `persistent.gamebeat` | 写 `True`，全工程无读取分支 | `day32_*.rpy:668/859/1037/1278`、`day33_hiro.rpy:914` | `_unlock_secret_menu()` |
| 10 | Love-Love 数值门槛（`.score_*` ≥ 90 → 最好结局） | 剧情变量 `score_hiro/…/score_taigabot` | `day33_hiro.rpy:918-922`、`day32_taiga.rpy:676`、`day32_natsumi.rpy:1286`、`day32_hunter.rpy:867`、`day32_yoichi.rpy:1043-1045` | `_unlock_scores()` |
| 11 | 全部 `seen_image` 兜底（10657 张图） | `persistent._seen_images` | `renpy/exports.py:2414-2439`（SDK） | `_unlock_all_seen_images()` |

---

## 1. 引擎层事实（决定补丁形态）

| 事实 | 证据（Ren'Py 8.6.2 SDK） | 对补丁的影响 |
|------|--------------------------|--------------|
| persistent 在 init 代码**之前**从磁盘载入 | `renpy/main.py:441`（`persistent.init()`）→ `:468`（`persistent.update()`）→ `:476`（`renpy.store.persistent = …`）→ 之后才跑 initcode | `init 999 python` 里直接改 persistent 是安全的，启动一次即生效，等价于 `splashscreen` 钩子；且不会覆盖玩家设置 |
| `config.start_callbacks` 存在且无参调用 | `renpy/common/00start.rpy:34`（`= []`）、`:174`（`for i in config.start_callbacks: i()`） | 新游戏入口，用 `init 999 python` 注册 |
| `config.after_load_callbacks` + `label _after_load` → 用户 `label after_load` | `00start.rpy:57`、`:120`（回调）、`:143-144`（`jump expression "after_load"`） | 读档入口（`after_load` 标签原本**不存在**于本工程，新增不冲突；lint 已验证无重名）。注意 8.x 的回调**会让异常穿透并中断读档**，所以 `_unlock_all()` 一律吞异常 |
| `renpy.mark_image_seen(name)` 在 8.6 仍存在，且会把每个分量 `str()` 化后写 `renpy.game.persistent._seen_images` | `renpy/exports/persistentexports.py:129-139`；`seen_image` 同一 key（`:113-126`） | 只要 key 与 `GalleryItem.images[0]` 完全一致即可解锁，空格分隔即 tuple 分段 |
| `renpy.list_images()` 在 8.6 仍返回字符串名列表 | `renpy/display/image.py:47-53` | 全量兜底 sweep 可用，无需枚举 10657 条硬编码 |
| 用户脚本在 8.6 里跑 **Python 3.12**（不再是 Py2 + `unicode_literals`） | pkg 内置 `lib/py3-*` 解释器 | 补丁必须 Py3 语法：无 `long`/`unicode`/`xrange`/`iteritems`/`print 语句`；字符串统一 `str`，不存在 Py2 隐式转码问题 |
| 游戏自带 `label splashscreen` / `label before_main_menu` | `script.rpy:26045`、`hanhua_splash.rpy:11` | **不能再定义**这两个标签，所以启动入口走 `init 999 python`（时机等价且更早于主菜单） |

---

## 2. 逐类详解

### 2.1 CG / 侧写画廊（最大的一类）

**锁变量**
- `persistent._seen_images`（key = `tuple(image_name.split())`）— 由 `renpy.seen_image()` 读取
- `persistent.sx_unlocked`（list of display 名，三语种混存）
- `persistent.sx_purchased`（list of display 名，仅 `name.startswith("sx")` 的条目）
- `persistent.currency`（徽章数，购买 sx 条目一次扣 `sx_price=2`，`gallery_config.rpy:4`）

**判定代码**
```
gallery_config.rpy:62-70   def is_purchased(img):  sx 条目 -> img.display in persistent.sx_purchased
gallery_config.rpy:72-78   def unlock_img(img):    currency >= 2 且未购买 -> currency -= 2, sx_purchased.append(display)
gallery_config.rpy:81-88   class GalleryItem(name, display, images)
gallery_config.rpy:91-96   def refresh_lock(self):
                               if renpy.seen_image(self.images[0]) or self.display in persistent.sx_unlocked:
                                   self.is_locked = False
                               else: self.is_locked = True
```
**读取方**：`screen gallery`（`gallery.rpy:207,276` 每格调 `refresh_lock()`；`:209,278` 画锁图；`:214` 画购买按钮；`:224` 判 `persistent.currency >= sx_price`；`:187` 显示徽章数）、`screen gallery_closeup`。

**解锁条件（原版）**：条目首图在剧情里被 `show/scene` 过，或对应 sx 场景做过 → display 进 `sx_unlocked`；sx 条目还要花 2 徽章购买。

**补丁做法**：把 `gallery_images.rpy` 里 878 条 `GalleryItem(...)` 定义中的 images 全量抽出（2270 个唯一 image 名）逐个 `renpy.mark_image_seen`；把 520 个 display（西/葡/英三语 + 236 条 `persistent.sx_unlocked.append("…")` 字面量）并集进 `sx_unlocked`；280 个 sx display 并集进 `sx_purchased`（直接跳过扣费流程）；`currency` 抬到 9999。

> 只写 display 不够：`refresh_lock` 用 `images[0]` 的 `seen_image` 做主判定，must 两路都补。反过来只 mark seen 也不够：sx 条目仍会因 `is_purchased` 为 False 而显示"购买"遮罩。所以三条路一起补。

### 2.2 crack_gallery 页签（汉化组自带的 extra gallery）

**判定代码**
```
crack_gallery.rpy:31  if renpy.seen_image("sx crack_yoichixhiro_y1") or renpy.seen_image("sx crack_yoichixhiro_h1"):
crack_gallery.rpy:37  if renpy.seen_image("sx crack_natsumixhunter_u1") or renpy.seen_image("sx crack_natsumixhunter_n1"):
```
**读取方**：`screen crack_gallery`（第 0 页两个入口按钮）；第 1 页仍是 `crack_gallery_items[2..4]` 直出，无锁。

**解锁**：`crack_gallery_items`（5 条目 / 130 图）全部 mark seen，并显式补上面 4 个判定名。

### 2.3 fx 画廊（徽章 / 特写）

`fx_gallery.rpy:74-78` 走 `item.is_locked`，但同一处 `testy = True` 强制放行，实际不锁；仍把 192 个 fx image 全部 mark seen，避免任何版本差异（例如 iOS 版 UI 微调）下重新出现锁。

### 2.4 海报画廊（`long_gallery_items`，24 条目 / 206 图）

实测**没有锁**：`poster_gallery.rpy:35-42` 的 8 个 hotspot 全部无条件 `Function(change_poster, long_gallery_items[…])`，进入即看。
补丁仍把 206 个 image mark seen —— 成本极低，且可防御 iOS 重打包版 UI 微调后有人给海报加 `refresh_lock` 的差异。

### 2.5 秘密菜单 `secret_menu`

**判定代码**
```
screens.rpy:1371  if len(persistent.routes_completed) >= 1:
screens.rpy:1372-1376  button area (1460,854,35,57)   # 主菜单右下角门板敲两下
                      -> knocks>=1 时 ShowMenu("secret_menu", dissolve)
```
**读取方**：`screen main_menu`（第二份定义，`screens.rpy:1303` 起，覆盖 `:466` 的第一份）。

**解锁**：`persistent.routes_completed` 补齐 `["hiro","yoichi","natsumi","hunter","taiga"]`。注意**只在至少一条路线通关后才追加**（`day33_*we.rpy`、`day341_*ge.rpy`、`day35_*we.rpy`、`day50_*pe.rpy` 共 11 处 `routes_completed.append`），单周目永远只有 1~2 条 → 这是"内容锁"的核心来源。

### 2.6 Dress-up 服装

**判定代码** `dressup.rpy:268-281`
```
def dressup_unlocked(char):
    Hina    -> "hiro"    in routes_completed
    Yuki    -> "yoichi"  in routes_completed
    Archer  -> "hunter"  in routes_completed
    Heather -> "hunter"  in routes_completed
    Naoto   -> "natsumi" in routes_completed
    Kieran  -> "taiga"   in routes_completed
```
**读取方**：`screen dressup`（`dressup.rpy:323` 遍历 `char_list` 时调 `dressup_unlocked`）。
**解锁**：同一份 `routes_completed` 补齐即可，无需改 `dressup_char` 数据表（服装本体没有独立锁变量）。

### 2.7 角色图鉴 `about`

**判定代码** `about.rpy:13-29`，与 dressup 同一套映射，额外一条：
```
about.rpy:26  elif char2 == "William" and len(persistent.routes_completed) < 1: return False
```
**读取方**：`screen about`（`about.rpy:60,76`）。
**解锁**：同上。

### 2.8 通关标记 `persistent.gamebeat`

写点：`day32_natsumi.rpy:1278`、`day32_hunter.rpy:859`、`day32_yoichi.rpy:1037`、`day32_taiga.rpy:668`、`day33_hiro.rpy:914`；读取点：**全工程只有 `script.rpy:26383` 的 default**（无任何分支读取）。补丁把它设为 `True` 以保持"已通关"语义一致，对流程无副作用。

### 2.9 Love-Love / 数值门槛（结局分支）

**判定代码（>= 90 = 最好结局）**
```
day33_hiro.rpy:918-922     if score_hiro >= 1 and <= 49 / 50..89 / >= 90
day32_yoichi.rpy:1043-1045 if score_yoichi >= 50 and <= 89 / >= 90
day32_taiga.rpy:676        elif score_taiga >= 90
day32_natsumi.rpy:1286     elif score_natsumi >= 90
day32_hunter.rpy:867       elif score_hunter >= 90
```
变量集合：`score_hiro, score_hunter, score_natsumi, score_yoichi, score_taiga, score_taigatop, score_taigabot, score_goro, score_aiden`（`script.rpy` 的 `label start` 内 `$ score_* = 0` 初始化，属**会话变量**而非 persistent）。

**解锁**：`_unlock_scores()` 在变量已存在于 store 时抬到 `ZZZ_SCORE_TARGET = 90`（只升不降，`int/long` 判定）。开关 `persistent.zzz_unlock_scores`（默认 True）可关。

### 2.10 `seen_image` 全量兜底

`renpy.list_images()` 在 lint 中报 **10657 张**。`_unlock_all_seen_images()` 把注册表里所有 image 名 mark seen。全工程只有 3 处 `seen_image` 调用（`gallery_config.rpy:92`、`crack_gallery.rpy:31,37`），全部是画廊 UI 判定，因此全量 mark 不会改变任何剧情分支。

---

## 3. 数据规模（补丁内静态表）

| 表 | 条目 | 唯一 image 名 | display 名 |
|----|------|--------------|-----------|
| `gallery_items`（6 角色） | 558（=186 × 3 语种） | 2270 | 520（含 sx 场景字面量） |
| `fx_gallery_items`（6 角色） | 291（=97 × 3） | 192 | — |
| `long_gallery_items`（6 角色） | 24（=8 × 3） | 206 | — |
| `crack_gallery_items` | 5 | 130 | 5 |
| `persistent.sx_unlocked.append` 字面量 | 236 处（82 个文件） | — | 236 |

分角色条目数（含三语种重复）：neutral 60 / hiro 90 / hunter 93 / yoichi 84 / natsumi 96 / taiga 135。

---

## 4. 明确**不存在**的锁（避免误改）

| 需求里提到的类别 | 实际情况 | 证据 |
|------------------|----------|------|
| Journal / Scenes **回放** | 无回放系统。`journal.rpy` 是"填空猜词"小游戏（`screen word_screen/end/tutorial`，`label journal_start`），产物只有 `persistent.currency += words_correct`（`journal.rpy:1226`），本身不被任何锁门控 | `journal.rpy:1023,1075,1160,1235,1254`；全工程 screens 列表无 scenes/journal 回放屏 |
| 章节选择（day select） | 无章节选择 UI。主线是 `script.rpy:26066 label start` → `jump day1` 单向推进；主菜单只有 New/Load/Gallery/Settings。`persistent.save_routes/current_route/save_name` 只是读档界面用来标注"这个档是哪条路线"的元数据（`save.rpy`、`load.rpy:247`），不是门控 | 全工程 `ShowMenu("…")` 只有 load/save/options/help/history/secret_menu/text_*/volume/main_menu/preferences |
| 成就系统 | 无成就/奖杯变量。经济系统 = 徽章 `persistent.currency`（journal 答题 + `foreplay.rpy:1308` 各 +N） | `grep achievement` 零命中 |
| 语音 / Love 场景开关 | `persistent.voicereplay` 是**玩家设置**（`chinese_lang.rpy:29-32` 复选框），不是内容锁；不动它 | 同上 |
| 语言 | `chinese_lang.rpy:1-3` 只在 `not hasattr(persistent,"current_lang")` 时写 `"English"`；汉化版运行时是 `"Chinese"`，补丁完全不碰 `current_lang` | `chinese_lang.rpy:1-3` |

---

## 5. 补丁**不触碰**的玩家设置（防止覆盖玩家偏好）

`persistent.current_lang`、`persistent.mute`、`persistent.animations`、`persistent.voicereplay`、`persistent.button_colors`、`persistent.foreplaytutorial`、`persistent.first_time`、`persistent.save_name`、`persistent.save_routes`、`persistent.current_route`、`_preferences.*`（音量/文本速度/跳过设置）。

---

## 6. 函数 → 锁对照

```
_unlock_gallery()            2.1  seen_image + sx_unlocked + sx_purchased
_unlock_fx_gallery()         2.3
_unlock_poster_gallery()     2.4
_unlock_crack_gallery()      2.2
_unlock_secret_menu()        2.5 (+2.8 gamebeat)
_unlock_dressup()            2.6
_unlock_about()              2.7
_unlock_currency()           2.1 购买经济
_unlock_scores()             2.9
_unlock_all_seen_images()    2.10 全量兜底
_unlock_all()                汇总，幂等，三个入口共用
```
---

## 7. Py3 / Ren'Py 8.6.2 兼容自检（补丁本体）

| 检查项 | 结论 |
|--------|------|
| `long` / `unicode()` / `xrange` / `iteritems` / `print` 语句 | 0 处（`isinstance(cur, (int, long))` 已改为 `isinstance(cur, (int, float))` 并显式排除 `bool`） |
| `except X, e:` 旧写法 | 0 处，全部 `except Exception as e:` |
| `import store` 依赖 | 已移除；改用 `renpy.store`（`renpy/__init__.py:635` 在 7.4/8.6 都挂好），兜底 `globals()` |
| 整数除法语义 | 无 `/` 运算，不存在 Py2 截断 vs Py3 真除差异 |
| `dict.keys()` 索引 | 0 处；遍历 `for ch in ZZZ_CG_IMAGES` 与顺序无关 |
| 字符串编码 | 全 `str`（8.6 天然 unicode）；文件头保留 `# -*- coding: utf-8 -*-`，仅影响源文件解码 |
| 8.x 回调异常语义 | `config.after_load_callbacks` 在 8.x 会穿透异常并中断读档 → `_unlock_all()` 全程吞异常，错误写 `persistent.zzz_unlock_error` |
| `label after_load` 语义 | 8.6 `00start.rpy:143-144` 仍 `jump expression "after_load"`，末尾 `return` 正确 |
| `renpy.mark_image_seen` 归一化 | 8.6 会 `str()` 化各分量后再写 `_seen_images`；补丁传入的都是 str，key 与 `seen_image()` 一致 |
