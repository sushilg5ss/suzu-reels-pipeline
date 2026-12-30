#!/bin/bash
cd /home/claude/ns
for n in 3 4 6 9 10 7 2 5 11 1 0 8;do [ -f seg/$n.mp4 ] && continue; mkdir seg/$n.lock 2>/dev/null || continue
 python3 parts.py $n seg/${n}_t.mp4 >>seg/log 2>&1 && mv seg/${n}_t.mp4 seg/$n.mp4; done; echo WORKER_DONE >>seg/log
