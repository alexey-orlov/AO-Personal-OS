#!/bin/bash
# Sets up the outreach tracker's local links on this Mac, in two parts:
# 1. ~/Applications/Folder Opener.app, a faceless app (no Dock icon, no window)
#    that opens aofolder:<path> links in Finder. Rebuilt only when it is missing
#    or opener.applescript is newer, so its macOS file-access grant survives
#    re-runs.
# 2. linkd.py, a launch agent on 127.0.0.1:47823 that the tracker's links point
#    to (the claude.ai viewer opens only web links).
# Run once per Mac, and again after editing either script.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/Applications/Folder Opener.app"
PB=/usr/libexec/PlistBuddy
LSREG=/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister

mkdir -p "$HOME/Applications"
if [ ! -d "$APP" ] || [ "$HERE/opener.applescript" -nt "$APP/Contents/Resources/Scripts/main.scpt" ]; then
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
else
  echo "Folder Opener.app is current; not rebuilt"
fi

# The link helper. The claude.ai viewer opens only web links, so the tracker
# links to http://127.0.0.1:47823/folder and /teams, and linkd.py hands them to
# macOS (aofolder: for Folder Opener, msteams: for Teams). It runs from
# Application Support, outside ~/Documents (which a launchd job may not read
# without a privacy grant), as a launch agent that launchd keeps alive.
SUP="$HOME/Library/Application Support/AO-Personal-OS/folder-opener"
LABEL=com.user.folder-opener.linkd
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
mkdir -p "$SUP" "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cp "$HERE/linkd.py" "$SUP/linkd.py"
cat > "$PLIST" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>/usr/bin/python3</string><string>$SUP/linkd.py</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/folder-opener-linkd.err</string>
</dict>
</plist>
PL
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
for _ in 1 2 3 4 5 6 7 8 9 10 11 12; do
  if curl -fsS -m 2 "http://127.0.0.1:47823/ping" >/dev/null 2>&1; then
    echo "link helper answering on http://127.0.0.1:47823"
    exit 0
  fi
  sleep 1
done
echo "link helper did not answer on 127.0.0.1:47823: see ~/Library/Logs/folder-opener-linkd.err" >&2
exit 1
