#!/usr/bin/env python3
"""
Static audit of the produced .ipa (no iOS device needed):

  * zip / Payload layout
  * Info.plist: iOS 27 relevant keys
  * Mach-O: arm64, LC_BUILD_VERSION platform/minos/sdk
  * Ren'Py base/ payload: engine package, stdlib, compiled scripts, unlock patch

Usage: python3 verify_ipa.py <ipa>
"""
import plistlib
import struct
import sys
import zipfile

CPU_ARCH_ABI64 = 0x01000000
CPU_TYPE_ARM64 = 12 | CPU_ARCH_ABI64
PLATFORMS = {1: "MACOS", 2: "IOS", 3: "TVOS", 4: "WATCHOS", 6: "MACCATALYST", 7: "IOSSIMULATOR",
             8: "TVOSSIMULATOR", 9: "WATCHOSSIMULATOR", 11: "VISIONOS", 12: "VISIONOSSIMULATOR"}


def macho_build_version(blob):
    magic = struct.unpack("<I", blob[:4])[0]
    if magic != 0xFEEDFACF:          # MH_MAGIC_64, little endian
        return {"magic": hex(magic), "note": "not a 64-bit Mach-O"}
    (cputype, cpusubtype, filetype, ncmds, sizeofcmds, flags, _res) = struct.unpack("<iiIIIII", blob[4:32])
    out = {"cputype": cputype, "arm64": cputype == CPU_TYPE_ARM64, "ncmds": ncmds}
    off = 32
    for _ in range(ncmds):
        cmd, cmdsize = struct.unpack("<II", blob[off:off + 8])
        if cmd == 0x32:  # LC_BUILD_VERSION
            platform, minos, sdk, ntools = struct.unpack("<IIII", blob[off + 8:off + 24])
            out["build_version"] = {
                "platform": PLATFORMS.get(platform, platform),
                "minos": "%d.%d.%d" % (minos >> 16, (minos >> 8) & 0xFF, minos & 0xFF),
                "sdk": "%d.%d.%d" % (sdk >> 16, (sdk >> 8) & 0xFF, sdk & 0xFF),
            }
        off += cmdsize
    return out


def main(path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    print("ipa size: %.2f GiB" % (sum(i.file_size for i in z.infolist()) / 2**30))
    print("entries:", len(names))
    top = sorted({n.split("/")[0] for n in names})
    print("top level:", top)
    assert top == ["Payload"], top

    app = "Payload/CampBuddy.app/"
    need = [
        app + "CampBuddy",
        app + "Info.plist",
        app + "base/main.py",
        app + "base/renpy/bootstrap.py",
        app + "base/renpy/common/00build.rpyc",
        app + "base/lib/python3.12/os.pyc",
        app + "base/game/script.rpyc",
        app + "base/game/screens.rpyc",
        app + "base/game/zzz_unlock.rpyc",
        # Without these the engine recompiles every python block at launch and
        # iOS kills the app (0x8BADF00D, 10 s scene-update watchdog).
        app + "base/game/cache/bytecode-312.rpyb",
        app + "base/game/archive.rpa",
    ]
    for n in need:
        print(("  OK   " if n in names else "  MISS ") + n)
    assert all(n in names for n in need)
    assert not [n for n in names if "/x-" in n or n.endswith("/x-game")], "obfuscated names left!"

    pl = plistlib.loads(z.read(app + "Info.plist"))
    keys = ["CFBundleIdentifier", "CFBundleDisplayName", "CFBundleShortVersionString",
            "CFBundleVersion", "MinimumOSVersion", "LSRequiresIPhoneOS",
            "UISupportedInterfaceOrientations", "UIApplicationSceneManifest", "UIDeviceFamily"]
    print("\nInfo.plist:")
    for k in keys:
        v = pl.get(k, "<missing>")
        print("  %-32s %r" % (k, v))
    assert "UIApplicationSceneManifest" in pl, "iOS 27 UIScene manifest missing"
    assert not [n for n in names if n.endswith("/base/game/tl/spanish")], "unused translations shipped"
    assert "SDLSceneConfiguration" in str(pl["UIApplicationSceneManifest"])

    b = z.read(app + "CampBuddy")
    print("\nMach-O (%.1f MiB):" % (len(b) / 2**20))
    info = macho_build_version(b)
    print(" ", info)
    bv = info.get("build_version", {})
    assert info.get("arm64"), info
    assert bv.get("platform") == "IOS", bv
    assert bv.get("sdk", "0").startswith("27."), bv

    game = [n for n in names if n.startswith(app + "base/game/")]
    print("\nbase/game entries: %d" % len(game))
    print("rpyc: %d" % len([n for n in game if n.endswith(".rpyc")]))
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main(sys.argv[1])
