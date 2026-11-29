#!/usr/bin/env bash
#
# Build the renios (Ren'Py 8.6 / SDL3 / iOS 27) Xcode project for iOS device
# arm64 and package a structurally valid .ipa.
#
#   build-ipa.sh <project_dir> <out.ipa>
#
# Environment:
#   SIGN_MODE=none|adhoc       (default adhoc)
#   BUILD_CONFIG=Release|Debug (default Release)
#   TARGET=prototype           (Xcode target name)
#
# Assumes <project_dir>/base and <project_dir>/prebuilt/release exist.
set -euo pipefail

PROJECT_DIR=$(cd "${1:?project dir}" && pwd)
OUT_ARG=${2:?out ipa}
mkdir -p "$(dirname "$OUT_ARG")"
OUT_IPA=$(cd "$(dirname "$OUT_ARG")" && pwd)/$(basename "$OUT_ARG")
SIGN_MODE=${SIGN_MODE:-adhoc}
CONFIG=${BUILD_CONFIG:-Release}
TARGET=${TARGET:-prototype}

cd "$PROJECT_DIR"

[ -d base ] || { echo "FATAL: $PROJECT_DIR/base is missing (assemble it first)" >&2; exit 1; }
[ -f prebuilt/release/librenpython.a ] || { echo "FATAL: prebuilt/release static libs missing" >&2; exit 1; }
[ -f base/game/screens.rpyc ] || { echo "FATAL: base/game has no compiled scripts" >&2; exit 1; }

echo "== toolchain =="
xcodebuild -version
xcrun --sdk iphoneos --show-sdk-version
xcrun --sdk iphoneos --show-sdk-path

echo "== project =="
xcodebuild -list -project prototype.xcodeproj || true

echo "== build =="
rm -rf build
set -o pipefail
xcodebuild \
    -project prototype.xcodeproj \
    -target "$TARGET" \
    -configuration "$CONFIG" \
    -sdk iphoneos \
    -arch arm64 \
    SYMROOT="$PROJECT_DIR/build" \
    OBJROOT="$PROJECT_DIR/build/obj" \
    CODE_SIGNING_ALLOWED=NO \
    CODE_SIGNING_REQUIRED=NO \
    CODE_SIGN_IDENTITY="" \
    DEVELOPMENT_TEAM="" \
    PROVISIONING_PROFILE_SPECIFIER="" \
    build 2>&1 | tee "$PROJECT_DIR/build.log" | tail -60

APP_DIR=$(ls -d "$PROJECT_DIR"/build/"$CONFIG"-iphoneos/*.app 2>/dev/null | head -1 || true)
[ -n "$APP_DIR" ] || { echo "FATAL: no .app produced, see build.log" >&2; exit 1; }
echo "== produced: $APP_DIR =="
du -sh "$APP_DIR" || true

echo "== stage Payload =="
STAGE=$(mktemp -d)
mkdir -p "$STAGE/Payload"
ditto "$APP_DIR" "$STAGE/Payload/CampBuddy.app"
PL="$STAGE/Payload/CampBuddy.app/Info.plist"

EXEC_NAME=$(/usr/libexec/PlistBuddy -c "Print :CFBundleExecutable" "$PL")
[ -f "$STAGE/Payload/CampBuddy.app/$EXEC_NAME" ] || { echo "FATAL: CFBundleExecutable=$EXEC_NAME not in bundle" >&2; exit 1; }

echo "== fix up Info.plist =="
/usr/libexec/PlistBuddy -c "Set :CFBundleDisplayName Camp Buddy" "$PL" 2>/dev/null || \
  /usr/libexec/PlistBuddy -c "Add :CFBundleDisplayName string 'Camp Buddy'" "$PL"
/usr/libexec/PlistBuddy -c "Set :CFBundleName CampBuddy" "$PL" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :CFBundleIdentifier com.ccat.campbuddy" "$PL" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :CFBundleShortVersionString 2.3.0" "$PL" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :CFBundleVersion 230" "$PL" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :MinimumOSVersion 15.0" "$PL" 2>/dev/null || true
if ! /usr/libexec/PlistBuddy -c "Print :CFBundleSupportedPlatforms" "$PL" >/dev/null 2>&1; then
  /usr/libexec/PlistBuddy -c "Add :CFBundleSupportedPlatforms array" "$PL"
  /usr/libexec/PlistBuddy -c "Add :CFBundleSupportedPlatforms:0 string iPhoneOS" "$PL"
fi
# The UIScene manifest has to survive packaging: iOS 27 asserts without it.
if ! /usr/libexec/PlistBuddy -c "Print :UIApplicationSceneManifest" "$PL" >/dev/null 2>&1; then
  echo "FATAL: UIApplicationSceneManifest missing from the built Info.plist" >&2
  exit 1
fi
plutil -convert binary1 "$PL"

echo "== signing (SIGN_MODE=$SIGN_MODE) =="
if [ "$SIGN_MODE" = "adhoc" ]; then
    # inner Mach-O first (xcframework binaries), then nested bundles, then the app
    find "$STAGE/Payload/CampBuddy.app" -name '*.dylib' -o -name '*.so' 2>/dev/null | while IFS= read -r f; do
        codesign -f -s - --timestamp=none "$f" 2>/dev/null || true
    done
    find "$STAGE/Payload/CampBuddy.app" -name '*.framework' -maxdepth 4 2>/dev/null | while IFS= read -r fw; do
        codesign -f -s - --timestamp=none "$fw" 2>/dev/null || true
    done
    codesign -f -s - --timestamp=none "$STAGE/Payload/CampBuddy.app"
    codesign -dv "$STAGE/Payload/CampBuddy.app" 2>&1 | head -10 || true
else
    echo "leaving bundle unsigned"
fi

echo "== package ipa =="
rm -f "$OUT_IPA"
( cd "$STAGE" && zip -q -r -y "$OUT_IPA" Payload )

echo "== verify =="
ls -lh "$OUT_IPA"
unzip -l "$OUT_IPA" | head -8
unzip -l "$OUT_IPA" | tail -2
BIN="$STAGE/Payload/CampBuddy.app/$EXEC_NAME"
file "$BIN"
echo "-- LC_BUILD_VERSION --"
vtool -show-build "$BIN" 2>/dev/null | head -12 || otool -l "$BIN" | grep -A5 LC_BUILD_VERSION | head -12
echo "-- archs --"
lipo -archs "$BIN" 2>/dev/null || true

rm -rf "$STAGE"
echo "== done: $OUT_IPA =="