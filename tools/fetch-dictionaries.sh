#!/usr/bin/env bash
# Optional: bundle the English spell-check dictionaries so spell check works fully offline (no first-use download).
# Run once on a computer with internet access, then rebuild the AppImage; electron/main.js serves them locally.
set -euo pipefail
cd "$(dirname "$0")/../electron/dictionaries"
for l in en-us en-gb en-au; do
  curl -fSL -o "$l-10-1.bdic" "https://redirector.gvt1.com/edgedl/chrome/dict/$l-10-1.bdic"
done
ls -l *.bdic
