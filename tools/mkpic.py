# 魔弓士の絵の部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/mk252.js').read()+';0')
 open('/tmp/mp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1250;const x=c.getContext('2d');x.fillStyle='#6a7aa8';x.fillRect(0,0,1900,1250);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 [['moon',2],['prism',3,'#ff5a5a'],['prism',3,'#4ac8ff'],['pierce',3],['pierce',5],['tmoon',4],['cres',5],['full',6],['fang',7],['needle',8],['newm',9],['brush',10]].forEach(([k,t,c],i)=>at(320+(i%5)*370,70+((i/5)|0)*130,3,()=>DT.draw(MK.arS(k,t,3,c))));
 at(110,520,1,()=>MK.mo(0,0,90,'#fff4c0'));at(310,520,1,()=>MK.mo(0,0,70,'#e8ecff'));at(470,520,3,()=>MK.cres(0,0,18,0,'#fff4c0'));at(600,520,3,()=>MK.cres(0,0,18,.6,'#b0bcff',.7));for(let i=0;i<8;i++)at(720+i*70,470,1,()=>MK.phase(0,0,28,i/8));
 at(760,580,3,()=>MK.drop(0,0,9,'#dffbff'));at(880,570,3,()=>MK.prim(0,0,12));at(1010,640,1,()=>MK.susuki(0,0,200,1));at(1090,640,1,()=>MK.susuki(0,0,160,-1));
 at(1300,560,3,()=>MK.it('rab0',0,0,1,0,3));at(1560,560,3,()=>MK.it('rab1',0,0,1,0,3));at(300,860,1.6,()=>MK.it('boat',0,0,1,0,2.4));
 at(800,1230,1.3,()=>MK.it('tgold',0,0));at(1200,1230,1.3,()=>MK.it('tsilver',0,0))});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
