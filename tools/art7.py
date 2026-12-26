import sys;sys.path.insert(0,'/tmp')
from base import *
from PIL import Image
with sync_playwright() as pw:
 b,pg=start(pw,1200,640);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);ims=[]
 pg.add_style_tag(content='#hud,#chat{opacity:0!important}')
 for m,k in(('alley','rat'),('abyss','blackcat'),('moonshore','moonrabbit'),('clockcity','clockowl')):
  E("P.lv=300;derive();P.god=999;P.inv=999;enterMap('%s',900);0"%m);pg.wait_for_timeout(2600)
  E("mobs.filter(m=>m.type==='%s').forEach((m,i)=>{m.x=800+i*60;m.y=M.ground;m.x0=0;m.x1=M.w;m.frz=99});0"%k);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/x.png');ims.append(Image.open('/tmp/x.png').convert('RGB'))
 o=Image.new('RGB',(2400,1280));[o.paste(x,(i%2*1200,i//2*640)) for i,x in enumerate(ims)];o.resize((1500,800)).save('/home/claude/audit/art7.png');print(pg.errs)
