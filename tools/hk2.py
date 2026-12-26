import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(300);pg.evaluate(CLK)
 for k in('hei2f','hei4d'):
  print(k,E("""(()=>{__prep('hei10',1000,'dawnhill');const m=mobs.find(m=>!m.d.boss&&!m.dead&&!m.dying);m.hp=m.mhp=1e15;P.x=Math.max(60,m.x-300);P.y=m.y;settle(P);P.dir=1;P.cd={};P.actT=0;const r=[];useSkill('%s');for(let i=0;i<30;i++){r.push([Math.round(P.x),Math.round(P.y),Math.round(P.vx),P.sw?+P.sw.t.toFixed(2):'x',P.ground?1:0,P.rope?1:0,P.mvU&&P.mvU['%s'],P.actT.toFixed(2)].join('/'));__tick(33)}return r.join(' ')})()"""%(k,k)))
 print(pg.errs)
