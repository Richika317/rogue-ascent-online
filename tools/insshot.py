import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  rows=[]
  for lv,k in((60,'ins2a'),(60,'ins2b'),(130,'ins3c'),(300,'ins4a'),(300,'ins4b'),(495,'ins5a'),(495,'ins5b'),(495,'ins5c')) if len(sys.argv)<2 else ((550,'ins6a'),(550,'ins6b'),(650,'ins7b'),(750,'ins8b'),(850,'ins9b'),(995,'ins10a'),(995,'ins10b'),(995,'ins10b')):
   E("__prep('ins%d',%d,'%s')"%(max(j for j,q in((2,50),(3,100),(4,200),(5,400),(6,500),(7,600),(8,700),(9,800),(10,900)) if q<=lv),lv,'dawnhill' if lv>900 else 'eclipsekeep' if lv>400 else 'skygarden'))
   E("P.god=0;P.inv=0;if(!/ins2/.test('"+k+"'))P.x=900;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<5){m.x=P.x+130+i*105;m.y=P.y;m.x0=m.x-3;m.x1=m.x+3;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];0")
   if k=='ALL':E("['nui2b','nui3b','nui4c','nui5c','nui7b','nui9b'].forEach((k,i)=>{P.actT=0;P.x=720+i*95;useSkill(k)});P.x=640;0")
   else:E("useSkill('%s');0"%k)
   ims=[]
   for t in((7,4,3,4) if k!='ins2e' else (12,12,16,20)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%t);ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=88))).resize((480,270)))
   if k=='ALL':pg.screenshot(path='/tmp/all.jpg',type='jpeg',quality=88)
   w=Image.new('RGB',(1920,270))
   for i,m in enumerate(ims):w.paste(m,(i*480,0))
   rows.append(w)
  o=Image.new('RGB',(1920,270*len(rows)))
  for i,w in enumerate(rows):o.paste(w,(0,i*270))
  o.save('/tmp/is%d.jpg'%(len(sys.argv)>1)+'',quality=85);print(pg.errs[:4])
