import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.evaluate(CLK)
  print(E("(()=>{__prep('sen10',1000,'dawnhill');for(let i=0;i<20;i++)__tick(33);P.cd={};P.actT=0;P.god=0;useSkill('sen10b');const a=!!P.kr;P.hp=0;for(let i=0;i<5;i++)__tick(17);const b=!!P.kr;doRevive();for(let i=0;i<60;i++)__tick(17);P.cd={};P.actT=0;useSkill('sen10b');const c=!!P.kr;for(let i=0;i<40;i++)__tick(17);return JSON.stringify([a,b,P.hp>0,c,!!P.kr])})()"),pg.errs)
