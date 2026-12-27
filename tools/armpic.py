import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/am.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1100;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1100);swapCtx(x,()=>{for(let i=0;i<9;i++){x.save();x.translate(180+(i%5)*375,150+(i/5|0)*300);x.scale(1.9,1.9);AMR(i+2);AMX[i+2]();x.restore();pxNinPut('xv'+(i+2),110+i*200,700,1.5,0,0,1);pxNinPut('xv'+(i+2),80+i*110,900,.45,0,0,1)}pxNinPut('xvpalm',1700,480,2,0,0,1)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
