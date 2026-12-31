import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
KS=sys.argv[2].split(',')
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");rows=[]
  for k in KS:
   import re
   t=int(re.findall(r'\d+',k)[0]);lv=[0,0,60,130,300,495,550,650,750,850,995][t]
   E("__prep('maj%d',%d,'%s')"%(t,lv,'dawnhill' if lv>900 else 'eclipsekeep' if lv>400 else 'skygarden'))
   E("P.god=0;P.inv=0;P.x=900;P.dir=1;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<5){m.x=P.x+130+i*85;m.y=P.y;m.x0=m.x-3;m.x1=m.x+3;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];MJQ.n=%d;useSkill('%s');0"%(5 if t%2 else 2,k))
   ims=[]
   for n in ((3,4,6,8) if k!='maj10b' else (6,8,8,9)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%n);ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((220,100,1280,696)).resize((640,360)))
   w=Image.new('RGB',(2560,360));[w.paste(m,(i*640,0)) for i,m in enumerate(ims)];rows.append(w)
  o=Image.new('RGB',(2560,360*len(rows)));[o.paste(w,(0,i*360)) for i,w in enumerate(rows)];o.save(sys.argv[1],quality=86);print(pg.errs[:4],E("JSON.stringify(window.__fxe||0)")[:300])
