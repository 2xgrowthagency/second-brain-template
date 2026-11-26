#!/usr/bin/env bash
# Checks the brain has its required folders and front-door files.
set -euo pipefail
cd "$(dirname "$0")/.."
fail=0
for d in inbox profile work research plans knowledge docs templates scripts; do
  [ -d "$d" ] || { echo "missing folder: $d"; fail=1; }
done
for f in AGENTS.md Home.md README.md START-PROMPT.md CRON.md bootstrap.sh; do
  [ -f "$f" ] || { echo "missing file: $f"; fail=1; }
done
[ "$fail" -eq 0 ] && echo "structure ok"
exit "$fail"
