#!/bin/bash
# 更新一式： ship.sh 旧版 新版 職業名 10次id "技:コマ,…"   （先に PNOTE の内容を /tmp/note.txt へ：1行目=題、2行目から=本文）
set -e; O=$1; N=$2; J=$3; T=$4; Z=$5
cd /home/claude/ra-online
python3 - "$O" "$N" <<'P'
import sys,json
o,n=sys.argv[1:]
p='/tmp/mk130.sh';s=open(p).read();assert s.count("'%s')"%o)==1;open(p,'w').write(s.replace("'%s')"%o,"'%s')"%n))
open('version.json','w').write('{"v":"%s"}'%n)
import time
L=open('/tmp/note.txt').read().strip().split('\n');d=time.strftime('%m/%d',time.gmtime(time.time()+9*3600))
p='patch142.js';s=open(p).read();i=s.index("PNOTE=[\n")+8
open(p,'w').write(s[:i]+"['%s','%s','%s',[%s]],\n"%(n,d,L[0],','.join("'%s'"%x for x in L[1:]))+s[i:])
P
bash /tmp/mk130.sh | tail -1; touch /tmp/built
cd /home/claude/audit; echo "--er"; python3 /tmp/er.py 2>&1 | grep -v -e proxy -e accounts -e "^If\|^Use\|^Allowed\|^\[agent\|^- [a-z0-9]" | head -5 || true
echo "--bugs"; python3 /tmp/bugs.py 2>&1 | grep -e "^6" -e "^7"
timeout 170 /home/claude/gh/deploy.sh "$N ${J}を細かく描き直し" </dev/null 2>&1 | tail -1
cd /home/claude/rogue-ascent-online && git fetch -q && git show origin/main:version.json; echo
bash /home/claude/handover/save.sh "$N" 2>&1 | tail -1
cd /home/claude/audit; NEAR="110+i*100" python3 zoomshot.py "/home/claude/out/${J}_${N}の細かさ.jpg" "$Z" 2>&1 | grep "^\[\|Error" || true; touch /tmp/shotdone
cp /home/claude/ra-online/dbg.html /home/claude/ra-online/dbgf.html; python3 filmall.py $T /home/claude/out/$N.mp4 >/tmp/film.log 2>&1 || tail -3 /tmp/film.log; rm -f /home/claude/ra-online/dbgf.html
cd /home/claude/out; ffmpeg -y -loglevel error -i ${N}_s.mp4 -c:v libx264 -crf 29 -preset veryfast -pix_fmt yuv420p -c:a copy "$N $J.mp4"; ls -la "$N $J.mp4"; rm -f $N.mp4.pcm
