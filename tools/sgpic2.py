# 大魔術師の絵の部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/sg260.js').read()+';0')
 open('/tmp/gp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#5a6a98';x.fillRect(0,0,1900,1500);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 at(150,150,1.3,()=>SG.mc(0,0,100,0,'a',SG.PAL[3].g,1,6));at(430,150,1.3,()=>SG.mc(0,0,100,0,'b',SG.EL.fire,1,5));at(720,150,1.3,()=>SG.mc(0,0,100,.3,'c',SG.PAL[8].g,.4,7));
 at(930,230,1,()=>SG.ice(0,0,160,60));at(1010,230,1,()=>SG.ice(0,0,110,44,.2));at(1110,150,1,()=>SG.snow(0,0,50,.2));at(1230,60,1,()=>SG.bolt(0,0,40,200,3,SG.EL.thunder));at(1380,150,1,()=>SG.rock(0,0,60,.3));
 ['fire','water','wind','thunder'].forEach((k,i)=>at(1520+i*100,150,1,()=>SG.spirit(k,0,0,24,.3)));
 for(let i=0;i<5;i++)at(90+i*150,400,2.2,()=>SG.it('bk'+i,0,0,1,0,2.4));at(860,400,2.2,()=>SG.it('open',0,0,1,0,2.4));at(1040,400,3,()=>SG.it('stone',0,0,1,0,3));at(1180,400,1.6,()=>SG.sheet(0,0,40,52,.2));for(let i=0;i<10;i++)at(1300+i*56,400,1,()=>SG.rune(0,0,40,i,'#ffe46a',3));
 for(let t=2;t<11;t++)at(1500+((t-2)%5)*90,t<7?800:1100,1.5,()=>SG.staff(t,1,0));for(let i=0;i<3;i++)SG.fine(1000+i*8,1300,70,.3,SG.PAL[3+i*2].g,i,1.3);at(1150,1400,1,()=>SG.mc(0,0,160,0,'z',SG.PAL[4].g,1,6));for(let i=0;i<9;i++)at(120+i*110,1330,1,()=>SG.staff(i+2,2,0));at(200,1040,2.3,()=>SG.it('quill',0,0,1,0,2.4));at(700,1040,1.5,()=>{SG.it('doorF',0,0,1,0,2.4);SG.it('doorL',-76,0,1,0,2.4);cx.scale(-1,1);SG.it('doorL',-76,0,1,0,2.4)});at(1300,1040,2,()=>SG.it('shelf',0,0,1,0,2.4))});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
