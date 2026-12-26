import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((240,220,1040,670)).resize((640,360)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  for lv,k in((60,'kam2f'),):
    E("__prep('kam%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;useSkill('%s');if(%s>3)keys.up=1;0"%(k,k[3]))
    T(8);shot();T(6);shot();T(2);shot();E("keys.up=0;0");print(k,E("[P.x|0,P.y|0,P.flyT||0].join()"))
  o=Image.new('RGB',(1920,360*1))
  for i,m in enumerate(ims[:18]):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/kr2.jpg',quality=88);print(pg.errs[:4])
