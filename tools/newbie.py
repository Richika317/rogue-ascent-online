# 新しい人の遊びはじめ：本物のキー操作だけで、町→草原→敵をたおす→Lv10→電球→転職 まで
import sys,json,time;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);S=lambda n:pg.screenshot(path=f'/tmp/nb_{n}.png')
 print(E("JSON.stringify([P.keys,mapId,P.x,M.portals.map(p=>[p.x,p.y,p.to])])"));S('0')
 # 草原へ歩く
 pt=json.loads(E("JSON.stringify(M.portals.find(p=>p.to==='field1'))"));t0=time.time()
 def go(x,lim=25,tol=12):
  t=time.time()
  while time.time()-t<lim:
   px=E("P.x")
   if abs(px-x)<tol:break
   k='ArrowRight' if px<x else 'ArrowLeft';pg.keyboard.down(k);pg.wait_for_timeout(min(900,max(30,int(abs(px-x)/.25))));pg.keyboard.up(k)
 go(pt['x']);print('出口まで',round(time.time()-t0),'秒',E("P.x+','+P.y"),pt)
 pg.keyboard.press('ArrowUp',delay=80);pg.wait_for_timeout(1500);print('今',E("mapId"));S('1')
 atk=E("Object.keys(P.keys).find(k=>P.keys[k]==='atk'||P.keys[k]==='attack')");print('攻撃キー',atk,E("JSON.stringify(ACTS)")[:300])
 t0=time.time();lv=1;log=[]
 key={'ControlLeft':'Control','KeyX':'x','KeyZ':'z','Space':' '}.get(atk,atk)
 while time.time()-t0<240:
  q=json.loads(E("(()=>{const m=mobs.filter(m=>!m.dead&&!m.dying&&Math.abs(m.y-P.y)<40).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];return JSON.stringify([P.x,m?m.x:null,P.lv,P.hp,P.mhp,P.gold,mapId,drops.length])})()"))
  if q[2]!=lv:lv=q[2];log.append((round(time.time()-t0),lv))
  if q[3]<=0:log.append((round(time.time()-t0),'死亡'));S('dead');pg.wait_for_timeout(2500);break
  if q[1] is None:
   go(q[0]+300 if q[0]<2000 else 1000,3);continue
  dx=q[1]-q[0]
  if abs(dx)>70:
   k='ArrowRight' if dx>0 else 'ArrowLeft';pg.keyboard.down(k);pg.wait_for_timeout(min(700,int((abs(dx)-55)/.25)+20));pg.keyboard.up(k)
  else:
   pg.keyboard.press('ArrowRight' if dx>0 else 'ArrowLeft',delay=20);pg.keyboard.press(key,delay=40);pg.wait_for_timeout(380)
 print('経過',log,q,E("Object.values(P.qs).length"),pg.errs);S('2')
