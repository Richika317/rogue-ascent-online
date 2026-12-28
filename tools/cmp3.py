# 見た目の見本：cmp3.py ファイル 出力の頭
import sys,io,base64;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
f,out=sys.argv[1],sys.argv[2]
with sync_playwright() as pw:
  b,pg=start(pw,1920,1080,f);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(300)
  E("__prep('tenkyuushin',480,'eclipsekeep');enterMap('town',1560);P.dir=-1;0");pg.wait_for_timeout(2500);pg.screenshot(path=out+'_town.png')
  sm='true' if 'C' in f else 'false'
  open(out+'_gear.png','wb').write(base64.b64decode(E("""(async()=>{const c=document.createElement('canvas');c.width=1500;c.height=560;const x=c.getContext('2d');x.fillStyle='#3a4456';x.fillRect(0,0,1500,560);x.imageSmoothingEnabled=%s;x.imageSmoothingQuality='high';const S=['wpn','head','body','bottom','shoes','glove','sub','cape'];let row=0;
 for(const[cls,lv,w]of[['sniper',430,'bow'],['kyo2',880,'kyoken']]){for(let i=0;i<S.length;i++){const it=makeCls(makeItem(lv,{rar:2,slot:S[i],lv}),cls);it.lv=lv;const s=icon(it),m=s.match(/<svg[\\s\\S]*?<\\/svg>/)||s.match(/<img[^>]*src="([^"]+)"/);let u=m&&m[1];if(m&&!u){let v=m[0];if(!/xmlns=/.test(v))v=v.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"');v=v.replace('<svg','<svg width="248" height="248"');if(%s)v=v.replace(/pixelated/g,'auto');u='data:image/svg+xml;utf8,'+encodeURIComponent(v)}if(!u)continue;const im=new Image();im.src=u;await im.decode().catch(e=>0);x.drawImage(im,6+i*128,10+row*270,124,124)}
  const T=ICO.T[tierOf(lv)],ev={head:T.m,body:T.m,bottom:tint(T.t,-.15),shoes:T.h,glove:T.t,cape:T.g,w,wl:tierOf(lv),hl:tierOf(lv),hj:cls};for(const[p,X]of[['stand',1130],['attack',1360]])swapCtx(x,()=>{x.save();x.translate(X,250+row*270);x.scale(2.6,2.6);drawChibi(0,0,1,p,.12,lookOf(cls,{hair:'#8a5a3a',hs:2,fc:0,col:'#888',skin:'#ffe4d0'},ev),1,'');x.restore()});row++}
 return c.toDataURL('image/png').split(',')[1]})()"""%(sm,sm))));print(pg.errs[:2])
