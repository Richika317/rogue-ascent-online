import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/drone.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1530;c.height=1130;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1530,1130);x.imageSmoothingEnabled=false;swapCtx(x,()=>{for(let t=2;t<11;t++){const i=t-2;x.save();x.translate(255+(i%3)*510,150+Math.floor(i/3)*300);pxNinPut('xh'+t,0,0,2.6,0,0,1);x.restore();const g=hoImg(t);x.drawImage(g,60+i*160,930,g.width*3,g.height*3);x.drawImage(g,60+i*160,1070,g.width*1.6,g.height*1.6)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
