#!/bin/bash
# worker: takes the next part whose scenes are ready; run a second copy when Blender is done
declare -A DEP=([15]="lamps" [6]="city under" [8]="sanct town" [3]="corridor lamps" [9]="beach corridor linga2" [5]="pool t_badri" [2]="sanct sign t_badri t_ked" [1]="doors t_him lamps sign t_ked" [18]="doors t_him lamps t_ked" [0]="t_him" [11]="bull t_ked" [10]="beach desk pots t_badri" [14]="sign" [13]="desk t_him sign" [12]="t_him pool pots t_gang" [16]="t_him t_ked" [17]="beach kalash t_gang" [7]="work" [4]="")
declare -A HF=([14]=count [15]=compare [16]=dates)
while :;do left=0
 for n in 4 15 6 8 3 9 5 2 1 18 11 10 12 16 17 14 13 0 7;do [ -f seg/$n.mp4 ] && continue; left=1; ok=1
  for s in ${DEP[$n]};do [ -f r/$s/ok ] || ok=0;done; h=${HF[$n]}; [ -n "$h" ] && [ ! -f hf/out/$h.mp4.ok ] && ok=0
  [ $ok = 1 ] || continue; mkdir seg/$n.lock 2>/dev/null || continue; bash pr.sh $n; [ -f seg/$n.mp4 ] || rmdir seg/$n.lock; continue 2
 done
 [ $left = 0 ] && break; sleep 20
done; echo SCHED_DONE >>seg/log
