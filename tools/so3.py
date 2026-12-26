import json,math
R=json.load(open('/tmp/so1.json'))+json.load(open('/tmp/so2.json'))
gm=lambda L:math.exp(sum(map(math.log,L))/len(L))
for lv in sorted({r['lv'] for r in R}):
  J=[r for r in R if r['lv']==lv and r['g']=='sim' and r['hs']];B=[r for r in R if r['lv']==lv and r['g']=='base' and r['hs']]
  print(lv,'会心%.2f'%(sum(min(1,r['cri']) for r in J)/len(J)),*['%d番%.2f(〜%.2f)'%(i+1,gm([r['hs'][min(i,len(r['hs'])-1)] for r in J]),max(r['hs'][min(i,len(r['hs'])-1)] for r in J)) for i in range(5)],'基準1番%.2f'%gm([r['hs'][0] for r in B]))
J=[r for r in R if r['lv']==995 and r['g']=='sim'];print([(r['e'],[round(x,1) for x in r['hs'][:5]]) for r in J])
