J=ank10,gek10,gin10,gou10,hei10,hou10,ins10,tom10,kam10,sbe10,kob10,mec10,juu10,kai10,kikai10,kon10,kyo10,mas10,mugen10,muk10,nin10,nui10,rei10,ryu10,sei10,sen10,seijo10,serei10,shi10,ten10,tsu10,uta10,yume10
rm -f /tmp/ah*.txt
(for r in 1 2; do timeout 280 python3 steadyb.py 130,995 0 $J 2>/dev/null|grep "%" ; done > /tmp/ah1.txt) &
(for r in 1 2; do timeout 280 python3 steadyb.py 495,300 0 $J 2>/dev/null|grep "%" ; done > /tmp/ah2.txt) &
wait
python3 - <<'P'
import re,collections
J="ank10,gek10,gin10,gou10,hei10,hou10,ins10,tom10,kam10,sbe10,kob10,mec10,juu10,kai10,kikai10,kon10,kyo10,mas10,mugen10,muk10,nin10,nui10,rei10,ryu10,sei10,sen10,seijo10,serei10,shi10,ten10,tsu10,uta10,yume10".split(',')
D=collections.defaultdict(list)
for f in('/tmp/ah1.txt','/tmp/ah2.txt'):
  for l in open(f):
    lv=l.split()[0];v=eval(l[l.index('['):l.rindex(']',0,l.rindex('[')) +1]);D[lv].append([x[0] for x in v])
R={j:{} for j in J}
for lv,rs in D.items():
  a=[sum(r[i] for r in rs)/len(rs) for i in range(len(J))];m=sum(a)/len(a)
  for i,j in enumerate(J):R[j][lv]=round(a[i]/m,2)
print({k:len(v) for k,v in D.items()})
for j,d in sorted(R.items(),key=lambda x:-sum(x[1].values())):print(j,round(sum(d.values())/len(d),2),d)
P
