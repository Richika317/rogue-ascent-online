import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/hd.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1500;c.height=1000;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1500,1000);swapCtx(x,()=>{for(let i=0;i<9;i++){x.save();x.translate(130+(i%5)*300,190+(i/5|0)*330);x.scale(1.9,1.9);MO['xrh'+(i+2)]();x.restore()}for(let t=2;t<11;t++){x.save();x.beginPath();x.rect((t-2)*166,680,164,320);x.clip();x.translate(-0,0);mcBody(t,70+(t-2)*166,1560,3.1,1,{T:1,nw:1});x.restore()}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
