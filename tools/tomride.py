import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((240,220,1040,670)).resize((640,360)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  for lv,k in((60,'tom2f'),(300,'tom4d'),(495,'tom5d')):
    E("__prep('tom%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;0")
    E("useSkill('%s');0"%k);T(2);shot();T(3);shot();print(k,E("[P.x|0,P.y|0].join()"))
    E("P.cd={};P.actT=0;keys.up=1;useSkill('%s');0"%k);T(4);shot();E("keys.up=0;0");print(' up',E("[P.x|0,P.y|0].join()"))
  E("__prep('tom4',300,'skygarden');P.god=9;P.x=900;P.dir=1;0");T(12)
  for i in range(6):
    E("P.cd={};P.actT=0;useSkill('tom4b');0");T(4);print('focus',E("ltN()+' h='+(P.y-6-hitBox(SK.tom4b).t|0)"))
  T(16);shot();E("P.dir=-1;0");print('turn',E("ltN()"));E("P.dir=1;P.cd={};P.actT=0;useSkill('tom4a');0");T(4);shot()
  E("enterMap('archer_town',1230);0");T(10);pg.wait_for_timeout(900);T(40);shot();print('map',E("ltN()+' '+mapId"))
  E("P.god=0;__prep('tom8',750,'skygarden');0");T(5);E("P.cd={};P.actT=0;useSkill('tom8b');P.hp=0;0");T(20);print('dead',E("P.hp"))
  o=Image.new('RGB',(1920,360*4))
  for i,m in enumerate(ims):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/tr.jpg',quality=88);print(pg.errs[:4])
