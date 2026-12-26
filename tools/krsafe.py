import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.evaluate(CLK);pg.wait_for_timeout(300)
  E("window.__q={bad:[],V:[],c:0};0")
  for mp in('skygarden','eclipsekeep','dawnhill','canyon','ghostroad'):
    E("__prep('sen10',1000,'%s');for(let i=0;i<30;i++)__tick(33);0"%mp)
    for r in range(4):
      E("""(()=>{const ks=lineage('sen10').flatMap(j=>JOBS[j].skills).filter(k=>krAn(k)||SK[k].t==='mv'&&/^sen/.test(k));for(let i=0;i<80;i++){P.god=9;P.hp=P.mhp;P.mp=P.mmp;P.cd={};P.actT=0;keys.left=Math.random()<.4;keys.right=Math.random()<.4;const id=ks[Math.random()*ks.length|0];useSkill(id);if(P.kr)__q.c++;let n=0;while(P.kr&&n<80){__tick(17);n++}if(n>60)__q.bad.push('長い'+id+P.kr.i+'/'+P.kr.L.length+' '+P.hp+' '+mapId);__q.V.push(n);for(let j=0;j<4;j++)__tick(17);if(!(P.x>=20&&P.x<=M.w-20&&P.y<=M.ground+1&&P.y>-900))__q.bad.push(mapId+Math.round(P.x)+','+Math.round(P.y))}})();0""")
  print(E("JSON.stringify([__q.c,__q.bad.length,__q.bad.slice(0,4),Math.max(...__q.V)])"),pg.errs)
  E("keys.left=keys.right=0;P.cd={};P.actT=0;useSkill('sen10a');enterMap('town',500);for(let i=0;i<20;i++)__tick(17);0");print('マップ移動',E("[!!P.kr,Math.round(P.x)]"))
  E("__prep('sen10',1000,'dawnhill');for(let i=0;i<20;i++)__tick(33);P.cd={};P.actT=0;P.god=0;useSkill('sen10b');P.hp=0;for(let i=0;i<5;i++)__tick(17);0");print('死亡',E("[!!P.kr]"),pg.errs)
