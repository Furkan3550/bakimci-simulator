#!/bin/bash
# bütün modelleri AO pişirerek dışa aktarır; /tmp/ao.log
cd /home/claude/bs2/tools
while pgrep -f "hol2.py .* isik" > /dev/null; do sleep 5; done
python3 - <<'P' > /tmp/aolist.txt
from kayit import MAK, DZ, DUN
print('\n'.join(DZ + MAK + ['forklift'] + DUN))
P
while read a; do nice -n 4 python3 uret.py $a ao 2>/dev/null | grep "glb\|sn"; done < /tmp/aolist.txt
for a in amb1 amb2 amb3 ek film pe gravur donusum; do nice -n 4 python3 hol2.py $a ao 2>/dev/null | grep glb; done
nice -n 4 python3 dunya.py 2>/dev/null | tail -2; echo BITTI
