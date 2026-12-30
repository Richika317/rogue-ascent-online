import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/mj262.js').read()+';0')
 open('/tmp/mj.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1900;const x=c.getContext('2d');x.fillStyle='#5a6a98';x.fillRect(0,0,1900,1900);swapCtx(x,()=>{
 for(let t=2;t<11;t++){cx.save();cx.translate(100+(t-2)*205,230);MJ.staff(t,2.2,0);cx.restore()}
 for(let i=0;i<4;i++){MJ.heart(70+i*90,450,1.8-i*.35,MJ.RBW[i]);MJ.pst(70+i*90,540,1.8-i*.35,MJ.RBW[i+2],0,i%2)}MJ.bow(440,480,1.8,'#ff8ab8');for(let i=0;i<4;i++)MJ.sword(560+i*90,600,1.2,3+i,0);MJ.candy(980,490,1.3,'#ff6a9a',.3);MJ.balloon(1090,480,1.6,'#7ad0ff');MJ.note(1150,480,2,'#ffe06a');
 MJ.cake(1300,600,1.5);MJ.plush('b',1500,600,1.5);MJ.plush('r',1680,600,1.5);MJ.wheel(240,900,1.8,.2);MJ.moon(700,900,1.5);for(let i=0;i<4;i++)MJ.book(i,1050+i*210,1000,1.6);MJ.stg(620,1640,1.7);MJ.rainbow(1500,1700,260,240,13,1,1)});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
