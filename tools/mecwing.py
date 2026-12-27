import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400);pg.evaluate(CLK);pg.wait_for_timeout(200)
  o=Image.new('RGB',(1920,1080));n=0
  for t,lv,k in((4,300,'mec4d'),(7,650,'mec5d'),(9,850,'mec5d'),(10,995,'mec5d')):
    E("__prep('mec%d',%d,'%s');P.god=9;P.x=700;P.dir=1;0"%(t,lv,'dawnhill' if t>9 else 'skygarden'))
    T=lambda m:E("for(let i=0;i<%d;i++)__tick(33);0"%m);T(12);E("texts=[];P.cd={};P.actT=0;useSkill('%s');keys.up=1;0"%k);T(14)
    for a,m in(("keys.right=1",12),("keys.up=0;keys.right=1",9),("keys.right=0;keys.left=1;P.dir=-1;keys.down=1",16)):
      E(a+";0");T(m);im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92)))
      if m==9:im.save('/tmp/cw%d.jpg'%t)
      o.paste(im.resize((640,360) if 0 else (480,270)),((n%4)*480,(n//4)*270));n+=1
    E("for(const q in keys)keys[q]=0;P.flyT=0;0")
  o.crop((0,0,1920,810)).save('/tmp/cw.jpg',quality=90);print(pg.errs[:3])
