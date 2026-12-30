import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/bi263.js').read()+';0')
 open('/tmp/bi.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1800;const x=c.getContext('2d');x.fillStyle='#4a5a88';x.fillRect(0,0,1900,1800);swapCtx(x,()=>{
 for(let t=2;t<11;t++){cx.save();cx.translate(100+(t-2)*205,290);BI.staff(t,2.1,0);cx.restore()}
 BI.wing(200,720,1.2,1);BI.wing(180,720,1.2,-1);BI.halo(190,520,40);BI.rose(520,640,120,0,4);BI.rose(790,640,120,0,8);BI.cross(1010,640,1.1);BI.swd(1160,760,1.1);BI.bell(1330,740,1.5);BI.scale(1640,560,1.4,.12);
 BI.gate(300,1300,1.4,.6);BI.lily(640,1200,1.8);BI.lamp(780,1100,1.8);BI.cloud(960,1120,1.5);BI.ark(1450,1300,1.6);BI.gate(780,1700,.9,0)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
