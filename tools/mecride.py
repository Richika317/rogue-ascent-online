import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot(z=0):
    im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92)));ims.append((im.crop((480,260,880,560)) if z else im.crop((240,130,1040,730))).resize((640,480)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  E("__prep('mec5',495,'skygarden');P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];0");T(12);shot();shot(1)
  E("keys.right=1;0");T(8);shot(1);T(4);shot(1);E("keys.right=0;keys.down=1;0");T(4);shot(1);print('pBox しゃがみ',E("(b=>[b.r-b.l,b.b-b.t].join())(pBox())"));E("keys.down=0;pressed.jump=1;0");T(1);E("pressed.jump=0;0");T(5);shot();print('pBox',E("(b=>[b.r-b.l,b.b-b.t].join())(pBox())"));T(14)
  for lv,k in((60,'mec2c'),(130,'mec3d'),(300,'mec4d')):
    E("__prep('mec%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;useSkill('%s');if(%s>3)keys.up=1;0"%(k,k[3]));T(4 if k[3]=='3' else 13);shot();E("keys.up=0;0");print(k,E("[P.x|0,P.y|0].join()"))
  E("P.rope=null;0")
  r=E("JSON.stringify((M.ropes||[])[0]||null)");print('rope',r)
  E("(()=>{const r=(M.ropes||[])[0];if(r){P.rope=r;P.x=r.x;P.y=(r.t+r.b)/2||r.t+60;P.flyT=0}})();0");T(2);shot();print('ロープ',E("mcOn(P)+' '+P.pose"))
  E("P.rope=null;enterMap('mage_town',830);0");T(6);pg.wait_for_timeout(600);T(20);shot();print('町',E("mcOn(P)"))
  E("__prep('mec8',750,'eclipsekeep');P.god=0;P.x=700;0");T(10);E("P.hp=0;P.pose='hit';0");T(4);shot();print('dead',E("mcOn(P)"))
  o=Image.new('RGB',(1920,480*4))
  for i,m in enumerate(ims[:12]):o.paste(m,(i%3*640,i//3*480))
  o.save('/tmp/cr.jpg',quality=88);print(pg.errs[:4])
