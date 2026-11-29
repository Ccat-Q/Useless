# Camp Buddy 汉化版 V2.3 → iOS 27 IPA

把 Android 版的《Camp Buddy 汉化版 V2.3》（Ren'Py 7.4.11 / Python 2.7 / 混淆过的 APK）
重打包成 **iOS 27 原生 IPA**，并内置**内容全解锁**补丁。

## 为什么不是“格式转换”

APK 里的可执行文件是 `lib/arm64-v8a/librenpython.so`（ELF），iOS 要的是 arm64 Mach-O；
`classes.dex` 也无法在 iOS 上运行。真正的移植路径是：**把游戏数据（脚本 + 素材）搬到
Ren'Py 官方的 iOS 运行时上重新构建**。

Ren'Py 7 的 `.rpyc` 是 Python 2 字节码，而 iOS 27 需要的那一代 renios（Ren'Py 8.6.2）
跑的是 Python 3.12 + SDL3 + MetalANGLE，并且**已经采用 UIScene 生命周期**——这正是 iOS 27
强制要求的东西（见 Apple TN3187：iOS 26 只告警，下一个大版本变成 assert）。
所以流程是：

```
APK ──反混淆──> game/ ──unrpyc──> *.rpy ──fix_scripts──> Ren'Py 8.6.2 编译 ──> *.rpyc(Py3.12)
                                                                      │
renios 8.6.2 Xcode 工程 (UIScene / SDL3) + prebuilt arm64 静态库 ───────┤
                                                                      ▼
                                              xcodebuild (iOS 27 SDK) → Payload/CampBuddy.app → .ipa
```

## 仓库结构

| 路径 | 作用 |
| --- | --- |
| `game-src/game/**/*.rpy` | 从 APK 反编译并规范化后的游戏源码（1027 个，含 `tl/chinese` 汉化） |
| `unlock/zzz_unlock.rpy` | 内容全解锁补丁（11 类锁，见 `unlock/UNLOCK_MAP.md`） |
| `scripts/prepare_game.py` | 解 APK、剥掉路径段上的 `x-` 混淆前缀、丢弃 Android 专用资源；`--media-only` 只取素材 |
| `scripts/fix_scripts.py` | Py2→Py3 与 Ren'Py 7→8 语法归一（幂等，可重复跑） |
| `scripts/assemble_base.sh` | 组装 renios 需要的 `base/`（main.py + renpy/ + lib/python3.12 + game/） |
| `ios/prototype/` | renios 8.6.2 工程（已改：arm64-only、无签名、bundle id `com.ccat.campbuddy`） |
| `ios/scripts/build-ipa.sh` | xcodebuild + Payload 组装 + ad-hoc 签名 + zip + 自检 |
| `.github/workflows/build-ios.yml` | 两段式 CI：ubuntu 编译脚本，Xcode 27 打 IPA |

## 构建

推 `main` 或手动 `workflow_dispatch` 即可，产物：
- Actions artifact `camp-buddy-ios27-ipa`
- Release `ios-ipa` 下的 `CampBuddy.ipa`

输入参数：`sign_mode`（`adhoc` 默认 / `none`）、`publish_release`。

游戏数据（1.77 GB APK）以 `game-data` release 的 `apk.part00..04` 分片提供，CI 里
`cat` 回单文件并校验 `sha256`。

## 安装

产出的 IPA 是 **未签名 / ad-hoc 签名**，结构合法（`Payload/CampBuddy.app`，arm64 Mach-O，
`LC_BUILD_VERSION` 指向 iOS SDK 27，含 `UIApplicationSceneManifest`），但需要你自己签名：
TrollStore 直装，或用 Sideloadly / AltStore / Xcode 重签（需自备开发者证书）。
