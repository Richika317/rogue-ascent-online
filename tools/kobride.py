import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  def shot():ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((240,220,1040,670)).resize((640,360)))
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  E("__prep('kob4',300,'skygarden');P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];for(const m of mobs)m.hp=m.mhp=1e15;KBS.n=0;0");T(12);shot()
  E("window.__m=[];const _z=doZone;doZone=s=>{__m.push([+s.m.toFixed(3),s.r|0,s.h|0]);return _z(s)};0") if 0 else None
  for hold in(2,12,22,32,60):
    E("P.cd={};P.actT=0;keys['sk:kob4a']=1;0");T(hold);
    if hold in(22,32):shot()
    st=E("P.az?[P.az.t.toFixed(2),P.az.l].join('/'):'出た'");E("keys['sk:kob4a']=0;0");T(1);print('おす',hold*33,'ms',st,'→ KBS.l',E("KBS.l+' cd='+(P.cd.kob4a||0).toFixed(2)+' az='+!!P.az"));T(3)
    if hold in(2,32):shot()
    pg.wait_for_timeout(300);T(12)
  print('ためなし8回',E("(()=>{const r=[];KBS.n=0;for(let i=0;i<10;i++){P.cd={};P.actT=0;useSkill('kob4a');r.push(KBS.l)}return r.join()})()"));T(20)
  E("P.cd={};P.actT=0;keys['sk:kob4b']=1;keys.right=1;P.x=900;0");T(20);print('ため中の移動',E("P.x|0"));E("enterMap('warrior_town',350);0");T(2);pg.wait_for_timeout(500);T(3);print('町',E("!!P.az"));E("keys={};0") if 0 else E("keys['sk:kob4b']=0;keys.right=0;0");T(20);shot()
  for lv,k in((60,'kob2f'),(300,'kob4d'),(495,'kob5d')):
    E("__prep('kob%s',%d,'skygarden');0"%(k[3],lv));E("P.god=9;P.x=900;P.dir=1;mcR=null;SUMS=[];fx=[];0");T(12);E("P.cd={};P.actT=0;useSkill('%s');if(%s>3)keys.up=1;0"%(k,k[3]));T(4 if k[3]<'4' else 11);shot();E("keys.up=0;0");print(k,E("[P.x|0,P.y|0].join()"))
  E("__prep('kob8',750,'skygarden');P.god=0;P.cd={};P.actT=0;keys['sk:kob8b']=1;0");T(8);E("P.hp=0;0");T(6);print('dead',E("!!P.az+' '+P.hp"));E("keys['sk:kob8b']=0;0")
  o=Image.new('RGB',(1920,360*4))
  for i,m in enumerate(ims[:12]):o.paste(m,(i%3*640,i//3*360))
  o.save('/tmp/vr.jpg',quality=88);print(pg.errs[:4])
