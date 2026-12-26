import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():
    im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90)));ims.append(im.crop((240,130,1040,580)).resize((640,360)))
  for lv,k in((60,'ins2c'),(130,'ins3d'),(300,'ins4d'),(495,'ins5d')):
    t=int(k[3]);E("__prep('ins%d',%d,'skygarden');0"%(t,lv))
    E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];P.cd={};fx=[];for(let i=0;i<12;i++)__tick(33);P.cd={};P.actT=0;useSkill('%s');0"%k)
    for n in(3,4,8):
      E("for(let i=0;i<%d;i++)__tick(33);0"%n);shot()
    print(k,E("[P.x|0,P.y|0,P.flyT||0].join()"))
  # くぼ地
  E("__prep('ins8',750,'skygarden');0");E("P.god=9;P.cd={};for(let i=0;i<12;i++)__tick(33);P.actT=0;useSkill('ins8b');for(let i=0;i<16;i++)__tick(33);0");pg.wait_for_timeout(700)
  E("P.actT=0;P.x+=250;useSkill('ins8a');for(let i=0;i<10;i++)__tick(33);0");pg.wait_for_timeout(700);E("for(let i=0;i<9;i++)__tick(33);0");shot();print('pits',E("INB.length"))
  E("enterMap('mage_town',1500);for(let i=0;i<10;i++)__tick(33);0");pg.wait_for_timeout(900);E("for(let i=0;i<40;i++)__tick(33);0");shot();print('after map',E("INB.length+' '+mapId"))
  E("__prep('ins8',750,'skygarden');0");E("P.cd={};P.actT=0;useSkill('ins8b');P.god=0;P.hp=0;for(let i=0;i<20;i++)__tick(33);0");pg.wait_for_timeout(900);E("for(let i=0;i<20;i++)__tick(33);0");shot();print('dead',E("INB.length+' '+P.hp"))
  o=Image.new('RGB',(1920,360*5))
  for i,m in enumerate(ims):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/ir.jpg',quality=88);print(pg.errs[:4])
