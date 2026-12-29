# 精霊弓士：弓9種と大きな部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/sf257.js').read()+';0')
 open('/tmp/sf.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1700;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1700);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 for(let t=2;t<11;t++){const i=t-2;at(70+i*205,230,1,()=>SE.bow(t,1,i%3?0:.5,0))}
 at(230,950,1,()=>SE.tree('oak',0,0,1));at(650,950,1,()=>SE.tree('sakura',0,0,1));at(1070,950,1,()=>SE.tree('ygg',0,0,1));at(1480,950,1,()=>SE.tree('young',0,0,1));
 for(let i=0;i<5;i++)SE.mushB(110+i*170,1180,1.3,i,i%2);at(1100,1380,1,()=>DT.draw(SE.big('hand')));at(1330,1200,1,()=>DT.draw(SE.big('arm')));at(1560,1500,1,()=>DT.draw(SE.big('lotus')));
 SE.rootF([[60,1650],[120,1560],[200,1580],[280,1480],[380,1500],[460,1400],[560,1420]],34,'#7a5230',{lf:'#4ab04a',L:16,moss:1});for(let i=0;i<4;i++)SE.fine(200+i*160,1320,70,.2+i*.15,SE.PAL[3+i],i,1.4,i%2)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
