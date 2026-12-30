import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 for f in('jb261','rj261'):E(open('/home/claude/ra-online/%s.js'%f).read()+';0')
 open('/tmp/rj.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1900;const x=c.getContext('2d');x.fillStyle='#5a6a98';x.fillRect(0,0,1900,1900);swapCtx(x,()=>{
 for(let t=2;t<11;t++){cx.save();cx.translate(100+(t-2)*205,290);RJ.staff(t,2.1,0);cx.restore()}
 for(let i=0;i<7;i++)RJ.paw(60+i*60,560,1.5,RJ.RBW[i],i*.2);RJ.fang(5,680,580,2);RJ.fang(2,840,580,1.4);RJ.circ(980,600,110,0,6);RJ.circ(1230,600,110,.2,7,.4);for(let i=0;i<3;i++)RJ.fox(1400+i*80,600,24+i*6,i*.4);JB.fine(1720,590,80,.3,RJ.PAL[4].g,1,1.3,(X,Y,i,a,s)=>RJ.paw(X,Y,s*.4,RJ.PAL[4].g[1],a));
 RJ.head(200,900,2.2,0,1,'#3a5ad0','#ffb04a');RJ.head(560,900,1.3,.2,1,'#3a9a5a','#e0f07a');RJ.neck([[640,1000],[700,900],[800,860],[840,760]],16,'#3a9a5a','#f0f0c0');RJ.whale(1080,860,1.6,1);RJ.hoof(1420,960,1.1);RJ.hand(1600,960,1.1,'#6a7ad0');RJ.jaw(1780,860,.9,6,40);
 RJ.turtle(620,1560,2.6)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
