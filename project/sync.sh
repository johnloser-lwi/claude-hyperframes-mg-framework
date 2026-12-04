#!/bin/bash
# sync.sh [SCENE...] : copy ../engine and ../style into each scene's assets/ (all scenes if none given)
cd "$(dirname "$0")"
S=("$@"); [ ${#S[@]} -eq 0 ] && for d in */; do d=${d%/}; [ -f "$d/index.html" ] && S+=("$d"); done
for d in "${S[@]}"; do
  mkdir -p "$d/assets"
  rsync -a --delete ../engine/ "$d/assets/engine/"
  rsync -a --delete --exclude '*.md' ../style/ "$d/assets/style/"
  echo "synced $d"
done
