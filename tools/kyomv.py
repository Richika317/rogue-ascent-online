import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK)
  o=Image.new('RGB',(1920,810))
  for r,(j,lv,k,ts) in enumerate((('kyo2',60,'kyo2f',(4,5,5,4)),('kyo4',300,'kyo4d',(8,14,14,14)),('kyo5',495,'kyo5a',(4,3,2,4)))):
    E("__prep('%s',%d,'skygarden');P.x=1300;P.dir=1;for(let i=0;i<9;i++)__tick(33);P.cd={};keys.right=1;useSkill('%s');0"%(j,lv,k))
    for i,t in enumerate(ts):
      E("for(let i=0;i<%d;i++)__tick(33);0"%t);o.paste(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).resize((480,270)),(i*480,r*270))
    E("keys.right=0;0")
  o.save('/tmp/kmv.jpg');print(pg.errs)
