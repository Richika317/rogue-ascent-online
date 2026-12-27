import sys,base64;sys.path.insert(0,'/tmp')
from base import *
F=sys.argv[1] if len(sys.argv)>1 else 'dbg.html'
with sync_playwright() as pw:
 b,pg=start(pw,f=F);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/mc.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1500);x.imageSmoothingEnabled=false;swapCtx(x,()=>{const pil=(X,Y)=>{x.save();x.translate(X,Y);x.scale(.62,.62);drawChibi(0,0,1,'stand',0,myLook(),1,'ch_x');x.restore()};
 for(let t=2;t<11;t++)mcBody(t,100+(t-2)*208,350,.95,1,{T:1});
[[2,{fl:1}],[3,{fl:1}],[4,{fl:1}],[5,{fl:1}],[6,{fl:1}],[7,{fl:1}],[8,{fl:1}],[9,{fl:1}],[10,{fl:1}]].forEach(([t,q],i)=>mcBody(t,110+i*208,720,.95,1,{T:1,...q}));for(let t=2;t<11;t++)mcBody(t,70+(t-2)*110,890,.95,1,{T:1});drawChibi(1050,890,1,'stand',0,myLook(),1,'ch_x');mcBody(5,1250,890,.95,1,{T:1,cr:1});mcBody(10,1500,890,.95,-1,{T:1,wk:1});
 for(let t=2;t<11;t++){pxNinPut('xrw'+t,60+(t-2)*208,1010,1.2,0,0,1);pxNinPut('xrh'+t,160+(t-2)*208,1010,1.1,0,0,1);pxNinPut('xrb'+t,60+(t-2)*208,1230,1.1,0,0,1);pxNinPut('xrs'+t,160+(t-2)*208,1230,1.1,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
