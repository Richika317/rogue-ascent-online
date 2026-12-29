# 魔弓士：月の弓9種と細かい部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/mg258.js').read()+';0')
 open('/tmp/mg.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#6a7aa8';x.fillRect(0,0,1900,1500);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 for(let t=2;t<11;t++){const i=t-2;at(70+i*205,230,1,()=>MK.bow(t,1,i%3?0:.5,0))}
 MK.mo(260,760,230,'#fff4c0');MK.mo(620,640,90,'#e8ecff');MK.mo(760,640,30,'#fff4c0');at(900,700,3.4,()=>MK.it('rab0',0,0));at(1220,700,3.4,()=>MK.it('rab1',0,0));at(1560,640,1.7,()=>MK.it('boat',0,0));
 at(700,1480,1.15,()=>MK.it('tgold',0,0));at(1060,1480,1.15,()=>MK.it('tsilver',0,0));MK.susuki(1300,1480,300,1);MK.susuki(1380,1480,240,-1);MK.susuki(1460,1480,340,.6);for(let i=0;i<4;i++)MK.fine(1560+(i%2)*170,1080+(i>>1)*200,70,.2+i*.15,MK.PAL[3+i*2],i,1.4)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
