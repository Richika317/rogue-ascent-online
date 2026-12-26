import json,math
V=json.load(open('/tmp/v1.json'))+json.load(open('/tmp/v2.json'))
gm=lambda L:math.exp(sum(map(math.log,L))/len(L));F={}
for lv in sorted({v[0] for v in V}):
  a=[]
  for r in V:
    if r[0]!=lv or not r[3]:continue
    n=len(r[4])//4 or 1;d=sorted(x/r[3] for i,x in enumerate(r[4]) if (i%n)%5<3 );a.append(max(.01,d[len(d)//2]))
  a.sort();F[lv]=gm(a[2:-2]);print(lv,'gm%.2f'%F[lv],[round(x,2) for x in a],V[[v[0] for v in V].index(lv)][2:4])
json.dump(F,open('/tmp/F.json','w'))
