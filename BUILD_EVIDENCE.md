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
