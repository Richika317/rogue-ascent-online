import sys;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/audit')
from spd import *
for f in('dbg211.html','dbg.html'):
 with sync_playwright() as pw:
  b,pg=start(pw,1280,720,f);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.evaluate(CLK);pg.wait_for_timeout(200)
  print(f,E("""(()=>{const o=[];for(const j of['nin10','sei10','muk10','rei10']){__prep(j,1000,'dawnhill');for(const m of mobs){m.dead=1;m.resp=999}P.x=600;P.y=M.ground;PET.on=null;PET.s.buff=0;for(const k in PB)delete PB[k];keys={};
   const run=on=>{for(const k in PB)delete PB[k];P.cd={};P.actT=0;P.x=600;P.y=M.ground;P.vy=0;PET.s.buff=on;PET.bt=0;keys.right=1;let st=0,lx=P.x,pose=0;for(let i=0;i<60;i++){for(const m of mobs)m.dead=1,m.resp=999;P.god=9;P.mp=P.mmp;if(on)petBuff(.033);__tick(33);if(i>6&&Math.abs(P.x-lx)<1)st++;if(P.actT>0)pose++;lx=P.x}keys.right=0;return[st,Math.round(P.x-600),pose,Object.keys(PB).length]};
   o.push(j+' バフなし'+run(0)+' / ペット'+run(1))}return o.join('  |  ')})()""".replace("keys={};","")),pg.errs[:2])
