import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400);pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  rows=[]
  for j,lv,k in [a.split(':') for a in sys.argv[2:]]:
    E("__prep('%s',%s,'skygarden')"%(j,lv));E("P.x=1500;P.y=M.ground;P.dir=1;P.god=99;SUMS=[];{const s=skillDef('%s'),B=hitBox(s);window.__B=B;let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=B.l+30+(B.r-B.l-60)*i/3;m.y=P.y;m.x0=m.x-5;m.x1=m.x+5;m.hp=m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<9;i++)__tick(33);P.x=1500;P.dir=1;P.cd={};texts=[];fx=[];LFX.length=0;0"%k);E("useSkill('%s');0"%k)
    w=Image.new('RGB',(1920,360))
    for i,t in enumerate((4,5,6)):
      E("for(let i=0;i<%d;i++)__tick(33);0"%t);im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90)))
      q=json.loads(E("JSON.stringify([__B.l-cam.x,__B.t-cam.y,__B.r-cam.x,__B.b-cam.y,VW,VH])"));from PIL import ImageDraw;z=1280/q[4];ImageDraw.Draw(im).rectangle([q[0]*z,max(2,q[1]*z),q[2]*z,q[3]*z],outline=(255,0,0),width=3);w.paste(im.resize((640,360)),(i*640,0))
    rows.append(w)
  o=Image.new('RGB',(1920,360*len(rows)))
  for i,w in enumerate(rows):o.paste(w,(0,i*360))
  o.save(sys.argv[1],quality=84);print(pg.errs[:3])
