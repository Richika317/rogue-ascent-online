import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK)
  o=Image.new('RGB',(1920,1080))
  for r,(j,lv,k,ts) in enumerate((('hou10',995,'',(30,5)),('hou5',495,'hou5a',(8,8)),('hou5',495,'hou5d',(10,14)))):
    E("__prep('%s',%d,'%s');P.x=1300;P.dir=1;P.god=99;if(%d)for(const m of mobs){m.dead=1;m.resp=99}for(let i=0;i<20;i++)__tick(33);P.cd={};0"%(j,lv,'skygarden',r!=1))
    if r==1:E("{let i=0;for(const m of mobs){if(m.d.boss||i>0){m.dead=1;m.resp=99;continue}i++;m.x=P.x+330;m.y=P.y;m.x0=m.x-3;m.x1=m.x+3;m.hp=m.mhp=1e15}}for(let i=0;i<20;i++)__tick(33);P.x=1300;P.dir=1;0")
    if k:E("useSkill('%s');0"%k)
    for i,t in enumerate(ts):
      E("for(let i=0;i<%d;i++)__tick(33);0"%t);o.paste(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92))).crop((320,270,1280,630)),(i*960,r*360))
  o.save('/tmp/hz.jpg');print(pg.errs)
