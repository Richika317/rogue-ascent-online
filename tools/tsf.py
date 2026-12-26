import sys;sys.path.insert(0,'/tmp')
from spd import *
import subprocess
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK);E("OPT.dmg=0;0")
 for j,l in(('tsu2',60),('tsu6',650),('tsu10',1000)):
  E("__prep('%s',%d,'dawnhill');for(let i=0;i<9;i++)__tick(33);{let i=0;for(const m of mobs)if(m.d.boss||i>=5){m.dead=1;m.resp=999}else{m.hp=m.mhp=1e15;m.x=1180+i*95;m.y=M.ground;m.x0=m.x-9;m.x1=m.x+9;m.dead=m.dying=0;i++}}P.x=1000;P.y=M.ground;P.ground=true;P.dir=1;P.cd={};P.actT=0;0"%(j,l))
  E("window.__h=0;window.__hh=0;for(const m of mobs)m._h0=m.hp;0")
  r=[]
  for i in range(90):
   E("P.god=9;P.hp=P.mhp;__tick(33);0")
   if i>20:r.append(E("[TSB.filter(b=>b.s===1).length,TSB.filter(b=>b.s===2).length,TSB.filter(b=>!b.s).length]"))
   if j=='tsu10' and i in(30,33,36,39):pg.screenshot(path=f'/tmp/tsf_{(i-30)//3}.jpg',type='jpeg',quality=88)
  n=len(r);print(j,'つらぬき中・帰り・手もと 平均',[round(sum(x[k] for x in r)/n,1) for k in(0,1,2)])
 print(pg.errs)
subprocess.run("montage /tmp/tsf_[0-3].jpg -tile 2x2 -geometry 960x540+0+0 /tmp/tsf.jpg",shell=True)
