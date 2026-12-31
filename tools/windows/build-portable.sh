#!/usr/bin/env bash
# Build the Windows portable program  WorkDesk-Chrome-v<version>-x64-portable.exe  (no installer) from Linux.
# Needs: tools/windows/setup-toolchain.sh run once; network for npm (electron win32 build + electron-builder).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
VERSION=$(node -p "require('$ROOT/electron/package.json').version")
EXE="$ROOT/backend/target/x86_64-pc-windows-gnullvm/release/workdesk-chrome.exe"
[ -f "$EXE" ] || "$HERE/build-backend.sh"
W=${WORK:-/tmp/wd-win}; rm -rf "$W/stage" "$W/out"; mkdir -p "$W/stage/app" "$W/stage/res"
cd "$W"
[ -d node_modules/electron-builder ] || { npm init -y >/dev/null; npm_config_platform=win32 npm_config_arch=x64 npm i --silent electron@41.10.7 electron-builder@26 >/dev/null; }
cp "$ROOT/electron/main.js" "$ROOT/electron/preload.js" "$ROOT/electron/icon.png" "$ROOT/electron/package.json" stage/app/ && cp -r "$ROOT/electron/dictionaries" stage/app/dictionaries
cp "$EXE" stage/res/workdesk-chrome.exe
python3 - "$ROOT/electron/icon.png" stage/icon.ico <<'PY'
import sys
from PIL import Image
Image.open(sys.argv[1]).convert('RGBA').save(sys.argv[2], sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
PY
cat > stage/builder.yml <<YML
appId: com.workdesk.app
productName: WorkDesk
electronVersion: 41.10.7
electronDist: $W/node_modules/electron/dist
npmRebuild: false
asar: true
directories: { output: $W/out }
files: [main.js, preload.js, icon.png, package.json]
extraResources: [{ from: $W/stage/res/workdesk-chrome.exe, to: bin/workdesk-chrome.exe }]
win:
  target: [{ target: portable, arch: x64 }]
  icon: $W/stage/icon.ico
  signAndEditExecutable: false
portable:
  artifactName: WorkDesk-Chrome-v\${version}-x64-portable.exe
  requestExecutionLevel: user
compression: maximum
YML
# run from the app folder: that is the project dir, so nothing of the build tooling's node_modules gets packed
(cd stage/app && "$W/node_modules/.bin/electron-builder" --win portable --x64 --config "$W/stage/builder.yml" --publish never)
ls -la out/*.exe
