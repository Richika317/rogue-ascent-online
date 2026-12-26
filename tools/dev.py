import json,math,collections
R=sum([json.load(open(f'/tmp/rg{i}.json')) for i in(1,2,3,4)],[]);gm=lambda L:math.exp(sum(math.log(x) for x in L)/len(L))
D=collections.defaultdict(lambda:collections.defaultdict(list));key=lambda r:(r['lv'],r['g'])
G=collections.defaultdict(list)
for r in R:G[key(r)].append(r)
M={k:(gm([r['dps'] for r in v]),gm([r['hd'] for r in v])) for k,v in G.items()}
for r in R:D[r['e']][key(r)].append((r['dps']/M[key(r)][0],r['hd']/M[key(r)][1]))
LV=[300,395,495,595,695,795,895,950,995]
F={}
for e in D:
  a=[gm([x[0] for x in D[e][(l,g)]]) for l in LV for g in('lvl','long')];b=[gm([x[1] for x in D[e][(l,g)]]) for l in LV for g in('lvl','long')];F[e]=(gm(a),gm(b))
  n=next(r['n'] for r in R if r['e']==e);print(f"{e:9}{n[:8]:9} ボス{F[e][0]:.2f} 狩り{F[e][1]:.2f} base{gm([gm([x[0] for x in D[e][(l,'base')]]) for l in LV]):.2f} |",' '.join('%.2f'%gm([x[0] for x in D[e][(l,'lvl')]]) for l in LV),'|',' '.join('%.2f'%gm([x[0] for x in D[e][(l,'long')]]) for l in LV))
json.dump(F,open('/tmp/dev.json','w'))
