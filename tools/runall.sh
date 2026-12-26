cd /home/claude/ra-online
while pgrep -f /tmp/allsk.py >/dev/null; do sleep 3; done
(timeout 1700 python3 /tmp/allbs.py 0 2 >/tmp/allbs0.log 2>&1 &) ; (timeout 1700 python3 /tmp/allbs.py 1 2 >/tmp/allbs1.log 2>&1 &); sleep 5
while pgrep -f /tmp/allbs.py >/dev/null; do sleep 3; done
for t in mono bsk j9 bst die9 pot9 dism nm9 gz9 fuzz9 sy9 sy10 rs cl; do echo "== $t"; timeout 500 python3 /tmp/$t.py >/tmp/o_$t.log 2>&1; echo "rc $?"; done >/tmp/runall.log
echo done >>/tmp/runall.log
