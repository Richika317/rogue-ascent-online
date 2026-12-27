import sys,base64;sys.path.insert(0,'/tmp')
from base import *
F=sys.argv[1] if len(sys.argv)>1 else 'dbg.html'
with sync_playwright() as pw:
 b,pg=start(pw,f=F);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/bt.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1500);x.imageSmoothingEnabled=false;swapCtx(x,()=>{const pil=(X,Y)=>{x.save();x.translate(X,Y);x.scale(.62,.62);drawChibi(0,0,1,'stand',0,myLook(),1,'ch_x');x.restore()};
 for(let t=2;t<11;t++)btBody(t,105+(t-2)*208,390,1.75,1,{T:1});
 [[2,{wk:.6}],[3,{wk:1.6}],[4,{wk:2.6}],[5,{wk:3.6}],[7,{wk:4.6}],[8,{wk:5.6}],[9,{wk:1}],[10,{fl:1}],[4,{fl:1}]].forEach(([t,q],i)=>btBody(t,110+i*208,600,1.1,1,{T:1,...q}));
 [[2,{at:.15}],[3,{at:.4}],[5,{at:.6}],[6,{at:.45,a2:1}],[7,{ro:.5}],[9,{ro:.5}],[8,{up:1}],[2,{cr:1}],[5,{wi:1}]].forEach(([t,q],i)=>btBody(t,110+i*208,850,1.1,i%4===3?-1:1,{T:1,...q}));drawChibi(30,1010,1,'stand',0,myLook(),1,'ch_x');for(let t=2;t<11;t++)btBody(t,80+(t-2)*90,1010,.72,1,{T:1});
 for(let t=2;t<11;t++){pxNinPut('xra'+t,60+(t-2)*208,1130,1,0,0,1);pxNinPut('xre'+t,160+(t-2)*208,1130,1,0,0,1);pxNinPut('xrx'+t,60+(t-2)*208,1340,1,0,0,1);pxNinPut('xro'+t,160+(t-2)*208,1340,1,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
