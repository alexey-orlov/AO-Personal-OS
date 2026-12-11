#!/bin/bash
# Builds and registers ~/Applications/Folder Opener.app: a faceless app (no Dock
# icon, no window) that opens aofolder:<path> links in Finder. The outreach
# tracker's Folder column uses these links. Run once per Mac, and again after
# editing opener.applescript.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/Applications/Folder Opener.app"
PB=/usr/libexec/PlistBuddy
LSREG=/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister

mkdir -p "$HOME/Applications"
rm -rf "$APP"
osacompile -o "$APP" "$HERE/opener.applescript"

PL="$APP/Contents/Info.plist"
$PB -c "Set :CFBundleIdentifier com.ao-personal-os.folder-opener" "$PL" 2>/dev/null \
  || $PB -c "Add :CFBundleIdentifier string com.ao-personal-os.folder-opener" "$PL"
$PB -c "Delete :LSUIElement" "$PL" 2>/dev/null || true
$PB -c "Add :LSUIElement bool true" "$PL"
$PB -c "Delete :CFBundleURLTypes" "$PL" 2>/dev/null || true
$PB -c "Add :CFBundleURLTypes array" "$PL"
$PB -c "Add :CFBundleURLTypes:0 dict" "$PL"
$PB -c "Add :CFBundleURLTypes:0:CFBundleURLName string com.ao-personal-os.folder-opener" "$PL"
$PB -c "Add :CFBundleURLTypes:0:CFBundleURLSchemes array" "$PL"
$PB -c "Add :CFBundleURLTypes:0:CFBundleURLSchemes:0 string aofolder" "$PL"

# Editing Info.plist breaks osacompile's signature: sign again, ad hoc.
codesign --force --deep --sign - "$APP"
"$LSREG" -f "$APP"
echo "aofolder: links now open in Finder through $APP"
