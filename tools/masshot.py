import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  rows=[]
  for lv,k in((60,'mas2a'),(60,'mas2b'),(60,'mas2e'),(130,'mas3b'),(130,'mas3c'),(300,'mas4a'),(300,'mas4b'),(495,'mas5a'),(495,'mas5b'),(995,'mas8b'),(995,'mas9b'),(995,'mas10a')):
   E("__prep('mas%d',%d,'%s')"%(max(j for j,q in((2,50),(3,100),(4,200),(5,400),(10,900)) if q<=lv),lv,'dawnhill' if lv>900 else 'eclipsekeep' if lv>400 else 'skygarden'))
   E("P.god=0;P.inv=0;if(!/mas2/.test('"+k+"'))P.tfU=performance.now()+9e6;P.x=900;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<5){m.x=P.x+90+i*70;m.y=P.y;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];0")
   if k=='ALL':E("['nui2b','nui3b','nui4c','nui5c','nui7b','nui9b'].forEach((k,i)=>{P.actT=0;P.x=720+i*95;useSkill(k)});P.x=640;0")
   else:E("useSkill('%s');0"%k)
   ims=[]
   for t in((5,4,4,5) if k!='mas2e' else (12,12,16,20)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%t);ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=88))).crop((280,130,1000,600)).resize((480,313)))
   if k=='ALL':pg.screenshot(path='/tmp/all.jpg',type='jpeg',quality=88)
   w=Image.new('RGB',(1920,313))
   for i,m in enumerate(ims):w.paste(m,(i*480,0))
   rows.append(w)
  o=Image.new('RGB',(1920,313*len(rows)))
  for i,w in enumerate(rows):o.paste(w,(0,i*313))
  o.save('/tmp/xs.jpg',quality=85);print(pg.errs[:4])
