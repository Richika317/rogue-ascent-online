import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(300);pg.evaluate(CLK)
 for j,k,l,keys in(('tsu2','tsu2f',130,''),('tsu2','tsu2f',130,'up'),('tsu3','tsu3g',250,''),('tsu10','tsu4d',1000,'right'),('tsu10','tsu5d',1000,'right')):
  E("__prep('%s',%d,'%s');for(let i=0;i<9;i++)__tick(33);for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}else m.hp=m.mhp=1e15;P.x=1500;P.y=M.ground;P.ground=true;P.dir=1;P.cd={};P.actT=0;0"%(j,l,'skygarden' if l<900 else 'dawnhill'));E("__tick(33);keys.up=keys.right=0;%s;0"%("keys.%s=1"%keys if keys else '0'))
  r=[]
  for i in range(36):
   E("P.mp=P.mmp;if(%d)useSkill('%s');__tick(33);0"%(1 if i==0 or l>900 else 0,k))
   if i%3==0:r.append(E("[Math.round(P.x),Math.round(M.ground-P.y),P.ground?'地':P.hang>0?'止':'空',TSB.filter(b=>b.s).length].join('/')"))
   if l>900 and i in(8,9):pg.screenshot(path=f'/tmp/tsm_{k}_{i}.jpg',type='jpeg',quality=88)
  print(k,keys,r)
 print(pg.errs)
