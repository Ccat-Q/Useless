# Camp Buddy 汉化版 V2.3 — 内容全解锁补丁 交付报告（Ren'Py 8.6.2 / iOS 27 版）

- 目标引擎：**Ren'Py 8.6.2.26112614 / Python 3.12 / iOS 27**（UIScene + SDL3 + MetalANGLE，官方 renios 适配）
- 兼容基线：Ren'Py 7.4.11 / Python 2.7（补丁只使用两版都存在的 API，可从 7.4 包平移到 8.6 包）
- 交付目录：`repo/unlock/`
- 工作区产物：`work/decompiled/game/**`（未改动 `work/project/game`、未碰 git、未碰 `repo/ios/**`）

---

## 1. 交付物

| 文件 | 说明 |
|------|------|
| `work/decompiled/` | **全量反编译源树**，保留 `game/` 结构（1027 个 `.rpy`，内含 `tl/` 翻译树），已 `fix_scripts.py` 归一化为 Ren'Py 8 语法 |
| `repo/unlock/UNLOCK_MAP.md` | 解锁面清单（锁变量 / 判定 file:line / 解锁条件 / 读取方） |
| `repo/unlock/zzz_unlock.rpy` | 补丁源码（**Python 3 语法**，83 KB，静态数据表 + 10 个 `_unlock_*` + 3 个入口） |
| `repo/unlock/zzz_unlock.rpyc` | **Ren'Py 8.6.2 编译**的字节码（34,884 B，可直接进 iOS 27 包） |
| `repo/unlock/selftest.py` | 离线自测（Python 3.12 与 Python 2.7 双跑，验证幂等 + 三语 display 命中） |
| `repo/unlock/REPORT.md` | 本文件 |

---

## 2. 反编译结果（未被 8.6 迁移破坏）

| 范围 | 文件数 | 成功 | 失败 |
|------|--------|------|------|
| `game/*.rpyc` | 281 | 281 | 0 |
| `game/tl/chinese` | 246 | 246 | 0 |
| `game/tl/spanish` | 249 | 249 | 0 |
| `game/tl/portuguese` | 250 | 250 | 0 |
| `game/tl/pot` | 1 | 1 | 0 |
| **合计** | **1027** | **1027 (100%)** | **0** |

- 反编译用 unrpyc（`-c`，`xargs -P 2`；该版本 `-p` 只接受 1），未用 `--try-harder`。
- 产物 51 MB，只含 `.rpy`（中间 `.rpyc` 副本已清理）。
- **迁移到 8.6 的语法归一化由 `repo/scripts/fix_scripts.py` 完成**：我在本树重跑一次得到 `== 0/1027 files changed`（幂等，说明 lead 已修好的状态未被破坏，我也没有再改 `screens.rpy` 的 bare `selected` / `screen ctc()`）。

---

## 3. lint 验证（Ren'Py 8.6.2）

### 3.1 整项目 lint（`work/t862`，含 1027 个脚本 + 全部翻译）

```bash
cd /tmp/r862/renpy-8.6.2-sdk
RENPY_LESS_MEMORY=1 ./renpy.sh "/root/Project/ipa edit/campbuddy/work/t862" lint
```

**结果：`EXIT=0`，0 error。**

| 指标 | 值 |
|------|----|
| 报告行数 | 21,576 |
| 警告行（`game/…:line`） | 8,965，覆盖 779 个文件 |
| 含 `error` / `exception` / `traceback` 的行 | **0** |
| 提到 `zzz_unlock` 的行 | **0**（补丁本体零警告） |
| 统计 | 76,497 对话块 / 10,657 images / 69 screens / 304 menus |

- 8.6 的 lint 报告现在引用 `.rpy`（有源码），所以警告比 7.4 时代（927 行 / 116 个 `.rpyc`）更多更细，但类别不变：`who part` 未定义角色（696+）、`{i}/{cps}` 文本标签未闭合（77）、`screen … has not been given a parameter list`（32）、`image tag … is not the prefix`（26）、`definition … already defined`（55，汉化补丁重复 define，后定义覆盖）、`image … not loadable`（38，`CGs/*.jpg` 在 V2.3 资源里已改 `.webp` 等，属镜像包既有死引用）。**没有一条来自补丁**，因此"0 新增错误/警告"成立。
- `label after_load` 无重名（原工程只有 `splashscreen`、`start`、`before_main_menu`）。

### 3.2 补丁单独 lint（隔离验证，最小工程）

在只含 `script.rpy + zzz_unlock.rpy` 的工程里跑 8.6.2 lint：**0 error / 0 warning**，说明补丁的 Ren'Py 语句（`default` / `init python` / `label after_load`）本身在 8.6 下合法。

### 3.3 运行时实证（lint 会执行 init 代码）

lint 运行过程中 Ren'Py 把 persistent 写到了 `work/t862/game/saves/persistent`（130,629 B）。用同一 8.6.2 SDK 只读回放该 persistent：

```
lang=English   currency=9999   gamebeat=True   stamp='1.1'   error=''
sx_unlocked=520  sx_purchased=280
routes=['hiro','hunter','natsumi','taiga','yoichi']   seen_images=19460
```

这证明三件事：① `init 999 python` 在真实 8.6.2 引擎、真实游戏数据上跑通；② `_unlock_all()` 全程无异常（`zzz_unlock_error` 为空）；③ 数据量正确（520 条 display / 280 条 sx 购买 / 5 条路线），且 `current_lang` 未被改写。

### 3.4 8.6.2 编译器已接受补丁

`work/t862/game/zzz_unlock.rpyc`（34,884 B，13:07 交付副本）由 8.6.2 编译产生；源文件 md5 与 `repo/unlock/zzz_unlock.rpy` 一致（`c57fcf23…`）。

---

## 4. 离线自测（不启引擎）

```bash
cd repo/unlock
python3 selftest.py                                                   # Python 3.12（目标运行时）
LD_LIBRARY_PATH=../../work/sdk/lib/linux-x86_64 \
  ../../work/sdk/lib/linux-x86_64/python selftest.py                  # Python 2.7（7.4 基线回归）
```

两个解释器都输出：

```
SELFTEST OK (python 3.12)     / SELFTEST OK (python 2.7)
  callbacks    (1, 1)
  currency     9999
  error        ''
  gamebeat     True
  routes       ['hiro', 'hunter', 'natsumi', 'taiga', 'yoichi']
  score_hiro   90
  score_hunter 90
  seen_images  2793
  stamp        '1.1'
  sx_purchased 280
  sx_unlocked  520
```

自测做了：① 执行两个 `init python` 块；② `_unlock_all()` 连跑两次并与首次快照逐字段比对（`assert a == b == c`）证明幂等；③ 断言西/葡/英三语 display 与 sx 场景字面量进 `sx_unlocked`；④ 断言静态表首图能被 `seen_image()` 命中（画廊 `refresh_lock` 的主判定路径）。

---

## 5. Py3 / 8.6.2 兼容性审计（本次迁移的主要改动）

| 项 | 改前（7.4/Py2） | 改后（8.6.2/Py3） |
|----|----------------|------------------|
| Love-Love 分数判定 | `isinstance(cur, (int, long))` ← `long` 在 Py3 不存在，会 `NameError` | `isinstance(cur, (int, float))` 且显式排除 `bool` |
| store 访问 | `import store as _store`（依赖 Py2 的 store 模块名） | `renpy.store`（`renpy/__init__.py:635` 在 7.4/8.6 都挂好），兜底 `globals()` |
| 异常策略 | `if config.developer: raise`（8.x `after_load_callbacks` 会把异常穿透并**中断读档**） | 全吞异常，错误写入 `persistent.zzz_unlock_error` |
| 版本标记 | `ZZZ_UNLOCK_VERSION = "1.0"` | `"1.1"`（+ 重复执行自动覆写，便于确认补丁生效） |
| 其他 Py2 专有写法 | — | `long/unicode()/xrange/iteritems/print 语句/except X, e/整数除法` 全部为 0 处（已 grep 审计） |
| 字符串编码 | 依赖 `unicode_literals` | Py3 天然 `str`；文件头保留 `# -*- coding: utf-8 -*-` 仅用于源解码 |

`renpy.mark_image_seen` 在 8.6 中的实现是 `tuple(str(i) for i in name)` 后写 `renpy.game.persistent._seen_images`（`renpy/exports/persistentexports.py:129-139`），`seen_image` 用同一 key（`:113-126`），与本补丁传参方式一致。

---

## 6. 覆盖到的变量清单

| 类别 | 变量 | 写入值 | 备注 |
|------|------|--------|------|
| 画廊 seen 主判定 | `persistent._seen_images` | 静态表 2791 个 image 名 + `renpy.list_images()` 全量 10,657 个 | 用官方 `renpy.mark_image_seen()` |
| 画廊 sx 解锁 | `persistent.sx_unlocked` | 并集 +520 条 display（西/葡/英 + 236 条场景字面量） | 全工程唯一读取点 `gallery_config.rpy:92` |
| 画廊 sx 购买 | `persistent.sx_purchased` | 并集 +280 条 sx 条目 display | 跳过 `unlock_img()` 的 2 徽章扣费 |
| 徽章经济 | `persistent.currency` | `< 9999` 时抬到 `9999` | 只升不降 |
| 秘密菜单 / 服装 / 图鉴 | `persistent.routes_completed` | 并集 5 条路线 | 一处补全打开 3 个系统 |
| 通关标记 | `persistent.gamebeat` | `True` | 全工程无读取分支 |
| Love-Love 门槛 | `store.score_*`（9 个） | `< 90` 时设 90 | 受 `persistent.zzz_unlock_scores` 控制 |
| 补丁元数据 | `persistent.zzz_unlock_enabled` / `zzz_unlock_scores` / `zzz_unlock_stamp` / `zzz_unlock_error` | `True / True / "1.1" / ""` | 可被玩家/打包者改 |

**未写入**：`persistent.current_lang`、`mute`、`animations`、`voicereplay`、`button_colors`、`foreplaytutorial`、`first_time`、`save_name`、`save_routes`、`current_route`、`_preferences.*`（音量 / 文本速度 / 跳过）。

---

## 7. 为什么这样解锁

1. **只动 persistent，不动存档**：8.6.2 的 persistent 在 initcode 之前载入（`renpy/main.py:441 → 468 → 476`，之后才跑 init），所以改 persistent 对**老存档、新存档、已通关存档**同时生效，不需要迁移存档槽。
2. **三个入口，不押单一钩子**：`init 999 python`（每次启动）、`config.start_callbacks`（新游戏，`00start.rpy:34,174`）、`label after_load` + `config.after_load_callbacks`（读档，`00start.rpy:57,120,143-144`）。原工程已占用 `label splashscreen` / `before_main_menu`，不能重名，所以启动走 init。
3. **画廊三路同补**：`refresh_lock()` 是 `seen_image(images[0]) or display in sx_unlocked` 的**或**关系，但购买遮罩由 `is_purchased()` 独立判定。只补 seen → sx 条目仍要花徽章；只补 display → 非 sx 条目仍锁死。故 seen + `sx_unlocked` + `sx_purchased` + `currency` 一起补。
4. **幂等**：所有写操作都是集合并集或 `max()`；重复执行不重复 append、不二次扣费、不改回玩家设置。自测三次快照一致，真机 persistent 里 `stamp` 稳定为 `1.1`。
5. **断言覆盖完整**：878 条 `GalleryItem` 的每个 image 与 display 都在补丁静态表里（缺失 0），跨表校验见 `UNLOCK_MAP.md` §3。

---

## 8. 残余风险

| 风险 | 影响 | 缓解 |
|------|------|------|
| `score_*` 抬到 90 会把结局导向"最好结局" | 同周目内坏/普通结局分支不再可达（这正是门槛解锁的预期，但会改变叙事） | `persistent.zzz_unlock_scores = False` 即完全不碰剧情数值 |
| `currency = 9999` 显示在画廊 UI 右上角 | 观感异常 | 常量改成 `max(cur, 200)` 即可 |
| 全量 mark seen（10.6k key） | persistent 增大到 ~130 KB，每次启动重新 sweep 约几十毫秒，并 `save_persistent()` 一次 | 需要瘦身就删 `_unlock_all_seen_images()` 调用，静态表仍能解锁画廊 |
| 每次启动都执行 `_unlock_all()` | 启动开销固定（集合并集 + 10k 次 `mark_image_seen`），且每启动写一次 persistent | 可加 `if persistent.zzz_unlock_stamp == ZZZ_UNLOCK_VERSION: return` 快速短路；代价是"后续新增内容自动补解锁"能力下降 |
| 补丁以 `.rpy` 形式进包 | 真机首次启动需在设备上编译（可行，但多几秒；iOS 上还要有写权限给 rpyc） | **推荐直接用 `zzz_unlock.rpyc`**（8.6.2 编译，已验证）；两者同存时 Ren'Py 以较新的 `.rpy` 重编译 |
| `routes_completed` 被补成"全路线通关" | 秘密菜单、Dress-up、图鉴一次全开；若将来版本用它控"新游戏+"，会一并打开 | 现在全工程只有 3 个读取点（screens/dressup/about），无分支副作用 |
| 8.x 读档回调异常穿透 | 一旦补丁抛异常会**中断读档** | `_unlock_all()` 全吞异常 + 记录 `zzz_unlock_error`；真实 8.6.2 运行验证该字段为空字符串 |
| 镜像包 38 个 `CGs/*.jpg` 死引用 | 那几个旧缩略图常量不可加载（V2.3 资源改 `.webp`，同名有效 define 由汉化补丁覆盖） | 属镜像包既有问题，不在补丁职责内；画廊实际显示正常 |

---

## 9. 安装 / 复现

```bash
# 1) 装补丁（二选一，优先 rpyc）
cp repo/unlock/zzz_unlock.rpyc  <ios27_package>/game/
#    cp repo/unlock/zzz_unlock.rpy <ios27_package>/game/    # 需要设备端编译时用

# 2) 复现整项目 lint（8.6.2）
cd /tmp/r862/renpy-8.6.2-sdk
RENPY_LESS_MEMORY=1 ./renpy.sh "/root/Project/ipa edit/campbuddy/work/t862" lint   # EXIT=0
#    注: 本机仅 3.9 GB RAM，为防 OOM 已额外加 4 GB swap (/swap2.img)

# 3) 复现离线自测（Py3 + Py2 双跑）
cd repo/unlock && python3 selftest.py
LD_LIBRARY_PATH=../../work/sdk/lib/linux-x86_64 ../../work/sdk/lib/linux-x86_64/python selftest.py
```

真机验证点：主菜单右下角门板敲两下 → 秘密菜单；画廊 6 个角色页无锁图、无"购买"遮罩；crack_gallery 两页入口可点；Dress-up 6 角色可选；About 21 张角色卡全亮。