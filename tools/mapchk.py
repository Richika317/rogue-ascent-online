# 全地図：出る敵・出口・行き止まり・足場・NPCの点検と、全地図の絵
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 print(E("JSON.stringify([MAPS.field1.spawns.slice(0,3),MAPS.field1.portals,MAPS.field1.plats.slice(0,2),MAPS.field1.ropes&&MAPS.field1.ropes.slice(0,2)])"))
 print(E("""(()=>{const b=[],seen={};for(const k in MAPS){const M=MAPS[k];const T=new Set(JSON.stringify(M.spawns||[]).match(/"([a-z0-9_]+)"/gi)?.map(x=>x.slice(1,-1))||[]);for(const t of T)if(MOBS[t]&&!MOBD[t])b.push(k+' 敵の絵なし '+t);
  for(const p of M.portals||[]){const to=p.to||p[1];if(typeof to==='string'&&!MAPS[to])b.push(k+' 出口→ない地図 '+to);else if(typeof to==='string')(seen[to]=seen[to]||[]).push(k)}
  if(!(M.portals||[]).length&&!M.bossRoom)b.push(k+' 出口なし');}
  for(const k in MAPS)if(!seen[k]&&!MAPS[k].bossRoom)b.push(k+' へ行く出口がない');
  return b.join('\\n')})()"""))
 maps=json.loads(E("JSON.stringify(Object.keys(MAPS))"));E("P.lv=900;PET.on=null;derive();0")
 import os
 for m in maps:
  try:
   E("closeAll();enterMap('%s',700);P.god=9999;0"%m);pg.wait_for_timeout(750);pg.screenshot(path=f'/tmp/map_{m}.png',clip={'x':0,'y':0,'width':1280,'height':760})
  except Exception as e:print(m,str(e)[:200])
  if pg.errs:print(m,pg.errs[:2]);pg.errs.clear()
 json.dump(maps,open('/tmp/maps.json','w'))
