# 全ボス部屋を、早回しで動かして エラーと こわれた位置を さがす： bosstest.py 秒
import sys
from spd import *
SEC=int(sys.argv[1]) if len(sys.argv)>1 else 60
with sync_playwright() as pw:
 b,pg=start(pw,900,560);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("PET.on=null;PET.s.active=null;P.job='muk9';P.lv=1000;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();0");pg.evaluate(CLK)
 bad=[];R=[m for m in E("Object.keys(MAPS)") if E("!!MAPS['%s'].bossRoom"%m)]
 for m in R:
  for ph in (1,.45,.12):
   try:
    E("closeAll();enterMap('%s',400);__tick(1500);P.god=9999;P.hp=P.mhp;for(const q of mobs)if(q.d.boss){q.hp=q.d.hp*%f;q.mhp=q.mhp||q.d.hp};0"%(m,ph))
    for i in range(int(SEC*1000/60/40)):
     E("for(let i=0;i<40;i++){P.god=9999;P.hp=P.mhp;P.x=Math.max(60,Math.min(M.w-60,P.x+Math.sin((performance.now()/900))*9));__tick(60)}0")
     q=E("JSON.stringify([mapId,mobs.filter(q=>!isFinite(q.x)||!isFinite(q.y)||q.x<-400||q.x>M.w+400).map(q=>q.type+':'+q.x+','+q.y),isFinite(P.x)&&isFinite(P.y)&&P.y<=M.ground+2])");j=json.loads(q)
     if j[1] or not j[2]:bad.append((m,ph,q));break
   except Exception as e:bad.append((m,ph,str(e)[:500].replace('\n',' ')))
 print('ボス部屋',len(R),R,'わるい所',len(bad),pg.errs[:5])
 for x in bad:print(x)
