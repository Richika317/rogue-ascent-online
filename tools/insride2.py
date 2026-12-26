import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():
    im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90)));ims.append(im.crop((240,220,1040,670)).resize((640,360)))
  for lv,k in((60,'ins2c'),(130,'ins3d'),(300,'ins4d'),(495,'ins5d')):
    t=int(k[3]);E("__prep('ins%d',%d,'skygarden');0"%(t,lv))
    E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];P.cd={};fx=[];for(let i=0;i<12;i++)__tick(33);P.cd={};P.actT=0;useSkill('%s');if(+'%s'[3]>3){keys.up=1}0"%(k,k))
    for n in(2,2,9):
      E("for(let i=0;i<%d;i++)__tick(33);0"%n);shot()
    E('keys.up=0;0');print(k,E("[P.x|0,P.y|0,P.flyT||0].join()"))
  o=Image.new('RGB',(1920,360*4))
  for i,m in enumerate(ims):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/ir2.jpg',quality=88);print(pg.errs[:4])
