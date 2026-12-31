#!/bin/bash
# いまの開発ファイルを handover ブランチにまとめて保存する： save.sh "説明"
# 版を上げたら毎回これも動かすと、いつでも引き継げる
set -e
H=/home/claude/handover; cd $H; rm -rf src tools tmp gh; mkdir -p src tools tmp gh
cp /home/claude/ra-online/*.{js,css,json,txt} src/ 2>/dev/null || true
for f in /home/claude/ra-online/*.html; do case $f in */index.html|*/dbg*.html) ;; *) cp $f src/;; esac; done
cp /tmp/{p129.py,ins130.py,mk130.sh,base.py,srv.sh,er.py,tb.py,bugs.py,kpm.py,bal9.py,mb6.py,hp9.json,sq.json,gx.json.g,v1.json,v2.json,F.json,runall.sh} tmp/
find /home/claude/audit -maxdepth 1 \( -name '*.py' -o -name '*.sh' \) -exec cp {} tools/ \;
cp /home/claude/audit/bal10v.json tools/; rm -f tools/ins130*.py tools/p129.py tools/mk130*.sh
cp /home/claude/gh/{build.py,deploy.sh,files.json,README.md,config.js,database.rules.json,net.js} gh/; cp -r /home/claude/gh/vendor gh/vendor
mkdir -p src/mobart; cp /home/claude/ra-online/mobart/*.{py,json,webp} src/mobart/ 2>/dev/null || true
git add -A; git commit -qm "${1:-開発ファイルを保存}" || echo 変更なし; git push origin handover 2>&1 | tail -1
