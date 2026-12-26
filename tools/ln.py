import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  S={'h':[('hei5',550,'hei5a'),('hei8',800,'hei8b'),('hei10',1000,'hei10a')],'v':[('valkyrie',60,'vrose'),('sekijo',300,'dawnrain'),('sei7',700,'sei7h'),('sei10',1000,'sei10b')],'s':[('assassin',60,'assassinate'),('tokoyami',300,'darkfang'),('shi8',800,'shi8h'),('shi10',1000,'shi10b')],'p':[('paladin',60,'gbash'),('paladin',60,'guardaura'),('seijo8',800,'seijo8h'),('seijo10',1000,'seijo10b')]}
  for g in S:
   rows=[]
   for j,lv,k in S[g]:
    E("__prep('%s',%d,'%s')"%(j,lv,'dawnhill' if lv>900 else 'eclipsekeep' if lv>600 else 'skygarden'))
    E("P.x=900;P.y=M.ground;P.dir=1;SUMS=[];LFX.length=0;{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=P.x+110+i*80;m.y=P.y;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];0");E("useSkill('%s');0"%k)
    w=Image.new('RGB',(1920,313))
    for i,t in enumerate((4,4,6,10)):
     E("for(let i=0;i<%d;i++)__tick(33);0"%t);w.paste(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).crop((280,130,1000,600)).resize((480,313)),(i*480,0))
    rows.append(w)
   o=Image.new('RGB',(1920,313*len(rows)))
   for i,w in enumerate(rows):o.paste(w,(0,i*313))
   o.save(f'/tmp/ln_{g}.jpg',quality=86)
  print(pg.errs[:4])
