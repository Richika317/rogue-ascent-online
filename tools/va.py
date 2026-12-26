import json,math
V=json.load(open('/tmp/v1.json'))+json.load(open('/tmp/v2.json'));H=json.load(open('/tmp/hurt.json'))
gm=lambda L:math.exp(sum(map(math.log,L))/len(L))
for lv in sorted({v[0] for v in V}):
  a=[]
  for r in V:
    if r[0]!=lv or not r[3]:continue
    d=sorted(x/r[3] for x in r[4]);n=len(d)
    if n:a.append(max(.001,d[int(n*.3)]))
  h=[x for x in H if x[0]==lv];a.sort()
  now=[(x[5] if lv>400 else x[2])*x[4] for x in h]
  print(lv,'一斉/HP gm%.2f 弱%.2f 下1/4%.2f 強%.2f'%(gm(a),a[0],a[len(a)//4],a[-1]),'| 1発今 平均%.0f%% (%.0f〜%.0f) r=%.4f 素r=%.4f 軽減%.2f'%(100*sum(now)/len(now),100*min(now),100*max(now),gm([x[2] for x in h]),gm([x[3] for x in h]),sum(x[4] for x in h)/len(h)))
