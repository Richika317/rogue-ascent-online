import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/gs.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=900;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,900);swapCtx(x,()=>{for(let i=0;i<10;i++){x.save();x.translate(100+i*187,560);gBlade(i<9?i+2:9,480,78,.3,i===9,0);x.restore();if(i<9)pxNinPut('xg'+(i+2),90+i*187,790,1.1,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
