import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300)
 pg.evaluate("window.__rn=performance.now.bind(performance)");pg.evaluate(CLK)
 for j in('serei10','kikai10','gou10'):
  E("__prep('%s',1000,'dawnhill');for(const m of mobs)m.hp=m.mhp=1e15;0"%j)
  print(j,E("(()=>{const r=[];for(let i=0;i<70;i++){const t=Date.now?window.__rn():0;__step();for(const m of mobs)if(!m.d.boss)m.hp=1e15;__tick(33);r.push(window.__rn()-t)}r.sort((a,b)=>a-b);return '平均'+(r.reduce((a,b)=>a+b)/70).toFixed(1)+'ms 重い時(95%)'+r[66].toFixed(1)+' 技の最大ヒット'+Math.max(...lineage(P.job).flatMap(q=>JOBS[q].skills).map(k=>(SK[k].hits||1)*(SK[k].mh||1)))})()"))
 print(pg.errs)
