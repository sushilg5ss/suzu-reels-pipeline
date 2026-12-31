#!/usr/bin/env bash
# Publish a file for The Kisan Academy at a stable public HTTPS URL (GitHub Pages of the public repo suzu-reels-media).
# Kisan files live only under kisan/<EP>/ in that repo; nothing outside kisan/ is ever touched. Normal commits only, never force-push.
# usage: kisan/tools/host.sh FILE EP     e.g. kisan/tools/host.sh reel.mp4 2027-01-01-am      -> prints the URL
set -euo pipefail
F="$(realpath "$1")"; EP="${2:?episode id required}"; N="$(basename "$F")"
MEDIA="${MEDIA_REPO:-$HOME/suzu-reels-media}"; URL="https://sushilg5ss.github.io/suzu-reels-media/kisan/$EP/$N"
log(){ echo "host.sh: $*" >&2; }
[ "$(stat -c%s "$F")" -lt $((45*1024*1024)) ] || { log "file over 45 MB, re-encode first"; exit 2; }
[ -d "$MEDIA/.git" ] || git clone -q --depth 1 https://github.com/sushilg5ss/suzu-reels-media "$MEDIA"
cd "$MEDIA"; git config user.name "Sushil Kumar"; git config user.email "sushil@suzutravels.com"
CUT=$(date -u -d '7 days ago' +%Y-%m-%d); ok=0
for try in 1 2 3 4; do
  git fetch -q --depth 1 origin main && git reset -q --hard origin/main
  mkdir -p "kisan/$EP"; cp "$F" "kisan/$EP/$N"
  for d in kisan/*/; do b=$(basename "$d"); [[ "${b:0:10}" < "$CUT" ]] && rm -rf "$d"; done
  git add -A kisan; git diff --cached --quiet && { ok=1; break; }
  git commit -qm "Kisan Academy media $EP/$N"
  git push -q origin HEAD:main && { ok=1; break; } || { log "push refused (try $try), another job pushed first; retrying"; sleep $((try*7)); }
done
[ $ok = 1 ] || { log "push failed"; exit 1; }
SIZE=$(stat -c%s "$F")
for i in $(seq 1 45); do L=$(curl -s -o /dev/null -w "%{http_code} %{size_download}" "$URL" || true); [ "$L" = "200 $SIZE" ] && { echo "$URL"; exit 0; }; sleep 10; done
log "URL not live after 7.5 min: $URL"; exit 1
