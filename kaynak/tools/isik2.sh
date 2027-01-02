#!/bin/bash
cd /home/claude/bs2/tools; rm -f /tmp/isik2.ok
while pgrep -f isikla.sh > /dev/null; do sleep 5; done
nice -n 5 python3 hol2.py amb2 isik 2>&1 | grep --line-buffered "^\["; touch /tmp/isik2.ok; echo ISIK2_BITTI
