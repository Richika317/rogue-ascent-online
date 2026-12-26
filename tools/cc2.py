import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
K=sys.argv[1].split(',');out=sys.argv[2]
def cap(f):
 R=[]
 with sync_playwright() as pw:
  b,pg=start(pw,1280,720,f);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK);E("OPT.dmg=0;popDmg=()=>{};popText=()=>{};Math.random=(s=>()=>(s=s*16807%2147483647)/2147483647)(7);0")
  for k in K:
   E("window.__q=skillDef('%s').r;0"%k)
   j=E("Object.keys(JOBS).find(j=>JOBS[j].skills.includes('%s'))"%k);E("__prep('%s',1000,'clockcity');0"%j)
   E("(()=>{P.x=900;P.y=M.ground;P.dir=1;P.ground=true;let i=0;for(const m of mobs){if(m.d.boss||i>3){m.dead=1;m.resp=999;i++;continue}m.x=P.x+__q*(.2+i*.25);m.y=P.y;m.x0=m.x-5;m.x1=m.x+5;m.hp=1e15;m.mhp=1e15;i++}for(let i=0;i<14;i++)__tick(33);P.x=900;P.dir=1;P.cd={};fx=[];P.actT=0;useSkill('%s')})()"%k)
   for t in(6,5,5):
    E("for(let i=0;i<%d;i++){P.god=9;__tick(33)}0"%t);R.append(Image.open(io.BytesIO(pg.screenshot())).crop((300,60,1100,640)).resize((480,348)))
  print(pg.errs[:2])
 return R
A=cap(sys.argv[3]);B=cap('dbg.html');W=Image.new('RGB',(480*6,348*len(K)))
for i in range(len(K)):
 for q in range(3):W.paste(A[i*3+q],(q*480,i*348));W.paste(B[i*3+q],((q+3)*480,i*348))
W.save(out,quality=88)
