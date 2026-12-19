#!/usr/bin/env bash
# Temporary public link (valid ~15 min) for a full-quality long video or its thumbnail, so the Zapier YouTube upload can fetch it.
# No re-encoding, unlike host.sh (45 MB limit). usage: tools/host_big.sh FILE EP   -> prints the URL; upload right away.
# If filebin is full or down (HTTP 507 happened on 19 Dec 2026), it falls back to GitHub Pages with a copy under 90 MB (needs EP, slower).
set -euo pipefail
F="$(realpath "$1")"; N="$(basename "$F")"; UA="SuzuTravelsReels/1.0 (contact: suzutravels.com)"
for try in 1 2 3; do
  B="suzuyt$(date +%Y%m%d%H%M%S)$RANDOM"; J="$(mktemp)"
  if [ "$(curl -s -o /dev/null -w '%{http_code}' -A "$UA" -X POST --data-binary @"$F" "https://filebin.net/$B/$N")" = 201 ]; then
    curl -s -A "$UA" -c "$J" -b "$J" -o /dev/null "https://filebin.net/$B/$N"
    U=$(curl -s -A "$UA" -c "$J" -b "$J" -D - -o /dev/null "https://filebin.net/$B/$N" | grep -i '^location:' | sed 's/^[Ll]ocation: //' | tr -d '\r')
    if [ -n "$U" ] && [ "$(curl -s -o /dev/null -r 0-99 -w '%{http_code}' "$U")" = 206 ]; then echo "$U"; exit 0; fi
  fi; sleep 20
done
echo "host_big.sh: filebin failed 3 times, trying GitHub Pages" >&2
[ -n "${2:-}" ] || { echo "host_big.sh: give the episode id as 2nd argument for the fallback" >&2; exit 1; }
MAX_MB=90 exec "$(dirname "$(realpath "$0")")/host.sh" "$F" "$2"
