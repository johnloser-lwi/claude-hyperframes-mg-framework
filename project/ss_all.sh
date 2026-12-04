#!/bin/bash
# ss_all.sh : supersampled delivery render of every scene folder -> renders/<scene>.mov
cd "$(dirname "$0")"
for d in */; do d=${d%/}; [ -f "$d/index.html" ] || continue; case $d in _*|renders|node_modules) continue;; esac
  python3 ss_render.py "$d" "$d" "$@" || echo "FAILED $d"; done
echo "ALL DONE"
