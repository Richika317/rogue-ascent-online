import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((240,220,1040,670)).resize((640,360)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  for lv,k in((60,'kam2f'),(130,'kam3g'),(300,'kam4d'),(495,'kam5d')):
    E("__prep('kam%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;useSkill('%s');if(%s>3)keys.up=1;0"%(k,k[3]))
    T(3);shot();T(5);shot();T(4);shot();E("keys.up=0;0");print(k,E("[P.x|0,P.y|0,P.flyT||0].join()"))
  E("__prep('kam5',495,'skygarden');P.god=9;P.x=900;P.dir=1;KMS.n=0;KMS.t=0;0");T(8);E("P.hp=P.mhp*.3|0;0")
  for i in range(14):
    E("P.cd={};P.actT=0;for(const m of mobs){m.hp=m.mhp=1e15}useSkill('%s');0"%('kam5b' if i%2 else 'kam5c'));T(7);pg.wait_for_timeout(430);T(3)
    print(i,E("KMS.n+' t='+KMS.t.toFixed(1)+' hp='+(P.hp/P.mhp).toFixed(2)"))
    if i in(6,):shot()
    if E("KMS.t>4")and len(ims)<15:T(10);shot()
  E("enterMap('thief_town',850);0");T(10);pg.wait_for_timeout(700);T(40);shot()
  E("__prep('kam8',750,'skygarden');P.god=0;KMS.t=4;0");T(3);E("P.hp=0;0");T(10);print('dead',E("KMS.t+' '+P.hp"))
  o=Image.new('RGB',(1920,360*6))
  for i,m in enumerate(ims[:18]):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/kr.jpg',quality=88);print(pg.errs[:4])
