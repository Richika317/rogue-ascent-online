# 部品の一覧： pic.py 出力 幅 高さ "描く式" ファイル…
import sys,base64;sys.path.insert(0,'/tmp')
from base import *
out,w,h,js,*fs=sys.argv[1:]
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 for f in fs:E(open('/home/claude/ra-online/%s.js'%f).read()+';0')
 open(out,'wb').write(base64.b64decode(E("(()=>{const c=document.createElement('canvas');c.width=%s;c.height=%s;const x=c.getContext('2d');x.fillStyle='#4a5a88';x.fillRect(0,0,%s,%s);swapCtx(x,()=>{const at=(X,Y,f)=>{cx.save();cx.translate(X,Y);f();cx.restore()};%s});return c.toDataURL().split(',')[1]})()"%(w,h,w,h,js))));print(pg.errs[:3])
