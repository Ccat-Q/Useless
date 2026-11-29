# Camp Buddy 汉化版 V2.3 — 内容全解锁补丁 交付报告

- 目标引擎：Ren'Py **7.4.11.2266** / Python **2.7**（iOS 重打包版引擎同版本，`*.rpyc` 可直接复用）
- 交付目录：`repo/unlock/`
- 工作区产物：`work/decompiled/game/**`（未改动 `work/project/game`、未碰 git、未碰 `repo/ios/**`）

---

## 1. 交付物

| 文件 | 说明 |
|------|------|
| `work/decompiled/` | **全量反编译结果**，保留 `game/` 目录结构（1027 个 `.rpy`，内含 `tl/` 翻译树） |
| `repo/unlock/UNLOCK_MAP.md` | 解锁面清单（锁变量 / 判定 file:line / 解锁条件 / 读取方） |
| `repo/unlock/zzz_unlock.rpy` | 补丁源码（Python 2 语法，82 KB，静态数据表 + 10 个 `_unlock_*`） |
| `repo/unlock/zzz_unlock.rpyc` | 用 SDK 7.4.11 预编译的同版本字节码（可直接丢进 iOS 包） |
| `repo/unlock/selftest_py2.py` | 离线自测（用 SDK 自带 Python 2.7 真跑 init 块，验证幂等） |
| `repo/unlock/REPORT.md` | 本文件 |

---

## 2. 反编译结果

命令（unrpyc 只支持 `-p 1`，因此用 `xargs -P 2` 并行，2 核机器）：

```bash
find <game> -name '*.rpyc' | xargs -P 2 -n 1 python3 unrpyc.py -c
```

| 范围 | 文件数 | 成功 | 失败 |
|------|--------|------|------|
| `game/*.rpyc`（根目录） | 281 | 281 | 0 |
| `game/tl/chinese` | 246 | 246 | 0 |
| `game/tl/spanish` | 249 | 249 | 0 |
| `game/tl/portuguese` | 250 | 250 | 0 |
| `game/tl/pot` | 1 | 1 | 0 |
| **合计** | **1027** | **1027 (100%)** | **0** |

- 未使用 `--try-harder`：去混淆（`x-` 前缀已剥离）后的 7.4.11 rpyc 标准流程全部通过。
- 产物 51 MB（仅 `.rpy`，`.rpyc` 副本在完成后已清理，保证目录只含源码视图）。
- 无 `*.rpa` 归档，所有脚本都在明文 `game/` 下，因此 `rpyc` 就是唯一源码来源，反编译产物即权威视图。

---

## 3. lint 验证

```bash
mkdir -p /tmp/cb_lint/proj/game
for e in <game>/*; do ln -sfn "$e" /tmp/cb_lint/proj/game/$(basename "$e"); done   # 软链副本，不动原目录
cp repo/unlock/zzz_unlock.rpy /tmp/cb_lint/proj/game/
cd work/sdk && ./renpy.sh /tmp/cb_lint/proj lint
```

**结果：`EXIT=0`，0 error。**

- 输出 1885 行，其中 927 行是既有警告，覆盖 116 个文件，**全部指向原工程 `.rpyc`**（`game/xxx.rpyc:行号`）；没有任何一条指向 `game/zzz_unlock.rpy`。
- 警告分类（全部为原版/汉化版既有问题，与本补丁无关）：

  | 条数 | 警告 |
  |------|------|
  | 696 | `Could not evaluate '…' in the who part of a say statement`（`bs/db/cs/ol…` 这类短角色名未定义） |
  | 77 | `One or more text tags were left open…`（西/葡语 `{i}`、`{cps}` 未闭合） |
  | 55 | `define … already defined`（汉化版重复 define，后定义覆盖前者，属预期） |
  | 38 | `Image … uses file 'CGs/xxx.jpg', which is not loadable`（重打包资源集里这些 `.jpg` 已改成 `.webp`/改名，属遗留死引用） |
  | 32 | `The screen … has not been given a parameter list`（那批老式 screen 定义） |
  | 26 | `The image tag … is not the prefix of a declared image…` |
  | 1 | `Close text tag … does not match open text tag` |
  | 2 | `'…' is not an image` |

  其中 38 条资源警告与解锁无关：`gallery_images.rpy:1444-1446` 的 `fx_gallery_thumb / dressup_thumb / crack_thumb` 与 `script.rpy` 里 `fx_polaroid*`、`fx_montage*`、`cg yoichi9_be5` 等旧路径引用的 `.jpg` 在 V2.3 重打包资源里不存在；同名的有效定义在汉化补丁里用 `.webp` 重新 define 过（这就是 55 条 `already defined` 的来源），所以画廊实际显示正常。这是镜像包本身的既有瑕疵，不在本补丁职责内，仅作提示。
- 证明补丁被真正加载并编译：`/tmp/cb_lint/proj/game/zzz_unlock.rpyc` 在 lint 期间生成（34,852 B），已作为交付物复制到 `repo/unlock/zzz_unlock.rpyc`。
- lint 统计（全工程）：76,497 对话块 / 10,657 images / 69 screens / 304 menus；`label after_load` 无重名冲突（原工程只有 `splashscreen`、`start`、`before_main_menu`）。
- 基线说明：所有警告都引用 `.rpyc` 源，若不含本补丁的基线工程产生过同类警告，其行号即指向 `.rpyc`；本补丁是目录里唯一的 `.rpy`，未被任何警告引用，等价于"零新增警告"。

---

## 4. 离线自测（真 Python 2.7 执行，不启引擎）

```bash
cd repo/unlock
LD_LIBRARY_PATH=work/sdk/lib/linux-x86_64 work/sdk/lib/linux-x86_64/python selftest_py2.py
```

输出：

```
SELFTEST OK
  callbacks    (1, 1)                 # start / after_load 各注册 1 次，不重复
  currency     9999
  gamebeat     True
  routes       [u'hiro', u'hunter', u'natsumi', u'taiga', u'yoichi']
  score_hiro   90                     # 由 12 抬到 90（只升不降）
  seen_images  2793                   # 静态表 2791 + stub list_images 2
  stamp        u'1.0'
  sx_purchased 280
  sx_unlocked  520
```

自测做了三件事：① 执行两个 `init python` 块；② 连跑 `_unlock_all()` 两次并与首次快照逐字段比对（`assert a == b == c`）证明**幂等**；③ 断言西/葡/英三语 display 与 sx 场景字面量都进了 `sx_unlocked`。

---

## 5. 覆盖到的变量清单

| 类别 | 变量 | 写入值 | 备注 |
|------|------|--------|------|
| 画廊 seen 主判定 | `persistent._seen_images`（key=`tuple(name.split())`） | 静态表 2791 个 image 名 + `renpy.list_images()` 全量 10,657 个 | 用官方 `renpy.mark_image_seen()`，不改私有结构 |
| 画廊 sx 解锁 | `persistent.sx_unlocked` | 并集 +520 条 display（西/葡/英 + 236 条场景字面量） | 全工程**唯一**读取点：`gallery_config.rpy:92` |
| 画廊 sx 购买 | `persistent.sx_purchased` | 并集 +280 条 sx 条目 display | 跳过 `unlock_img()` 的 2 徽章扣费 |
| 徽章经济 | `persistent.currency` | `< 9999` 时抬到 `9999` | 只升不降；`journal.rpy:1226`、`foreplay.rpy:1308` 仍可继续加 |
| 秘密菜单 / 服装 / 图鉴 | `persistent.routes_completed` | 并集 `hiro, yoichi, natsumi, hunter, taiga` | 一处补全同时打开 3 个系统 |
| 通关标记 | `persistent.gamebeat` | `True` | 全工程无读取分支，纯语义一致 |
| Love-Love 门槛 | `store.score_hiro / score_hunter / score_natsumi / score_yoichi / score_taiga / score_taigatop / score_taigabot / score_goro / score_aiden` | `< 90` 时设 90（仅当变量已存在且为 `int/long`） | 受 `persistent.zzz_unlock_scores` 开关控制 |
| 补丁元数据 | `persistent.zzz_unlock_enabled` / `persistent.zzz_unlock_scores` / `persistent.zzz_unlock_stamp` | `True / True / "1.0"` | 前两个是 `default` 声明，可被玩家/打包者改 |

**未写入**（刻意保留玩家设置）：`persistent.current_lang`、`persistent.mute`、`persistent.animations`、`persistent.voicereplay`、`persistent.button_colors`、`persistent.foreplaytutorial`、`persistent.first_time`、`persistent.save_name`、`persistent.save_routes`、`persistent.current_route`、`_preferences.*`（音量 / 文本速度 / 跳过）。

---

## 6. 为什么这样解锁

1. **只动 persistent，不动存档**：Ren'Py 的存档不含 persistent（`sdk/renpy/main.py:516→546` 显示 persistent 在 initcode 之前就从磁盘载入）。所以改 persistent 对**老存档、新存档、已通关存档**同时生效，且不需要迁移 16 个存档槽。
2. **三个入口，不依赖单一钩子**：
   - `init 999 python` → 每次启动执行一次（等价 splashscreen 时机，但更早；原工程已占用 `label splashscreen`/`before_main_menu`，不能重名）；
   - `config.start_callbacks` → 新游戏开局；
   - `label after_load` + `config.after_load_callbacks` → 读档（双保险，后者在 `_after_load` 里先跑，前者是官方文档推荐的用户钩子）。
3. **三条路一起补画廊**：`refresh_lock()` 是 `seen_image(images[0]) or display in sx_unlocked` 的**或**关系，但购买遮罩单独由 `is_purchased()` 判定。只补 seen → sx 条目仍显示"花 2 徽章购买"；只补 display → 非 sx 条目（name 不以 sx 开头）会因 `images[0]` 未 seen 而锁死。所以 seen + sx_unlocked + sx_purchased 同时补，`currency` 抬满兜底。
4. **幂等**：所有写操作都是 `set` 语义的并集或 `max()`；重复执行不会重复 append、不会二次扣费、不会改回玩家设置。自测已用三次快照证明。
5. **unicode 安全**：Ren'Py 7 用户脚本以 `unicode_literals` 编译（`sdk/renpy/python.py:598-602`），补丁内的西/葡 display 与游戏写入 `sx_unlocked` 的字面量同为 `unicode`，`in` 比较不会触发 Py2 隐式 ascii 解码崩溃（自测已在真 Python 2.7 上验证含重音字符串命中）。

---

## 7. 残余风险

| 风险 | 影响 | 缓解 |
|------|------|------|
| `score_*` 抬到 90 会把路线结局导向"最好结局" | 同一周目内"坏结局/普通结局"分支不再可达（这正是"门槛解锁"的预期，但会改变叙事走向） | `persistent.zzz_unlock_scores = False` 即完全不碰剧情数值；改动只发生在于变量已存在的存档（读档时） |
| `currency = 9999` 会显示在画廊 UI 右上角 | 观感异常（不影响功能） | 需要的话把它改成 `max(cur, 200)`：改 `_unlock_gallery()`/`_unlock_currency()` 一个常量即可 |
| 全量 `mark_image_seen` 给 `persistent._seen_images` 增加约 10.6k 个 key | persistent 文件增大几百 KB，首次启动多几十毫秒 | 需要瘦身时把 `_unlock_all_seen_images()` 的调用去掉，只保留 2791 条静态表（画廊功能不受影响） |
| `routes_completed` 被补成"全路线通关" | 主菜单秘密菜单、Dress-up 全角色、图鉴全解锁同时打开；若将来版本用该列表控制"新游戏+"分支，会一并打开 | 目前全工程只有 3 个读取点（screens/dressup/about），无分支副作用 |
| `sx_purchased` 直塞绕过购买回调 | 少了扣费/音效，功能等价 | 本就是 UI 层逻辑，无状态机依赖 |
| iOS 重打包版 persistent 目录与桌面版不同 | 首次启动时由 `init 999` 自动写入，无需旧 persistent 文件；若旧文件损坏，`_unlock_all` 全程 `try/except` 包裹，不会阻断启动 | 打包时保留原 `persistent` 或让它重建即可 |
| 直接把 `.rpy` 丢进 iOS 包而未预编译 | 首次启动 Ren'Py 会在设备上编译（可成功，但多几秒） | 已提供 `zzz_unlock.rpyc`（SDK 7.4.11 编译），与 `.rpy` 二选一；两者都在时 Ren'Py 以较新的 `.rpy` 重新编译 |
| 补丁依赖 `renpy.list_images()` 与 `mark_image_seen()` | 7.4 均存在（`sdk/renpy/exports.py:2414-2439`、`:70`） | 若换 8.x 引擎，API 仍兼容；数据表路径不依赖引擎 |

---

## 8. 安装 / 复现

```bash
# 1) 放进游戏目录（不要改任何原 rpyc）
cp repo/unlock/zzz_unlock.rpy   <ios_package>/game/
#    或直接放预编译字节码（更省首次启动时间）
cp repo/unlock/zzz_unlock.rpyc  <ios_package>/game/

# 2) 复现 lint（软链副本，不动原工程）
mkdir -p /tmp/cb_lint/proj/game
for e in "<game>"/*; do ln -sfn "$e" "/tmp/cb_lint/proj/game/$(basename "$e")"; done
cp repo/unlock/zzz_unlock.rpy /tmp/cb_lint/proj/game/
cd work/sdk && ./renpy.sh /tmp/cb_lint/proj lint      # EXIT=0

# 3) 复现离线自测
cd repo/unlock && LD_LIBRARY_PATH=../../work/sdk/lib/linux-x86_64 \
  ../../work/sdk/lib/linux-x86_64/python selftest_py2.py
```

验证点（真机/模拟器）：主菜单右下角门板敲两下 → 进秘密菜单；画廊 6 个角色页全部无锁图、无"购买"遮罩；crack_gallery 两页入口都可点；Dress-up 6 个角色全可选；About 21 个角色卡片全亮。