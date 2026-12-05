# Reactor 2: Idle Nuclear Tycoon 1.1.16 — iOS IPA (No Ads / Free IAP / No Stutter)

本仓库用于通过 GitHub Actions **编译（重打包）** 修改后的 IPA。

- 基包：`reactor2-base` Release 的 `base.ipa`（已解密的原版 1.1.16）。
- `patch_reactor.py`：对 `UnityFramework`（Unity 6000.3.27f1 / IL2CPP metadata v39）做二进制补丁：
  - 去广告：`AdsManager.RewardedAdsSkipOwned/CanShowRewarded=true`、`CanShowInterstitial=false`、`AdsMAX.Init/ShowBanner/...=ret`，奖励广告走 skipPlayback 直接发奖。
  - 内购免费：`IAPManagerSO.BuyBillingProduct` 存根按 productId 调 `OnPurchaseSuccess`；`CanInitiatePurchase/get_CanPurchase/IsBillingProductPurchased/IsLifetimeOwned/IsSubscriptionActive/...` 强制 true。
  - 卡顿修复：跳过 `RsgSaveManager` 每 15s 的主线程 `BinaryFormatter` 全量存档（改为在 pause/focus 丢失/quit 时保存）；`ReconcilePurchaseFlow`（每 15s StoreKit 轮询）置空。
  - 反作弊兜底：`CheatFlagsSO.Raise` 置空、`IsFlagged=false`、`ProgressReset.CanStart=false`。
- 工作流 `build-reactor2-ipa` 下载基包、打补丁、重打包并上传 artifact（需重签后安装）。
