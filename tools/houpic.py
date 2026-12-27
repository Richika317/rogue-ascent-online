import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/hp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1180;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1180);swapCtx(x,()=>{for(let f=0;f<9;f++){x.save();x.translate(150+(f%5)*370,330+(f/5|0)*350);x.scale(2.4,2.4);DOT.RB.draw(0,0,1,'stand',0,null,f,1);x.restore()}['stand','walk','attack','jump','climb','sit','crouch','hit'].forEach((p,i)=>{DOT.RB.draw(110+i*130,900,1,p,.3,.1,(i*2)%9,1)});for(let t=2;t<11;t++){x.save();pxNinPut('xh'+t,120+(t-2)*200,1050,.9,0,0,1);pxNinPut('xh'+t,1200+(t-2)*70,880,.25,0,0,1);x.restore()}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
