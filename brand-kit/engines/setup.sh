#!/bin/bash
# Installs the optional video engines next to the brand kit (each new session starts clean). Chromium comes from Playwright.
set -e; cd "$(dirname "$0")"
export CHROME=$(node -e "console.log(require('playwright').chromium.executablePath())")
(cd remotion && npm i -s)                         # Remotion: React video. render: node render.mjs out.mp4 (uses $CHROME via browserExecutable)
mkdir -p hyperframes && (cd hyperframes && npm init -y >/dev/null && npm i -s hyperframes@0.10.79)   # HyperFrames (HeyGen): HTML -> MP4
echo "ready. Chromium: $CHROME"
