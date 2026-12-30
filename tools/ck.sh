#!/bin/bash
# 重さと、当たり範囲・絵の比べ： ck.sh 10次id 技の名前…
cd /home/claude/audit; J=$1; shift
python3 jbperf.py $J gou10 $J 2>&1 | grep 平均
for s in "$@"; do python3 rng2.py /tmp/rngc.jpg 0 1 "$s" >/dev/null 2>&1; python3 rngshow.py /tmp/rngc.jpg; done
