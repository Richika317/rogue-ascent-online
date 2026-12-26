import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(500);pg.evaluate(CLK)
 for j,lv in(('rei10',1000),('shoukan',90)):
  E("__prep('%s',%d,'%s');OPT.dmg=0;0"%(j,lv,'dawnhill' if lv>900 else 'skygarden'));E("P.x=Math.min(M.w/2,1500);settle(P);P.cd={};P.actT=0;useSkill(lineage(P.job).flatMap(j=>JOBS[j].skills).find(k=>KBST[k]&&P.sk[k]>0&&k!=='smfawn'));0")
  ims=[];D={}
  for i in range(300):
   E("P.god=9;P.hp=P.mhp;for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}else if(!m.dead)m.hp=m.mhp=1e15;__tick(33);0")
   for k,x,y in E("SUMS.map(s=>[s.sk.beast,s.x-P.x,s.y-P.y])"):
    D.setdefault(k,[]).append((abs(x),y))
   if i in(20,60,90,120):ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=88))).resize((960,540)))
  o=Image.new('RGB',(1920,1080));[o.paste(m,((i%2)*960,(i//2)*540)) for i,m in enumerate(ims)];o.save('/tmp/be_%s.jpg'%j,quality=85)
  print(j,{k[3:]:(round(sum(a for a,_ in v)/len(v)),round(max(a for a,_ in v))) for k,v in D.items()})
 print(pg.errs[:3])
