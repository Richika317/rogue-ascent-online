cd /home/claude/audit
bash /tmp/srv.sh
for j in "$@"; do [ -s /tmp/f_${j}_s.mp4 ] || timeout 700 python3 filmall.py $j /tmp/f_$j.mp4 > /tmp/f_$j.log 2>&1; done
