#!/bin/sh
# Zip each skill for upload to claude.ai (Customize > Skills): one zip per skill, the skill folder at the zip's root.
# Usage: scripts/package.sh [out-dir]   (default: dist/). Writes zips only; installs nothing.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
out=${1:-"$root/dist"}
mkdir -p "$out"
cd "$root/plugins/ef-pllc-skills/skills"
for skill in */; do
  name=${skill%/}
  rm -f "$out/$name.zip"
  zip -qr "$out/$name.zip" "$name" -x "$name/tests/*"
  echo "$out/$name.zip"
done
