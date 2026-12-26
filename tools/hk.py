import sys;sys.path.insert(0,'/tmp')
from spd import *
import subprocess
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300);pg.evaluate(CLK)
 def go(job,lv,mp,sk,keysq,n,name,shots,x=700):
  E("__prep('%s',%d,'%s');for(let i=0;i<20;i++)__tick(33);for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}else m.hp=m.mhp=1e15;P.x=%d;P.y=M.ground;P.vx=P.vy=0;P.ground=true;P.dir=1;P.rope=null;P.cd={};P.actT=0;0"%(job,lv,mp,x))
  for _ in range(30):E("__tick(33);0")
  tr=[]
  for i in range(n):
   for k in('left','right','up','down'):E("keys.%s=%d;0"%(k,1 if k in keysq(i) else 0))
   E("P.god=9;P.mp=P.mmp;if('%s'&&(%s))useSkill('%s');__tick(33);0"%(sk,'1' if sk else '0',sk))
   if i%4==0:tr.append(E("[Math.round(P.x),Math.round(M.ground-P.y),Math.round(P.vx),+(P.swA||0).toFixed(2),P.mvU?P.mvU['%s']||0:0,P.ground?1:0].join('/')"%sk))
   if i in shots:pg.screenshot(path=f'/tmp/hk_{name}_{shots.index(i)}.jpg',type='jpeg',quality=85)
  E("keys.left=keys.right=keys.up=keys.down=0;0");print(name,tr,flush=True)
 go('hei10',1000,'dawnhill','hei4d',lambda i:['right'],60,'R',[4,12,20,32])
 go('hei2',130,'skygarden','hei2f',lambda i:['right','up'] if i<16 else ['right'],70,'U',[3,8,14,30])
 go('hei2',130,'skygarden','hei2f',lambda i:['up'] if i<22 else ['down'],60,'V',[4,14,26,32])
 go('hei10',1000,'dawnhill','hei5d',lambda i:[],50,'M',[2,5,9,16],1500)
 print(pg.errs);b.close()
for n in'RUVM':subprocess.run(f"montage /tmp/hk_{n}_[0-3].jpg -tile 2x2 -geometry 960x540+0+0 /tmp/hkm_{n}.jpg",shell=True)
