# 星詠みの絵の部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/hs253.js').read()+';0')
 open('/tmp/hp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1100;const x=c.getContext('2d');x.fillStyle='#5a6a98';x.fillRect(0,0,1900,1100);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 [['lance',3],['zodiac',5],['scorp',7],['red',9],['seed',10]].forEach(([k,t],i)=>at(360+i*370,80,3,()=>DT.draw(HY.arS(k,t,3))));
 at(90,260,3,()=>HY.st5(0,0,20));at(230,260,3,()=>HY.st5(0,0,20,'#8ab4ff',.3));at(350,260,3,()=>HY.tw(0,0,14,'#ffe46a'));at(520,260,2.4,()=>HY.bhole(0,0,22,0));at(760,260,2,()=>HY.comet(0,0,-.4,120,12,HY.PAL[4].g));at(1100,270,1,()=>HY.armil(0,0,110,.6));
 Object.keys(HY.PLN).forEach((k,i)=>at(130+i*200,520,1.6,()=>HY.planet(k,0,0)));
 at(330,860,2,()=>HY.galaxy(0,0,100,.3,HY.PAL[3].g,1,'v'));at(900,860,2.4,()=>HY.galaxy(0,0,100,1,HY.PAL[6].g,.5,'b'));at(1500,860,2.4,()=>HY.galaxy(0,0,100,2,['#c02a7a','#ff8ac8','#fff0f6'],.5,'p'))});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
