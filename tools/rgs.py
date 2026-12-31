import json,glob,math
D={}
for f in sorted(['/tmp/rgA.json','/tmp/rgB2.json','/tmp/rgB.json','/tmp/rgC.json','/tmp/rgD.json']):
  for r in json.load(open(f)):D.setdefault(r['lv'],{}).setdefault(r['g'],[]).append(r)
gm=lambda L:math.exp(sum(math.log(max(1e-9,x)) for x in L)/len(L))
for lv in sorted(D):
  o=[]
  for g in('base','mid','lvl','long'):
    R=D[lv].get(g)
    if R:o.append(f"{g}: 部屋{gm([r['rb'] for r in R]):.0f}秒(範囲{min(r['rb'] for r in R):.0f}-{max(r['rb'] for r in R):.0f}) 野外{gm([r['fb'] for r in R]):.0f}秒 雑魚{gm([r['mob'] for r in R]):.2f}発")
  r=D[lv]['base'][0];print('Lv',lv,r['nr'],'/',r['nf'],'|',' | '.join(o))
