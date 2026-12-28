# 精霊弓士の絵の部品の一覧
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(open('/home/claude/ra-online/se251.js').read()+';0')
 open('/tmp/sp.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1300;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1300);swapCtx(x,()=>{const at=(X,Y,z,f)=>{cx.save();cx.translate(X,Y);cx.scale(z,z);f();cx.restore()};
 [['gale',2],['tree',3],['petal',3],['king',4],['ygg',5],['thorn',6],['tsubaki',7],['seed',9],['futaba',10]].forEach(([k,t],i)=>at(330+(i%5)*370,60+(i>4?120:0),3,()=>DT.draw(SE.arS(k,t,3))));
 at(260,330,3,()=>SE.it('bird0',0,0,1,0,3));at(560,330,3,()=>SE.it('bird1',0,0,1,0,3));at(830,340,2.4,()=>SE.it('dhead',0,0,1,0,2.4));at(1120,470,1.7,()=>SE.it('hand',0,0,1,0,2.4));at(1560,360,1.2,()=>SE.it('lotusB',0,0,1,0,1.8));
 at(60,520,3,()=>SE.leaf(0,0,-.4,22,'#4ab04a'));at(170,520,3,()=>SE.petal(0,0,-.4,16,'#ffb4d2'));at(280,520,3,()=>SE.flower(0,0,9,'#ffe06a'));at(390,520,3,()=>SE.sakura(0,0,11));at(500,520,3,()=>SE.tsubaki(0,0,10));at(650,560,2,()=>SE.lotus(0,0,40));
 at(800,560,3,()=>SE.mush(0,0,1,'#e8483a',0));at(930,560,3,()=>SE.mush(0,0,1,'#8a6ae0',1));at(90,650,3,()=>SE.bfly(0,0,1,'#6ab8ff',1));at(230,650,3,()=>SE.bfly(0,0,1,'#ff9ac8',.4));at(370,660,3,()=>SE.wisp(0,0,7,SE.PAL[4].g,0));
 at(560,700,1,()=>SE.root([[0,0],[40,-30],[90,-20],[140,-70],[200,-60],[260,-120]],26,'#7a5230',{lf:'#4ab04a',L:18}));
 at(220,1280,1.25,()=>SE.tree('oak',0,0));at(700,1280,1.25,()=>SE.tree('sakura',0,0));at(1180,1280,1.25,()=>SE.tree('ygg',0,0));at(1640,1280,1.25,()=>SE.tree('young',0,0))});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
