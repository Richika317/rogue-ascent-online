import sys;sys.path.insert(0,'/tmp')
from base import *
names=sys.argv[1].split(',');out=sys.argv[2]
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg)
 u=pg.evaluate("c=>__e(c)","(()=>{const N='%s'.split(',');const c=document.createElement('canvas');c.width=1300;c.height=Math.ceil(N.length/5)*270;const x=c.getContext('2d');x.fillStyle='#3a4a6a';x.fillRect(0,0,c.width,c.height);swapCtx(x,()=>{N.forEach((n,i)=>{x.save();x.translate(130+i%%5*260,130+(i/5|0)*270);x.scale(1.5,1.5);MO[n](.3);x.restore();x.fillStyle='#fff';x.font='16px sans-serif';x.fillText(n,20+i%%5*260,262+(i/5|0)*270)})});return c.toDataURL('image/png')})()"%','.join(names))
 import base64;open(out,'wb').write(base64.b64decode(u.split(',')[1]));print(pg.errs)
