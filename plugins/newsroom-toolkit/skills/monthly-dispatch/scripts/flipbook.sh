#!/usr/bin/env bash
# Turn an edition PDF into a silent page-by-page "flip-book" video for social media.
#
# Usage: flipbook.sh edition.pdf [vertical|landscape] [seconds-per-page]
# Needs: pdftoppm (poppler-utils) and ffmpeg.
# Output: <pdf name>-vertical.mp4 (1080x1920) or <pdf name>-landscape.mp4 (1920x1080)
set -euo pipefail

pdf="${1:?usage: flipbook.sh edition.pdf [vertical|landscape] [seconds-per-page]}"
mode="${2:-vertical}"
secs="${3:-4}"

if [ "$mode" = "vertical" ]; then W=1080; H=1920; else W=1920; H=1080; fi
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

pdftoppm -r 150 -png "$pdf" "$work/page"
out="${pdf%.pdf}-${mode}.mp4"

ffmpeg -y -loglevel error -framerate "1/${secs}" -pattern_type glob -i "$work/page-*.png" \
  -vf "scale=${W}:${H}:force_original_aspect_ratio=decrease,pad=${W}:${H}:(ow-iw)/2:(oh-ih)/2:white,format=yuv420p" \
  -c:v libx264 -preset veryfast -r 30 -an "$out"

echo "$out"
