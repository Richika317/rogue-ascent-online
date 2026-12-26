
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/robo.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1620;c.height=900;const x=c.getContext('2d');x.fillStyle='#5a6a88';x.fillRect(0,0,1620,900);swapCtx(x,()=>{for(let t=0;t<9;t++){['stand','attack','walk','jump','sit'].forEach((p,i)=>{x.save();x.translate(90+t*180,150+i*170);x.scale(1.5,1.5);const g=DOT.RB.build(t,p,1);x.imageSmoothingEnabled=false;x.drawImage(g,-92,-88-10,216,168);x.restore()});x.save();x.translate(140+t*180,40);x.scale(.5,.5);MO['xh'+(t+2)](0);x.restore()}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
