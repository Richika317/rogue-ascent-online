import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/mt.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1020;const x=c.getContext('2d');x.fillStyle='#5a6488';x.fillRect(0,0,1900,1020);const t0=performance.now();for(let i=2;i<11;i++)metBake(i);window._ms=performance.now()-t0;swapCtx(x,()=>{for(let i=0;i<9;i++){x.save();x.translate(190+(i%5)*375,190+(i/5|0)*370);x.scale(2,2);MR[i+2]();x.restore();pxNinPut('xm'+(i+2),80+i*150,840,.8,0,0,1);pxNinPut('xm'+(i+2),80+i*150,950,.35,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs,pg.evaluate("window._ms"))
