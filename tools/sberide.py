import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((240,130,1040,580+90)).resize((640,432)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  E("__prep('sbe4',300,'skygarden');P.god=9;P.x=500;P.dir=1;mcR=null;SUMS=[];for(const m of mobs)m.hp=m.mhp=1e15;0");T(12)
  print('滑る',E("(()=>{const r=[];keys.right=1;for(let i=0;i<36;i++){__tick(33);if(i%4==3)r.push((P.x|0)+'/'+(SBS.v|0))}return r.join(' ')})()"));pg.wait_for_timeout(200);shot()
  E("P.cd={};P.actT=0;useSkill('sbe4a');0");print('攻撃中',E("(()=>{const r=[];for(let i=0;i<8;i++){__tick(33);r.push((P.x|0))}return r.join(' ')})()"));shot()
  E("keys.right=0;0");print('止まる',E("(()=>{const r=[];for(let i=0;i<24;i++){__tick(33);if(i%3==2)r.push((P.x|0)+'/'+(SBS.v|0))}return r.join(' ')})()"));shot()
  print('跳ぶ',E("(()=>{const r=[];keys.right=1;for(let i=0;i<10;i++)__tick(33);pressed.jump=1;__tick(33);pressed.jump=0;for(let i=0;i<16;i++){__tick(33);r.push((P.x|0)+','+(P.y|0))}keys.right=0;return r.join(' ')})()"))
  print('左はし',E("(()=>{P.x=200;keys.left=1;for(let i=0;i<40;i++)__tick(33);keys.left=0;return P.x+' '+SBS.v})()"))
  for lv,k in((60,'sbe2f'),(130,'sbe3g'),(300,'sbe4d'),(495,'sbe5d')):
    E("__prep('sbe%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;useSkill('%s');if(%s>3)keys.up=1;0"%(k,k[3]))
    T(5);shot();T(6);
    if k[3]>'3':shot()
    E("keys.up=0;0");print(k,E("[P.x|0,P.y|0,P.flyT||0].join()"))
  E("enterMap('warrior_town',540);keys.right=1;0");T(6);pg.wait_for_timeout(500);T(12);E("keys.right=0;0");shot();print('町',E("P.x|0"))
  E("__prep('sbe8',750,'skygarden');P.god=0;keys.right=1;0");T(9);E("P.hp=0;0");T(10);print('dead',E("SBS.v+' '+SBT.length+' '+P.hp"));E("keys.right=0;0")
  o=Image.new('RGB',(1920,432*4))
  for i,m in enumerate(ims[:12]):o.paste(m,(i%3*640,i//3*432))
  o.save('/tmp/zr.jpg',quality=88);print(pg.errs[:4])
