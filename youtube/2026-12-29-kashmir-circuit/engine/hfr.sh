cd /home/claude/kc/hf
for id in "$@"; do [ -s ../ep/hf/$id.mp4 ] && continue; DO_NOT_TRACK=1 npx hyperframes render . -c compositions/$id.html -o ../ep/hf/tmp_$id.mp4 -f 25 --crf 15 -w 2 > /tmp/hfr_$id.log 2>&1 && mv ../ep/hf/tmp_$id.mp4 ../ep/hf/$id.mp4 && echo "$id ok $(date +%T)" || { echo "$id FAIL"; tail -5 /tmp/hfr_$id.log; }; done; echo HFDONE
