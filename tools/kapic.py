# からくり弓士の絵の部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/ka250.js').read()+';0')
 open('/tmp/kp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1250;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1250);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};for(let t=2;t<11;t++){const i=t-2;at(330+(i%5)*370,60+(i>4?110:0),3,()=>DT.draw(KA.shS(t,3)))}
 ['bomb','missile','dart','drone','sat','hand','bluep'].forEach((k,i)=>at(90+i*150,360,2.2,()=>KA.it(k,0,0,1,0,2.4)));at(1270,480,1.6,()=>KA.it('fist',0,0,1,0,2.4));at(1640,440,1.3,()=>KA.it('button',0,0,1,0,2.4));
 at(110,760,2,()=>KA.sum('sm_turret',0));at(330,760,2,()=>KA.sum('sm_turret',1));at(600,760,1.7,()=>KA.sum('sm_cannon',0));at(900,760,1.7,()=>KA.sum('sm_cannon',1));at(1200,790,1.6,()=>KA.sum('sm_titan',0));at(1450,790,1.6,()=>KA.sum('sm_titan',1));at(950,1150,1.5,()=>KA.it('fort',0,0,1,0,1.8));for(let i=0;i<4;i++)KA.gear(140+i*120,1050,[50,34,24,16][i],[14,12,10,8][i],.2,['#c89a40','#e8c06a','#9aa8b8','#b8794a'][i])});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
