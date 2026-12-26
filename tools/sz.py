import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK)
  o=Image.new('RGB',(1920,1080))
  for r,(j,lv) in enumerate((('sen4',300),('sen7',650),('hou4',300))):
    E("__prep('%s',%d,'skygarden');P.x=1300;P.y=M.ground;P.dir=1;KRN=20;KRL=performance.now();{let i=0;for(const m of mobs){if(m.d.boss||i>3){m.dead=1;m.resp=99;continue}m.x=P.x+180+i*120;m.y=M.ground;m.x0=m.x-3;m.x1=m.x+3;m.hp=m.mhp=1e15;i++}}for(let i=0;i<24;i++)__tick(33);0"%(j,lv))
    for i in range(3):
      if r<2 and i==1:E("P.dir=1;P.cd={};P.actT=0;useSkill('%s');0"%('sen4a' if r==0 else 'sen7b'))
      for q in range(3 if r==2 else 2):E("KRL=performance.now();__tick(33);0")
      o.paste(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92))).crop((320,360,1280,720)).resize((640,240)),(i*640,r*240))
    
  o.crop((0,0,1920,720)).save('/tmp/sz.jpg');print(pg.errs)
