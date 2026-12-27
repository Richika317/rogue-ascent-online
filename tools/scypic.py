import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/sy.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1240;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1240);swapCtx(x,()=>{for(let i=0;i<9;i++){x.save();x.translate(130+(i%5)*375,430+(i/5|0)*560);jScy(i+2,262);x.restore();x.save();x.translate(1560+(i%5)*70,860+(i/5|0)*130);jScy(i+2,70);x.restore();pxNinPut('xj'+(i+2),1580+(i%5)*70,1040+(i/5|0)*80,.8,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
