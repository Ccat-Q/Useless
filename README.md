# Upload Labs 3.0.15 — iOS IPA (No Ads / Free IAP)

本仓库用于通过 GitHub Actions **编译（重打包）** 修改后的 IPA。

- 基包：`uploadlabs-base` Release 的 `base.ipa`（已解密的原版 3.0.15）。
- `patch_uploadlabs.py` + `gdc_codec.py`：对 Godot 4.7.2 的 PCK 内 GDScript 二进制 token（`.gdc` / GDSC v101 / zstd）做字节级重写：
  - 去广告：`scripts/Ads.gdc` 的 `_ready()` 直接 `return`（不初始化 MobileAds/UMP、不加载广告）；`show_ad()` 不再播放激励广告，改为直接 `ad_shown.emit()` + `reward()`（照发 50 token）。
  - 内购免费：`scripts/premiums.gdc` 的 `update_premiums()` 三个平台分支的 `premiums[i] = ...` 一律改为 `true` → 所有 premium 及其 features（ad_remover / permanent_boost / chronomancer / daily_tokens ...）直接变为已拥有。
- 只改 PCK 内 2 个文件（重算 md5、重建 PCK 目录），其余 2763 个条目原样。
- 工作流 `build-uploadlabs-ipa` 下载基包、打补丁、重打包并上传 artifact（需重签后安装）。
