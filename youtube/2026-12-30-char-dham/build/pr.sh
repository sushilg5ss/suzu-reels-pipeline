#!/bin/bash
# render the listed parts one after another, skip finished ones
for n in "$@";do [ -f seg/$n.mp4 ] && continue; s=$(date +%s); python3 parts.py $n seg/$n.tmp.mp4 >seg/$n.log 2>&1 && mv seg/$n.tmp.mp4 seg/$n.mp4 && echo "part $n $(( $(date +%s)-s ))s" >>seg/log || echo "part $n FAIL" >>seg/log;done
