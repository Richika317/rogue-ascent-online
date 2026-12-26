import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':420,'height':300});pg.evaluate(CLK);pg.wait_for_timeout(300)
  E("PET.on=null;P.lv=1000;P.job='nin10';derive();0")
  print(E("""(()=>{const bad=[];let n=0;const T=k=>{for(let i=0;i<k;i++){P.god=9;P.hp=P.mhp;fx=[];texts=[];__tick(33)}};
  for(const k in MAPS){if(BROOMS[k]||k==='trial')continue;for(const p of MAPS[k].portals){if(BROOMS[p.to])continue;n++;keys.up=0;enterMap(k,p.x);P.x=p.x;P.y=p.y||M.ground;P.vy=0;P.ground=true;P.portT=0;P.upH=0;for(const m of mobs)m.dead=1,m.resp=999;T(2);keys.up=1;T(3);if(mapId!==p.to){bad.push(k+'→'+p.to+' 入れない:'+mapId);keys.up=0;continue}
   const q=M.portals.find(q=>q.to===k);if(!q){bad.push(k+'→'+p.to+' 戻りなし');keys.up=0;continue}if(Math.abs(P.x-q.x)>40||Math.abs(P.y-(q.y||M.ground))>30)bad.push(k+'→'+p.to+' 位置 '+Math.round(P.x)+','+Math.round(P.y)+' 口'+q.x+','+(q.y||M.ground));
   T(40);if(mapId!==p.to)bad.push(k+'→'+p.to+' 押しっぱなしで戻った');keys.up=0;T(3);keys.up=1;T(3);if(mapId!==k)bad.push(p.to+'→'+k+' 戻れない:'+mapId);else if(Math.abs(P.x-p.x)>40)bad.push('戻り位置 '+k);keys.up=0}}return n+'個 '+(bad.join('\\n')||'全部OK')})()"""),pg.errs[:3])
