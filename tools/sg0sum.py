import json,math,sys
R=json.load(open('/tmp/sg0.json'))+json.load(open('/tmp/sg1.json'));gm=lambda L:math.exp(sum(math.log(max(1e-9,x)) for x in L)/len(L))
for lv in sorted({r['lv'] for r in R}):
  b={r['e']:r for r in R if r['lv']==lv and r['g']=='base'}
  for g in('base','sim','old'):
    J=[r for r in R if r['lv']==lv and r['g']==g];t=[r['rb'] for r in J];x=''
    if g!='base':n=len(J);x=' レア度平均'+str([round(sum(r['rar'][i] for r in J)/n,1) for i in range(6)])+f" 効く緑{sum(r['use'] for r in J)/sum(r['tot'] for r in J)*100:.0f}%({sum(r['use'] for r in J)/n/J[0]['nk']:.1f}行/個) 装備Lv{sum(r['il'] for r in J)/n:.0f}({sum(r['lagT'] for r in J)/n:.1f}段前) +{sum(r['en'] for r in J)/n:.1f} 上限{sum(r['li'] for r in J)/n:.1f} 更新{sum(r['sw'] for r in J)/n:.0f}"
    ph=gm([r['dps'] for r in J if not r['mg']])/gm([r['dps'] for r in J if r['mg']])
    print(f"{lv:4} {g:5} 倍率{gm([r['dps']/b[r['e']]['dps'] for r in J]):5.2f} 部屋{gm(t):4.0f}s({min(t):.0f}-{max(t):.0f}) 狩場{gm([r['fb'] for r in J]):5.1f}s 雑魚{gm([r['mob'] for r in J]):.2f} 差{max(r['dps'] for r in J)/min(r['dps'] for r in J):.2f} 物/魔{ph:.2f}"+x)
