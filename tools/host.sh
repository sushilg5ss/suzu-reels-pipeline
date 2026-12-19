#!/usr/bin/env bash
# Publish a file at a stable public HTTPS URL that Meta (Instagram/Facebook) and Zapier (YouTube) can fetch.
#
# Primary:  GitHub Pages of the public repo sushilg5ss/suzu-reels-media
#           -> https://sushilg5ss.github.io/suzu-reels-media/reels/<EP>/<file>   (served as video/mp4, image/jpeg)
#           The repo keeps only the last 7 days of files in a single commit (force-pushed), so it never grows.
# Fallback: filebin.net (link valid ~15 min), used only when the Pages URL is not live within 6 minutes.
#
# usage: tools/host.sh FILE EP        e.g. tools/host.sh episodes/2026-12-15-am/reel.mp4 2026-12-15-am
# Prints the URL on stdout. Videos over 45 MB are re-encoded to a hosting copy under 45 MB first.
# MAX_MB=90 raises that limit (used by host_big.sh for long YouTube videos; GitHub refuses files over 100 MB).
# Several files of one episode: call once per file (cover first, reel last is fine).
set -euo pipefail
F="$(realpath "$1")"; EP="${2:?episode id required, e.g. 2026-12-15-am}"; N="$(basename "$F")"
MEDIA="${MEDIA_REPO:-$HOME/suzu-reels-media}"
BASE="https://sushilg5ss.github.io/suzu-reels-media"
log(){ echo "host.sh: $*" >&2; }

SRC="$F"; MAX_MB="${MAX_MB:-45}"
if [[ "$N" == *.mp4 ]] && [ "$(stat -c%s "$F")" -gt $((MAX_MB*1024*1024)) ]; then
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")
  VB=$(python3 -c "print(int((($MAX_MB-1)*8*1024*1024/$D - 192000)/1000))")   # kbit/s video, leaves room for 192k audio
  SRC="$(mktemp --suffix=.mp4)"
  log "re-encoding $N to ${VB}k for hosting (original is over $MAX_MB MB)"
  ffmpeg -loglevel error -y -i "$F" -c:v libx264 -preset medium -b:v ${VB}k -maxrate $((VB*2))k -bufsize $((VB*4))k \
    -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$SRC"
fi

primary(){
  [ -d "$MEDIA/.git" ] || git clone -q --depth 1 https://github.com/sushilg5ss/suzu-reels-media "$MEDIA"
  cd "$MEDIA"
  git config user.name "Sushil Kumar"; git config user.email "sushil@suzutravels.com"
  git fetch -q --depth 1 origin main && git reset -q --hard origin/main
  mkdir -p "reels/$EP"; cp "$SRC" "reels/$EP/$N"; touch .nojekyll
  # keep only episode folders from the last 7 days (folder names start with YYYY-MM-DD)
  CUT=$(date -u -d '7 days ago' +%Y-%m-%d)
  for d in reels/*/; do [ -d "$d" ] || continue; b=$(basename "$d"); [[ "${b:0:10}" < "$CUT" ]] && rm -rf "$d" && log "pruned $b"; done
  rm -rf test
  # one fresh commit holding only the current files, so history never grows
  git checkout -q --orphan tmp-media
  git add -A
  git commit -qm "Media files (last 7 days)"
  if ! git push -q -f origin tmp-media:main 2>/dev/null; then
    log "force-push refused; pushing a normal commit instead"
    C=$(git commit-tree "$(git rev-parse 'tmp-media^{tree}')" -p origin/main -m "Add $EP/$N")
    git -c push.negotiate=true push -q origin "$C:main"
    git checkout -q main && git reset -q --hard "$C" && git branch -q -D tmp-media
  else
    git branch -M tmp-media main
  fi
  cd - >/dev/null
  URL="$BASE/reels/$EP/$N"; SIZE=$(stat -c%s "$SRC")
  for i in $(seq 1 36); do              # GitHub Pages deploy usually takes 30-90 s
    L=$(curl -s -o /dev/null -w "%{http_code} %{size_download}" "$URL" || true)
    [ "$L" = "200 $SIZE" ] && { echo "$URL"; return 0; }
    sleep 10
  done
  return 1
}

fallback(){
  local B="suzureels$(date +%Y%m%d%H%M%S)$RANDOM" UA="SuzuTravelsReels/1.0 (contact: suzutravels.com)" J; J="$(mktemp)"
  curl -sf -A "$UA" -X POST --data-binary @"$SRC" "https://filebin.net/$B/$N" -o /dev/null
  curl -s -A "$UA" -c "$J" -b "$J" -o /dev/null "https://filebin.net/$B/$N"
  curl -s -A "$UA" -c "$J" -b "$J" -D - -o /dev/null "https://filebin.net/$B/$N" | grep -i '^location:' | sed 's/^[Ll]ocation: //' | tr -d '\r'
  rm -f "$J"
}

if primary; then exit 0; fi
log "GitHub Pages URL not live after 6 min; falling back to filebin (link valid ~15 min, publish right away)"
fallback
