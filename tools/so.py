import json,math
R=json.load(open('/tmp/so1.json'))+json.load(open('/tmp/so2.json'))
gm=lambda L:math.exp(sum(map(math.log,L))/len(L))
for lv in sorted({r['lv'] for r in R}):
 for g in('base','sim','old'):
  J=[r for r in R if r['lv']==lv and r['g']==g and r['hs']]
  if not J:continue
  f=lambda i:[r['hs'][min(i,len(r['hs'])-1)] for r in J]
  md=[r['hs'][len(r['hs'])//2] for r in J];mi=[r['hs'][-1] for r in J]
  print(lv,g,J[0]['mlv'],J[0]['mhp'],'技数%.1f'%(sum(len(r['hs']) for r in J)/len(J)),'最強%.2f(〜%.2f)'%(gm(f(0)),max(f(0))),'まん中%.2f(〜%.2f)'%(gm(md),max(md)),'最弱%.2f(〜%.2f)'%(gm(mi),max(mi)))
