#!/bin/bash
cd /home/claude/bs2/tools
python3 - <<'P' > /tmp/aolist.txt
from kayit import MAK, DZ, DUN, TIR
print('\n'.join(DZ + MAK + ['forklift'] + TIR + DUN))
P
while read a; do nice -n 4 python3 uret.py $a ao 2>/dev/null | grep "glb\|sn"; done < /tmp/aolist.txt
while [ ! -f /tmp/isik2.ok ]; do sleep 5; done
for a in amb1 amb2 amb3 ek film pe gravur donusum; do nice -n 4 python3 hol2.py $a ao 2>/dev/null | grep glb; done
nice -n 4 python3 dunya.py 2>/dev/null | tail -2; echo BITTI
