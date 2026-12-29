cd /home/claude/cd; while ! grep -q ALLDONE q.log; do sleep 10; done
for x in t_ked t_badri t_gang t_him; do nice -n 5 python3 run.py $x full >> q.log 2>&1; done; echo ALLDONE2 >> q.log
