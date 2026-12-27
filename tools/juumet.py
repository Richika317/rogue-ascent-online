import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open('/tmp/jl.png','wb').write(base64.b64decode(E("""(()=>{const c=document.createElement('canvas');c.width=1530;c.height=1130;const x=c.getContext('2d');x.fillStyle='#8a9ab8';x.fillRect(0,0,1530,1130);x.imageSmoothingEnabled=false;swapCtx(x,()=>{for(let t=2;t<11;t++){const i=t-2;x.save();x.translate(255+(i%3)*510,150+Math.floor(i/3)*300);pxNinPut('xrye'+t,0,0,1.9,0,0,1);x.restore();['a','b','c','d','e','u'].forEach((q,j)=>{const n='xry'+q+t;x.save();x.translate(60+i*165+(j%3)*52,950+(j/3|0)*80);x.scale(.32,.32);MO[n](0);x.restore()})}});return c.toDataURL().split(',')[1]})()""")));print(pg.errs)
