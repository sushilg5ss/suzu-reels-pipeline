#!/usr/bin/env bash
# Upload a file to filebin.net and print a direct, public HTTPS URL (valid ~15 min) that Meta can fetch.
# usage: tools/host.sh FILE [BIN]
set -euo pipefail
F="$1"; B="${2:-suzureels$(date +%Y%m%d%H%M%S)$RANDOM}"; N="$(basename "$F")"
UA="SuzuTravelsReels/1.0 (contact: suzutravels.com)"
J="$(mktemp)"
curl -sf -A "$UA" -X POST --data-binary @"$F" "https://filebin.net/$B/$N" -o /dev/null
curl -s -A "$UA" -c "$J" -b "$J" -o /dev/null "https://filebin.net/$B/$N"          # first GET sets the 'verified' cookie
curl -s -A "$UA" -c "$J" -b "$J" -D - -o /dev/null "https://filebin.net/$B/$N" | grep -i '^location:' | sed 's/^[Ll]ocation: //' | tr -d '\r'
rm -f "$J"
