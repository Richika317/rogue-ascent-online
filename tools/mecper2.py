import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
  for t in(5,8,10):print(t,E("""(()=>{const c=document.createElement('canvas');c.width=1280;c.height=720;const x=c.getContext('2d');const o=[];swapCtx(x,()=>{for(const q of[{},{wk:1},{fl:1},{at:.5}]){let m=0,s=performance.now();for(let i=0;i<8;i++){const a=performance.now();mcBody(%d,600,600,1,1,{...q,T:i*.0568});x.getImageData(0,0,1,1);m=Math.max(m,performance.now()-a)}const f=performance.now()-s;s=performance.now();for(let i=0;i<80;i++)mcBody(%d,600,600,1,1,{...q,T:(i%%8)*.0568,tr:null});x.getImageData(0,0,1,1);o.push(Object.keys(q)+' 初回最大'+m.toFixed(0)+' 平均'+((performance.now()-s)/80).toFixed(1))}});return o.join(' / ')})()"""%(t,t)))
