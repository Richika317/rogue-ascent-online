import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E)
  E("__prep('sen10',1000,'skygarden');0");pg.wait_for_timeout(500)
  print('実時間',E("P.cd={};P.actT=0;P.mp=P.mmp;P.dir=1;window.__x=P.x;useSkill('sen4a');!!P.kr"));pg.wait_for_timeout(700);print(E("[!!P.kr,P.hp>0,Math.round(P.x-__x)]"),pg.errs)
  pg.evaluate(CLK)
  for ms in(16,17,33):
    print(ms,E("""(()=>{P.kr=null;P.cd={};P.actT=0;P.mp=P.mmp;P.hp=P.mhp;const x=P.x;useSkill('sen4a');const r=[!!P.kr];for(let i=0;i<30;i++){__tick(%d);if(!P.kr){r.push('終わり'+i);break}}r.push(P.kr?P.kr.i+'/'+P.kr.L.length+' u'+P.kr.u:0);return JSON.stringify(r)})()"""%ms),pg.errs)
