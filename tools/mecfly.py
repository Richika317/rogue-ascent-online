import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.evaluate(CLK);pg.wait_for_timeout(200)
  T=lambda n:E("for(let i=0;i<%d;i++)__tick(33);0"%n)
  for t,lv,k in((4,300,'mec4d'),(6,590,'mec5d'),(9,890,'mec5d'),(10,995,'mec5d')):
    E("__prep('mec%d',%d,'eclipsekeep');P.god=9;P.x=900;P.dir=1;0"%(t,lv));T(10);E("P.cd={};P.actT=0;useSkill('%s');keys.up=1;0"%k);T(10);E("keys.up=0;keys.right=1;0");T(20);x0=E("P.x");T(20);x1=E("P.x");E("keys.right=0;0");n=0
    while E("P.flyT>0") and n<40:T(30);n+=1
    print(t,'速さ',round((x1-x0)/.66),'飛んだ秒',round(1.65+n*.99,1),E("[P.x|0,P.y|0].join()"));
  E("keys.up=1;0");T(5);E("keys.up=0;pressed.jump=1;0");T(2);print('ジャンプでおりる',E("P.flyT"));T(40);E("pressed.jump=0;P.cd={};P.actT=0;useSkill('mec5d');0");T(12);a=E("P.flyT>1e8");E("P.cd={};P.actT=0;useSkill('mec5d');0");T(1);print('もう一度',a,E("P.flyT"));print(pg.errs[:3])
