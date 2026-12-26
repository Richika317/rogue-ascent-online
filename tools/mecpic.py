import sys,base64;sys.path.insert(0,'/tmp')
from base import *
F=sys.argv[1] if len(sys.argv)>1 else 'dbgm.html'
with sync_playwright() as pw:
 b,pg=start(pw,f=F);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/mc.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1900;c.height=1500;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1900,1500);x.imageSmoothingEnabled=false;swapCtx(x,()=>{const pil=(X,Y)=>{x.save();x.translate(X,Y);x.scale(.62,.62);drawChibi(0,0,1,'stand',0,myLook(),1,'ch_x');x.restore()};
 for(let t=2;t<11;t++){const i=t-2;mcBody(t,110+i*208,480,2,1,{T:1,pil})}
 [{T:1,pil},{T:1,wk:.6,pil},{T:1,wk:1.9,pil},{T:1,wk:3.5,pil},{T:1,at:.2,pil},{T:1,at:.42,pil},{T:1,at:.7,pil},{T:1,up:1,pil},{T:1,fl:1,pil}].forEach((p,i)=>{mcBody(5,110+i*208,760,1,1,p);mcBody(8,110+i*208,1010,1,i%2?-1:1,p)});drawChibi(30,760,1,'stand',0,myLook(),1,'ch_x');
 for(let t=2;t<11;t++){pxNinPut('xrw'+t,110+(t-2)*208,1150,1.3,0,0,1);pxNinPut('xrh'+t,60+(t-2)*208,1360,1,0,0,1);pxNinPut('xrb'+t,160+(t-2)*208,1360,.8,0,0,1);pxNinPut('xrq'+t,160+(t-2)*208,1360,.8,0,0,1)}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
