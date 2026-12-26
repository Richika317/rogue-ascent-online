#!/bin/bash
# GitHub版を更新する： deploy.sh "説明"
set -e
cd /home/claude/gh && python3 build.py && cd /home/claude/rogue-ascent-online && cp -r ../gh/site/. . && git add -A && git commit -qm "$1" && git push origin main 2>&1 | tail -1
