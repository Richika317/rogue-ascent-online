# 狙撃手の絵の部品の一覧（gou249.js を直接読みこむ）
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/gou249.js').read()+';0')
 open('/tmp/gp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1350;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1350);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};for(let t=2;t<11;t++){const i=t-2;at(345+(i%5)*375,60+(i>4?110:0),2.6,()=>DT.draw(GU.arS(t,3)));at(105+i*205,470,1,()=>GU.bow(t,1.2,.5,t))}
 [-1,0,1,2].forEach((f,i)=>at(110+i*190,850,1.5,()=>GU.hk(3,1,f)));at(870,850,1.5,()=>GU.hk(5,1,1));at(1060,850,1.5,()=>GU.hk(7,1,2));at(1330,850,1.7,()=>DT.draw(GU.drag()));at(170,1150,1.2,()=>DT.draw(GU.moon()));at(460,1150,1.2,()=>DT.draw(GU.sun()));at(800,1140,.9,()=>DT.draw(GU.mato()))});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
