import sys;sys.path.insert(0,'/tmp')
from spd import *
import subprocess
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300);pg.evaluate(CLK)
 for nm,j,k,l,keys,rep,shots in(('A','hei3','hei3g',130,'right',0,(5,9,14,22)),('B','hei10','hei5d',1000,'right',0,(3,6,10,16)),('C','hei10','hei10a',1000,'',1,(4,9,26,44))):
  E("__prep('%s',%d,'dawnhill');for(let i=0;i<9;i++)__tick(33);{let i=0;for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}else{m.hp=m.mhp=1e15;if(%d&&i++)m.dead=1,m.resp=999;else if(%d){m.x=1900;m.y=M.ground;m.x0=1890;m.x1=1910;m.dead=m.dying=0}}}P.x=1500;P.y=M.ground;P.ground=true;P.dir=1;P.cd={};P.actT=0;0"%(j,l,rep,rep));E("for(let i=0;i<20;i++)__tick(33);keys.right=%d;useSkill('%s');0"%(1 if keys else 0,k))
  r=[]
  for i in range(60):
   if i==20:E("keys.right=0;0")
   if rep:E("P.mp=P.mmp;useSkill('%s');0"%k)
   E("P.god=9;__tick(33);0")
   if i%3==0:r.append(E("[Math.round(P.x),Math.round(M.ground-P.y),Math.round(P.vx),P.ground?'地':P.sw&&P.sw.t<P.sw.T?'飛':'滑',bldL.length].join('/')"))
   if i in shots:pg.screenshot(path=f'/tmp/hk_{nm}_{shots.index(i)}.jpg',type='jpeg',quality=85)
  print(k,r)
 print(pg.errs)
for n in'ABC':subprocess.run(f"montage /tmp/hk_{n}_[0-3].jpg -tile 2x2 -geometry 960x540+0+0 /tmp/hkm_{n}.jpg",shell=True)
