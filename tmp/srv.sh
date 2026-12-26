cd /home/claude/ra-online; curl -s -m 3 -o /dev/null localhost:8765/version.json || { setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 </dev/null & sleep 1; }
