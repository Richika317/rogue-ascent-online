import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(300);pg.evaluate(CLK)
 for j,l in(('tsu2',60),('tsu10',1000)):
  E("__prep('%s',%d,'dawnhill');for(let i=0;i<9;i++)__tick(33);for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}else m.hp=m.mhp=1e15;P.x=2000;P.y=M.ground;0"%(j,l))
  print(j,E("(()=>{let k=0,far=0,s=TSB.map(b=>b.s);for(let i=0;i<150;i++){P.god=9;__tick(20);TSB.forEach((b,i)=>{if(b.s===1&&s[i]!==1)k++;s[i]=b.s;if(b.s)far=Math.max(far,Math.abs(b.x-P.x))})}return '1本が1秒に'+(k/3/TSB.length).toFixed(2)+'回 いちばん遠い所'+Math.round(far)})()"))
 print(pg.errs)
