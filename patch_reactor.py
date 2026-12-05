import sys, struct
from keystone import Ks, KS_ARCH_ARM64, KS_MODE_LITTLE_ENDIAN

BIN=sys.argv[1]
data=bytearray(open(BIN,"rb").read())
ks=Ks(KS_ARCH_ARM64, KS_MODE_LITTLE_ENDIAN)

def asm(src, addr):
    enc,cnt=ks.asm(src, addr=addr)
    if enc is None: raise RuntimeError("asm failed: "+src)
    return bytes(enc)

def patch_insns(rva, insns, note=""):
    addr=rva
    blob=b""
    for s in insns:
        b=asm(s, addr+len(blob))
        blob+=b
    data[rva:rva+len(blob)]=blob
    print(f"[patch] {rva:#x} {note:34s} {len(blob)}B  {insns}")

def ret_true(rva,note=""):
    patch_insns(rva, ["mov w0,#1","ret"], note)
def ret_false(rva,note=""):
    patch_insns(rva, ["mov w0,#0","ret"], note)
def ret_void(rva,note=""):
    patch_insns(rva, ["ret"], note)

# ---------- ADS ----------
ret_true (0x2C405F4, "AdsManager.get_RewardedAdsSkipOwned")
ret_true (0x2C409B4, "AdsManager.CanShowRewarded")
# force rewarded coroutine skip-playback path so reward is granted without any ad
patch_insns(0x2C417C4, ["mov w8,#1"], "ShowRewardedCoroutine force skipPlayback")
ret_false(0x2C41044, "AdsManager.CanShowInterstitial")
ret_void (0x2C3F670, "AdsMAX.Init")
ret_void (0x2C3F77C, "AdsMAX.ShowBanner")
ret_void (0x2C3F7BC, "AdsMAX.HideBanner")
ret_false(0x2C3F7FC, "AdsMAX.IsInterstitialReady")
ret_void (0x2C3F83C, "AdsMAX.RequestInterstitial")
ret_true (0x2C3F87C, "AdsMAX.IsRewardedReady")
ret_void (0x2C3F940, "AdsMAX.RequestRewarded")

# ---------- IAP gates ----------
ret_true (0x2C87AAC, "IAPProductSO.get_CanPurchase")
ret_true (0x2C87B00, "IAPManagerSO.CanInitiatePurchase")
ret_true (0x2C8B7E8, "IAPManagerSO.IsBillingProductPurchased")
ret_true (0x2C8B838, "IAPManagerSO.IsLifetimeOwned")
ret_true (0x2C8B2F8, "IAPManagerSO.IsSubscriptionActive")
ret_true (0x2C8B594, "IAPManagerSO.IsSubscriptionPlanEntitled")
ret_true (0x2C8B648, "IAPManagerSO.IsSubscriptionOwnedForPurchaseUi")

# ---------- Anti-cheat neutralise ----------
ret_void (0x2AB23C4, "CheatFlagsSO.Raise")
ret_false(0x2AB058C, "CheatFlagsSO.get_IsFlagged")
ret_false(0x2C814A8, "ProgressReset.CanStart")

# ---------- Universal purchase bypass: BuyBillingProduct(productId) ----------
B=0x2C87E1C
GP=0x2C8A1F0; GPP=0x2C8A524; GCP=0x2C8A300; OPS=0x2C95248; COPS=0x2C86278
GRANT_PROD=B+0x44
GRANT_CUR =B+0x4C
DONE      =B+0x50
stub=[
 f"stp x29,x30,[sp,#-0x30]!",
 f"stp x19,x20,[sp,#0x10]",
 f"mov x19,x0",
 f"mov x20,x1",
 f"mov x0,x19",
 f"mov x1,x20",
 f"bl #{GP:#x}",
 f"cbnz x0,#{GRANT_PROD:#x}",
 f"mov x0,x19",
 f"mov x1,x20",
 f"bl #{GPP:#x}",
 f"cbnz x0,#{GRANT_PROD:#x}",
 f"mov x0,x19",
 f"mov x1,x20",
 f"bl #{GCP:#x}",
 f"cbnz x0,#{GRANT_CUR:#x}",
 f"b #{DONE:#x}",
 f"bl #{OPS:#x}",         # GRANT_PROD
 f"b #{DONE:#x}",
 f"bl #{COPS:#x}",        # GRANT_CUR
 f"ldp x19,x20,[sp,#0x10]", # DONE
 f"ldp x29,x30,[sp],#0x30",
 f"ret",
]
addr=B; blob=b""
for s in stub:
    b=asm(s, addr+len(blob)); blob+=b
data[B:B+len(blob)]=blob
# pad rest of BuyBillingProduct (until next func 0x2C88260) with NOP
NEXT=0x2C88260
nop=asm("nop", B+len(blob))
i=B+len(blob)
while i<NEXT:
    data[i:i+4]=nop; i+=4
print(f"[patch] {B:#x} BuyBillingProduct STUB      {len(blob)}B + nop fill to {NEXT:#x}")

# ---------- STUTTER FIX (~1s freeze every ~15s) ----------
# 1) RsgSaveManager autosave loop: every 15s it runs SaveInternal -> BinaryFormatter.Serialize
#    of the whole save on the main thread (~1s stall). Skip the periodic call; progress still
#    saved on OnApplicationPause/Focus-lost/Quit (all call SaveInternal(flush=1)).
patch_insns(0x2ACC558, ["nop"], "RsgSaveManager autosave skip periodic SaveInternal")
# 2) OfferSchedulerDriver.EvaluationRoutine (every 15s) -> IAPManagerSO.ReconcilePurchaseFlow
#    -> VoxelBusters BillingServices.GetTransactions (StoreKit poll). Disable; IAP is bypassed.
ret_void (0x2C8CF10, "IAPManagerSO.ReconcilePurchaseFlow (15s StoreKit poll)")
# 3) Leaderboard reporter submits a Game Center score on periodic market ticks (network).
#    Disable to remove periodic Game Center network stalls.
ret_void (0x2C7EB18, "GameServicesLeaderboardReporter.OnMarketTick (periodic GS submit)")

open(BIN,"wb").write(data)
print("written", BIN)
