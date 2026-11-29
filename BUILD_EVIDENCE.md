# 构建证据（CI 实跑记录）

- Workflow：`.github/workflows/build-ios.yml`（`build-ios27-ipa`）
- 成功运行：GitHub Actions run `46266804999`（commit `49564e3`，`workflow_dispatch`）
- Release 产物：`ios-ipa` → `CampBuddy.ipa`，**1,698,143,330 字节（1.58 GiB）**

## 环境（来自 runner 日志）

| 项 | 值 |
| --- | --- |
| Runner 镜像 | `xcode-27-arm64` / 20261123.0387（macOS 27） |
| Xcode | **27.1**（Build 27A9275） |
| iOS SDK | **iPhoneOS27.1.sdk** |
| 编译目标三元组 | `arm64-apple-ios15.0` |
| 链接库 | `-lrenpython -lrenpy -lpython3.12 -lSDL3 -lSDL3_image -lassimp -lavformat … -lstdc++` + `-framework MetalANGLE` 等 |

## 关键日志

```
Xcode 27.1
Build version 27A9275
== produced: .../build/Release-iphoneos/CampBuddy.app ==
Format=app bundle with Mach-O thin (arm64)
Payload/CampBuddy.app/CampBuddy: Mach-O 64-bit executable arm64
-- LC_BUILD_VERSION --
      cmd LC_BUILD_VERSION
  platform IOS
     minos 15.0
       sdk 27.1
      arm64
== done: .../out/CampBuddy.ipa ==
```

## 两段式流水线

1. `scripts`（ubuntu-latest）
   - 从 `game-data` release 拉 `apk.part00..04` → `cat` → `sha256sum -c`（`3f6800a4…`）
   - `prepare_game.py` 解包 + 剥 `x-` 混淆前缀
   - 覆盖 `game-src/` 的反编译源码 + `unlock/zzz_unlock.rpy`，`fix_scripts.py` 归一
   - Ren'Py 8.6.2 `compile` → 1027 个 Py3.12 `.rpyc` → `rpyc.tar.gz`（74 MB artifact）
2. `ios`（xcode-27）
   - 拉 APK 分片、解素材（`--media-only`，29541 个文件 / 8.8 s）
   - 叠加编译好的 `.rpyc`
   - `assemble_base.sh` 组装 `base/`（main.py + renpy/ + lib/python3.12 + game/）
   - `build-ipa.sh`：xcodebuild（无签名）→ `Payload/CampBuddy.app` → ad-hoc 签名 → zip → 自检

## 验证

`python3 scripts/verify_ipa.py CampBuddy.ipa` 做静态审计：Payload 结构、Info.plist
（`UIApplicationSceneManifest` 必须在）、Mach-O arm64 + `LC_BUILD_VERSION sdk 27.x`、
`base/{renpy,lib/python3.12,game}` 齐全、无 `x-` 残留目录。

## 真机首启崩溃与修复（iOS 27.0.1 / iPhone18,3，0x8BADF00D）

首版 IPA 装机后启动被杀，崩溃报告关键行：

```
Exception Type: EXC_CRASH (SIGKILL)
Termination Reason: 0x8BADF00D  (scene-update watchdog, 10.00 s)
Thread 0 (main):
  launcher_main → Py_RunMain → pymain_run_file → run_mod → PyEval_EvalCode
    → builtin_compile → PyAST_obj2mod → obj2ast_expr (recursion)
```

根因三条，全部已修：

1. **没有随包发布 bytecode 缓存**：Ren'Py 把每个 `python:` 块的字节码放在
   `game/cache/bytecode-312.rpyb`。包内缺失时，启动必须把所有脚本块从源码重新
   `compile()`（也就是崩溃栈里的 `builtin_compile`）。本机实测：同一份 base，
   **无缓存 `Loading script` 74.8 s，有缓存 9.7 s**。
   → 流水线新增 “Warm the caches”：启动一次游戏、等 `bytecode-312.rpyb` 出现后
   SIGKILL，再把 `game/cache/*.rpyb` 一起打进包。

2. **debug 配置**：APK 里 `config.developer = True` 且 `config.debug_image_cache = True`
   （汉化组调试遗留）。前者开启 pyanalysis/控制台，后者禁用图像缓存回收。
   → `options.rpy` 改为 `False`（init 3.5 s → 1.4 s）。

3. **Ren'Py 8 的 breaking change**：`config.search_prefixes` 默认从 `["", "images/"]`
   变为 `[""]`，于是 `image logo = "UI/logo.png"`（实际文件 `images/UI/logo.webp`）
   解析失败，闪屏直接抛 `FileNotFoundError`。
   → `game-src/game/zzz_compat.rpy` 恢复 7.x 默认，同时把 `asset_fallback` 改成
   前缀感知（`""` 与 `images/` 双向 + 扩展名替换）。

另外两处稳健性改动：
- 解锁补丁拆分：`init` 只写少量 persistent（货币/画廊集合/路线），1 万张图的
  `seen` 兜底改到首帧之后的 `config.periodic_callbacks`，不再占用启动窗口。
- 补齐缺失资源的降级：`config.missing_image_callback` 返回占位 Text（并记录到
  `persistent.zzz_missing_images`），`renpy.movie_cutscene` 包 try/except，
  避免汉化包自带的 38 处死链（`CGs/*.jpg`、部分 `Audio/Voice/voices/*.ogg`）把游戏打断。

启动耗时（本机 2 核 VPS，仅为相对参考）：修前 ~33 s → 修后 ~13 s
（`Loading script` 9.7 s + init 1.4 s + interface 2.0 s），真机预计 3–5 s。

未改：`tl/chinese` 保留；`tl/spanish`/`tl/portuguese` 移除（游戏语言菜单仍在，
选择后会回落到英文原文），省下 30 MB 的 rpyc 反序列化时间与包体积。

## v2 产物（含启动修复）

- CI run `46275644732`（commit `36fddb8` / `53089e0` 之后），成功
- Release `ios-ipa` → `CampBuddy.ipa`，**1,677,079,103 字节**，sha256
  `c8351133fd27b5f3072cf762c05afac0d9b03393b883beee93c3aa0d5115ba96`
- 包内新增：`base/game/cache/{bytecode-312,screens,py3analysis}.rpyb`（CI 日志：
  “bytecode cache ready after ~5s”，bytecode-312.rpyb = 7.7 MB）
- `verify_ipa.py` 断言项新增：`base/game/cache/bytecode-312.rpyb` 必须存在，
  `base/game/tl/spanish` 必须不存在
- rpyc 数量：530（= 源文件数，含 `tl/chinese` 与解锁补丁）

## v3：素材归档（继续压低启动 I/O，汉化完全保留）

- CI run `46320416942`（commit `632ac46`），成功；Release `ios-ipa` →
  `CampBuddy.ipa` **1,662,481,301 字节**
- `scripts/pack_rpa.py` 把 `game/` 下 28,172 个散装素材打成 `game/archive.rpa`
  （1.22 GB，RPA-3.0，index 在尾部，header 回填），散装文件从 3 万降到 ~1.4 千：
  `packed 28172 files, 1219.8 MiB payload ... removed 28172 loose files`
- 例外：`.webm/.mp4/.avi/.mkv` 保持散装（播放要真实文件路径）；`.rpyc` 与
  `game/cache/*.rpyb` 也保持散装（脚本与缓存直接命中磁盘）
- 本机对同一 payload 验证：主菜单正常；FROG 画廊 10 张 CG 全部带中文标题
  （欢迎来到营地/合照/宿敌/兄弟法则/Aiden 的事故/日落守望/同眠/偷听/欺凌/群浴），
  金币 9999 —— 汉化与全解锁均不受归档影响
- 本机计时（2 核 VPS，波动较大）：散装 `Loading error handling` 1.5 s → 归档 0.9 s；
  `Loading script` 仍为 10–14 s（纯 AST 反序列化，34 MB，中文翻译 11 MB 占其中一部分）
