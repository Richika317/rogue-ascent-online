import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gn.json.g'))
from PIL import Image
import io
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  rows=[]
  for lv,k in((60,'nin2a'),(60,'nin2b'),(130,'nin3a'),(495,'nin5a'),(495,'nin5b'),(995,'nin10a'),(995,'nin10b')):
   E("__prep('nin%d',%d,'%s')"%(max(j for j,q in((2,50),(3,100),(4,200),(5,400),(10,900)) if q<=lv),lv,'dawnhill' if lv>900 else 'eclipsekeep' if lv>400 else 'skygarden'))
   E("P.x=900;P.dir=1;mcR=null;{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<5){m.x=P.x+70+i*60;m.y=P.y;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);for(const m of mobs)if(!m.dead){m.y=P.y}P.dir=1;P.cd={};texts=[];fx=[];useSkill('%s');0"%k)
   ims=[]
   for t in((4,4,4,4) if k not in('nin5e','nin8c','nin10c') else (12,12,16,20)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%t);ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=85))).crop((280,130,1000,600)).resize((480,313)))
   w=Image.new('RGB',(1920,313))
   for i,m in enumerate(ims):w.paste(m,(i*480,0))
   rows.append(w)
  o=Image.new('RGB',(1920,313*len(rows)))
  for i,w in enumerate(rows):o.paste(w,(0,i*313))
  o.save('/tmp/ns.jpg',quality=85);print(pg.errs[:4])
