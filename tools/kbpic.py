# からくり弓士：機械弓9種と大きな部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/kb255.js').read()+';0')
 open('/tmp/kb.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1500);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 for(let t=2;t<11;t++){const i=t-2;at(170+(i%5)*370,150+(i>4?300:0),1.9,()=>KA.xbow(t,1.9/1.9,0,0))}
 at(230,1000,1,()=>DT.draw(KA.big('fist')));at(520,820,1,()=>DT.draw(KA.big('arm')));at(1230,900,1,()=>DT.draw(KA.big('fort')));at(900,1250,1,()=>{DT.draw(KA.big('dome'));DT.draw(KA.big('base'))});KA.bgear(1600,1260,200,18,.2,'#c89a40',{sp:7});KA.lbeam(60,1420,700,1440,26,KA.PAL[5].g,.2,1)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
