# 持ち物・地図・ペット・椅子・クエスト・マクロ・設定が、開きなおしても残るか
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 a=json.loads(E("""(()=>{for(const t in P.pouch)P.pouch[t]=Array(300).fill(null);let i=0;for(const k in USE)P.pouch.use[i++]={cat:'use',id:k,n:2};i=0;for(const k in ETCN)P.pouch.etc[i++]={cat:'etc',id:k,n:3};i=0;for(const k in CHAIRS)P.pouch.chair[i++]=typeof chairIt==='function'?chairIt(k):{cat:'chair',id:k,n:1};
  i=0;for(const s in SLOTS)for(const t of TIER)for(let r=0;r<RAR.length;r++)if(i<300&&(i%3||1)){const x=makeItem(t[0],{slot:s,lv:t[0],rar:r});if((i++)%2)P.pouch.eq[i]=x}
  for(const j in JOBS)if(JOBS[j].tier>7&&i<300){}
  PET.s.owned=Object.keys(PETS);PET.s.active=PET.s.owned[5];for(const q of QUESTS)P.qs[q.id]={st:'done'};P.lv=900;persist();return JSON.stringify([save,Object.keys(MAPS),Object.keys(USE).length,Object.keys(ETCN).length])})()"""))
 sv,maps=a[0],a[1];print('消費',a[2],'その他',a[3],'装備',sum(1 for x in sv['pouch']['eq'] if x))
 def dif(x,y,p=''):
  if type(x)!=type(y):return[(p,str(x)[:80],str(y)[:80])]
  if isinstance(x,dict):return[d for k in set(x)|set(y) for d in dif(x.get(k),y.get(k),p+'.'+k)]
  if isinstance(x,list):return([(p,'長さ',len(x),len(y))] if len(x)!=len(y) else [d for i,(u,v) in enumerate(zip(x,y)) for d in dif(u,v,p+f'[{i}]')])
  return [] if x==y else [(p,x,y)]
 bad=[]
 for k,m in enumerate([None]+maps):
  c=json.loads(json.dumps(sv))
  if m:
   c['map']=m;c['x']=600
   if k>1:
    for t in c['pouch']:c['pouch'][t]=[None]*24
  pg.goto('http://localhost:8765/version.json');pg.evaluate("s=>localStorage.setItem('ra_chars',s)",json.dumps({'list':[c],'cur':0}));pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(350)
  E("(()=>{startTitle&&0;selSlot=0;enterGame();return 1})()");pg.wait_for_timeout(120)
  r=json.loads(E("(()=>{persist();return JSON.stringify(save)})()"));d=[z for z in dif(c,r) if z[0] not in('.x','.sp','.uid','.party')]
  if d:bad.append((m,len(d),d[:4]))
  if pg.errs:bad.append((m,'エラー',pg.errs[:2]));pg.errs.clear()
 print('地図',len(maps),'ちがい',len(bad));[print(str(x)[:420]) for x in bad]
