import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");rows=[]
  for t,k in((4,'kyo4e'),(5,'kyo5e'),(6,'kyo6c'),(7,'kyo7c'),(8,'kyo8c'),(9,'kyo9c'),(10,'kyo10c')):
   E("__prep('kyo%d',%d,'eclipsekeep')"%(t,[0,0,60,130,300,450,550,650,750,850,1000][t]))
   E("P.tfU=performance.now()+9e6;P.x=900;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<5){m.x=P.x+90+i*70;m.y=P.y;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];useSkill('%s');0"%k)
   ims=[]
   for s in((14,16,4,12) if t<10 else (15,30,40,40)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%s);ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=88))).resize((480,270)))
   w=Image.new('RGB',(1920,270));[w.paste(m,(i*480,0)) for i,m in enumerate(ims)];rows.append(w)
  o=Image.new('RGB',(1920,270*len(rows)));[o.paste(w,(0,i*270)) for i,w in enumerate(rows)];o.save('/tmp/kyu.jpg',quality=85);print(pg.errs[:3])
