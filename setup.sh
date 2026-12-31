#!/bin/bash
# 新しい環境で、開発できる状態を作る（1回だけ）。場所は決まっているので変えない
#   git clone -b handover https://github.com/Richika317/rogue-ascent-online.git /home/claude/handover && bash /home/claude/handover/setup.sh
set -eo pipefail
H=/home/claude/handover; M=/home/claude/rogue-ascent-online; S=/home/claude/ra-online; G=/home/claude/gh; A=/home/claude/audit
[ -d $M ] || git clone -b main "$(git -C $H remote get-url origin)" $M
mkdir -p $S $G/audio $A /home/claude/out
cp -r $H/src/* $S/; cp -r $M/images $M/app $M/audio $S/
cp -r $H/gh/. $G/; cp $M/audio/*.mp3 $G/audio/; chmod +x $G/deploy.sh
cp $H/tools/* $A/; cp $H/tmp/* /tmp/
python3 -c 'import playwright' 2>/dev/null || pip install --break-system-packages -q playwright pillow
bash /tmp/mk130.sh | tail -1
python3 - <<'P'
a=open('/home/claude/ra-online/index.html').read();b=open('/home/claude/rogue-ascent-online/index.html').read()
import re
v=lambda s:re.search(r"'(v\d+)','\d+/\d+'",s).group(1)
i=a.index('<script data-esc>');j=b.index('<script data-esc>')
print('作り直した版',v(a),'公開中の版',v(b),'→ 中身は','同じ（準備できました）' if a[i:]==b[j:] else 'ちがう（src か ins130.py が公開版より新しい／古い）')
P
