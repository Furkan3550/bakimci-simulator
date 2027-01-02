#!/bin/bash
cd /home/claude/bs2/tools
for a in ek film pe gravur donusum; do [ -f ../public/veri/hol/${a}_i.json ] || nice -n 5 python3 hol2.py $a isik 2>&1 | grep --line-buffered "^\["; done; echo ISIK_BITTI
