# 星詠み：星の杖9種と細かい惑星・銀河の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/hy259.js').read()+';0')
 open('/tmp/hy.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#5a6a98';x.fillRect(0,0,1900,1500);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 for(let t=2;t<11;t++){const i=t-2;at(110+i*205,300,2.2,()=>HY.staff(t,1,0))}
 Object.keys(HY.PLN).forEach((k,i)=>HY.planet(k,130+i*205,700,k==='sun'?70:80));HY.planet('saturn',260,1180,160);HY.planet('earth',640,1200,34);HY.planet('jup',740,1200,20);
 HY.galaxy(1100,1180,260,.3,HY.PAL[3].g,1,'v');HY.galaxy(1600,1250,240,1,HY.PAL[6].g,.5,'b');HY.galaxy(1600,1000,90,1,['#c02a7a','#ff8ac8','#fff0f6'],.5,'p');for(let i=0;i<3;i++)HY.fine(720+i*10,960,70,.3,HY.PAL[4+i*2],i,1.4)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
